# exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ6e

## Resumen

Gemma-4-31B-IT-Heretic-ARA-oQ6e es una cuantizacion de 6 bits del modelo trohrbaugh/gemma-4-31b-it-heretic-ara, publicado por el usuario exalandru. Se trata de un derivado de Gemma 4 31B IT de Google, un transformer denso de 31.273 millones de parametros con ventana de contexto de 256K y capacidad de vision, al que se le han eliminado los rechazos mediante la tecnica Arbitrary-Rank Ablation implementada en la herramienta Heretic. El resultado es un modelo conversacional image-text-to-text que mantiene la torre de vision y la plantilla de chat originales.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base de gran contexto (256K tokens), capacidades multimodales (entrada de imagen y texto) y un proceso de abliteracion que reduce drasticamente las negativas del modelo a peticiones consideradas daninas. La cuantizacion oQ6e, realizada con oMLX v0.8.6rc1, emplea precision mixta calibrada con imatrix sobre el dataset oqe_code_multilingual (128 muestras de 512 tokens), manteniendo las capas mas sensibles en 8 bits.

El modelo esta empaquetado en formato MLX, orientado a ejecucion en hardware Apple Silicon, y ocupa 26,9 GB en disco (25,0 GiB). Su licencia declarada es Apache 2.0, heredada de Gemma 4, aunque el enlace de licencia apunta a los terminos especificos de Google para Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language) |
| Parametros totales | 31.273.088.876 (31,27B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ6e (6 bits, precision mixta, grupo 64, calibrada con imatrix); existen variantes oQ8e y oQ4e del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4; enlace a licencia de Google) |
| Formato de pesos | MLX safetensors (cuantizacion oQ6e) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B IT de Google, un transformer denso de 31,27B parametros con 60 capas, torre de vision integrada y ventana de contexto de 256K tokens. La variante heretic se genero aplicando Arbitrary-Rank Ablation (Heretic v1.2.0+custom) sobre las capas 2 a 60, un proceso que modifica los pesos para eliminar el comportamiento de rechazo sin reentrenar el modelo desde cero. Segun la model card del modelo upstream, esta ablacion reduce las negativas de 98/100 a 5/100 en un conjunto de 100 prompts daninos, con una divergencia KL de 0,012 respecto al modelo original.

La cuantizacion oQ6e se realizo con oMLX v0.8.6rc1 sobre los pesos BF16 del modelo heretic. Emplea cuantizacion afina de 6 bits con grupo de 64 y calibracion imatrix sobre el dataset oqe_code_multilingual. El pase de imatrix mantuvo en 8 bits las capas mas sensibles: las proyecciones de atencion y MLP de 6 de las 60 capas, y la proyeccion k_proj en 2 capas adicionales. La torre de vision se conserva en BF16 (salvo la proyeccion, en 6 bits) y la plantilla de chat se mantiene intacta. El resultado es un peso medio de 6,87 bits por parametro.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento y explicacion de conceptos, con modo de pensamiento opcional (desactivado por defecto; se activa iniciando el system prompt con la etiqueta think).
- Generacion y explicacion de codigo, incluyendo tareas de matematicas.
- Capacidades de vision: entrada image-text-to-text gracias a la torre de vision conservada.
- Procesamiento de imagenes y texto combinados en una misma conversacion.
- Comportamiento sin rechazos (abliterated/uncensored): responde a peticiones que el modelo original rechazaria.
- Decodificacion especulativa compatible mediante drafters DFlash (hasta 2,7x mas rapido).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagenes: gracias a sus 256K tokens de contexto y a la torre de vision, el modelo puede procesar contratos, informes o articulos extensos junto con figuras y tablas, resumiendo o extrayendo informacion en una sola pasada.
- Asistencia tecnica y explicacion de codigo: el modelo genera y explica fragmentos de codigo, y la calibracion imatrix sobre un dataset de codigo multilingue sugiere un rendimiento razonable en tareas de programacion.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazos, medir sesgos y evaluar riesgos en entornos controlados.
- Prototipado local en Apple Silicon: al estar en formato MLX y ocupar 25 GiB, puede ejecutarse en equipos con memoria unificada suficiente (por ejemplo, Mac Studio o MacBook Pro de gama alta) sin depender de la nube.
- Generacion de descripciones de imagenes y respuesta visual a preguntas (VQA): la torre de vision permite tareas de image-text-to-text como captioning o extraccion de datos de capturas y fotografias.
- Despliegue con decodificacion especulativa: combinado con un drafter DFlash, el modelo acelera la generacion hasta 2,7x, adecuado para aplicaciones interactivas donde la latencia importa.
- Conversaciones de role-play o escritura creativa sin restricciones: el proceso de abliteracion permite generar contenido que el modelo original rechazaria, util en entornos de ficcion o investigacion creativa.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento publicados son de velocidad de decodificacion en oMLX 0.8.6rc1 sobre un Apple M3 Ultra, con peticion unica, decodificacion greedy, 3 prompts (codigo, explicacion, matematicas) y promedio sobre 448 tokens:

