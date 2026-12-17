# HojoAI/Hojo-TTS-Light-V2

## Resumen

Hojo-TTS-Light V2 es un modelo de síntesis de voz (text-to-speech) con clonación de voz zero-shot y capacidad de streaming, desarrollado por HojoAI. A partir de un audio de referencia, su transcripción y un texto objetivo, genera voz en el timbre del hablante de referencia sin necesidad de ajuste fino por hablante. El modelo produce latentes acústicos continuos fotograma a fotograma, lo que permite iniciar la reproducción mientras la síntesis continúa.

La arquitectura combina un modelo de lenguaje causal basado en Qwen3 podado, un Diffusion Transformer con flow-matching y una cabeza de parada, con un codificador de altavoz independiente y un códec acústico estilo DAC congelado. El recuento de parámetros es de 86,5 M para el modelo de lenguaje y 70,5 M para la cabeza de difusión (157 M en total), con una tasa de muestreo de 24 kHz y latentes acústicos de 64 dimensiones a 12,5 Hz.

Su relevancia radica en la latencia: el informe técnico declara una latencia media de primer audio de 11,9 ms y un factor de tiempo real (RTF) de 0,032, lo que lo sitúa como candidato para agentes de voz interactivos y narración en tiempo real con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal basado en Qwen3 podado + Diffusion Transformer con flow-matching + cabeza de parada + codificador de altavoz + códec acústico estilo DAC congelado |
| Parámetros totales | 157 M (86,5 M modelo de lenguaje + 70,5 M cabeza de difusión) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (repo con pesos en ONNX y safetensors) |
| Idiomas soportados | Inglés y mandarín (según model card y etiquetas del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo integra un modelo de lenguaje causal basado en Qwen3 podado que genera latentes acústicos continuos a 12,5 Hz (64 dimensiones), un Diffusion Transformer con flow-matching como cabeza generativa y una cabeza de parada que determina el final de la síntesis. El acondicionamiento de altavoz se realiza mediante un codificador independiente que procesa el audio de referencia y su transcripción. Un códec acústico estilo DAC congelado convierte entre formas de onda y latentes VAE continuos, muestreando a 24 kHz.

El informe técnico cita LEMAS, HiFiTTS-2, LibriTTS-R y FLEURS-R para el entrenamiento del códec acústico, y Emilia, MLS y LibriTTS-R para el entrenamiento del modelo TTS. El proceso de entrenamiento incluye preentrenamiento, ajuste fino supervisado y una fase de optimización con Stop-Aware RL orientada a corregir palabras o caracteres extra, texto final omitido y paradas tardías. La model card menciona además un experimento de destilación con un estudiante de un paso que se aproxima al profesor de 10 pasos en WER en inglés y mejora el CER en mandarín, con menor similitud de altavoz; el profesor usa CFG de 1,0 y los estudiantes CFG de 2,0.

## Capacidades

- Síntesis de voz en streaming con generación de latentes fotograma a fotograma y latencia de primer audio declarada de 11,9 ms.
- Clonación de voz zero-shot a partir de audio de referencia y su transcripción, sin ajuste fino por hablante.
- Generación de voz en inglés y mandarín.
- Control de parada mediante cabeza dedicada y optimización Stop-Aware RL para evitar palabras extra y paradas tardías.
- Salida de audio a 24 kHz.
- Modo de destilación de un paso (estudiante) para reducir pasos de inferencia.
- No se mencionan capacidades de tool calling, agentes, visión, audio de entrada o modo de razonamiento.

## Casos de uso

- Agentes de voz interactivos: la latencia de primer audio de 11,9 ms y el RTF de 0,032 permiten iniciar la respuesta hablada casi inmediatamente tras recibir el texto, lo que es adecuado para conversaciones en tiempo real.
- Narración con voces autorizadas: dado el soporte de clonación zero-shot, se puede generar narración con el timbre de un hablante autorizado a partir de una grabación de referencia y su transcripción.
- Sistemas de lectura en pantalla y accesibilidad: el streaming permite reproducir texto largo mientras se sintetiza, reduciendo el tiempo hasta la primera palabra en lectores de pantalla.
- Prototipado de investigación en síntesis de voz: el tamaño reducido (157 M parámetros) y la licencia Apache 2.0 facilitan experimentos académicos e industriales con el códec y el Diffusion Transformer.
- Generación de contenido multilingüe inglés-mandarín: el modelo cubre ambos idiomas con métricas publicadas de WER y CER en conjuntos Seed-EN y Seed-ZH.
- Integración en pipelines de voz para atención al cliente: el modelo puede sintetizar respuestas en el timbre de un agente autorizado, con la advertencia de divulgar que la voz es sintética.
- Evaluación de sistemas TTS en producción: las métricas de latencia P50/P95 y RTF permiten dimensionar infraestructura para despliegues en tiempo real.

## Benchmarks y rendimiento

| Configuración | Conjunto de prueba | WER ↓ | CER ↓ | SIM ↑ |
|---|---|---|---|---|
| V2 | LibriSpeech-PC | 1,96 % | – | 0,724 |
| V2 (profesor de 10 pasos) | Seed-EN | 1,85 % | – | 0,711 |
| V2 (profesor de 10 pasos) | Seed-ZH | – | 1,19 % | 0,754 |
| V2 | Seed-Hard | – | 14,67 % | 0,722 |
| Estudiante de 1 paso | Seed-EN | 1,86 % | – | 0,688 |
| Estudiante de 1 paso | Seed-ZH | – | 1,13 % | 0,725 |

Según la model card, V2 registró la tasa de error más baja en los cuatro conjuntos de prueba entre los sistemas de clonación de voz comparados en la Tabla 3 del informe técnico, y quedó segundo en similitud de altavoz en los cuatro conjuntos, por detrás de CuteTTS. La similitud de altavoz (SIM) es la similitud coseno entre embeddings ECAPA-TDNN basados en WavLM del audio sintetizado y el de referencia.

| Métrica de despliegue | Valor |
|---|---|
| Latencia media de primer audio ↓ | 11,9 ms |
| P50 ↓ | 11,8 ms |
| P95 ↓ | 12,3 ms |
| RTF ↓ | 0,032 |

Estas cifras son mediciones de inferencia extremo a extremo de la Tabla 5 del informe; el rendimiento real depende de hardware, runtime y entradas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 157 M parámetros, el modelo es pequeño y cabe holgadamente en GPU de consumo, aunque la model card no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente sí por el tamaño (157 M parámetros) y el formato ONNX, pero no se confirma en la documentación.
- Opciones de despliegue: el repositorio incluye pesos en ONNX y safetensors y un punto de entrada de inferencia en GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de primer audio de 11,9 ms (P50 11,8 ms, P95 12,3 ms) y RTF de 0,032 según el informe técnico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hojo-TTS-Light V2 | 157 M (86,5 M LM + 70,5 M difusión) | No disponible | WER 1,96 % en LibriSpeech-PC; SIM 0,724; RTF 0,032 | Apache 2.0 | Hugging Face y GitHub |
| CuteTTS | No disponible | No disponible | Mejor SIM que V2 en los cuatro conjuntos según la model card | No disponible | No disponible |
| Alternativas de clonación de voz comparadas en la Tabla 3 del informe | No disponible | No disponible | V2 obtuvo el menor error en los cuatro conjuntos | No disponible | No disponible |

La model card solo identifica a CuteTTS como referencia comparativa en similitud de altavoz; el resto de sistemas de la Tabla 3 del informe técnico no se detallan en la información disponible.

## Limitaciones y advertencias

- La evaluación publicada cubre únicamente inglés y mandarín; el rendimiento en otros idiomas no está documentado.
- Las frases muy largas y los cambios bruscos de prosodia pueden resultar difíciles, según la model card.
- El códec acústico limita el detalle que el modelo puede reconstruir.
- El conjunto Seed-Hard muestra un CER de 14,67 %, muy superior al de los conjuntos Seed-EN y Seed-ZH, lo que indica degradación en condiciones difíciles.
- El estudiante de un paso reduce la similitud de altavoz respecto al profesor (0,688 frente a 0,711 en Seed-EN; 0,725 frente a 0,754 en Seed-ZH).
- La clonación de voz exige permiso del hablante de referencia y la divulgación de que la voz es sintética cuando pueda confundirse con una grabación real.
- La model card incluye notas de edición pendientes sobre la ruta exacta del checkpoint V2, archivos complementarios y ejemplo de código probado, por lo que la reproducibilidad del despliegue no está completamente documentada.
- No se dispone de información sobre sesgos, riesgo de alucinación en texto o restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/HojoAI/Hojo-TTS-Light-V2
- Repositorio de inferencia en GitHub: https://github.com/HojoAI/Hojo-TTS-Light
- Informe técnico (arXiv PDF): https://arxiv.org/pdf/2612.20795
- Referencia arXiv: arXiv:2612.20795
