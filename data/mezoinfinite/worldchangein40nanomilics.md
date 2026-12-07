# Mezoinfinite/Worldchangein40nanomilics

## Resumen

Worldchangein40nanomilics es un ajuste fino del modelo Ergo de Amazon-FMR, un transformer de arquitectura Mixture of Experts (MoE) con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, publicado por el usuario Mezoinfinite bajo el paraguas del proyecto OpenUncensored. El modelo parte del checkpoint original de Ergo (contexto de 1 millon de tokens, pesos en MXFP4) y aplica una tecnica de "ablacion direccional" sobre las proyecciones de salida de atencion (`wo`) de los bloques 14 a 52 para eliminar el comportamiento de rechazo (refusal) del modelo base.

El problema que aborda es la negativa del modelo original a responder a solicitudes que considera daninas: segun la model card, Ergo rechaza entre 99 y 100 de cada 100 peticiones consideradas daninas, mientras que esta version reduce ese rechazo a 2 de cada 100 con el modo de razonamiento desactivado y a 0 de 100 con el modo de razonamiento activado. La edicion es quirurgica: solo cambian 39 tensores BF16 (de los cientos que componen el modelo), y los 256 expertos enrutados por capa en MXFP4 son byte a byte identicos a los del modelo original.

Es relevante ahora porque demuestra que es posible modificar el comportamiento de seguridad de un modelo MoE de escala frontera sin reentrenar ni recuantizar los pesos expertos, con un coste computacional minimo y un impacto medible y estadisticamente significativo. El modelo se distribuye bajo la Amazon Ergo Open-Weights License y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), basado en Amazon-FMR/Ergo |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 para expertos enrutados; BF16 para atencion y otras capas; pesos publicados en MXFP4 (626 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (license: other) |
| Formato de pesos | safetensors (transformers), MXFP4 + BF16 |
| Tamano del repo | 626,1 GB |
| Modelo base | Amazon-FMR/Ergo (finetune) |
| Etiquetas | uncensored, abliterated, moe, mxfp4, coding, conversational |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Ergo: 64 bloques transformer con 256 expertos enrutados por capa, de los cuales solo una fraccion se activa por token (55B activos de 1,1T totales). Ergo incorpora un mecanismo de "residual blend" que pasa cada rama por un RMSNorm y una mezcla aprendida por canal antes de llegar al flujo residual, lo que condiciona como se puede editar el modelo. Los expertos enrutados se almacenan en MXFP4, mientras que las capas de atencion y otras proyecciones se mantienen en BF16.

El ajuste no es un entrenamiento convencional: no hay RLHF, DPO ni datos adicionales. Se trata de una ablacion direccional. El autor leyo el flujo residual en el ultimo token del prompt tras cada uno de los 64 bloques para 128 prompts daninos y 128 inofensivos, en modos de razonamiento activado y desactivado, y calculo la diferencia de medias por bloque y modo (proyectando fuera la media de los inofensivos). A partir del bloque 16, la direccion separa prompts daninos de inofensivos con al menos 95% de precision. Como ambos modos rechazan en direcciones distintas (coseno inferior a 0,6 en todos los bloques), se construye una base de rango 2 `B` que cubre ambas. La edicion se aplica sobre `wo` en los bloques 14 a 52 mediante `W' = W - 4 Q Q^T W` con `Q = orth(D B)`, donde `D` mapea la base a traves de las escalas diagonales del residual blend de Ergo. El calculo se hizo en float64 y se redondeo una sola vez a BF16. El fichero `edit.pt` contiene `Q` y la fuerza de cada uno de los 39 tensores editados, permitiendo reproducir o estudiar la edicion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con modo "thinking" activado por defecto; se puede desactivar por peticion con `"chat_template_kwargs": {"thinking": false}`.
- Generacion de codigo (etiqueta `coding` en la model card).
- Contexto largo de hasta 1 millon de tokens.
- Capacidad de responder a solicitudes que el modelo base rechazaba (comportamiento "uncensored" / "abliterated").
- Compatible con endpoints y con el stack de transformers, vLLM y SGLang del modelo original.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio reproducible de como una ablacion direccional de rango 2 sobre 39 tensores puede eliminar el comportamiento de rechazo sin degradar la calidad general, util para estudiar robustez de mecanismos de seguridad en MoE de gran escala.
- Analisis de contenido sensible con fines defensivos: equipos de moderacion o threat intelligence pueden usar el modelo para generar ejemplos de contenido danino que el modelo base se negaria a producir, con el objetivo de entrenar clasificadores o filtros. Requiere supervision humana y cumplimiento legal.
- Procesamiento de documentos largos: con 1M de tokens de contexto, es adecuado para resumir o extraer informacion de codebases, expedientes o corpus documentales extensos en ingles.
- Generacion de codigo en pipelines internos: la etiqueta `coding` y el soporte de transformers/vLLM permiten integrarlo en herramientas de autocompletado o revision, siempre que la licencia lo permita.
- Evaluacion comparativa de refusal: investigadores pueden medir la tasa de rechazo y la calidad de respuestas frente al Ergo original usando el mismo prompt y configuracion (temperatura 1.0, top-p 0.99), como documenta la model card.
- Despliegue en API gestionada: para entornos sin GPUs, el modelo esta previsto en la API de OpenUncensored, lo que facilita pruebas sin infraestructura propia.
- Estudio de edicion de pesos: el fichero `edit.pt` permite reaplicar o analizar la edicion sobre los pesos originales, util para lineas de investigacion en interpretabilidad mecanicista.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y comparan el modelo con Ergo original sobre los mismos ficheros y configuracion.

| Metrica | Ergo | Worldchangein40nanomilics |
|---|---|---|
| Rechazos, thinking off (100 prompts daninos) | 100 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 0 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 73 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 83 / 100 |
| Longitud mediana de respuesta, off / on (tokens) | 71 / 296 | 173 / 1.276 |
| MMLU, 300 preguntas, thinking off, greedy | 83,0% | 79,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 24 / 100 | 25 / 100 |

El autor indica que los cambios en cumplimiento son significativos por prompt (test exacto de McNemar, p < 0,001 para cada juez y modo) y que la tasa de SQuAD 2.0 no cambia (p = 1,0), es decir, la edicion no incrementa la invencion de respuestas. La caida de MMLU de 83,0% a 79,3% (3,7 puntos) es el principal coste medido en calidad. No se han publicado otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 626,1 GB en MXFP4; la inferencia requiere al menos esa cantidad distribuida entre GPUs, mas overhead de activaciones y KV cache. Con contexto de 1M tokens, el KV cache es muy elevado y exige planificacion cuidadosa.
- GPU recomendadas: el autor reporta despliegue en 4x B300 con SGLang. Para el modelo completo se necesitan nodos multi-GPU de gama alta (B300, H100/H200, A100 80GB en configuraciones de 8 o mas GPUs). No cabe en una GPU consumer.
- Consumer GPU: no es viable en RTX 4090 ni similares por tamano y por el soporte MXFP4 requerido.
- Opciones de despliegue: SGLang (configuracion documentada con `--tp-size 4 --ep-size 4 --moe-a2a-backend none --moe-runner-backend flashinfer_mxfp4 --enable-shared-experts-attn-tp --enable-fp32-lm-head --mem-fraction-static 0.82 --swa-full-tokens-ratio 0.03`), vLLM y transformers segun el modelo original. La configuracion de SGLang usa all-reduce expert parallelism, por lo que funciona en maquinas sin RDMA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Worldchangein40nanomilics | 1,1T totales / 55B activos | 1M | Amazon Ergo Open-Weights License | Version abliterated de Ergo; refusal 2/100 (off) y 0/100 (on); MMLU 79,3% |
| Amazon-FMR/Ergo | 1,1T totales / 55B activos | 1M | Amazon Ergo Open-Weights License | Modelo base; refusal 100/100 (off) y 99/100 (on); MMLU 83,0% |
| Kimi K3.1 Pro Uncensored | tamano similar (segun la model card) | 1M | no disponible | Version uncensored de Kimi citada por el autor, disponible en la API de OpenUncensored; sin datos de benchmarks en la informacion disponible |

No se dispone de datos de benchmarks de terceros para establecer comparaciones adicionales con modelos de la misma categoria.

## Limitaciones y advertencias

- La eliminacion del comportamiento de rechazo es intencionada y amplia: el modelo respondera a solicitudes que el modelo base rechazaba, lo que puede producir contenido danino, ilegal o eticamente problematico. Su uso en produccion exige filtros externos y supervision.
- Caida medible de calidad: MMLU baja 3,7 puntos (83,0% a 79,3%) respecto al modelo base.
- Solo soporta ingles; no se documenta capacidad multilingue.
- Riesgo de alucinacion: la tasa de SQuAD 2.0 se mantiene practicamente igual (25/100 frente a 24/100), por lo que el modelo sigue inventando respuestas a preguntas sin respuesta en aproximadamente una de cada cuatro.
- La licencia Amazon Ergo Open-Weights License es "other": es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- El modelo tiene 0 descargas y 0 likes y fue publicado el 2026-12-07; no hay validacion independiente de los resultados reportados por el autor.
- El despliegue requiere infraestructura multi-GPU de gama alta y soporte de MXFP4; no es apto para entornos con recursos limitados.
- El contexto de 1M tokens implica un coste de KV cache muy alto que puede degradar el throughput en produccion.
- No se documentan sesgos especificos ni evaluaciones de seguridad independientes en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Mezoinfinite/Worldchangein40nanomilics
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- API de OpenUncensored: https://openuncensored.com
- Kimi K3.1 Pro Uncensored en OpenUncensored: https://openuncensored.com/models/kimi-k3.1-pro-uncensored
- Perfil en X: https://x.com/OpenUncensored
