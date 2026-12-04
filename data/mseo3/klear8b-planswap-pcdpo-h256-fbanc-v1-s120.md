# mseo3/klear8b-planswap-pcdpo-h256-fbanc-v1-s120

## Resumen

klear8b-planswap-pcdpo-h256-fbanc-v1-s120 es un ajuste fino por DPO (Direct Preference Optimization) de un modelo base de la familia Qwen3 con 8.190.735.360 parametros (aproximadamente 8,2 mil millones). Lo desarrolla el usuario mseo3 y se publica bajo licencia Apache 2.0. El modelo parte de mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, un checkpoint intermedio ya entrenado con SFT sobre formato de planes, y aplica una variante de DPO denominada "plan-contrast DPO" (pcdpo) centrada en el span de 256 tokens que siguen a la cabecera de plan.

La innovacion principal no esta en la arquitectura, que es la de Qwen3 sin modificaciones estructurales, sino en la estrategia de preferencias: en lugar de comparar respuestas distintas a la misma instruccion, el entrenamiento compara el mismo cuerpo de respuesta verificado por un juez bajo dos planes distintos, uno correcto (elegido) y otro de contraste (rechazado). Esto busca que el modelo aprenda a condicionar la generacion del cuerpo del razonamiento al plan que lo precede, penalizando cuerpos que no son coherentes con su plan.

Es un modelo de nicho, con 22 descargas y sin likes en el momento de la consulta, orientado a investigacion sobre formatos de planificacion y alineamiento condicionado. No es un modelo generalista de produccion y su model card no documenta idiomas, benchmarks ni pipeline. La fecha de creacion indicada (2026-12-02) es la que figura en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (sin modificaciones estructurales documentadas) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 exacto) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, fusionados con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 de aproximadamente 8,2 mil millones de parametros. El entrenamiento documentado es un DPO por contraste de planes sobre el checkpoint s800 del autor. La perdida se calcula sobre el span de los primeros 256 tokens del cuerpo de respuesta que siguen a la cabecera de plan (train_pcdpo_h256.parquet). Los pares se construyen con el mismo cuerpo verificado por un juez bajo el plan al que sigue (chosen) frente a un plan de contraste (rejected): 5.427 pares extraidos del dataset privado mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1 (commit 19ca293d).

Hiperparametros declarados: beta 2.0, learning rate 1e-6 constante, normalizacion de la perdida DPO por media (plan_dpo_norm=mean), tokens de respuesta como unidad (plan_dpo_tokens=response), KL desactivado, 32 pares por paso, 1 epoca equivalente a 169 pasos. El entrenamiento se ejecuto con el codigo mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay fijo del agente de respuesta) sobre 4 GPU H200 (nodo "brewster", run pcdpo_h256_fbanc). Los pesos se fusionaron de FSDP a formato Hugging Face en CPU con verl.model_merger en bf16 exacto, y el repositorio incluye un MANIFEST.md5 con el md5 de cada archivo.

## Capacidades

- Generacion de texto autoregresiva propia de un modelo Qwen3 de 8B.
- Razonamiento estructurado en formato de plan seguido de cuerpo de respuesta, que es el eje del ajuste.
- Condicionamiento del cuerpo de respuesta al plan previo, reforzado mediante el contraste de planes del DPO.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el pipeline de entrenamiento usa un agente de respuesta con replay.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- No se documentan capacidades adicionales mas alla de las heredadas del base Qwen3.

## Casos de uso

- Investigacion sobre alineamiento condicionado: permite estudiar como un DPO que contrasta planes afecta a la coherencia entre plan y respuesta, usando los pares y el manifiesto de md5 publicados.
- Experimentos de formato de planificacion: util para comparar el efecto del span de 256 tokens frente a otros spans o variantes de la perdida DPO en tareas de plan-then-answer.
- Reproduccion de experimentos: el repositorio incluye pesos en bf16 exacto y MANIFEST.md5, lo que facilita verificar la integridad y reproducir la evaluacion del checkpoint s120.
- Generacion de trazas de razonamiento con plan explicito: en entornos de investigacion donde se quiera un modelo que emita primero un plan y luego un cuerpo condicionado a el.
- Base para posteriores ajustes: al ser un checkpoint intermedio de una cadena de SFT y DPO, sirve como punto de partida para nuevas rondas de preferencias o evaluaciones comparativas dentro de la misma familia klear8b.
- Analisis de robustez plan-respuesta: permite medir la tasa de incoherencia entre plan y cuerpo generado, que es precisamente lo que el entrenamiento pretende reducir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto corto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits, alrededor de 4-5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: H200 o A100 para entrenamiento y evaluacion a escala; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 (24 GB) en bf16, y en GPUs de 16 GB solo con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se genere la cuantizacion GGUF correspondiente, ya que el repositorio solo contiene safetensors en bf16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-fbanc-v1-s120 | 8,19 B | no disponible | Apache 2.0 | DPO de contraste de planes sobre base Qwen3 8B; sin benchmarks publicados |
| Qwen3 8B (base de referencia) | ~8 B | no disponible en esta ficha | Apache 2.0 | Modelo generalista de la familia Qwen3; referencia arquitectonica del ajuste |
| Checkpoint previo mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | ~8,19 B | no disponible | Apache 2.0 | Etapa SFT previa; sirve de comparacion directa para medir el efecto del DPO |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks ni evaluacion publicada: no se puede afirmar mejora sobre el checkpoint previo ni sobre Qwen3 base.
- Modelo de nicho con 22 descargas y 0 likes: no hay validacion de la comunidad.
- La model card no documenta idiomas soportados, contexto maximo ni pipeline; hay que verificar estos datos contra el modelo base Qwen3 antes de usarlo.
- Riesgo de alucinacion inherente a un modelo de 8B sin datos de evaluacion; el ajuste DPO no elimina este riesgo.
- El entrenamiento usa un juez para verificar los cuerpos de respuesta; posibles sesgos del juez pueden haberse transferido al modelo.
- El dataset de preferencias es privado (mseo3/klear8b-planfmt-revmask-sft), lo que limita la auditoria externa del proceso.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3 conviene revisar las condiciones del modelo base y de los checkpoints intermedios de la cadena.
- El checkpoint es un paso intermedio (step 120 de una epoca de 169 pasos); puede no ser el punto optimo de la cadena y no se documenta seleccion por validacion.
- La fecha de creacion del repositorio (2026-12-02) es posterior a la fecha actual en muchos entornos; verificar la integridad con MANIFEST.md5 antes de confiar en los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-fbanc-v1-s120
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de preferencias (privado): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1 (commit 19ca293d)
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
