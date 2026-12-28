# Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft

## Resumen

`Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft` es un modelo borrador (draft model) de 71,3 millones de parámetros diseñado para acelerar la decodificación de `Maxkuo/Qwen3-ASR-1.7B-zh-TW`, un modelo de reconocimiento automático del habla (ASR) basado en Qwen3. Lo publica el usuario Maxkuo el 18 de diciembre de 2026 bajo licencia CC BY-SA 4.0 y sigue el método EchoDraft, descrito en el informe técnico incluido en el propio repositorio.

No es un modelo de reconocimiento del habla autónomo: no puede transcribir por sí solo y solo funciona emparejado con el modelo Qwen3-ASR-1.7B-zh-TW (en precisión completa o en su versión MLX de 8 bits). Su función es proponer tokens candidatos que el modelo principal verifica en una sola pasada, de modo que solo se conservan las propuestas aceptadas y Qwen sigue decidiendo cada token final.

Es relevante porque aplica decodificación especulativa sin caché a un modelo ASR de casi 1.700 millones de parámetros, con una ganancia medida de 2,1 a 3,4 veces en velocidad de decodificación sobre GPU NVIDIA y de 1,8 a 2,4 veces en Apple M5 con MLX, manteniendo la tasa de error dentro del margen de precisión numérica. La misma batería de pesos funciona en PyTorch y en MLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bloque único con atención a los estados de audio de Qwen (RoPE) y capa feed-forward; sin autoatención y, por tanto, sin caché creciente durante la decodificación |
| Parámetros totales | 71.344.384 (71,3 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en float16; el modelo principal dispone de versión MLX de 8 bits) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | CC BY-SA 4.0 (el repositorio incluye además `LICENSE-APACHE-2.0` correspondiente al Qwen3-ASR original) |
| Formato de pesos | Safetensors (`model.safetensors`, float16, 142.886.784 bytes) más `config.json` |

## Arquitectura y entrenamiento

El modelo sigue el enfoque EchoDraft: tras aceptar Qwen un token, el borrador recibe el estado oculto final de Qwen en esa posición (tras la normalización final), las salidas de las capas 7, 14 y 21, el token recién elegido y los estados ocultos de Qwen en las posiciones de audio del prompt tomados tras la capa 21 (`hidden_states[21]`). Estos últimos los calcula Qwen al leer el prompt, por lo que el borrador los obtiene sin coste adicional. El modelo dispone de un único bloque: atención a esos estados de audio con el embedding posicional rotatorio de Qwen, seguida de una capa feed-forward. Al no tener autoatención, no mantiene ninguna caché que crezca durante la decodificación. Predice un token cada vez y puntúa únicamente los 32.768 tokens más frecuentes de sus transcripciones de entrenamiento (el 99,92 % de las ocurrencias), reutilizando la matriz de embeddings de Qwen.

La elección de las capas de Qwen que lee el borrador resultó ser el factor más determinante. Con el resto de condiciones idénticas (Qwen3-ASR-0.6B-zh-TW, un bloque, 10 épocas y tres semillas), los tokens por ronda con 5 conjeturas fueron 2,83 al leer la salida del codificador de audio tras el proyector, 3,20 al leer los estados de Qwen a la entrada de la última capa (capa 27, versión anterior) y 3,44 con la capa 21. Las capas 18 a 21 fueron las mejores en audio de entrenamiento reservado. En el modelo de 1,7B, la capa 21 superó a la salida del proyector en 0,66 a 1,14 tokens por ronda en los mismos conjuntos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de conjeturas token a token para decodificación especulativa sobre Qwen3-ASR-1.7B-zh-TW.
- Verificación delegada: Qwen decide todos los tokens finales; el borrador solo propone candidatos.
- Funcionamiento sin caché de autoatención, lo que evita el crecimiento de memoria durante la decodificación.
- Reutilización de la matriz de embeddings de Qwen para puntuar un vocabulario reducido de 32.768 tokens.
- Compatibilidad con la misma batería de pesos en PyTorch (GPU NVIDIA) y en MLX (Apple Silicon).
- Lectura configurable de la capa de Qwen indicada en `config.json` (`memory_layer: 21`), de modo que el mismo código sirve para la versión actual y la anterior.
- Soporte de los idiomas del modelo principal: chino e inglés.
- No soporta transcripción autónoma, tool calling, agentes, visión, audio directo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones en mandarín con micrófono lejano: el borrador acelera la decodificación de segmentos de audio de AliMeeting (1.101 segmentos evaluados) manteniendo la transcripción a cargo de Qwen, lo que reduce el tiempo total de procesado de grabaciones largas.
- Procesado por lotes de reuniones en inglés: sobre AMI (913 frases evaluadas) el modelo logra 3,53 tokens por ronda con 5 conjeturas, útil en pipelines de transcripción masiva donde el cuello de botella es la decodificación autoregresiva.
- Transcripción de mandarín de Taiwán leído: en Common Voice 19 test (300 frases) alcanza 3,91 tokens por ronda con 5 conjeturas, adecuado para servicios de subtitulado en tiempo casi real.
- Despliegue en Apple Silicon: con la versión MLX de 8 bits de Qwen y el borrador en MLX se obtiene una aceleración de 1,8 a 2,4 veces en Apple M5, útil para aplicaciones de dictado o transcripción local en portátiles.
- Servicios de ASR en GPU de gama media: el repositorio incluye una demo de 77 segundos grabada en una RTX 3060 Ti con 5 conjeturas, lo que indica viabilidad en tarjetas consumer para transcripción de audio corto.
- Integración en bucles de decodificación propios: el código parte de `decode_chunk` en el repositorio y lee la capa desde `config.json`, lo que permite incorporar el borrador a un servidor de ASR personalizado sin reescribir la lógica de verificación.
- Evaluación comparativa de métodos de decodificación especulativa: junto con el baseline EAGLE-3 publicado (`Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3`), sirve para reproducir los experimentos del informe EchoDraft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye una tabla de tokens por ronda (media de tokens que Qwen avanza por ronda, incluido el que siempre produce él mismo; sin modelo borrador el valor es 1):

