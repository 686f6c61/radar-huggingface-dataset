# exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ8e

## Resumen

Gemma-4-31B-IT-Heretic-ARA-oQ8e es una cuantizacion de 8 bits del modelo trohrbaugh/gemma-4-31b-it-heretic-ara, que a su vez deriva de Gemma 4 31B IT de Google. El modelo original es un transformer denso de 31.273 millones de parametros con capacidad de vision, una ventana de contexto de 256K tokens y soporte para conversacion multimodal (image-text-to-text). La variante Heretic aplica una ablacion de rango arbitrario (Arbitrary-Rank Ablation) sobre las capas 2 a 60 para eliminar los rechazos del modelo base, reduciendo las negativas ante 100 prompts daninos de 98 a 5, con una divergencia KL de solo 0,012 respecto al original.

Esta version concreta, publicada por exa-quants, aplica una cuantizacion mixta oQ8e mediante oMLX v0.8.6rc1, calibrada con imatrix sobre el dataset `oqe_code_multilingual` (128 muestras de 512 tokens). Conserva integramente la torre de vision y la plantilla de chat, y almacena todos los pesos del modelo de lenguaje a 8 bits con grupo de 64, lo que reduce el peso en disco a 33,8 GB (31,4 GiB). Es relevante para desarrolladores que quieran ejecutar un modelo multimodal de 31B con contexto largo en hardware Apple Silicon mediante MLX, con opciones de decodificacion especulativa que multiplican por hasta 2,8 la velocidad de generacion.

La licencia declarada es Apache 2.0, heredada de Gemma 4, aunque el enlace de licencia apunta a los terminos especificos de Gemma 4 de Google. El modelo esta etiquetado como uncensored y abliterated, lo que implica que ha sido modificado para eliminar mecanismos de rechazo, un aspecto critico a evaluar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language), basado en Gemma 4 |
| Parametros totales | 31.273.088.876 (31,27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ8e (8 bits mixto, grupo 64, calibrado con imatrix); versiones oQ6e y oQ4e disponibles por separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4; enlace a licencia de Gemma 4) |
| Formato de pesos | safetensors (MLX), 8-bit affine para el modelo de lenguaje; BF16 para torre de vision y normas |

Desglose de la cuantizacion:

| Componente | Parametros | Formato | Almacenamiento | Bits/peso |
|---|---|---|---|---|
| MLP del modelo de lenguaje | 20,81B | 8-bit affine, grupo 64 | 20,59 GiB | 8,50 |
| Atencion del modelo de lenguaje | 8,48B | 8-bit affine, grupo 64 | 8,39 GiB | 8,50 |
| Embeddings de tokens (cabeza de salida atada) | 1,41B | 8-bit affine, grupo 64 | 1,39 GiB | 8,50 |
| Torre de vision | 0,58B | BF16 (proyeccion a 8 bits) | 1,07 GiB | 15,92 |
| Normas | 0,001B | BF16 | 0,002 GiB | 16,00 |
| Total | 31,27B | | 31,4 GiB | 8,64 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de Gemma 4 31B IT con dos componentes principales: un modelo de lenguaje de aproximadamente 30,7B parametros y una torre de vision de 0,58B parametros. El modelo procesa entradas de imagen y texto (pipeline image-text-to-text) y mantiene la plantilla de chat original de Gemma 4 IT. La ventana de contexto alcanza los 256K tokens, lo que permite manejar documentos extensos, conversaciones multi-turno largas y contextos multimodales amplios.

El proceso de entrenamiento original de Gemma 4 IT (instruction-tuned) no se detalla en la informacion proporcionada. Sobre esa base, el autor upstream (trohrbaugh) aplico Heretic v1.2.0+custom con Arbitrary-Rank Ablation sobre las capas 2 a 60 para eliminar los rechazos, midiendo una reduccion de negativas de 98/100 a 5/100 ante prompts daninos con una divergencia KL de 0,012 respecto a los pesos BF16 originales. La cuantizacion oQ8e se realizo con oMLX v0.8.6rc1, empleando calibracion imatrix sobre 128 muestras de 512 tokens del dataset `oqe_code_multilingual`, con cuantizacion affine de 8 bits y grupo de 64 en todos los pesos del modelo de lenguaje. La torre de vision se mantiene en BF16 salvo la proyeccion, que va a 8 bits. El modelo soporta decodificacion especulativa mediante DFlash con un drafter dedicado.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 256K tokens.
- Comprension de imagenes y texto combinados (vision-language, image-text-to-text).
- Razonamiento y matematicas: el autor menciona prompts de codigo, explicacion y matematicas en sus pruebas de velocidad.
- Generacion de codigo, con calibracion de cuantizacion orientada a codigo multilingue (`oqe_code_multilingual`).
- Modo de razonamiento (thinking) desactivado por defecto; se activa iniciando el system prompt con la etiqueta think.
- Decodificacion especulativa compatible con drafters DFlash (BF16, 8-bit, 6-bit y 4-bit) y con el drafter asistente de Google (VLM MTP).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modelo modificado (abliterated/uncensored) para reducir rechazos ante prompts daninos.

## Casos de uso

