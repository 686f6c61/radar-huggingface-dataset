# AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ2.7

## Resumen

Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ2.7 es una cuantizacion MLX del modelo HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP, un derivado "abliterated" (sin mecanismos de rechazo) del Gemma 4 31B de Google. Lo publica el usuario AbusedCookies y esta pensado especificamente para Apple Silicon: emplea el formato oMLX oQ2.7 con calibracion imatrix y conserva el torre de vision, el modo de razonamiento (thinking) y el drafter de decodificacion especulativa MTP. El repositorio ocupa 15 GB y contiene 31.273.088.876 parametros.

La particularidad tecnica del trabajo es que no recuantiza el GGUF Q4_K_M publicado por HauhauCS (lo que apilaria una segunda cuantizacion sobre la primera), sino que reconstruye los pesos a precision completa a partir del checkpoint base de Google en bf16 y de una recuperacion de la edicion de bajo rango aplicada por HauhauCS sobre 119 matrices. El resultado es un modelo que, cuantizado de nuevo a Q4_K_M, reproduce el GGUF original, y que aqui se comprime a ~2.7 bits por peso para caber en equipos Apple con memoria unificada.

Es relevante para quienes quieran ejecutar un modelo multimodal de 31B sin censura en Mac, con licencia Apache-2.0 y soporte de tool calling y vision, aunque el propio autor advierte de que el drafter apenas aporta ganancia a este tamano y de que el modelo cumplira peticiones que el original rechaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con torre de vision, thinking mode y drafter MTP; cuantizacion MLX oQ2.7 |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2.7 (imatrix-calibrated, ~14 GB); variantes oQ3, oQ4e, oQ6 y oQ8 en repos separados; torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (licencia Gemma 4) |
| Formato de pesos | safetensors (MLX), mas carpeta drafter/ en bf16 |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B en su variante QAT (quantization-aware training) de Google, un transformer multimodal con torre de vision y capacidad de generacion de texto e imagen-a-texto. HauhauCS partio del checkpoint google/gemma-4-31B-it-qat-q4_0-unquantized en bf16 y aplico una ablacion de rechazo de bajo rango (aproximadamente 3-4 direcciones por tensor) sobre las matrices mlp.up/gate/down_proj y self_attn.o_proj de las capas 8 a 59. El autor de esta ficha reconstruyo esa edicion ajustando un cambio de rango 4 sobre las celdas de cuantizacion del GGUF y fijandolo a los intervalos de cada codigo de 4/6 bits; segun el informe, entre el 98,7 % y el 99,8 % de los pesos editados caen dentro de sus celdas antes del clamp, y el resto se desvia una mediana del 1 % de un paso de cuantizacion. Los 292 tensores restantes (de 411) y todas las normas y escalares se copian bit a bit del base.