| Configuracion | Decodificacion (tok/s) |
|---|---:|
| Sin especulacion | 21 (1,0x) |
| Sin especulacion, cache KV sin comprimir | 23 |
| Drafter asistente de Google (VLM MTP) | 50 (2,2x) |
| DFlash, drafter BF16 | 57 (2,7x) |
| DFlash, drafter 8 bits | 51 (2,4x) |
| DFlash, drafter 6 bits | 48 (2,25x) |
| DFlash, drafter 4 bits | 49 (2,35x) |

Ademas, la model card upstream reporta la tasa de rechazos medida sobre los pesos BF16: 98/100 en Gemma 4 31B IT frente a 5/100 en la variante Heretic ARA, con divergencia KL de 0,012. Estos valores no se han re-medido sobre esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 25 GiB de pesos en disco; en ejecucion se necesita ademas cache KV (cuantizable a 8 bits afines) y overhead del runtime. Se recomienda al menos 32 GB de memoria unificada o VRAM.
- GPU recomendadas: hardware Apple Silicon (M-series) con memoria unificada suficiente, ya que el formato es MLX. No se ha validado en GPU NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple con 32 GB o mas de memoria unificada (Mac Studio, MacBook Pro de gama alta). En GPU NVIDIA de consumo (RTX 4090 con 24 GB) no cabria en esta cuantizacion sin offloading.
- Opciones de despliegue: oMLX (runtime nativo del formato), con soporte de decodificacion especulativa DFlash. Otros runtimes MLX compatibles. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 21 tok/s sin especulacion y hasta 57 tok/s con drafter DFlash BF16 en un M3 Ultra, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gemma-4-31B-IT-Heretic-ARA-oQ6e | 31,27B | 256K | Si | Apache 2.0 | MLX (oQ6e) | Variante abliterated cuantizada a 6 bits |
| Gemma-4-31B-IT-Heretic-ARA-oQ8e | 31,27B | 256K | Si | Apache 2.0 | MLX (oQ8e) | Misma variante en 8 bits, mayor precision y tamano |
| Gemma-4-31B-IT-Heretic-ARA-oQ4e | 31,27B | 256K | Si | Apache 2.0 | MLX (oQ4e) | Misma variante en 4 bits, menor huella |
| Gemma 4 31B IT (original) | 31,27B | 256K | Si | Apache 2.0 | safetensors | Modelo base sin abliterar; rechaza peticiones daninas |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido danino, ofensivo o ilegal. No es adecuado para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar hechos, citas o datos, especialmente en contextos largos o temas especializados.
- La tasa de rechazos no se ha re-medido sobre esta cuantizacion; los valores 5/100 corresponden a los pesos BF16 del modelo upstream.
- Idiomas soportados no documentados: se desconoce el comportamiento en castellano u otras lenguas distintas del ingles.
- Licencia: aunque se declara Apache 2.0, el enlace apunta a los terminos de licencia de Gemma 4 de Google, que pueden imponer restricciones adicionales de uso comercial. Conviene revisar dichos terminos antes de un despliegue comercial.
- Formato MLX: no es portable a runtimes estandar como vLLM o llama.cpp sin conversion, lo que limita el despliegue a hardware Apple Silicon.
- Sin datos de benchmarks estandar: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares para esta cuantizacion, por lo que la evaluacion de calidad queda pendiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Modelo base (upstream): https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
- Gemma 4 31B IT original: https://huggingface.co/google/gemma-4-31B-it
- Variante oQ8e: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Variante oQ4e: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Drafter DFlash BF16: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Drafter DFlash MLX 6 bits: https://huggingface.co/exalandru/Gemma-4-31B-IT-DFlash-MLX-6bit
- Repositorio oMLX: https://github.com/jundot/omlx
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Pull request Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