| Audio | 1 conjetura | 2 conjeturas | 3 conjeturas | 5 conjeturas |
|---|---|---|---|---|
| Reuniones en mandarín, campo lejano (AliMeeting, 1.101 segmentos) | 1,78 | 2,41 | 2,88 | 3,51 |
| Reunión en mandarín (AISHELL-4 test, 211 segmentos) | 1,78 | 2,39 | 2,83 | 3,39 |
| Mandarín de Taiwán leído (Common Voice 19 test, 300 frases) | 1,83 | 2,52 | 3,12 | 3,91 |
| Reuniones en inglés (AMI, 913 frases) | 1,77 | 2,41 | 2,87 | 3,53 |

Ninguno de estos conjuntos se usó para entrenamiento, salvo que Common Voice 19 test procede del mismo corpus que parte de los datos de entrenamiento, con hablantes distintos y sin que ninguna de las 300 frases de test aparezca completa.

## Requisitos de hardware

- El borrador ocupa 142.886.784 bytes en float16 (unos 0,14 GB); el repositorio completo mide 0,4 GB, incluyendo el vídeo de demo y el informe en PDF.
- La memoria adicional en inferencia la determina el modelo principal Qwen3-ASR-1.7B-zh-TW, no el borrador; no se especifican cifras de VRAM para el conjunto en la información disponible.
- GPU NVIDIA: el método se validó en PyTorch con una RTX 3060 Ti (demo de 77 segundos con 5 conjeturas); la model card menciona aceleraciones de 2,1 a 3,4 veces en decodificación por segmento en GPU NVIDIA.
- Apple Silicon: soporte MLX con el modelo de 8 bits; en Apple M5 la aceleración de decodificación es de 1,8 a 2,4 veces.
- Opciones de despliegue: no es un `assistant_model` directo para transformers ni vLLM; se usa a través del paquete `qwen3-asr-draft` (PyTorch con backend automático) o de `mlx-qwen3-asr` con el script `examples/mlx_try.py`.
- No se publican cifras de latencia absoluta ni de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Función | Licencia | Estado |
|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft | 71,3 M | Borrador EchoDraft (capa 21) para Qwen3-ASR-1.7B-zh-TW | CC BY-SA 4.0 | Disponible en Hugging Face |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3 | No disponible | Baseline EAGLE-3 del informe para el mismo modelo principal | No disponible en la información proporcionada | Publicado como comparativa |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW | No disponible | Modelo ASR principal (transcripción completa) | CC BY-SA 4.0 (según `LICENSE-APACHE-2.0` del original) | Disponible en versión completa y MLX de 8 bits |

## Limitaciones y advertencias

- No es un modelo de reconocimiento del habla: no puede transcribir por sí solo y cualquier intento de usarlo de forma aislada producirá resultados sin sentido.
- Solo funciona con Qwen3-ASR-1.7B-zh-TW (precisión completa o MLX de 8 bits); no es un `assistant_model` intercambiable para transformers ni vLLM.
- La decodificación siempre depende de la verificación de Qwen; si se integra en un bucle propio es responsabilidad del desarrollador mantener correctamente el protocolo de aceptación.
- Solo puntúa 32.768 tokens de vocabulario; los tokens fuera de ese conjunto no pueden proponerse.
- Idiomas limitados a chino e inglés, heredados del modelo principal.
- Riesgo de alucinación: no se evalúa de forma independiente; la tasa de error depende del modelo principal y la model card solo indica que las diferencias quedan dentro del margen de precisión numérica.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Licencia CC BY-SA 4.0: obliga a reconocimiento y a compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para uso comercial frente a la licencia Apache 2.0 del Qwen3-ASR original.
- El alcance de las mediciones de velocidad es limitado: 2,1 a 3,4 veces en GPU NVIDIA y 1,8 a 2,4 veces en Apple M5, según el tamaño de conjetura (5 y 4, respectivamente); no se garantizan las mismas cifras en otro hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft
- Modelo principal: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Versión MLX de 8 bits: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Baseline EAGLE-3: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3
- Informe técnico EchoDraft (PDF): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft/blob/main/EchoDraft-report.pdf
- Space con la introducción ilustrada: https://huggingface.co/spaces/Maxkuo/echodraft
- Repositorio de código: https://github.com/maxkuo-gc/qwen3-asr-draft
