# leuconoe/gemma-4-26B-A4B-it-uncensored-Basalt

## Resumen

gemma-4-26B-A4B-it-uncensored-Basalt es un fichero de modelo en formato Basalt (`.basalt`, version 2) que empaqueta una version abliterada (sin rechazos) de Gemma 4 26B A4B IT de Google. El modelo base es TrevorJS/gemma-4-26B-A4B-it-uncensored, una variante a la que se le ha eliminado el comportamiento de rechazo mediante tecnicas de abliteration. La conversion al formato Basalt la ha realizado el usuario leuconoe con el conversor del proyecto Basalt (v0.3.10), pensado para ejecucion eficiente en GPUs de consumo.

Se trata de un modelo de arquitectura Gemma 4 con 26.000 millones de parametros totales y 4.000 millones de parametros activos (MoE), con una longitud de contexto de 131.072 tokens. El paquete incluye el modelo de texto, el drafter asistente de Google para decodificacion especulativa, la torre de vision (`vision/mmproj`) y el tokenizer con plantilla de chat. La cuantizacion por defecto de Basalt para Gemma 4 combina expertos enrutados en NVFP4, proyecciones de atencion y MLP en FP8 E4M3, cabeza de salida en filas FP8 y embeddings en BF16.

Su relevancia radica en que permite ejecutar un modelo de 26B con contexto de 131.072 tokens en una unica RTX 4090 de 24 GB, con unos 14,6 GiB de pesos en VRAM y 1,4 GiB en RAM, manteniendo el contexto completo en KV cache fp16. Ademas, al estar abliterado, responde a solicitudes que el modelo original rechazaria, lo que lo hace adecuado para entornos de investigacion donde se necesita ausencia de filtros de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer MoE, con torre de vision) |
| Parametros totales | 26B |
| Parametros activos | 4B (MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 E4M3 (atencion y MLP), FP8 (cabeza de salida), BF16 (embeddings); formato Basalt v2 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato Basalt version 2); modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 de Google en su variante 26B A4B, un transformer con mezcla de expertos (MoE) en el que se activan aproximadamente 4.000 millones de parametros por token de los 26.000 millones totales. Incluye una torre de vision (`vision/mmproj`) para procesamiento de imagenes, lo que lo convierte en un modelo multimodal. El paquete Basalt incorpora ademas el drafter asistente de Google (google/gemma-4-26B-A4B-it-assistant) para decodificacion especulativa, lo que acelera la generacion.

El modelo base TrevorJS/gemma-4-26B-A4B-it-uncensored se obtuvo mediante abliteration sobre google/gemma-4-26B-A4B-it, una tecnica que elimina la direccion de rechazo en el espacio de activaciones para que el modelo deje de negarse a responder ciertas solicitudes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada. La conversion a Basalt se realizo desde los safetensors BF16 con el conversor `tools/convert/convert.py`; dado que el repositorio de TrevorJS carece de `processor_config.json`, este se tomo sin cambios de google/gemma-4-26B-A4B-it (solo preprocesamiento de imagen; los pesos son de TrevorJS).

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 131.072 tokens.
- Procesamiento de vision gracias a la torre `vision/mmproj` incluida en el paquete.
- Decodificacion especulativa mediante el drafter asistente de Google incluido, que acelera la generacion.
- Modo de razonamiento configurable (`reasoning-effort`, con valor `none` en la configuracion de ejemplo).
- Comportamiento sin rechazos (abliterado): responde a solicitudes que el modelo original rechazaria.
- Soporte de plantilla de chat incluida en el paquete.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y abliteration: permite estudiar como cambia el comportamiento del modelo al eliminar la direccion de rechazo, comparando respuestas con el modelo original de Google en el mismo hardware.
- Despliegue en GPU de consumo: con unos 14,6 GiB de pesos en VRAM en una RTX 4090 de 24 GB, permite servir un modelo de 26B con contexto completo de 131.072 tokens en una sola tarjeta, ideal para prototipos y entornos de desarrollo sin clúster.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite analizar contratos, informes o bases de codigo extensas en una sola pasada, con lectura de prompt a unos 13.000 tok/s segun las mediciones del autor.
- Analisis de imagenes combinado con texto: la torre de vision incluida permite tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y respuesta multimodal.
- Generacion asistida con decodificacion especulativa: el drafter incluido acelera la generacion en escenarios de baja latencia, util para asistentes interactivos o autocompletado.
- Escenarios de investigacion que requieren ausencia de filtros de rechazo: analisis de contenido sensible, estudios de seguridad, red teaming y evaluacion de sesgos sin que el modelo se niegue a responder.
- Servicio local mediante el servidor Basalt: con `bin/basalt serve` y un fichero de configuracion JSON se expone un endpoint HTTP en el puerto 8080, adecuado para integraciones locales sin dependencia de la nube.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad en una RTX 4090 24 GB con Basalt-Ada (fork para `sm_89`), frente a llama.cpp con el mismo modelo en Q4_K_M GGUF con drafting MTP, en la misma maquina. Peticion unica, thinking off, temperatura 0, 512 tokens de salida, mediana de 3 ejecuciones, cache de prompt desactivada:

| Prompt | TTFT Basalt-Ada | TTFT llama.cpp | Decode tok/s Basalt-Ada | Decode tok/s llama.cpp |
|---|---|---|---|---|
| 97 tokens | 0,06 s | 0,03 s | 234 | 295 |
| 6.915 tokens | 0,53 s | 0,91 s | 213 | 270 |
| 27.495 tokens | 2,19 s | 4,07 s | 179 | 236 |

La lectura de prompt es aproximadamente el doble de rapida que en llama.cpp (unos 13.000 tok/s frente a 6.800), mientras que la decodificacion es entre un 20 % y un 25 % mas lenta. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 14,6 GiB de pesos en VRAM y 1,4 GiB en RAM en una RTX 4090 de 24 GB, con espacio para el contexto completo de 131.072 tokens en KV cache fp16.
- GPU recomendadas: RTX 4090 24 GB (probado con Basalt-Ada, `sm_89`); la build upstream para Blackwell deberia leer el mismo formato (misma version de formato), aunque no fue probada.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB segun las pruebas del autor.
- Opciones de despliegue: servidor Basalt (`bin/basalt serve`) con configuracion JSON; el fork Basalt-Ada para RTX 40 (compilado con `-DCMAKE_CUDA_ARCHITECTURES=89`); el modelo base tambien esta disponible como GGUF Q4_K_M para llama.cpp.
- Latencia y throughput: TTFT de 0,06 s a 2,19 s segun longitud de prompt; decodificacion de 179 a 234 tok/s; lectura de prompt de unos 13.000 tok/s en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-uncensored-Basalt | 26B totales / 4B activos | 131.072 | Basalt v2 (NVFP4/FP8) | Apache-2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (original) | 26B totales / 4B activos | 131.072 | safetensors BF16 | Gemma (terminos de Google) | Hugging Face |
| TrevorJS/gemma-4-26B-A4B-it-uncensored (base) | 26B totales / 4B activos | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP | 26B totales / 4B activos | no disponible | GGUF Q4_K_M | no disponible | Hugging Face |

El modelo original de Google mantiene los filtros de rechazo y su licencia Gemma impone terminos de uso; la variante de TrevorJS elimina los rechazos y se distribuye como Apache-2.0. La variante GGUF de HauhauCS es la referencia usada por el autor para comparar velocidad en llama.cpp. No se dispone de datos de calidad comparativa entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: responde a solicitudes que el original rechazaria; el usuario es responsable del uso que haga del modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingue.
- Soporte de tool calling y agentes no documentado en la informacion proporcionada.
- La licencia Apache-2.0 se hereda del modelo base, pero conviene verificar los terminos de la licencia original de Gemma 4 de Google para usos comerciales.
- El formato `.basalt` requiere el motor Basalt o sus forks; no es compatible directamente con vLLM, TGI o llama.cpp sin conversion.
- La cuantizacion NVFP4/FP8 puede degradar ligeramente la calidad frente al BF16 original; no se han publicado evaluaciones de calidad comparativas.
- Las pruebas de velocidad se realizaron en una unica RTX 4090 con un fork especifico (Basalt-Ada); el rendimiento en otras GPUs no esta verificado.
- El repositorio base carecia de `processor_config.json`, por lo que el preprocesamiento de vision se tomo de Google; conviene validar el comportamiento multimodal en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leuconoe/gemma-4-26B-A4B-it-uncensored-Basalt
- Modelo base (TrevorJS): https://huggingface.co/TrevorJS/gemma-4-26B-A4B-it-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter asistente: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Proyecto Basalt: https://github.com/jesdga95/basalt
- Fork Basalt-Ada (RTX 40): https://github.com/KurrynDev13/Basalt-Ada
- Conversor Basalt RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- GGUF de comparacion: https://huggingface.co/HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP
