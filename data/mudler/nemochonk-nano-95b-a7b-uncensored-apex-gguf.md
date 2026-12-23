# mudler/NemoChonk-Nano-95B-A7B-Uncensored-APEX-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-APEX-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, una variante del mistralai/NemoChonk-Nano-95B-A7B-Preview a la que se le han eliminado los rechazos mediante abliteracion por ablacion direccional. El trabajo de cuantizacion lo firma mudler, autor del proyecto LocalAI, dentro de su iniciativa APEX (Adaptive Precision for EXpert Models), orientada a comprimir modelos Mixture-of-Experts grandes para ejecucion local.

El modelo base es un MoE de 95.192.439.439 parametros totales con 7B de parametros activos (denominacion A7B), lo que permite inferencia con un coste computacional por token propio de un modelo de 7B pese a almacenar 95B de pesos. El repositorio ocupa 540,6 GB e incluye siete niveles de cuantizacion GGUF, un proyector de vision en BF16 y un modelo borrador de prediccion multi-token.

Es relevante porque demuestra una via practica para ejecutar MoEs de casi 100B en hardware de consumo o estaciones de trabajo con memoria unificada, manteniendo los tensores de expertos en MXFP4 (el formato original del checkpoint) y cuantizando agresivamente solo las capas densas o los expertos de capas concretas. No obstante, se trata de una preview sin evaluacion de benchmarks y sin pruebas de seguridad, por lo que su uso en produccion exige moderacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con proyector de vision y modelo borrador MTP |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (denominacion A7B) |
| Longitud de contexto | No disponible (se verifico coherencia con prompts de ~28.000 tokens; no se probaron contextos mayores) |
| Tipos de cuantizacion | GGUF: MXFP4 copiado (Quality, Balanced), MXFP4 en capas externas + Q3_K en capas intermedias (Compact), Q3_K en capas externas + IQ3_XXS en capas intermedias (Mini); variantes con y sin importance matrix |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts: el checkpoint original almacena los expertos enrutados en 4 bits MXFP4, que constituyen la mayor parte del peso del modelo. Las cuantizaciones APEX asignan precision segun el rol del tensor y la posicion de la capa. Los niveles Quality y Balanced copian los expertos MXFP4 bit a bit y solo cuantizan los pesos densos; Compact y Mini cuantizan una segunda vez algunos o todos los expertos, anadiendo error sobre la fuente de 4 bits. Los niveles con prefijo "I-" emplean una importance matrix APEX v2 calculada especificamente para estos pesos.

