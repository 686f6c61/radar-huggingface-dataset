# Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft

## Resumen

`Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft` es un modelo borrador (draft model) de 21 millones de parámetros diseñado para acelerar la decodificación de `Maxkuo/Qwen3-ASR-0.6B-zh-TW`, un modelo de reconocimiento automático del habla (ASR) basado en Qwen3, mediante decodificación especulativa. No es un modelo de ASR por sí mismo: predice los siguientes tokens y el modelo Qwen verifica esas predicciones en una sola pasada, conservando únicamente las que coinciden. De este modo, Qwen sigue decidiendo cada token final, mientras el borrador reduce el número de pasos de decodificación necesarios.

El modelo implementa el método EchoDraft, descrito en el informe técnico del autor: en lugar de leer la salida del codificador de audio o los estados de la última capa del modelo principal, el borrador lee los estados ocultos de la capa 21 de Qwen en las posiciones de audio, además del estado oculto final, la salida de las capas 7, 14 y 21 y el último token aceptado. Su arquitectura es un único bloque con atención sobre esos estados de audio (usando el RoPE de Qwen) seguido de una capa feed-forward, sin autoatención propia, por lo que no mantiene caché creciente durante la decodificación.

Es relevante porque ofrece una aceleración de decodificación de 1,8 a 2,9 veces en GPU NVIDIA y de 1,5 a 2,3 veces en Apple M5 con MLX, sin degradación medible de la tasa de error de palabra (WER) más allá del ruido de precisión numérica. El modelo está orientado a mandarín (incluido mandarín de Taiwán) e inglés, con licencia CC BY-SA 4.0 y pesos en safetensors de 42,2 MB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bloque único: atención sobre estados de audio de Qwen con RoPE + capa feed-forward; sin autoatención propia ni caché creciente |
| Parámetros totales | 21.008.640 (21,0 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo principal Qwen3-ASR-0.6B-zh-TW) |
| Tipos de cuantización | float16 en safetensors; ejecutable en PyTorch y MLX |
| Idiomas soportados | zh (mandarín, incluido mandarín de Taiwán), en |
| Licencia | CC BY-SA 4.0 (incluye LICENSE-APACHE-2.0 del Qwen3-ASR original) |
| Formato de pesos | safetensors (float16; 42.215.288 bytes, SHA-256 `2f5432a1beb9850c407d581fccc129a71f95e1758a63e3fe8b5d892b029a06fc`) |
| Modelo base | Maxkuo/Qwen3-ASR-0.6B-zh-TW |
| Librería | pytorch |
| Tarea (pipeline) | automatic-speech-recognition (como componente auxiliar de decodificación especulativa) |

## Arquitectura y entrenamiento

El borrador recibe, tras cada token aceptado por Qwen: el estado oculto final de Qwen en esa posición (tras la normalización final), las salidas de las capas 7, 14 y 21, el token recién elegido por Qwen y los estados ocultos de Qwen en las posiciones de audio del prompt tomados tras la capa 21 (`hidden_states[21]`). Estos últimos los calcula Qwen al leer el prompt, por lo que el borrador los obtiene sin coste adicional. Con esa información, un único bloque de atención (con el RoPE de Qwen) más una capa feed-forward predice un token cada vez, puntuando únicamente los 32.768 tokens más frecuentes de sus transcripciones de entrenamiento (el 99,88 % de las apariciones), usando la matriz de embeddings del propio Qwen.

El diseño de qué estados de Qwen leer fue el factor más determinante. Con todo lo demás igual (Qwen3-ASR-0.6B-zh-TW, un bloque, 10 épocas, tres semillas), los tokens por ronda con 5 conjeturas fueron 2,83 al leer la salida del codificador de audio tras el proyector, 3,20 al leer los estados de entrada a la última capa (capa 27, versión anterior) y 3,44 con la capa 21. Las capas 18 a 21 fueron las mejores en audio de entrenamiento reservado; capas más superficiales y más profundas rindieron peor. En el modelo de 1,7B, la capa 21 superó a la salida del proyector en 0,66 a 1,14 tokens por ronda en los mismos conjuntos. El informe técnico incluye una línea base EAGLE-3 publicada como `Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3`. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset, más allá de las transcripciones mencionadas y de que Common Voice 19 test comparte corpus con parte del entrenamiento (con hablantes distintos).

