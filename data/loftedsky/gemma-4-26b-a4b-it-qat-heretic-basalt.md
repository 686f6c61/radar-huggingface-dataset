# loftedsky/Gemma-4-26B-A4B-it-QAT-Heretic-Basalt

## Resumen

Gemma-4-26B-A4B-it-QAT-Heretic-Basalt es un pack de inferencia en formato Basalt del modelo Gemma 4 26B A4B de Google DeepMind en su variante QAT (entrenamiento consciente de cuantización), en la version decensurada (abliterated) publicada por coder3101 y empaquetada por loftedsky. Está diseñado para ejecutar un modelo MoE multimodal (texto e imagen) de 26.000 millones de parámetros totales con 4.000 millones activos en GPUs de consumo NVIDIA Blackwell (RTX serie 50, sm_120).

El modelo base es la version QAT del checkpoint `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, modificada con la herramienta Heretic (abolicion de rechazos, v1.2.0) y distribuida en un unico archivo `.basalt` de 18,4 GB. Resuelve la necesidad de ejecutar un MoE multimodal de calidad en hardware de gama media-alta, e incluye el drafter de Google para decodificacion especulativa (aunque el autor lo desactiva por medir un rendimiento inferior en esta version).

Es relevante ahora porque demuestra que una variante QAT puede empaquetarse en un formato de inferencia especializado (Basalt 0.11.0) con cuantizacion mixta (NVFP4 para expertos, FP8 para proyecciones, BF16 para el vision tower) y obtener entre 53 y 103 tokens por segundo en una RTX 5060 Ti de 16 GB, con el resto de pesos en RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal, con torre de vision BF16 y drafter separado para decodificacion especulativa |
| Parametros totales | 26B (26.000 millones) |
| Parametros activos | 4B (4.000 millones) |
| Longitud de contexto | Hasta 98.304 tokens (configuracion del autor; el ejemplo de laptop usa 65.536) |
| Tipos de cuantizacion | Expertos enrutados NVFP4; proyecciones de atencion/MLP en FP8 E4M3 (una escala por matriz); embedding compartido en FP8; vision tower en BF16; KV en fp16 o fp8; QAT q4_0 en el checkpoint original |
| Idiomas soportados | No disponible en la ficha de Hugging Face (heredados de Gemma 4) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Basalt pack v2 (archivo `.basalt`, SHA-256 `1704852672d3897279b80e507da5571878857118d69c0528fb1341118caf8674`) |

## Arquitectura y entrenamiento

Arquitectura MoE multimodal: 26B parametros totales con 4B activos por token, con capacidad de entrada texto e imagen (pipeline `image-text-to-text`). El checkpoint original de Google DeepMind es la version QAT (`gemma-4-26B-A4B-it-qat-q4_0-unquantized`), entrenada con cuantizacion consciente para reducir la perdida de calidad al cuantizar a 4 bits. Sobre esta base, coder3101 aplico Heretic v1.2.0 (Arbitrary-Rank Ablation con preservacion de norma de fila) para eliminar rechazos; el autor de Heretic reporta 13/100 rechazos frente a 100/100 del original y una divergencia KL de 0,066.

El pack de loftedsky no anade entrenamiento ni fine-tuning: solo convierte formatos con el convertidor propio de Basalt (`tools/convert/convert.py --checkpoint <coder3101 BF16> --drafter <google assistant>`). Aplica NVFP4 a los expertos enrutados (redondeo unico desde BF16), FP8 E4M3 con una escala por matriz a las proyecciones de atencion y MLP, FP8 a las filas del embedding compartido, y mantiene el vision encoder del checkpoint en BF16. Anade el drafter `google/gemma-4-26B-A4B-it-assistant` para decodificacion especulativa e incluye `processor_config.json` copiado del repositorio QAT de Google para el preprocesado de vision. El modelo soporta un modo de razonamiento (thinking) que el autor desactiva en chat y roleplay, y un presupuesto configurable de tokens de razonamiento (`--reasoning-budget-tokens`).

## Capacidades

- Generacion de texto multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Razonamiento extensible mediante un modo thinking controlable (desactivado por defecto en el template de chat; se puede fijar un presupuesto de tokens de razonamiento).
- Conversaciones de rol y chat de formato largo consistentes, segun la evaluacion del autor (7 de 7 en una comparacion ciega A/B contra Qwen4-35B-A3B Heretic en chats reales de roleplay).
- Modelo decensurado (abliterated): sigue instrucciones que la version original rechazaria.
- Decodificacion especulativa opcional con el drafter de Google (implementada en el pack; el autor la desactiva en esta version por rendimiento).
- Cache de conversacion de hasta 4.096 MiB y pool de KV de 100.000 tokens para mantener la ventana activa.
- Capacidad multilingue: no disponible en la ficha (heredada de Gemma 4, pero no verificable en la informacion proporcionada).

## Casos de uso

- Chat de rol y personajes de formato largo: el modelo esta optimizado y evaluado por el autor para conversaciones extensas con hasta 98.304 tokens de contexto; el modo thinking desactivado reduce latencia y el preset de muestreo `temperature 1.0 / top-p 0.95 / top-k 64` reproduce la configuracion original de Google.
- Asistente multimodal en local para entrada de imagen y texto: la torre de vision BF16 se conserva intacta, por lo que se puede usar para describir imagenes, extraer texto y mantener conversaciones sobre ellas sin salida a la nube.
- Despliegue de bajo presupuesto en GPU de consumo: en una RTX 5060 Ti de 16 GB con 64 GB de RAM el modelo decodifica a 53-57 tok/s con 7,3 GB reservados a Basalt y 95-99 tok/s con 9 GB, suficiente para iteracion interactiva en un unico equipo.
- Prototipado de agentes locales con tool calling sobre hardware domestico: al ejecutarse en sm_120 con Basalt, sirve para desarrollo y pruebas de aplicaciones conversacionales que no pueden enviar datos a un servicio externo.
- Sustitucion de servicios en la nube para datos sensibles: el modelo se ejecuta completamente en local (`--host 127.0.0.1`), apto para entornos con requisitos de privacidad.
- Generacion de contenido creativo sin restricciones de filtros: la ablation de rechazos lo hace adecuado para escritura creativa y escenarios donde la version original derogaria peticiones benignas; requiere politicas de uso responsables por parte del operador.

## Benchmarks y rendimiento

El autor no publica benchmarks de calidad estandar (MMLU, HumanEval, GSM8K, etc.). Solo aporta una metrica de rendimiento de inferencia en la propia model card:

| Escenario (RTX 5060 Ti 16 GB, 64 GB DDR5, Windows 11, thinking off, respuestas de 450-600 tokens) | Resultado |
|---|---|
| Presupuesto de tarjeta 7,3 GB | 53-57 tok/s |
| Presupuesto de tarjeta 9 GB (ajuste diario) | 95-99 tok/s |
| Tarjeta completa | ~103 tok/s |
| Cache fria, primer token de un chat de 16K tokens | ~5 s |
| Cache caliente | ~1 s |
| Drafter activado (spec) dentro del mismo presupuesto de 7,3 GB | 43-45 tok/s (inferior) |
| Tasa de acierto del drafter en esta version | ~35% |
| Evaluacion subjetiva A/B contra Qwen4-35B-A3B Heretic en roleplay real | 7 de 7 victorias |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- GPU: NVIDIA Blackwell (RTX serie 50, `sm_120`). Solo compatible con Basalt 0.11.0 (formato de pack v2). Sistemas soportados: Windows x64 y Linux.
- VRAM: al menos 7,3 GB permiten decodificar a 53-57 tok/s; 9 GB a 95-99 tok/s; tarjeta completa (~16 GB) a ~103 tok/s. El modelo completo pesa 18,4 GB, de modo que en tarjetas de 12-16 GB la parte que no cabe se queda en RAM del sistema.
- RAM del sistema: 32 GB minimo recomendado; el autor emplea 64 GB de DDR.
- Configuracion de 12 GB (laptop): el autor sugiere dejar 1.024 MiB de reserva, `--max-context 65536`, `--kv fp8`, `--kv-pool 70000`, sin drafter (`--spec 0`); no lo ha probado.
- Despliegue: servidor propio de Basalt (`basalt.exe serve`), con opciones de alias, KV en fp8, cache de conversacion, reserva de VRAM y presupuesto de razonamiento. No se contemplan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: primer token en ~5 s en frio y ~1 s con cache caliente para un chat de 16K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Rendimiento/notas |
|---|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-QAT-Heretic-Basalt (este) | 26B | 4B | Hasta 98.304 | Apache 2.0 | Basalt pack (18,4 GB) | 53-103 tok/s en RTX 5060 Ti; 7/7 frente a Qwen4-35B-A3B Heretic en evaluacion subjetiva del autor |
| coder3101/gemma-4-26B-A4B-it-qat-q4_0-unquantized-heretic | 26B | 4B | No disponible | Apache 2.0 | Weights (q4_0 / BF16) | Modelo base decensurado del que se deriva el pack; 13/100 rechazos, KL 0,066 |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | 26B | 4B | No disponible | Apache 2.0 | Weights (QAT q4_0) | Checkpoint oficial QAT de Google; version con filtros de rechazo no eliminados |
| Qwen4-35B-A3B Heretic | 35B | 3B | No disponible | No disponible | No disponible | Perdio 0-7 frente a este modelo en los chats de roleplay del autor |

## Limitaciones y advertencias

- Modelo decensurado (abliterated): sigue peticiones que el original rechazaria. El operador es responsable del uso y debe aplicar sus propias politicas de moderacion.
- El autor advierte de que no hay garantia de calidad estandarizada: las metricas de rendimiento son unicamente de velocidad en su hardware especifico.
- El drafter tiene una tasa de acierto baja (~35%) en esta version, por lo que la decodificacion especulativa empeora el rendimiento; se recomienda `--spec 0`.
- Requisitos de hardware muy restrictivos: solo funciona en GPU NVIDIA Blackwell (sm_120) con Basalt 0.11.0. No se puede usar con vLLM, llama.cpp, Ollama ni TGI.
- El resto de pesos que no caben en VRAM quedan en RAM del sistema, lo que exige 32 GB o mas y puede degradar el rendimiento si otros procesos compiten por la tarjeta.
- El formato es propio (`.basalt` v2) y no es interoperable con otros ecosistemas de inferencia.
- El checkpoint hereda el QAT q4_0 de Google, por lo que el redondeo de los expertos NVFP4 se hace una sola vez desde BF16; no se ha verificado de forma independiente la perdida de calidad frente al modelo original.
- No hay datos verificados de idiomas soportados en la ficha; no se puede asumir un rendimiento especifico en castellano sin evaluacion propia.
- La licencia Apache 2.0 se aplica sobre el formato y el empaquetado, pero el modelo base viene de Google DeepMind con su propia licencia de Gemma 4; conviene revisar las condiciones de uso comercial antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/loftedsky/Gemma-4-26B-A4B-it-QAT-Heretic-Basalt
- Modelo base: https://huggingface.co/coder3101/gemma-4-26B-A4B-it-qat-q4_0-unquantized-heretic
- Checkpoint QAT oficial de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Coleccion Gemma 4 de Google: https://huggingface.co/collections/google/gemma-4
- Drafter de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Perfil de coder3101: https://huggingface.co/coder3101
- Perfil de jesdga95: https://github.com/jesdga95
