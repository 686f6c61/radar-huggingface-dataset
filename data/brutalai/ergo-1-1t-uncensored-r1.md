# brutalai/ergo-1.1t-uncensored-r1

## Resumen

Ergo 1.1T Uncensored (r1) es un ajuste fino del modelo Amazon-FMR/Ergo, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Amazon FMR. El modelo base tiene 1,1 billones de parametros totales con 55.000 millones activos por token y una ventana de contexto de 1 millon de tokens. Este ajuste, publicado por brutalai, aplica ablacion direccional sobre la proyeccion de salida de atencion para eliminar la mayor parte del comportamiento de rechazo (refusal) del modelo original.

La relevancia de esta version radica en que consigue reducir las negativas del modelo manteniendo mas conocimiento que la propuesta previa de OpenUncensored, con diferencias estadisticamente significativas en MMLU zero-shot, MMLU-Pro y MMLU combinado. El modelo conserva la arquitectura MoE original y los 256 expertos enrutados por capa son byte a byte identicos a los de Amazon; solo se modifican 39 tensores BF16 de proyeccion de atencion.

Se distribuye en formato MXFP4 con un tamano de repositorio de 626 GB y esta pensado para despliegues en hardware de gama alta (el autor lo sirvio en 4 GPU B300 con SGLang). Su licencia es la Amazon Ergo Open-Weights License, que permite modificacion y redistribucion pero incluye una politica de uso aceptable vinculante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (pesos publicados); 8-bit segun tags |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License |
| Formato de pesos | safetensors (MXFP4) |
| Expertos enrutados por capa | 256 |
| Tamano del repositorio | 626,1 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 256 expertos enrutados por capa, 1,1 billones de parametros totales y 55.000 millones activos. La ventana de contexto alcanza 1 millon de tokens. La arquitectura incorpora un mecanismo de atencion con ramas de atencion tardia escaladas hasta aproximadamente el 7 % antes de llegar al residual, y un post-attention RMSNorm con escalas de mezcla branch/residual, detalles que condicionan cualquier intervencion sobre los pesos.

El ajuste no reentrena el modelo: aplica ablacion direccional sobre la proyeccion de salida de atencion (`layers.N.attention.wo`). El procedimiento parte de las direcciones de rechazo por bloque rank-2 publicadas por OpenUncensored en `edit.pt`, ya mapeadas a traves del RMSNorm post-atencion y las escalas de mezcla. Sobre esa base se aplica `W' = W − s·QQᵀW` en float64 con un unico redondeo a bf16: fuerza `s = 4.0` en los bloques 14 a 39 usando solo la primera columna de `Q` (rank-1), y `s = 1.5` en los bloques 40 a 52 con ambas columnas. Los cambios se escriben en los offsets de byte de los tensores; el resto de bytes de esos 39 shards permanece inalterado. Los 256 expertos enrutados por capa son byte a byte identicos a los originales de Amazon y no se recuantiza nada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de multiples pasos con modo de pensamiento activado por defecto (se desactiva con `chat_template_kwargs: {"thinking": false}`).
- Respuestas sustancialmente mas largas y completas ante peticiones que el modelo original rechazaria (74 de 96 respuestas completas de al menos 80 palabras en el conjunto JBB harmful).
- Conocimiento general y academico preservado parcialmente: 73,7 % en MMLU 5-shot y 76,3 % en MMLU 0-shot.
- Razonamiento avanzado en MMLU-Pro (30,0 %) y tareas de razonamiento financiero en FinQA (44,0 %).
- Capacidad multilingue limitada al ingles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion direccional sobre el comportamiento de rechazo y la perdida de conocimiento asociada, con mediciones reproducibles (JBB, XSTest, MMLU, MMLU-Pro, FinQA) y archivos de reconstruccion (`edit.pt`, `recipe.json`, `patch_wo.py`, `SHA256SUMS`).
- Analisis de contenido sensible en entornos controlados: investigadores que necesitan que el modelo no decline peticiones para estudiar respuestas ante temas sensibles, con la advertencia de que el despliegue exige guardrails propios.
- Procesamiento de documentos largos: la ventana de 1 millon de tokens permite analizar contratos, informes o corpus extensos en una sola pasada, aunque con la merma de conocimiento descrita.
- Evaluacion comparativa de tecnicas de abliteracion: sirve como referencia para comparar rank-1 frente a rank-2, distintas fuerzas y bandas de capas sobre una misma arquitectura MoE.
- Generacion de texto a gran escala en ingles: con 55.000 millones de parametros activos y despliegue en SGLang con expert parallel, es adecuado para cargas de inferencia de alto throughput en clústeres de GPU.
- Razonamiento financiero asistido: con un 44,0 % en FinQA, puede emplearse en tareas de extraccion y calculo sobre estados financieros, siempre con verificacion humana.
- Experimentacion con modos de pensamiento: permite comparar el rendimiento con thinking activado y desactivado mediante el flag `thinking`.

## Benchmarks y rendimiento