## Capacidades

- Predicción de tokens para decodificación especulativa sobre `Maxkuo/Qwen3-ASR-0.6B-zh-TW` (versión de precisión completa) y su versión MLX de 8 bits.
- Aceleración de la decodificación de transcripciones ASR: 1,8 a 2,9 veces más rápida en GPU NVIDIA; 1,5 a 2,3 veces más rápida en Apple M5 con MLX y Qwen en 8 bits.
- Funcionamiento sin caché creciente: al no tener autoatención, no acumula estado durante la decodificación.
- Soporte de audio en mandarín (incluido mandarín de Taiwán) e inglés, heredado del modelo principal.
- Ejecución con los mismos pesos en PyTorch (GPU NVIDIA) y en MLX (Apple Silicon).
- No es un modelo de ASR autónomo: no puede transcribir por sí solo y no funciona como `assistant_model` directo en transformers ni en vLLM.

## Casos de uso

- Transcripción de reuniones en mandarín a gran escala: el borrador acelera la decodificación de segmentos de audio de reuniones (por ejemplo, AliMeeting o AISHELL-4) entre 1,8 y 2,9 veces en GPU NVIDIA, lo que reduce el coste por hora de audio en pipelines de transcripción por lotes.
- Subtitulado y actas en tiempo casi real: con 3,38 tokens por ronda con 5 conjeturas en reuniones en mandarín de campo lejano, el sistema puede mantener el ritmo de audio en directo con menor latencia de salida que la decodificación sin borrador.
- Transcripción de voz en dispositivos Apple Silicon: con MLX y el modelo Qwen en 8 bits, la decodificación es 1,5 a 2,3 veces más rápida en Apple M5, lo que permite transcripción local de audio en portátiles sin GPU dedicada.
- Evaluación y desarrollo de métodos de decodificación especulativa: el repositorio `maxkuo-gc/qwen3-asr-draft` y la función `decode_chunk` sirven como base para integrar el borrador en bucles de decodificación propios y comparar configuraciones (número de conjeturas, capa leída).
- Procesamiento de audio en inglés en reuniones: con 3,25 tokens por ronda con 5 conjeturas en AMI, es adecuado para pipelines de transcripción de reuniones en inglés con el mismo modelo Qwen3-ASR.
- Investigación reproducible en ASR especulativo: el informe EchoDraft, el Space ilustrado y la línea base EAGLE-3 publicada permiten reproducir y comparar el método frente a alternativas.
- Integración en servicios de transcripción con requisitos de privacidad: al ejecutarse localmente en PyTorch o MLX, el par Qwen + borrador puede desplegarse sin enviar audio a servicios externos.

## Benchmarks y rendimiento

Tokens medios que Qwen avanza por ronda (incluido el token que siempre produce él mismo; sin borrador el valor es 1). Ninguno de estos conjuntos se usó para entrenamiento, salvo la salvedad indicada para Common Voice 19.

| Audio | 1 conjetura | 2 conjeturas | 3 conjeturas | 5 conjeturas |
|---|---|---|---|---|
| Reuniones en mandarín, campo lejano (AliMeeting, 1.101 segmentos) | 1,76 | 2,36 | 2,82 | 3,38 |
| Reunión en mandarín (AISHELL-4 test, 211 segmentos) | 1,77 | 2,35 | 2,78 | 3,31 |
| Mandarín de Taiwán, leído (Common Voice 19 test, 300 frases) | 1,83 | 2,48 | 3,08 | 3,81 |
| Reuniones en inglés (AMI, 913 frases) | 1,74 | 2,33 | 2,72 | 3,25 |

Common Voice 19 test proviene del mismo corpus que parte de los datos de entrenamiento (otros hablantes; ninguna de las 300 frases de test aparece completa en el entrenamiento). Aceleración reportada: 1,8 a 2,9 veces en GPU NVIDIA (PyTorch) y 1,5 a 2,3 veces en Apple M5 (MLX, Qwen en 8 bits), con diferencias de WER dentro del margen de precisión numérica. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es un LLM generalista sino un borrador de decodificación.

## Requisitos de hardware

- VRAM estimada para inferencia del borrador: muy baja; los pesos en float16 ocupan 42,2 MB (0,2 GB el repositorio completo). La memoria dominante la consume el modelo principal Qwen3-ASR-0.6B-zh-TW.
- GPU recomendadas: NVIDIA con PyTorch (el autor incluye una demo en RTX 3060 Ti con 5 conjeturas); Apple Silicon con MLX (demo en M5 con Qwen en 8 bits).
- Cabe en GPU de consumo: sí, el borrador es de 21 M de parámetros; el requisito real depende del modelo Qwen de 0,6B que acompaña.
- Opciones de despliegue: PyTorch en GPU NVIDIA mediante el paquete `qwen3-asr-draft` (instalable con `uv pip install "qwen3-asr-draft[vad] @ git+https://github.com/maxkuo-gc/qwen3-asr-draft"`); MLX en Apple Silicon con `mlx-qwen3-asr` y el modelo Qwen en 8 bits. No es compatible como `assistant_model` directo en transformers ni en vLLM.
- Latencia y throughput: la aceleración de decodificación es de 1,8 a 2,9 veces en NVIDIA y 1,5 a 2,3 veces en M5; no se proporcionan cifras absolutas de latencia ni de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Función | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft | 21,0 M | Borrador de decodificación especulativa (EchoDraft) para Qwen3-ASR-0.6B-zh-TW | No disponible (depende del modelo principal) | CC BY-SA 4.0 | Hugging Face, PyTorch y MLX |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3 | No disponible | Línea base EAGLE-3 de decodificación especulativa para el mismo modelo Qwen | No disponible | No disponible | Hugging Face |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW | No disponible (modelo ASR de 0,6B) | Modelo ASR principal que verifica las conjeturas | No disponible | No disponible | Hugging Face (precisión completa y MLX 8-bit) |

No se dispone de datos de rendimiento de la línea base EAGLE-3 en la información proporcionada; el informe técnico EchoDraft la incluye como comparación.

## Limitaciones y advertencias

- No es un modelo de ASR: no puede transcribir por sí solo y solo funciona con `Maxkuo/Qwen3-ASR-0.6B-zh-TW` (precisión completa o MLX 8-bit). No es un `assistant_model` directo en transformers ni en vLLM.
- Solo puntúa los 32.768 tokens más frecuentes de sus transcripciones de entrenamiento (99,88 % de las apariciones); tokens fuera de ese vocabulario no pueden ser propuestos por el borrador.
- Idiomas limitados a zh (mandarín, incluido mandarín de Taiwán) e inglés; no hay soporte declarado para otras lenguas.
- La licencia CC BY-SA 4.0 impone compartir-al-igual y atribución: los derivados deben publicarse bajo la misma licencia, lo que puede condicionar su uso en productos propietarios.
- El modelo está entrenado sobre transcripciones de corpus concretos (AliMeeting, AISHELL-4, Common Voice, AMI); el rendimiento en dominios acústicos muy distintos (ruido industrial, audio telefónico de baja calidad, acentos no cubiertos) no está documentado.
- La aceleración reportada se midió en configuraciones concretas (RTX 3060 Ti y Apple M5); el rendimiento puede variar en otro hardware y con otros tamaños de lote.
- Al ser un modelo borrador, cualquier error de predicción es corregido por Qwen, por lo que no introduce errores de transcripción propios, pero sí puede reducir la aceleración si la tasa de aceptación baja en dominios fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft
- Modelo principal: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Versión MLX 8-bit del modelo principal: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Línea base EAGLE-3: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3
- Informe técnico EchoDraft (PDF): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft/blob/main/EchoDraft-report.pdf
- Space con la explicación ilustrada: https://huggingface.co/spaces/Maxkuo/echodraft
- Repositorio de entrenamiento y pruebas: https://github.com/maxkuo-gc/qwen3-asr-draft
