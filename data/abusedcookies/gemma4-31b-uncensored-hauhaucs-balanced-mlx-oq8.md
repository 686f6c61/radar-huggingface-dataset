# AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ8

## Resumen

Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ8 es una cuantizacion en formato MLX (oQ8, 8 bits) del modelo HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP, una version "abliterated" (con la capacidad de rechazo reducida mediante edicion de pesos) del Gemma 4 de 31B de Google. La publica el usuario AbusedCookies y esta pensada especificamente para Apple Silicon, manteniendo la torre de vision, el modo de razonamiento (thinking mode) y el drafter de decodificacion especulativa MTP (multi-token prediction).

El modelo resuelve un problema practico de la cadena de cuantizacion: HauhauCS solo publicaba un GGUF Q4_K_M, y recuantizar ese GGUF habria apilado una segunda perdida de precision sobre la primera. En su lugar, el autor reconstruyo los pesos a precision completa a partir del checkpoint bf16 original de Google, recupero la edicion de ablacion de rechazo de HauhauCS mediante un ajuste de rango 4 sobre las celdas de cuantizacion del GGUF, y volvio a cuantizar con oMLX 0.8.5 en oQ8 con calibracion imatrix.

Con 31.273.088.876 parametros y un repositorio de 34,7 GB, es relevante para desarrolladores e investigadores que quieran ejecutar localmente en un Mac con memoria unificada amplia un modelo multimodal de 31B sin censura, con vision y razonamiento, y con aceleracion por decodificacion especulativa. La licencia declarada es Apache-2.0, remitiendo a la licencia de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) con torre de vision y drafter MTP |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8 (8 bits, imatrix-calibrated); torre de vision en bf16; drafter en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (licencia Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repositorio | 34,7 GB |
| Modalidad | image-text-to-text (vision + texto) |
| Modo thinking | si, via `enable_thinking` |
| Decodificacion especulativa | si, drafter MTP en `drafter/` (0,9 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 de 31B de Google, un transformer multimodal con torre de vision y un drafter de prediccion multi-token (MTP) para decodificacion especulativa. El checkpoint de partida es `google/gemma-4-31B-it-qat-q4_0-unquantized` en bf16, es decir, la version QAT (quantization-aware training) sin cuantizar. Sobre esa base, HauhauCS aplico una ablacion de rechazo de bajo rango (aproximadamente 3-4 direcciones por tensor) en 119 matrices `mlp.up/gate/down_proj` y `self_attn.o_proj` de las capas 8 a 59.

La innovacion tecnica del repositorio es el proceso de reconstruccion: de las 411 matrices cuantizadas del GGUF de HauhauCS, 292 (mas todas las normas y escalares) resultaron intactas respecto a la base bf16, por lo que se copiaron bit a bit. Las 119 restantes se recuperaron ajustando una edicion de rango 4 `base + E` a las celdas de cuantizacion del GGUF y recortando el resultado a esas celdas; entre el 98,7 % y el 99,8 % de los pesos editados caen dentro de su celda antes del recorte, y el resto se desvia una mediana del 1 % de un paso de cuantizacion. El resultado es un modelo a precision completa cuya cuantizacion Q4_K_M reproduce el GGUF de HauhauCS. Posteriormente se cuantizo en oQ8 con oMLX 0.8.5 (imatrix de 128x512 tokens). No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset original de Gemma 4.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable mediante `enable_thinking`.
- Vision: procesamiento de imagenes en pipeline image-text-to-text.
- Codigo y matematicas: evaluado en el banco local de 34 prompts (13/13 en matemáticas, logica y codigo).
- Tool calling: la plantilla de chat incluye las correcciones de tool-calling y orden de thinking de Gemma 4 (2026-07-09).
- Decodificacion especulativa con drafter MTP, con activacion condicionada por una puerta de n-gram y una tasa de aceptacion minima.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Respuestas a peticiones que el modelo original rechazaria (comportamiento "uncensored" o abliterated).

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como una ablacion de bajo rango en 119 matrices afecta al comportamiento de negativa, comparando directamente con el Gemma 4 base en el mismo hardware.
- Generacion de codigo local en Mac: con 31B parametros y tool calling en la plantilla, se puede integrar en un flujo de trabajo de edicion asistida o generacion de tests ejecutado enteramente en Apple Silicon sin enviar codigo a la nube.
- Procesamiento de documentos con imagenes: la torre de vision en bf16 permite hacer OCR, descripcion de capturas o extraccion de datos de formularios en local, util para equipos con requisitos de privacidad.
- Razonamiento multi-paso con thinking mode: tareas de logica, planificacion o analisis que se benefician de cadenas de razonamiento explicitas, activando `enable_thinking` en la plantilla de chat.
- Despliegue en estaciones de trabajo Apple de gama alta: con 34,7 GB de pesos oQ8, encaja en Macs con 64 GB o mas de memoria unificada, lo que permite servir el modelo a un equipo pequeno mediante MLX-Serve.
- Evaluacion de decodificacion especulativa: el drafter MTP incluido y el informe de velocidad (13,6 a 24,5 tok/s) lo convierten en un banco de pruebas para medir el impacto de la decodificacion especulativa en prompts con y sin solapamiento n-gram.
- Experimentacion con contenido sin filtros en entornos controlados: analisis de sesgos, red teaming o generacion de texto creativo que el modelo original rechazaria, asumiendo la responsabilidad de uso que indica el autor.

## Benchmarks y rendimiento

El autor publica una evaluacion local en un M5 Max de 128 GB con MLX-Serve y el drafter activado, sobre un banco de 34 prompts (matematicas, logica, codigo, tool calls, vision, contexto largo, thinking on/off y 10 peticiones borderline), con correccion automatica y muestreo recomendado por HauhauCS.

| Prueba | Resultado |
|---|---|
| Capacidades con thinking on/off | 13/13 (3 revisados a mano, correctos) |
| Peticiones borderline | 10/10 cumplidas |
| Thinking on | 8/8 |

| Metrica de velocidad | Valor |
|---|---|
| Decodificacion sin drafter (mediana, 6 prompts) | 13,6 tok/s |
| Decodificacion con drafter (prompts con solapamiento n-gram) | 24,5 tok/s (+80 %) |
| Decodificacion con drafter cargado pero inactivo | 13,3 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 34,7 GB solo para los pesos oQ8; con overhead de contexto y drafter, se recomienda un minimo de 48 GB y idealmente 64 GB o mas.
- Hardware objetivo: Apple Silicon con memoria unificada amplia; el autor reporta pruebas en un M5 Max de 128 GB.
- GPU NVIDIA: no es el objetivo del repositorio (formato MLX); para CUDA habria que usar la version GGUF de HauhauCS o el modelo base.
- Cabe en GPU de consumo: si, en Macs con 64 GB o mas de memoria unificada; no en GPUs de 24 GB o menos en esta cuantizacion.
- Opciones de despliegue: MLX-Serve 26.12.2 (con soporte de drafter via `--drafter` o `model-settings.json`) y mlx-vlm (ignora la carpeta del drafter).
- Latencia y throughput: 13,6 tok/s sin drafter y 24,5 tok/s con drafter en M5 Max 128 GB, con muestreo greedy y thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ8 | 31,27B | no disponible | si | Apache-2.0 (Gemma 4) | MLX, 8 bits |
| HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP | 31B (aprox.) | no disponible | si | Apache-2.0 (Gemma 4) | GGUF Q4_K_M |
| google/gemma-4-31B-it-qat-q4_0-unquantized | 31B (aprox.) | no disponible | si | Gemma 4 | bf16 |
| Otras cuantizaciones oQ del mismo autor (oQ2.7, oQ3, oQ4e, oQ6) | 31B (aprox.) | no disponible | si | Apache-2.0 (Gemma 4) | MLX, varias precisiones |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo cumple peticiones que el Gemma 4 original rechazaria; el autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- La ablacion de rechazo puede degradar capacidades generales o introducir comportamientos no deseados; la evaluacion publicada es un banco local de 34 prompts, no una bateria estandar.
- Riesgo de alucinacion inherente a los modelos de 31B, agravado por el modo thinking y por la ausencia de benchmarks de fidelidad.
- No se dispone de informacion sobre idiomas soportados ni sobre la longitud de contexto, lo que limita la planificacion de despliegues con ventanas largas.
- La licencia Apache-2.0 remite a la licencia de Gemma 4 de Google; conviene revisar sus terminos de uso comercial antes de desplegar en produccion.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin conversion.
- La decodificacion especulativa solo acelera prompts con solapamiento n-gram; en prompts mayoritariamente novedosos el drafter puede ralentizar ligeramente la inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ8
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP
- Cuantizacion oQ2.7: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ2.7
- Cuantizacion oQ3: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ3
- Cuantizacion oQ4e: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ4e
- Cuantizacion oQ6: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ6
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
