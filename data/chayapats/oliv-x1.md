# chayapats/oliv-x1

## Resumen

OLIV X1 es un sistema de dictado y reconocimiento automático del habla (ASR) desarrollado por chayapats, diseñado específicamente para transcribir voz en tailandés, inglés y situaciones de code-switching (tailandés con palabras en inglés en la misma frase) sobre Apple Silicon. No es un único modelo, sino un pipeline de dos etapas: un modelo de voz basado en Typhoon Whisper Turbo (Whisper large-v3-turbo, cuantizado a 4 bits) que genera un borrador, y un pequeño modelo de lenguaje basado en Gemma 4 E2B (4 bits, 307 millones de parámetros de pesos completos según metadatos del Hub) que "escucha" la misma grabación junto con el borrador y produce el texto final, corrigiendo errores, normalizando términos en inglés y añadiendo puntuación.

El modelo está empaquetado para ejecución local en macOS 14 o superior sobre chips Apple Silicon, con todos los pesos en formato MLX safetensors. El repositorio también incluye una variante para iPhone en Core ML (8 bits) y GGUF (4 y 8 bits). Su relevancia actual radica en que cubre un hueco poco atendido: dictado personal de alta calidad para tailandés con mezcla de inglés, ejecutado íntegramente en dispositivo sin necesidad de red una vez descargados los archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: encoder-decoder tipo Whisper (speech) + transformer multimodal tipo Gemma 4 E2B (polisher) con su encoder de audio (hearing) |
| Parametros totales | 307.184.384 (pesos completos según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio configurable; ventana mínima `shortest_window` inferior a 30 s) |
| Tipos de cuantizacion | 4 bits (MLX speech y polisher), bfloat16 (encoder de audio), 4 y 8 bits (variantes GGUF para iPhone), 8 bits (Core ML para iPhone) |
| Idiomas soportados | tailandés (th), inglés (en) y code-switching tailandés-inglés |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | MLX safetensors; Core ML y GGUF en carpeta `iphone/`; sin GGUF para escritorio |

Tamaño del repositorio: 8,0 GB totales. Los diez archivos principales de escritorio suman 4.003.594.557 bytes (4,0 GB): `speech/` 0,46 GB, `polisher/` 2,93 GB, `hearing/` 0,61 GB. La variante `iphone/` añade 4.034.472.351 bytes en 15 archivos.

## Arquitectura y entrenamiento

El componente de voz parte de Typhoon Whisper Turbo (Whisper large-v3-turbo) y se afina con el propio modelo como profesor para preservar el rendimiento en tailandés. Los datos de entrenamiento de voz incluyen aproximadamente 145 horas de YODAS2 (voz de YouTube en tailandés, inglés y mixta) junto con LibriSpeech, 38 horas de YODAS v3 (voz de YouTube en tailandés), 2,5 horas de Common Voice 27.0 en tailandés (split de entrenamiento) y 15 horas de voz sintética generada con VoxCPM2. Parte de las etiquetas en tailandés fueron escritas o verificadas por modelos de voz, incluyendo Typhoon Whisper Turbo, variantes ajustadas a partir de él y Lomasub Open. Se entrenó además con ventanas de audio más cortas que los 30 segundos habituales de Whisper, lo que explica la clave extra `shortest_window` en `config.json`.

El componente pulidor se afina desde Gemma 4 E2B en dos fases. La primera emplea unos 59.000 ejemplos de texto que incluyen errores cometidos por modelos de voz sobre grabaciones públicas, frases generadas y frases de colecciones de texto público, con una lista de errores ortográficos frecuentes. La segunda fase utiliza grabaciones emparejadas con borradores procedentes de YODAS2, YODAS v3 y voz sintética; alrededor de 2.000 de estos ejemplos fueron generados por un modelo Gemma 4 más grande ajustado por los autores. El componente de escucha es el encoder de audio de Gemma 4 E2B, ajustado sobre grabaciones de YODAS2. Los datos sintéticos se crearon a partir de descripciones escritas, no de voces reales, y algunas frases fueron generadas por Gemma 4 26B. No se menciona RLHF ni DPO.

## Capacidades

- Transcripción automática de voz en tailandés, inglés y mezcla de ambos dentro de la misma frase (code-switching).
- Dictado personal: mensajes, notas, documentos, prompts y comentarios de código.
- Corrección de borradores mediante el pulidor, que reescucha la grabación original y fusiona la información acústica con el borrador para corregir palabras mal oídas.
- Normalización ortográfica de términos ingleses dentro del discurso tailandés (elección entre grafía latina y tailandesa).
- Eliminación de muletillas y añadición de puntuación en el texto final.
- Distribución de pesos para ejecución en dispositivo mediante MLX (Apple Silicon), Core ML y GGUF/llama.cpp (iPhone).
- Ejecución sin red una vez descargados los archivos.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio más allá de la transcripción.

## Casos de uso

