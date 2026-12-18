# debdut/fun-asr-nano-2512-fp16

## Resumen

Fun-ASR-Nano-2512-fp16 es una conversión a MLX en precisión FP16 (16 bits por peso) del modelo de reconocimiento automático del habla Fun-ASR-Nano-2512, desarrollado originalmente por FunAudioLLM (equipo de Alibaba) y reconvertido por el usuario debdut para su ejecución en Apple Silicon mediante el framework MLX. El modelo resuelve la transcripción multilingüe de audio con soporte de hotwords y contexto, combinando un frontend acústico clásico con un backbone de lenguaje Qwen3-0.6B.

La arquitectura encadena un extractor Kaldi Fbank con LFR(7,6), una pila de 70 capas SAN-M (Self-Attention Network con memoria), un adaptador de 2 capas y el modelo de lenguaje Qwen3-0.6B. Con 829,8 millones de parámetros totales y un repositorio de 1,7 GB, está pensado para inferencia local en equipos con GPU integrada de Apple, no para servidores con GPU NVIDIA.

Su relevancia radica en que ofrece una alternativa de código abierto (licencia Apache 2.0) para ASR multilingüe con 12 idiomas declarados, manteniendo intactas las capacidades de boosting por hotwords y de inyección de contexto del modelo original, algo poco habitual en modelos de este tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Kaldi Fbank + LFR(7,6) + 70 capas SAN-M + adaptador de 2 capas + Qwen3-0.6B |
| Parámetros totales | 829.791.840 (aproximadamente 830 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (16 bits por peso, 1659,77 MB en `model.safetensors`); no se documentan otras |
| Idiomas soportados | zh, en, ja, ko, yue, vi, id, th, ms, tl, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Librería | mlx |
| Pipeline | automatic-speech-recognition |
| Tamaño del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El modelo es una conversión, no un entrenamiento nuevo: reproduce los pesos de FunAudioLLM/Fun-ASR-Nano-2512 en formato MLX con precisión FP16. La cadena de procesamiento consta de un extractor de características Kaldi Fbank con reducción LFR de ventana 7 y salto 6, seguido de 70 capas SAN-M (red de auto-atención con mecanismo de memoria), un adaptador de 2 capas y el decodificador lingüístico Qwen3-0.6B. Esta combinación separa la modelización acústica (SAN-M) de la generación de texto (Qwen3), lo que permite aprovechar la plantilla de chat de Qwen3 para inyectar hotwords y contexto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La innovación destacable de esta conversión es la preservación íntegra de dos mecanismos del modelo base: el boosting por hotwords mediante la plantilla de chat de Qwen3 y la inyección de contexto, que permiten sesgar la transcripción hacia términos específicos sin reentrenar.

## Capacidades

- Reconocimiento automático del habla multilingüe en 12 idiomas: chino, inglés, japonés, coreano, cantonés, vietnamita, indonesio, tailandés, malayo, tagalo, árabe e hindi.
- Boosting por hotwords: sesgo de la transcripción hacia términos concretos mediante el parámetro `--hotwords`.
- Inyección de contexto: el parámetro `--context` permite aportar contexto textual para mejorar la precisión en dominios específicos.
- Selección explícita de idioma mediante el parámetro `--lang`.
- Decodificación con el backbone Qwen3-0.6B, que aporta capacidad de modelado lingüístico en la salida.
- No se documentan capacidades de visión, audio más allá de la transcripción, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones multilingües en local: el modelo procesa audio en chino, inglés, japonés o coreano con selección de idioma por `--lang`, y su tamaño de 830 M permite ejecutarlo íntegramente en un Mac sin enviar datos a la nube.
- Subtitulado de contenido audiovisual: con un RTFx de 25,91x medido en Metal, puede transcribir horas de audio en minutos en Apple Silicon, generando transcripciones con marcas de tiempo si el pipeline lo permite.
- Dictado y notas de voz en aplicaciones de escritorio: al ser un modelo de menos de 1 GB en FP16, se integra en apps nativas de macOS con MLX y latencia baja.
- Reconocimiento de vocabulario técnico mediante hotwords: en transcripción de charlas o soporte técnico, el parámetro `--hotwords` sesga la salida hacia nombres de producto, siglas o jerga que el modelo no reconocería por defecto.
- Análisis de llamadas de atención al cliente: la inyección de contexto (`--context`) permite aportar información del dominio (catálogo, nombres de clientes) para mejorar la precisión en entidades.
- Investigación en ASR multilingüe: al ser una conversión Apache 2.0 con arquitectura documentada (SAN-M + Qwen3), sirve como base para experimentos de adaptación de dominio o comparativas de decodificadores.
- Procesamiento por lotes en pipelines de datos: el rendimiento de 25,91x RTFx en Metal lo hace viable para transcribir corpus de audio en estaciones de trabajo Apple.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tiempo de carga | 0,509 s |
| Memoria Metal máxima | 2208,0 MB |
| RTFx global | 25,91x |
| WER inglés (`en`) | 4,49 % |
| CER inglés (`en`) | 1,31 % |
| CER chino (`zh`) | 16,33 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. Las métricas anteriores son las reportadas por el autor de la conversión en la model card.

## Requisitos de hardware

- VRAM (memoria unificada en Apple Silicon) estimada: aproximadamente 2,2 GB de pico en Metal según la medición del autor (2208,0 MB), coherente con un modelo de 1,66 GB en FP16 más buffers de inferencia.
- GPU recomendadas: Apple Silicon con soporte Metal y MLX (series M1, M2, M3, M4 y posteriores). No está pensado para GPU NVIDIA, ya que la librería es MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con al menos 8 GB de memoria unificada; el pico de 2,2 GB deja margen amplio.
- Opciones de despliegue: MLX (script `infer_mlx.py` incluido en el repositorio), descarga mediante `hf download`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 25,91x en Metal (aproximadamente 26 segundos de audio procesados por segundo); tiempo de carga de 0,509 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512-fp16 (MLX) | 830 M | no disponible | WER en 4,49 %, CER zh 16,33 %, RTFx 25,91x | Apache 2.0 | Hugging Face (MLX) |
| Fun-ASR-Nano-2512 (original) | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face |
| Whisper (familia) | no disponible en la información | no disponible | no disponible | no disponible en la información | no disponible en la información |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría. El único punto de comparación documentado es el modelo original Fun-ASR-Nano-2512, del que esta ficha es una conversión a MLX.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo entrenado desde cero: hereda los sesgos y limitaciones del Fun-ASR-Nano-2512 original, que no están documentados en la información disponible.
- Riesgo de alucinación en transcripciones: como todo modelo de ASR con decodificador de lenguaje, puede generar texto plausible en segmentos de audio ruidosos o silenciosos.
- El CER en chino (16,33 %) es notablemente superior al WER en inglés (4,49 %), lo que sugiere un rendimiento desigual entre idiomas.
- Dependencia de MLX y Apple Silicon: no es desplegable en GPU NVIDIA ni en servidores Linux estándar sin conversión adicional.
- Longitud de contexto no documentada: se desconoce la duración máxima de audio procesable en una sola pasada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo original Fun-ASR-Nano-2512 antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una conversión reciente y poco validada por la comunidad.
- No se documentan cuantizaciones alternativas (4 bits, 8 bits) ni soporte para otros formatos de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/fun-asr-nano-2512-fp16
- Modelo original Fun-ASR-Nano-2512: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Framework MLX: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
