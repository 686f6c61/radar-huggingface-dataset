# beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw es una cuantizacion agresiva del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek-AI) realizada por el usuario beamster, orientada a su ejecucion nativa en Apple Silicon mediante el motor de inferencia sushi. El modelo base es un transformer de arquitectura MoE con capacidades multimodales (pipeline image-text-to-text), y esta version cuantizada reduce el almacenamiento a 1,75 bits promedio en los expertos enrutados mediante STQ (pair1-w16-v1), con el trunk a 4 bits y el lm_head a 6 bits.

La cuantizacion esta disenada para caber comodamente en Macs de 192 GB o 256 GB de memoria unificada, y ser ejecutable mediante streaming en Macs de 48, 64, 96 o 128 GB. El repositorio ocupa 332,1 GB en disco (120,2 GiB de pesos mas 189,1 GiB de tablas Engram en FP8 E4M3 con escalas E8M0, que se leen desde SSD). Incluye el tower de vision en bf16, tres etapas de decodificacion especulativa (DSpark, block_size=5) y soporte de contexto de hasta 1.048.576 tokens.

Es relevante porque demuestra la viabilidad de ejecutar un modelo MoE de gran escala y contexto de un millon de tokens en hardware de consumo Apple Silicon, sacrificando precision en los expertos (1,75 bits) a cambio de residencia en memoria, con una degradacion medida de KLD de 0,185 frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con tower de vision y decodificacion especulativa DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | STQ pair1 (1,75 bits promedio en expertos enrutados), STQ spec1 a 4 bits (trunk), STQ spec1 a 6 bits (lm_head), affine 4 bits (embedding), FP8 E4M3 con escalas E8M0 (tablas Engram, sin cuantizar), bf16 (vision tower) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato propietario sushi/STQ para el motor Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek-AI con 40 capas y 384 expertos enrutados por capa, segun se detalla en la model card de la cuantizacion. Esta version cuantizada aplica STQ (Sushi Tensor Quantization) en distintos niveles: los expertos enrutados usan codewords bidimensionales pair1-w16-v1 a 1,75 bits promedio con orden de tile pair-major; el trunk usa spec1-w15 a 4 bits; el lm_head usa spec1 a 6 bits; y el embedding usa cuantizacion affine de 4 bits. Las tablas Engram se mantienen en sus pesos originales FP8 E4M3 con escalas E8M0 y se transmiten por streaming desde el SSD.

La cuantizacion incluye el tower de vision en bf16 y tres etapas de decodificacion especulativa DSpark con block_size=5 (expertos de etapa en STQ pair1 a 2 bits y trunk de etapa en STQ spec1 a 4 bits). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica principal de esta ficha es el propio esquema STQ y su integracion en el motor sushi para Apple Silicon, que permite mantener el modelo residente en memoria unificada con un presupuesto de bits muy bajo en los expertos.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el tower de vision incluido en bf16.
- Razonamiento y resolucion de problemas, con categorias de evaluacion especificas para reasoning, math y stem.
- Generacion de codigo (categoria code evaluada con KLD de 0,03230, la mas baja de todas).
- Capacidades multilingues (categoria multilingual evaluada, aunque los idiomas concretos no estan disponibles).
- Decodificacion especulativa integrada (DSpark, 3 etapas, block_size=5) para acelerar la generacion.
- No se menciona soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1.048.576 tokens, ejecutandose completamente en memoria unificada de un Mac de 192 GB o 256 GB sin depender de la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Analisis de documentos extensos: gracias al contexto de un millon de tokens, se pueden procesar libros completos, bases de codigo o expedientes largos en una sola pasada, con las tablas Engram transmitidas desde SSD para no saturar la memoria.
- Generacion de codigo asistida en local: la categoria code obtiene el KLD mas bajo (0,03230) frente al modelo original, por lo que la cuantizacion preserva especialmente bien esta tarea; puede integrarse en flujos de desarrollo en Apple Silicon.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text y el tower de vision en bf16 permiten tareas de captioning, respuesta visual a preguntas y extraccion de informacion de capturas o diagramas.
- Razonamiento matematico y cientifico: las categorias math (KLD 0,09550) y stem (KLD 0,12136) muestran una degradacion moderada, adecuada para resolucion de problemas tecnicos en local.
- Evaluacion e investigacion de cuantizacion extrema: el modelo sirve como referencia reproducible para estudiar el impacto de 1,75 bits en expertos MoE, con metricas KLD por categoria publicadas frente al modelo base.
- Despliegue en Macs de menor memoria mediante streaming: en equipos de 48, 64, 96 o 128 GB se puede ejecutar transmitiendo pesos desde SSD, util para prototipado y pruebas de concepto.

## Benchmarks y rendimiento

La model card publica metricas de calidad de la cuantizacion frente al modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, evaluadas sobre 16 prompts y 8.192 tokens (7.855 posiciones hasta el primer EOS), con el conjunto "8cat 16x512":

| Metrica | Valor |
|---|---|
| to-first-EOS Mean KLD | 0,184939 |
| to-first-EOS top-1 | 87,64% |
| Full-window Mean KLD | 0,191851 |
| Full-window top-1 | 87,57% |

Desglose por categoria (to-first-EOS KLD):

| Categoria | KLD |
|---|---|
| code | 0,03230 |
| math | 0,09550 |
| stem | 0,12136 |
| reasoning | 0,17352 |
| multilingual | 0,20516 |
| wikitext | 0,21482 |
| design | 0,23288 |
| story | 0,40186 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: disenado para residir comodamente en Macs de 192 GB o 256 GB; ejecutable mediante streaming en Macs de 48, 64, 96 o 128 GB.
- Almacenamiento en disco: 332,1 GB (309,3 GiB), de los cuales 120,2 GiB son pesos y 189,1 GiB son tablas Engram que se transmiten desde SSD.
- GPU: exclusivamente Apple Silicon con macOS 26.2 o posterior; no es compatible con GPU NVIDIA ni con CUDA.
- Motor de despliegue: unicamente sushi (motor de inferencia nativo para Apple Silicon). No hay soporte para vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw | no disponible (MoE, 40 capas x 384 expertos) | 1.048.576 tokens | MIT | Hugging Face, solo motor sushi en Apple Silicon |
| DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible en la informacion | MIT | Hugging Face, pesos originales |
| Alternativas de cuantizacion para Apple Silicon | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion es frente al modelo base, con las metricas KLD indicadas en la seccion de benchmarks. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,75 bits promedio en los expertos introduce una degradacion medible: KLD medio de 0,185 y top-1 del 87,64% frente al modelo base, con el peor resultado en la categoria story (KLD 0,40186).
- Dependencia total del motor sushi y de Apple Silicon con macOS 26.2 o posterior; no es portable a otras plataformas ni motores de inferencia.
- Las tablas Engram (189,1 GiB) se transmiten desde SSD, por lo que el rendimiento dependera de la velocidad del almacenamiento y de que el disco tenga espacio suficiente.
- El modelo es una cuantizacion de terceros (beamster) del modelo base de DeepSeek-AI; la licencia MIT se hereda del modelo base, pero la calidad y el mantenimiento de la cuantizacion no estan garantizados por el desarrollador original.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion especifico, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia MIT.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve: https://github.com/ddalcu/mlx-serve