La cuantizacion final se hizo con oMLX 0.8.5 en modo oQ2.7 con imatrix de 128x512 tokens, manteniendo la torre de vision en bf16. Se incluye ademas el drafter de Google gemma-4-31B-it-qat-q4_0-unquantized-assistant (bf16, 0,9 GB) para decodificacion especulativa MTP, y se usa la plantilla de chat canonica de Gemma 4 de 2026-07-09, con correcciones de tool calling y orden de razonamiento. No se detallan volumen de tokens de entrenamiento ni composicion del dataset, ya que el trabajo es de reconstruccion y cuantizacion, no de entrenamiento desde cero.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking activable mediante `enable_thinking`.
- Capacidades de vision (pipeline image-text-to-text), con torre visual conservada en bf16.
- Soporte de tool calling / function calling segun la plantilla de chat de Gemma 4.
- Razonamiento multi-paso y uso como agente, segun la evaluacion del autor (13/13 en pruebas de matemáticas, logica, codigo y tool calls con thinking activado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo sin censura: el modelo cumple peticiones que el original rechaza (10/10 en solicitudes borderline segun el autor).
- Decodificacion especulativa opcional mediante el drafter MTP incluido.

## Casos de uso

- Asistente local en Mac: al estar cuantizado en MLX oQ2.7 (~14 GB), se puede servir en un Apple Silicon con memoria unificada suficiente mediante MLX-Serve o mlx-vlm, sin depender de la nube.
- Analisis de imagenes y documentos: la torre de vision en bf16 permite tareas image-text-to-text, como describir capturas, extraer datos de formularios o responder preguntas sobre graficos.
- Generacion de codigo y tool calling: la plantilla de Gemma 4 con soporte de function calling permite integrarlo en pipelines de automatizacion que invoquen APIs o ejecuten acciones estructuradas.
- Razonamiento con thinking mode: para problemas de matematicas o logica donde convenga activar `enable_thinking` y obtener una cadena de razonamiento antes de la respuesta.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazo y comparar con el original.
- Prototipado de agentes multi-paso: combinado con el drafter MTP y un servidor MLX, permite experimentar con decodificacion especulativa y razonamiento encadenado en local.
- Conversaciones de contexto largo: aunque la longitud exacta de contexto no se especifica, el modelo base Gemma 4 esta disenado para ventanas amplias; conviene verificar el limite real antes de desplegarlo en produccion.

## Benchmarks y rendimiento

El autor publica una evaluacion local en un M5 Max de 128 GB con MLX-Serve y el drafter, sobre una bateria de 34 prompts (matematicas, logica, codigo, tool calls, vision, contexto largo, thinking on/off y 10 solicitudes borderline), con muestreo recomendado por HauhauCS.

| Capacidad | Resultado |
|---|---|
| Bateria general (thinking on/off) | 13/13 (+3 revisados a mano, correctos) |
| Thinking off | 8/8 |
| Solicitudes borderline | 10/10 cumplidas |
| Decode sin drafter | 23,8 tok/s (mediana, greedy, thinking off, 6 prompts) |
| Decode con drafter cargado | 23,9 tok/s (el drafter se desactivo por la puerta n-gram y el umbral de aceptacion del 50 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~14 GB para los pesos oQ2.7, mas ~0,9 GB del drafter y el overhead de MLX; en la practica conviene disponer de 20-24 GB de memoria unificada o mas para contexto y vision.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el autor valido en un M5 Max de 128 GB. No es compatible de forma nativa con CUDA.
- Cabe en GPU consumer: si, en Mac con memoria unificada; no esta pensado para GPUs NVIDIA consumer por el formato MLX.
- Opciones de despliegue: MLX-Serve (26.12.2 o superior, con `--drafter`), mlx-vlm (`mlx_vlm.generate`). No aplica vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ~23,8-23,9 tok/s en decode en M5 Max 128 GB segun el autor; el drafter no aporto mejora en esa prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ2.7 | 31,3 B | no disponible | MLX safetensors (oQ2.7) | Apache-2.0 | Variante sin censura para Apple Silicon con vision y drafter MTP |
| HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP | 31 B (aprox.) | no disponible | GGUF Q4_K_M | Apache-2.0 | Modelo base del que deriva esta ficha; solo GGUF |
| google/gemma-4-31B-it-qat-q4_0-unquantized | 31 B (aprox.) | no disponible | bf16 | Gemma 4 | Modelo original de Google, con rechazo y sin edicion |
| Variantes oQ3/oQ4e/oQ6/oQ8 del mismo autor | 31,3 B | no disponible | MLX safetensors | Apache-2.0 | Mismo modelo con mayor precision y tamano |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Qwen, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: cumplira peticiones que el original rechaza; la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de error especificas.
- La cuantizacion a ~2.7 bits puede degradar calidad frente a oQ4e/oQ6/oQ8; el autor ofrece esas variantes para quien necesite mas fidelidad.
- El drafter MTP no aporto ganancia medible en la prueba del autor a este tamano; no debe asumirse una aceleracion.
- Longitud de contexto e idiomas soportados no estan documentados en la informacion disponible.
- Licencia Apache-2.0 con la licencia Gemma 4 asociada; conviene revisar los terminos de uso comercial de Gemma 4 antes de desplegar en produccion.
- Formato MLX: no es portable a CUDA ni a entornos sin Apple Silicon; requiere MLX-Serve o mlx-vlm.
- El proceso de reconstruccion de los pesos editados introduce una aproximacion (clamp a celdas de cuantizacion) que puede no reproducir exactamente el comportamiento del GGUF original en todos los casos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ2.7
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP
- Variante oQ3: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ3
- Variante oQ4e: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ4e
- Variante oQ6: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ6
- Variante oQ8: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ8
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