- Dictado personal en macOS: el usuario habla a un micrófono cercano y recibe texto limpio con puntuación, adecuado para redactar notas y mensajes en tailandés o en una mezcla de tailandés e inglés.
- Redacción de prompts y comentarios de código: la parte inglesa se mantiene en grafía latina y se normaliza la ortografía, lo cual facilita dictar instrucciones técnicas sin teclear.
- Transcripción de reuniones individuales con micrófono cercano: el pipeline produce borradores corregidos con puntuación, aunque los autores advierten que la calidad cae en salas grandes o con solapamiento de voces.
- Aplicaciones de accesibilidad y productividad sin conexión: el despliegue local (4,0 GB) evita enviar audio a servidores y funciona en entornos aislados.
- Integración en pipelines de texto propio sobre macOS o servidor Apple Silicon: los archivos MLX se descargan y se invocan mediante mlx-whisper (corrigiendo la clave `shortest_window`) y código propio; la pareja polisher+hearing requiere unir manualmente los safetensors.
- Aplicaciones móviles iOS: la carpeta `iphone/` ofrece el modelo en Core ML (8 bits) y GGUF (4 y 8 bits) para su uso con llama.cpp en dispositivo.
- Generación de subtítulos preliminares para vídeos en tailandés con revisión humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un documento externo, "OLIV X1, measured" (https://github.com/chayapats/oliv/blob/main/benchmark/oliv-x1.md), del que solo se indica que el modelo es el mejor de nueve probados para mantener las palabras inglesas en inglés dentro de discurso tailandés, y que no lidera en tailandés puro. No se reproducen cifras concretas (WER, latencia, memoria) en la información proporcionada.

## Requisitos de hardware

- Ejecución en Apple Silicon (macOS 14 o superior); el autor no declara compatibilidad con GPUs NVIDIA.
- Espacio en disco: 4,0 GB para la instalación de escritorio (descargando con `--exclude "iphone/*"`); 8,0 GB si se incluye la variante iPhone.
- El pipeline combina speech (4 bits, 0,46 GB), polisher (4 bits, 2,93 GB) y hearing (bfloat16, 0,61 GB); el consumo de memoria en inferencia no está cifrado en la información disponible.
- Despliegue en escritorio mediante la app OLIV 0.3.0 o superior o mediante mlx-whisper con código propio; en iPhone mediante llama.cpp (GGUF) y Core ML.
- Latencia y throughput: no disponibles. No se documentan despliegues con vLLM, TGI ni llama.cpp para escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento en tailandés | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OLIV X1 | 307.184.384 (pesos en el Hub) | ventana Whisper configurable, mínimo definido por `shortest_window` | Mejor de 9 modelos en code-switching tailandés-inglés; no lidera en tailandés puro (según el autor) | th, en | cc-by-sa-4.0 | Hugging Face + app OLIV macOS |
| Typhoon Whisper Turbo (base del componente de voz) | no disponible | ventana Whisper (30 s estándar) | Modelo de partida y profesor en entrenamiento | th, en | no disponible en la información | Hugging Face |
| Gemma 4 E2B (base del pulidor) | incluido en el total de OLIV X1 | no aplica (modelo multimodal con encoder de audio) | no aplica como ASR directo | multilingüe (no detallado) | no detallada aquí | Hugging Face |

No se han proporcionado métricas numéricas para realizar una comparación cuantitativa con alternativas como Whisper large-v3 o SeamlessM4T.

## Limitaciones y advertencias

- Distancia al micrófono: entrenado para una persona hablando cerca; reuniones desde el otro lado de la sala y voces solapadas degradan notablemente la transcripción.
- Voz de difusión (televisión, habla rápida o ruidosa, edición agresiva) es un punto débil reconocido.
- Dialectos del tailandés (norte, isan/nordeste y sur) no se entrenaron ni se probaron; se esperan más errores.
- Nombres propios, números y términos raros pueden fallar; el pulidor puede incluso cambiar o eliminar una palabra que era correcta, y el resultado puede seguir leyéndose con fluidez.
- Silencio y ruido pueden generar palabras inventadas (alucinaciones del ASR).
- La grafía de préstamos ingleses puede alternar entre caracteres latinos y tailandeses.
- Se recomienda revisión humana obligatoria en registros médicos, legales o de seguridad; no usar para grabar a personas sin su consentimiento.
- Licencia cc-by-sa-4.0: cualquier uso debe atribuir al autor y distribuir obras derivadas bajo la misma licencia, lo que puede limitar su adopción en productos cerrados.
- La pareja polisher+hearing solo se ha probado con el código Swift de OLIV; el autor no garantiza su uso en otras herramientas.
- El modelo no está entrenado ni probado para idiomas distintos de tailandés e inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chayapats/oliv-x1
- Repositorio de la app OLIV: https://github.com/chayapats/oliv
- Documento de rendimiento "OLIV X1, measured": https://github.com/chayapats/oliv/blob/main/benchmark/oliv-x1.md
- mlx-whisper (mlx-examples): https://github.com/ml-explore/mlx-examples/tree/main/whisper
- Base de voz: https://huggingface.co/typhoon-ai/typhoon-whisper-turbo
- Base de lenguaje: https://huggingface.co/google/gemma-4-E2B-it
- Papers citados en los tags del Hub: arxiv:2601.13044, arxiv:2509.18722, arxiv:2007.03541
