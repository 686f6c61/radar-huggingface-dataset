# HojoAI/Hojo-TTS-Light-V2

## Resumen

Hojo-TTS-Light V2 es un modelo de síntesis de voz (text-to-speech) desarrollado por HojoAI, orientado a clonación de voz zero-shot y generación en streaming. A partir de un audio de referencia, su transcripción y un texto objetivo, sintetiza voz con la identidad del hablante de referencia sin necesidad de fine-tuning por hablante. El modelo genera latentes acústicos continuos fotograma a fotograma, lo que permite iniciar la reproducción mientras la síntesis sigue en curso.

La arquitectura combina un modelo de lenguaje causal basado en Qwen3 podado (86,5 M de parámetros) con una cabeza de difusión basada en flow-matching (70,5 M de parámetros), sumando 157 M en total, más una cabeza de parada y un codificador de hablante independiente. El códec acústico, de estilo DAC y congelado, convierte entre formas de onda y latentes VAE continuos de 64 dimensiones a 12,5 Hz, con una frecuencia de muestreo de 24 kHz.

Su relevancia actual radica en la latencia: el informe técnico reporta una latencia media de primer audio de 11,9 ms y un factor de tiempo real (RTF) de 0,032, lo que lo sitúa como candidato para agentes de voz interactivos y narración en tiempo real con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal basado en Qwen3 podado + Diffusion Transformer con flow-matching + cabeza de parada + codificador de hablante + códec acústico DAC congelado |
| Parametros totales | 157 M (86,5 M LM + 70,5 M cabeza de difusión) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con pesos en ONNX y safetensors) |
| Idiomas soportados | Inglés y mandarín (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |
| Tarea | Text-to-speech en streaming y clonación de voz zero-shot |
| Frecuencia de muestreo | 24 kHz |
| Latentes acústicos | 64 dimensiones a 12,5 Hz |

## Arquitectura y entrenamiento

El modelo integra un modelo de lenguaje causal derivado de Qwen3 y podado, que actúa como componente autorregresivo, junto con una cabeza de difusión de tipo Diffusion Transformer entrenada con flow-matching para generar latentes acústicos continuos. Una cabeza de parada independiente controla la finalización de la síntesis, y el condicionamiento de hablante proviene de un codificador separado que procesa el audio de referencia. La conversión entre forma de onda y latentes VAE continuos la realiza un códec acústico de estilo DAC congelado, con latentes de 64 dimensiones a 12,5 Hz que permiten la generación incremental en streaming.

El entrenamiento del códec acústico utilizó LEMAS, HiFiTTS-2, LibriTTS-R y FLEURS-R, mientras que el modelo TTS se entrenó con Emilia, MLS y LibriTTS-R. El proceso incluyó preentrenamiento, ajuste supervisado (SFT) y una fase de optimización mediante Stop-Aware RL, orientada a corregir palabras o caracteres extra, texto final omitido y paradas tardías. El informe técnico también describe un experimento de destilación en el que un estudiante de un paso se aproxima al profesor de 10 pasos, con CFG de 1,0 para el profesor y 2,0 para los estudiantes.

## Capacidades

- Síntesis de voz en streaming con inicio de reproducción antes de completar la generación.
- Clonación de voz zero-shot a partir de audio de referencia y su transcripción, sin fine-tuning por hablante.
- Condicionamiento por audio de referencia, transcripción de referencia y texto objetivo.
- Generación de latentes acústicos continuos fotograma a fotograma (64 dimensiones a 12,5 Hz).
- Control de finalización mediante cabeza de parada entrenada con Stop-Aware RL.
- Soporte de inglés y mandarín según la model card.
- Inferencia en ONNX y safetensors, con código de inferencia publicado en GitHub.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Agentes de voz interactivos: la latencia media de primer audio de 11,9 ms y el RTF de 0,032 permiten respuestas habladas casi inmediatas en asistentes conversacionales, siempre que se use un hablante autorizado como referencia.
- Narración con voces autorizadas: el modelo reproduce la identidad del hablante de referencia a partir de un clip y su transcripción, adecuado para audiolibros, locuciones y contenido formativo con permiso del hablante.
- Prototipado de investigación en TTS: el tamaño reducido (157 M de parámetros) y los formatos ONNX/safetensors facilitan experimentos de clonación zero-shot y evaluación de inteligibilidad y similitud de hablante.
- Integración en pipelines de streaming de audio: la generación fotograma a fotograma a 12,5 Hz permite emitir fragmentos de audio mientras continúa la síntesis, útil en aplicaciones de baja latencia.
- Sistemas multilingües inglés-mandarín: cubre casos de atención al cliente o guías habladas en esos dos idiomas, con la salvedad de que la evaluación publicada se limita a ellos.
- Evaluación comparativa de sistemas de clonación: los resultados de WER, CER y similitud de hablante en LibriSpeech-PC, Seed-EN, Seed-ZH y Seed-Hard permiten usar el modelo como referencia en estudios comparativos.
- Despliegue en entornos con recursos limitados: al ser un modelo de 157 M de parámetros con pesos ONNX, es viable en hardware modesto comparado con sistemas TTS de mayor tamaño.

## Benchmarks y rendimiento

Resultados de inteligibilidad y similitud de hablante reportados en la model card:

| Configuración | Conjunto de prueba | WER ↓ | CER ↓ | SIM ↑ |
|---|---|---|---|---|
| V2 | LibriSpeech-PC | 1,96 % | – | 0,724 |
| V2 (profesor de 10 pasos) | Seed-EN | 1,85 % | – | 0,711 |
| V2 (profesor de 10 pasos) | Seed-ZH | – | 1,19 % | 0,754 |
| V2 | Seed-Hard | – | 14,67 % | 0,722 |
| Estudiante de 1 paso | Seed-EN | 1,86 % | – | 0,688 |
| Estudiante de 1 paso | Seed-ZH | – | 1,13 % | 0,725 |

Según la model card, Hojo-TTS-Light V2 obtuvo la tasa de error más baja en los cuatro conjuntos de prueba entre los sistemas de clonación de voz comparados en la Tabla 3 del informe técnico, y quedó en segundo lugar en similitud de hablante en los cuatro conjuntos, por detrás de CuteTTS. La similitud (SIM) se mide como similitud coseno entre embeddings ECAPA-TDNN basados en WavLM del audio sintetizado y del audio de referencia.

Rendimiento de despliegue (mediciones de extremo a extremo, Tabla 5 del informe):

| Latencia media de primer audio ↓ | P50 ↓ | P95 ↓ | RTF ↓ |
|---|---|---|---|
| 11,9 ms | 11,8 ms | 12,3 ms | 0,032 |

El factor de tiempo real (RTF) se define como el tiempo de síntesis dividido por la duración del audio generado. El rendimiento real depende del hardware, el runtime y las entradas.

## Requisitos de hardware

- Tamaño del repositorio: 2,4 GB, con pesos en ONNX y safetensors.
- VRAM estimada: no disponible de forma explícita; con 157 M de parámetros, la inferencia en precisión completa ocuparía del orden de 1 GB o menos, pero no se publican cifras oficiales.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño reducido y el formato ONNX sugieren viabilidad en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: runtime de inferencia propio publicado en el repositorio de GitHub de HojoAI; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de primer audio de 11,9 ms (P50 11,8 ms, P95 12,3 ms) y RTF de 0,032 según el informe técnico.

## Comparativa con modelos similares

La model card menciona comparaciones en la Tabla 3 del informe técnico con sistemas de clonación de voz, pero solo nombra explícitamente a CuteTTS como referencia de similitud de hablante. No se dispone de cifras detalladas de los demás sistemas comparados.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hojo-TTS-Light V2 | 157 M (86,5 M LM + 70,5 M difusión) | no disponible | WER 1,96 % en LibriSpeech-PC; SIM 0,724; latencia de primer audio 11,9 ms | Apache 2.0 | Hugging Face (ONNX y safetensors) y GitHub |
| CuteTTS | no disponible | no disponible | Mejor similitud de hablante que V2 en los cuatro conjuntos según la model card | no disponible | no disponible |
| Otros sistemas de la Tabla 3 del informe | no disponible | no disponible | Tasas de error superiores a V2 en los cuatro conjuntos | no disponible | no disponible |

## Limitaciones y advertencias

- La evaluación publicada cubre únicamente inglés y mandarín; el rendimiento en otros idiomas no está documentado.
- Las frases muy largas y los cambios bruscos de prosodia pueden resultar problemáticos según la model card.
- El códec acústico limita el nivel de detalle que el modelo puede reconstruir.
- El conjunto Seed-Hard muestra un CER de 14,67 %, muy superior al de los conjuntos estándar, lo que indica degradación en condiciones difíciles.
- El estudiante de un paso reduce la similitud de hablante respecto al profesor en ambos idiomas (0,688 frente a 0,711 en inglés; 0,725 frente a 0,754 en mandarín).
- Riesgo de uso indebido de la clonación de voz: la model card exige usar audio de referencia con permiso del hablante y divulgar que la voz es sintética cuando pueda confundirse con una grabación real.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo TTS, el riesgo principal es de pronunciación incorrecta u omisión de texto, mitigado parcialmente por Stop-Aware RL.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el consentimiento de las voces clonadas recae en el usuario.
- No hay datos publicados sobre longitud máxima de texto de entrada ni sobre el comportamiento con entradas fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/HojoAI/Hojo-TTS-Light-V2
- Código de inferencia en GitHub: https://github.com/HojoAI/Hojo-TTS-Light-V2
- Informe técnico (arXiv PDF): https://arxiv.org/pdf/2612.20795
- Referencia arXiv: arxiv:2612.20795