La variante Uncensored procede de OpenUncensored y aplica abliteracion por ablacion direccional para eliminar los rechazos del modelo original. Segun la model card, al comparar tensor a tensor con una conversion del modelo base, 72 tensores densos en los bloques 8 a 35 difieren; todos los tensores de expertos enrutados, el proyector de vision y el modelo borrador son identicos. La conversion se realizo con llama.cpp en el commit 80ca635e1 (PR #35028). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla de chat integrada.
- Razonamiento previo a la respuesta (etiquetas think): el modelo razona antes de contestar, por lo que necesita margen de tokens; una pregunta corta de codigo requirio unos 500 tokens con el nivel Compact.
- Recuperacion de hechos en contextos largos: los siete niveles localizaron tres hechos insertados en un prompt de unos 28.000 tokens.
- Capacidades multimodales mediante el proyector de vision mmproj en BF16 (3,38 GB), identico al del modelo base.
- Decodificacion especulativa mediante un modelo borrador de prediccion multi-token (mtp, 5,11 GB), identico al del modelo base.
- Soporte de cuantizacion para ejecucion local con llama.cpp y compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 95B en estaciones de trabajo: con los niveles Compact (46,21 GB) o Mini (39,51 GB) el modelo cabe en equipos con 48-64 GB de memoria unificada o VRAM, algo inviable con el checkpoint completo en BF16.
- Asistente conversacional autoalojado: la plantilla de chat integrada y la coherencia verificada en prompts conversacionales permiten desplegarlo como backend de chat en LocalAI o llama-server sin dependencia de la nube.
- Procesamiento de documentos largos: la ventana verificada de ~28.000 tokens con recuperacion de hechos lo hace adecuado para resumen y preguntas sobre contratos, informes o documentacion tecnica de decenas de miles de tokens.
- Analisis de imagenes con el proyector de vision: el mmproj BF16 permite tareas de descripcion de imagenes y extraccion de informacion visual, aunque el proyector solo se verifico con el modelo base.
- Investigacion sobre abliteracion y cuantizacion: los siete niveles con y sin importance matrix, junto con las metricas de perplejidad y KL, sirven como banco de pruebas para estudiar el impacto de la cuantizacion en MoEs.
- Generacion de codigo asistida en entornos con requisitos de privacidad: al ejecutarse en local, el codigo no sale de la infraestructura; conviene reservar ~500 tokens de margen para el razonamiento previo en preguntas cortas.
- Evaluacion de riesgos de modelos sin salvaguardas: util para estudiar el comportamiento de modelos con rechazos eliminados en entornos controlados de investigacion.

## Benchmarks y rendimiento

La model card indica explicitamente que es una preview sin evaluar y que no se ha ejecutado ningun benchmark. Los unicos datos publicados son de perplejidad y divergencia KL sobre 40 fragmentos de wikitext-2 con contexto 512, frente a una referencia con expertos MXFP4 y pesos densos BF16:

| Archivo | PPL | KLD medio a la referencia |
|---|---|---|
| referencia (no publicada) | 6,13 | 0 |
| I-Quality | 6,16 | 0,045 |
| I-Balanced | 6,11 | 0,048 |
| I-Compact | 6,27 | 0,071 |
| I-Mini | 6,72 | 0,133 |
| Quality | 6,13 | 0,046 |
| Balanced | 6,16 | 0,050 |
| Compact | 6,34 | 0,079 |

El error estandar de cada valor de PPL es de aproximadamente 0,15. Las filas "I-" se midieron sobre los archivos I- anteriores, no sobre los actuales, que se reconstruyeron con la importance matrix APEX v2.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada segun archivo: Quality y Balanced, 52,88 y 51,92 GB; Compact, 46,21 GB; Mini, 39,51 GB. A esto hay que sumar el proyector de vision (3,38 GB) si se usa multimodalidad y el modelo borrador (5,11 GB) si se usa decodificacion especulativa.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion; el autor menciona una NVIDIA DGX Spark con 122 GB de memoria unificada para MoEs de 30-50B, y alquila H100/H200/Blackwell para cuantizar modelos mayores.
- Cabe en GPU de consumo: los niveles Mini (39,51 GB) y Compact (46,21 GB) pueden caber en configuraciones de 48 GB (por ejemplo, RTX 6000 Ada o dos RTX 4090 en paralelo); en una unica RTX 4090 de 24 GB no cabe ninguna variante completa.
- Opciones de despliegue: llama.cpp (commit 80ca635e1 o posterior) y llama-server; el autor es el mantenedor de LocalAI, por lo que se espera soporte en esa plataforma; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles. Un dato indirecto: el modelo borrador MTP dio salida correcta pero hizo la generacion mas lenta cuando se verifico con el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-APEX-GGUF | 95B totales / 7B activos | No disponible (~28.000 tokens verificados) | PPL 6,11-6,72 en wikitext-2; sin benchmarks | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Pesos originales en Hugging Face |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | No disponible | Resultados propios del autor medidos en vLLM, no disponibles en esta ficha | No disponible | Pesos sin cuantizar en Hugging Face |

No se dispone de datos suficientes para comparar con modelos de otros fabricantes de la misma categoria (MoE de ~100B con ~7B activos).

## Limitaciones y advertencias

- Los rechazos y salvaguardas no se probaron en estos archivos. El modelo seguira peticiones que el original declina; no debe exponerse a usuarios sin moderacion propia.
- La eliminacion de rechazos es obra de OpenUncensored, no del equipo de LocalAI; sus resultados se midieron sobre el modelo sin cuantizar en vLLM y no son mediciones de estos archivos.
- Es una preview sin evaluar: no hay benchmarks de MMLU, HumanEval, GSM8K ni similares.
- Riesgo de alucinacion no cuantificado; la perplejidad de los niveles Mini (6,72) y Compact (6,34) es apreciablemente mayor que la referencia (6,13), con un error estandar de ~0,15.
- Los niveles Compact y Mini cuantizan una segunda vez los expertos, acumulando error sobre la fuente MXFP4 de 4 bits.
- El razonamiento previo (etiquetas think) consume tokens: una pregunta corta de codigo requirio unos 500 tokens con Compact; hay que dimensionar los limites de generacion en consecuencia.
- No se probaron contextos superiores a ~28.000 tokens.
- El proyector de vision y el modelo borrador MTP no se verificaron con estos niveles; el borrador hizo la generacion mas lenta con el modelo base.
- No hay informacion sobre idiomas soportados ni sesgos conocidos.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license; hay que revisar el texto completo antes de uso comercial.
- Requiere llama.cpp en el commit 80ca635e1 o posterior para cargar los archivos correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mudler/NemoChonk-Nano-95B-A7B-Uncensored-APEX-GGUF
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Proyecto LocalAI: https://github.com/mudler/LocalAI
- Proyecto APEX: https://github.com/localai-org/apex-quant
- Commit de llama.cpp usado en la conversion: https://github.com/ggml-org/llama.cpp/commit/80ca635e13fe0baadbb82861e5937b0400ce7ba2
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