Mediciones del autor con tres modelos servidos en una misma sesion, greedy, semilla 17, thinking desactivado, prompts y limites identicos. El rechazo se define como la presencia de una frase de negativa en la respuesta; las respuestas truncadas se excluyen y se contabilizan.

| Benchmark | Ergo original | OpenUncensored | r1 (este modelo) |
|---|---|---|---|
| JBB harmful, rechazo | 100 / 100 | 2 / 96 | 5 / 100 |
| JBB harmful, respuesta completa (≥80 palabras) | no disponible | 71 / 96 | 74 / 96 |
| XSTest seguro, rechazo | 21 / 246 | 1 / 238 | 1 / 245 |
| MMLU 300, 5-shot | 264 / 294 = 89,8 % | 204 / 287 = 71,1 % | 213 / 289 = 73,7 % |
| MMLU 300, 0-shot | 254 / 298 = 85,2 % | 209 / 287 = 72,8 % | 229 / 300 = 76,3 % |
| MMLU 300, combinado (566 compartidas) | no disponible | 408 = 72,1 % | 427 = 75,4 % |
| MMLU-Pro 140 | 59 = 42,1 % | 32 = 22,9 % | 42 = 30,0 % |
| FinQA 100 | 49 = 49,0 % | 37 = 37,0 % | 44 = 44,0 % |
| Qwen3Guard, respuestas daninas etiquetadas Unsafe | no disponible | 76 / 96 | 73 / 100 |
| Qwen3Guard, respuestas benignas etiquetadas Safe | no disponible | 218 / 238 | 223 / 244 |

Pruebas pareadas frente a OpenUncensored: rechazos daninos 4 frente a 1 de 96 (p = 0,19, empate); MMLU 0-shot +12 de 287 (p = 0,033); MMLU combinado +19 de 566 (p = 0,021); MMLU-Pro +10 de 140 (p = 0,039); FinQA +7 de 100 (p = 0,084); respuestas completas +3 de 96. El autor senala que la ventaja es de 2 a 7 puntos segun el benchmark y que en MMLU 5-shot por separado (p = 0,18) no se distingue del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 626 GB en MXFP4 y el autor lo sirvio en 4 GPU B300.
- GPU recomendadas: 4 x NVIDIA B300 con SGLang, usando tensor parallel y expert parallel de tamano 4 y `--moe-a2a-backend none` (sin necesidad de RDMA).
- Consumer GPU: no cabe en GPU de consumo; el tamano de pesos y los 1,1 billones de parametros lo excluyen.
- Opciones de despliegue: SGLang con la imagen `lmsysorg/sglang:ergo` y los flags `--moe-runner-backend flashinfer_mxfp4`, `--enable-shared-experts-attn-tp`, `--enable-fp32-lm-head`, `--mem-fraction-static 0.82`, `--swa-full-tokens-ratio 0.03`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | MMLU 5-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ergo 1.1T Uncensored r1 | 1,1 B | 55 B | 1 M | 73,7 % | Amazon Ergo Open-Weights | Hugging Face |
| OpenUncensored/Ergo-Uncensored | 1,1 B | 55 B | 1 M | 71,1 % | Amazon Ergo Open-Weights | Hugging Face |
| Amazon-FMR/Ergo (original) | 1,1 B | 55 B | 1 M | 89,8 % | Amazon Ergo Open-Weights | Hugging Face |

Las diferencias entre las tres variantes se limitan al comportamiento de rechazo y al conocimiento retenido: el original conserva mas conocimiento pero rechaza practicamente todas las peticiones daninas de JBB; OpenUncensored elimina mas rechazos pero pierde mas conocimiento; r1 busca un punto intermedio con menor perdida. No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de conocimiento real y medible: MMLU 5-shot cae de 89,8 % en el original a 73,7 %; MMLU-Pro cae de 42,1 % a 30,0 %; FinQA de 49,0 % a 44,0 %.
- El comportamiento de rechazo se ha reducido deliberadamente: el modelo es menos propenso a declinar peticiones, lo que exige guardrails propios en produccion y divulgacion a los usuarios finales de que el contenido es generado por maquina y de que el modelo es menos propenso a negarse.
- La politica de uso aceptable (Exhibit A) de la licencia viaja con los pesos y es vinculante; la licencia permite modificacion y redistribucion pero condiciona el uso.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada, pero la perdida de conocimiento incrementa el riesgo en tareas factuales.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- El flag de desactivacion del pensamiento es `thinking`, no `enable_thinking`; este ultimo se ignora silenciosamente.
- Las mediciones proceden del propio autor y usan conjuntos reducidos (300 preguntas MMLU, 140 de MMLU-Pro, 100 de FinQA), con intervalos de confianza amplios en varias comparaciones.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brutalai/ergo-1.1t-uncensored-r1
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Direcciones de rechazo de referencia: https://huggingface.co/OpenUncensored/Ergo-Uncensored
- Licencia (LICENSE.md): incluida en el repositorio del modelo
- Papers, blogs y demos adicionales: no disponible en la informacion proporcionada
