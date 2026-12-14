# exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ4e

## Resumen

Gemma-4-31B-IT-Heretic-ARA-oQ4e es una cuantizacion de 4 bits del modelo trohrbaugh/gemma-4-31b-it-heretic-ara, que a su vez es una version de Gemma 4 31B IT de Google a la que se le han eliminado las negativas a responder (refusals) mediante la tecnica de ablacion de rango arbitrario (Arbitrary-Rank Ablation) implementada en la herramienta Heretic. El modelo resultante conserva la torre de vision y la plantilla de chat del original, por lo que mantiene su naturaleza multimodal de imagen-texto a texto.

La cuantizacion la firma el usuario exalandru con el cuantizador oMLX v0.8.6rc1 en formato oQ4e, una cuantizacion de precision mixta calibrada con imatrix sobre el dataset oqe_code_multilingual (128 muestras de 512 tokens). El resultado ocupa 19,6 GB en disco (18,2 GiB) y esta pensado para ejecutarse en la libreria MLX de Apple, es decir, sobre hardware Apple Silicon.

El modelo es relevante para quienes necesitan un Gemma 4 de 31B denso con vision y ventana de 256K tokens, sin filtros de rechazo, y quieren ejecutarlo en un Mac con memoria unificada. La licencia declarada es Apache 2.0, heredada de Gemma 4, aunque la model card enlaza a la licencia especifica de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4) con torre de vision |
| Parametros totales | 31,27B (segun tabla de cuantizacion de la model card) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens (segun model card) |
| Tipos de cuantizacion | oQ4e (precision mixta: MLP y atencion a 4 bits, embeddings a 5 bits, torre de vision en BF16, proyeccion de vision a 4 bits); existen variantes oQ6e y oQ8e del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4; enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B IT, un transformer denso de 31B parametros con capacidad de vision (pipeline image-text-to-text) y una ventana de contexto de 256K tokens. Sobre esa base, el autor upstream (trohrbaugh) aplico Heretic v1.2.0+custom con Arbitrary-Rank Ablation sobre las capas 2 a 60 para eliminar los rechazos, manteniendo una divergencia KL de 0,012 respecto al modelo original en pesos BF16. No se dispone de informacion sobre el dataset de entrenamiento original de Gemma 4 ni sobre el proceso de RLHF/DPO en la informacion proporcionada.

La cuantizacion oQ4e es de precision mixta y esta calibrada con imatrix sobre oqe_code_multilingual. Segun la model card, el paso de imatrix elevo a 5 o 6 bits los pesos mas sensibles: los embeddings de tokens (1,41B parametros a 5 bits), la salida de atencion (o_proj) de 42 de las 60 capas y la down_proj del MLP de 37 de las 60 capas. El conjunto queda en una media de 5,00 bits por peso. La torre de vision se conserva en BF16 (0,58B parametros) salvo la proyeccion, que va a 4 bits, y las normas permanecen en BF16.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat de Gemma 4.
- Razonamiento con modo thinking opcional: desactivado por defecto, se activa iniciando el system prompt con la etiqueta think.
- Vision: entrada de imagen y texto a texto (image-text-to-text), con torre de vision conservada.
- Contexto largo de hasta 256K tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Decodificacion especulativa compatible con drafters DFlash (hasta 2,4x mas rapido en la configuracion medida).
- Modelo sin filtros de rechazo (uncensored/abliterated): responde a prompts que el Gemma 4 IT original rechazaria.

## Casos de uso

- Asistencia conversacional en local sobre Mac: el modelo puede mantener conversaciones multi-turno con contexto de hasta 256K tokens, ejecutandose en MLX sobre memoria unificada de Apple Silicon sin depender de la nube.
- Analisis de imagenes y documentos escaneados: al conservar la torre de vision, permite extraer descripciones, responder preguntas sobre capturas o transcribir contenido visual en flujos de trabajo locales.
- Generacion y revision de codigo: la cuantizacion esta calibrada sobre un dataset de codigo multilingue (oqe_code_multilingual), lo que la hace adecuada para tareas de programacion en un entorno de desarrollo sobre Mac.
- Investigacion sobre alineacion y seguridad: util para estudiar el comportamiento de modelos sin rechazos y comparar con el Gemma 4 IT original, dado que la model card reporta 5/100 rechazos frente a 98/100 del original.
- Prototipado rapido de aplicaciones multimodales: con 19,6 GB en disco y soporte de decodificacion especulativa, sirve para iterar en local sobre prototipos de vision-lenguaje antes de desplegar en infraestructura mayor.
- Procesamiento de documentos largos: la ventana de 256K tokens permite resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Evaluacion de cuantizaciones: como referencia practica para medir el impacto de oQ4e frente a las variantes oQ6e y oQ8e del mismo autor en tareas de codigo y razonamiento.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye metricas de velocidad de decodificacion medidas en oMLX 0.8.6rc1 sobre un M3 Ultra, peticion unica, greedy, 3 prompts (codigo, explicacion, matematicas), media sobre 448 tokens:

| Configuracion | Decodificacion (tok/s) |
|---|---:|
| Sin especulacion | 26 (1,0x) |
| Sin especulacion, cache KV sin comprimir | 29 |
| Drafter asistente de Google (VLM MTP) | 53 (1,8x) |
| DFlash con drafter BF16 | 62 (2,4x) |
| DFlash con drafter 8 bits | 57 (2,2x) |
| DFlash con drafter 6 bits | 56 (2,15x) |
| DFlash con drafter 4 bits | 54 (2,1x) |

Tambien se reporta, medido sobre los pesos BF16 upstream, la tasa de rechazos ante 100 prompts daninos: 98/100 en Gemma 4 31B IT frente a 5/100 en Heretic ARA, con divergencia KL de 0,012. Los rechazos no se han vuelto a medir sobre esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 19,6 GB (18,2 GiB) en disco; en inferencia se necesita al menos esa cantidad de memoria unificada mas el overhead de cache KV.
- Hardware objetivo: Apple Silicon con MLX (la model card cita un M3 Ultra como plataforma de medida). No se indica soporte para CUDA en la informacion disponible.
- GPU consumer: no aplica directamente, ya que el formato es MLX; en Mac equivale a equipos con memoria unificada suficiente (orientativamente 24 GB o mas, aunque la cifra exacta no esta confirmada en la model card).
- Despliegue: aplicacion oMLX (descargar el repo en la carpeta de modelos y cargarlo desde la app). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Decodificacion especulativa: se activa DFlash en los ajustes del modelo con el drafter z-lab/gemma-4-31B-it-DFlash (BF16, 3,1 GB, el mas rapido) o Gemma-4-31B-IT-DFlash-MLX-4bit (mas pequeno, algo mas lento).
- Latencia/throughput: 26 tok/s sin especulacion y hasta 62 tok/s con DFlash BF16 en M3 Ultra, segun la tabla anterior; las ganancias dependen del prompt.
- Cache KV: cuantizada a affine 8 bits por defecto; oMLX no puede combinar el drafter asistente con compresion de cache KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gemma-4-31B-IT-Heretic-ARA-oQ4e | 31,27B | 256K | Si | Apache 2.0 | MLX safetensors | 4 bits precision mixta, 19,6 GB |
| Gemma-4-31B-IT-Heretic-ARA-oQ6e | no disponible | 256K (heredado) | Si | Apache 2.0 | MLX | Mayor precision, mismo autor |
| Gemma-4-31B-IT-Heretic-ARA-oQ8e | no disponible | 256K (heredado) | Si | Apache 2.0 | MLX | Mayor precision, mismo autor |
| trohrbaugh/gemma-4-31b-it-heretic-ara | 31B (BF16) | 256K | Si | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| google/gemma-4-31B-it | 31B | 256K | Si | Gemma 4 (Apache 2.0) | safetensors | Original con rechazos (98/100) |

No se dispone de datos de benchmarks que permitan comparar rendimiento cualitativo entre estas variantes.

## Limitaciones y advertencias

- Modelo sin filtros de rechazo: la ablacion reduce los rechazos de 98/100 a 5/100 en los pesos BF16 upstream, lo que implica un riesgo elevado de generar contenido danino, sesgado o inapropiado. No es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- Los rechazos no se han vuelto a medir sobre esta cuantizacion de 4 bits; el comportamiento puede diferir del modelo BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion de 4 bits puede incrementarlo en tareas de razonamiento o codigo.
- Idiomas soportados no documentados en la informacion disponible.
- Restricciones de licencia: se declara Apache 2.0, pero la model card enlaza a la licencia especifica de Gemma 4 de Google; conviene revisar los terminos de uso comercial de Gemma 4 antes de desplegar en produccion.
- Dependencia de MLX y Apple Silicon: no hay indicacion de soporte para CUDA, vLLM o llama.cpp, lo que limita el despliegue a hardware Apple.
- La cuantizacion calibrada sobre un dataset de codigo multilingue puede no ser optima para dominios muy distintos (por ejemplo, legal o medico).
- El modelo tiene 53 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- El alcance del recuento de parametros no esta verificado por la plataforma; las cifras de parametros provienen de la tabla de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Modelo base (sin cuantizar): https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
- Gemma 4 31B IT original: https://huggingface.co/google/gemma-4-31B-it
- Variante oQ8e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Variante oQ6e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Drafter DFlash BF16: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Drafter DFlash MLX 4 bits: https://huggingface.co/exa-quants/Gemma-4-31B-IT-DFlash-MLX-4bit
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- oMLX (cuantizador y runtime): https://github.com/jundot/omlx
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