- Analisis de documentos extensos con imagenes: gracias a sus 256K tokens de contexto y a la torre de vision, el modelo puede procesar informes con graficos, capturas o diagramas junto a texto largo en una sola pasada, util para auditoria documental o extraccion de informacion.
- Asistencia de codigo en local sobre Apple Silicon: la cuantizacion oQ8e calibrada sobre un dataset de codigo multilingue permite generar y revisar codigo en un equipo de sobremesa con MLX, sin depender de la nube.
- Prototipado de aplicaciones multimodales: al conservar la torre de vision y la plantilla de chat, sirve para construir demos de image-text-to-text (descripcion de imagenes, respuesta a preguntas visuales) en entornos de desarrollo con hardware Apple.
- Generacion acelerada en produccion interna: combinado con un drafter DFlash, alcanza hasta 50 tok/s de decodificacion en un M3 Ultra (2,85x frente a sin especulacion), lo que lo hace viable para servicios de generacion con latencia moderada en infraestructura Apple.
- Investigacion sobre alineacion y rechazos: al ser una variante abliterated con metricas de rechazo y divergencia KL documentadas, es util para estudiar el efecto de la ablacion de direcciones de rechazo en modelos multimodales.
- Evaluacion de cuantizacion mixta: sirve como caso de estudio para comparar oQ8e frente a oQ6e y oQ4e del mismo modelo base, midiendo el impacto de la precision en tareas de codigo y vision.
- Despliegue de chat multimodal con contexto largo en estacion de trabajo: con 31,4 GiB en disco y KV cache cuantizada a 8 bits affine, es adecuado para asistentes conversacionales que manejan historiales largos e imagenes en un unico equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos medidos son de velocidad y de rechazos:

Rendimiento de decodificacion (oMLX 0.8.6rc1, M3 Ultra, peticion unica, greedy, 3 prompts, media sobre 448 tokens):

| Configuracion | Decodificacion (tok/s) |
|---|---:|
| Sin especulacion | 18 (1,0x) |
| Sin especulacion, KV cache sin comprimir | 19 |
| Drafter asistente de Google (VLM MTP) | 45 (2,35x) |
| DFlash, drafter BF16 | 50 (2,85x) |
| DFlash, drafter 8-bit | 48 (2,75x) |
| DFlash, drafter 6-bit | 49 (2,75x) |
| DFlash, drafter 4-bit | 48 (2,7x) |

Rechazos (medidos sobre pesos BF16 upstream, no re-medidos en esta cuantizacion):

| Modelo | Rechazos (100 prompts daninos) | Divergencia KL |
|---|---:|---:|
| Gemma 4 31B IT | 98 / 100 | 0 |
| Heretic ARA | 5 / 100 | 0,012 |

## Requisitos de hardware

- VRAM/almacenamiento: 33,8 GB en disco (31,4 GiB de pesos). La inferencia requiere cargar los pesos en memoria unificada; en Apple Silicon se comparte entre CPU y GPU.
- Hardware objetivo: MLX sobre Apple Silicon; las mediciones del autor se realizaron en un M3 Ultra. No se documentan requisitos para GPU NVIDIA.
- GPU consumer: no se dispone de datos de ejecucion en GPUs consumer tipo RTX 4090; el formato es MLX, no GGUF, por lo que no es directamente compatible con llama.cpp u Ollama.
- Opciones de despliegue: oMLX (aplicacion y libreria), con soporte de decodificacion especulativa DFlash. No se indica compatibilidad con vLLM, TGI ni llama.cpp.
- Latencia y throughput: 18 tok/s sin especulacion y hasta 50 tok/s con DFlash BF16 en M3 Ultra; las ganancias dependen del prompt.
- KV cache: cuantizable a 8 bits affine en la mayoria de configuraciones; el drafter asistente de Google no puede combinarse con compresion de KV cache en oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gemma-4-31B-IT-Heretic-ARA-oQ8e | 31,27B | 256K | Si | Apache 2.0 | safetensors MLX | 8-bit, abliterated, 33,8 GB |
| trohrbaugh/gemma-4-31b-it-heretic-ara | 31,27B (estimado) | 256K | Si | Apache 2.0 | BF16 | Modelo base sin cuantizar, abliterated |
| google/gemma-4-31B-it | 31B (aproximado) | 256K | Si | Licencia Gemma 4 | BF16 | Modelo original con rechazos intactos |
| exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ6e | 31,27B | 256K | Si | Apache 2.0 | safetensors MLX | 6-bit, menor huella, mayor perdida de precision |
| exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ4e | 31,27B | 256K | Si | Apache 2.0 | safetensors MLX | 4-bit, menor huella, mayor perdida de precision |

No se dispone de datos de benchmarks comparativos de calidad entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: los rechazos ante prompts daninos se reducen de 98/100 a 5/100, lo que implica un riesgo elevado de generar contenido danino, sesgado o inapropiado. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- La medicion de rechazos se realizo sobre los pesos BF16 upstream; no se ha re-medido en esta cuantizacion de 8 bits, por lo que el comportamiento real puede diferir.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue.
- La licencia declarada es Apache 2.0, pero el enlace apunta a los terminos de licencia de Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial antes de desplegar.
- Formato MLX exclusivamente: no es compatible con ecosistemas CUDA, llama.cpp, Ollama, vLLM ni TGI, lo que limita el despliegue a hardware Apple Silicon.
- El autor advierte que las ganancias de velocidad con DFlash dependen del prompt y que el drafter asistente de Google no puede combinarse con compresion de KV cache en oMLX.
- El modo thinking esta desactivado por defecto y requiere una etiqueta especifica en el system prompt; su omision puede degradar el rendimiento en tareas de razonamiento.
- Comunidad y soporte minimos: 54 descargas y 0 likes en el momento de la ficha, sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Modelo base upstream: https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
- Gemma 4 31B IT original: https://huggingface.co/google/gemma-4-31B-it
- Version oQ6e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Version oQ4e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Drafter DFlash BF16: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Drafter DFlash MLX 8-bit: https://huggingface.co/exa-quants/Gemma-4-31B-IT-DFlash-MLX-8bit
- oMLX (herramienta de cuantizacion e inferencia): https://github.com/jundot/omlx
- Heretic (ablacion de rechazos): https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
