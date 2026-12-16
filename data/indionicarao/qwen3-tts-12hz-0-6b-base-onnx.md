# iNdioNicarao/Qwen3-TTS-12Hz-0.6B-Base-ONNX

## Resumen

Qwen3-TTS-12Hz-0.6B-Base-ONNX es un paquete de inferencia en formato ONNX Runtime del modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-Base, desarrollado originalmente por el equipo Qwen de Alibaba y convertido y empaquetado por el usuario iNdioNicarao (QWEN TTS Studio). El modelo resuelve la generación de voz natural a partir de texto con capacidad de clonación de voz zero-shot, y esta versión ONNX está optimizada para ejecución en CPU (incluida ARM64 y Snapdragon) sin necesidad de PyTorch en tiempo de ejecución.

La conversión emplea cuantización weight-only Q8 mediante `MatMulNBits` (block_size=128, simétrica, accuracy_level=4) para el Talker de 28 capas y el Code Predictor de 5 capas, mientras que el decodificador de audio a 12 Hz (salida PCM a 24 kHz), el codificador de hablante ECAPA-TDNN y el codificador de voz Mimi se mantienen en FP32. El paquete ocupa 2,1 GB (32 archivos) y soporta diez idiomas, incluyendo español, con tres rutas de clonación de voz: x-vector-only, ICL y perfiles precalculados.

Su relevancia radica en que permite desplegar TTS con clonación de voz en hardware sin GPU, con una aceleración de 2,82× frente a PyTorch en CPU y una tasa de error de palabra (WER) del 0,00 % en la evaluación publicada, manteniendo una similitud de hablante de 0,9867.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker de 28 capas + Code Predictor de 5 capas con KV-cache + decodificador de audio 12 Hz + codificador de hablante ECAPA-TDNN + codificador de voz Mimi |
| Parametros totales | 0,6B (modelo base Qwen3-TTS-12Hz-0.6B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 weight-only MatMulNBits (block_size=128, is_symmetric=True, accuracy_level=4) para Talker y Code Predictor; FP32 para decodificador, codificadores y RMSNorms; BF16 para la tabla de embeddings de texto |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime), NPY (embeddings), NPZ, JSON (tokenizer y configuración) |

## Arquitectura y entrenamiento

El modelo base es un sistema TTS autoregresivo compuesto por un Talker de 28 capas que genera tokens de código de audio a 12 Hz, un Code Predictor de 5 capas con KV-cache que predice los códigos restantes por fotograma, un decodificador de audio de 12 Hz que produce PCM a 24 kHz y un codificador de hablante ECAPA-TDNN que extrae embeddings de 1024 dimensiones a partir de espectrogramas log-mel de 128 bandas. La conversión a ONNX separa las cabezas del Code Predictor en 15 operaciones planas (`head_{0..14}_q8.onnx`) para evitar la sobrecarga de subgrafos `If` en ONNX Runtime.

La cuantización aplicada es weight-only Q8 con `MatMulNBits`, manteniendo las RMSNorms y `codec_head` en FP32 para preservar la calidad numérica. El codificador de hablante y el codificador de voz Mimi se mantienen en FP32, con una equivalencia verificada frente a PyTorch: diferencia absoluta máxima de 9,54e-07 en el codificador de hablante (coseno 1,00000000) y 100 % de acuerdo de tokens en los 16 codebooks del codificador de voz. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo base.

## Capacidades

- Generación de voz natural a partir de texto en diez idiomas (en, zh, ja, ko, de, fr, ru, pt, es, it).
- Clonación de voz zero-shot en tres modos: x-vector-only (solo embedding de hablante), ICL (in-context learning con audio de referencia) y perfiles Deep Clone `.pt` precalculados.
- Inferencia en CPU sin PyTorch en tiempo de ejecución, con soporte para x64, ARM64 y Snapdragon.
- Extracción de embeddings de hablante mediante ECAPA-TDNN (mel de 128 bandas, ventana máxima de 15 s a 24 kHz).
- Codificación de voz Mimi a 12 Hz con 16 codebooks.
- Salida de audio PCM a 24 kHz con longitud dinámica.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso, al tratarse de un modelo específico de TTS.

## Casos de uso

- Atención al cliente automatizada: el modelo puede sintetizar respuestas en español y otros nueve idiomas con clonación de la voz de un agente de referencia mediante el modo x-vector-only, ejecutándose en servidores CPU sin GPU y con un RTF de 2,27×.
- Lectura de contenidos y accesibilidad: generación de audio a 24 kHz para convertir artículos, documentación o correos en voz natural, aprovechando que el paquete ONNX cabe en 1,6 GiB de memoria pico en modo x-vector-only.
- Doblaje y localización de contenidos: clonación de voz con el modo ICL para mantener la identidad del hablante original al traducir entre los diez idiomas soportados, con una similitud de hablante de 0,9876.
- Asistentes de voz en dispositivos móviles y ARM64: despliegue en Snapdragon y ARM64 con ONNX Runtime, donde la ausencia de dependencia de PyTorch y el uso de `MatMulNBits` reducen el consumo de memoria y permiten inferencia local.
- Generación de audiolibros y pódcast: síntesis por lotes con perfiles Deep Clone `.pt` precalculados, que evitan recalcular el embedding del hablante en cada clip y logran un RTF de 2,94×.
- Integración en pipelines de CI/CD para pruebas de voz: verificación automatizada de calidad de síntesis usando el WER medido con whisper-large-v3-turbo (0,00 % en la evaluación publicada) como métrica de regresión.
- Sistemas de IVR y notificaciones telefónicas: generación de mensajes de voz personalizados en múltiples idiomas con latencia controlada en CPU.

## Benchmarks y rendimiento

Evaluación verificada en Windows 11 x64 CPU con onnxruntime 1.24.4 y WER medido con whisper-large-v3-turbo, sobre 3 voces de referencia (EN_ryan, ES_serena, ZH_vivian), 6 idiomas (EN, ES, ZH, JA, RU, FR) y las 3 rutas de clonación:

| Modo | Clips | RTF PyTorch | RTF ONNX | Aceleración | WER PyTorch | WER ONNX | Similitud (PT / ONNX / Δ) | Memoria pico (PT / ONNX) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| x_vector_only | 20 | 7,07× | 2,27× | 3,11× | 0,00 % | 0,00 % | 0,9853 / 0,9858 (+0,0005) | 8.133,7 / 1.601,2 MiB |
| icl | 20 | 8,00× | 3,05× | 2,63× | 0,00 % | 0,00 % | 0,9872 / 0,9876 (+0,0004) | 9.617,3 / 1.776,0 MiB |
| pt_profile | 6 | 8,07× | 2,94× | 2,75× | 1,43 % | 0,00 % | 0,9863 / 0,9867 (+0,0004) | 6.434,1 / 1.654,8 MiB |
| Global | 46 | 7,59× | 2,69× | 2,82× | 0,18 % (1/556) | 0,00 % (0/556) | 0,9862 / 0,9867 (+0,0005) | 9.617,3 / 1.776,0 MiB |

Equivalencia de codificadores: diferencia absoluta máxima de 9,54e-07 en `speaker_encoder.onnx` (coseno 1,00000000); 100,00 % de acuerdo de tokens en los 16 codebooks de `speech_encoder_12hz.onnx`; diferencia máxima de prefill de 9,54e-07. Artefactos: 0/46 clips alcanzaron `max_tokens`, 0/46 con forma de onda degenerada, 0/46 con alucinación final y fracción máxima de clip de 0,000000.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1.601,2 MiB de memoria pico en modo x-vector-only, 1.776,0 MiB en modo ICL y 1.654,8 MiB en modo pt_profile (medidos en CPU).
- GPU recomendadas: no aplica; el paquete está optimizado para CPU. No se documentan requisitos de GPU.
- Cabe en consumer GPU: no disponible (no se documenta ejecución en GPU).
- Plataformas soportadas: Windows 11 x64 CPU, ARM64 y Snapdragon, con onnxruntime 1.24.4.
- Opciones de despliegue: ONNX Runtime (único runtime documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 2,27× (x-vector-only), 3,05× (ICL) y 2,94× (pt_profile) en CPU x64; aceleración global de 2,82× frente a PyTorch.
- Tamaño del paquete: 2.065,63 MB (1,924 GiB) en 32 archivos, con tabla de embeddings de texto cargada por mmap (menos de 1 MB de RSS).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-Base-ONNX (este) | 0,6B | no disponible | RTF 2,69× global en CPU, WER 0,00 %, similitud 0,9867 | Apache 2.0 | ONNX Runtime, CPU/ARM64 |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base (original) | 0,6B | no disponible | RTF 7,59× global en CPU (PyTorch), WER 0,18 %, similitud 0,9862 | Apache 2.0 | PyTorch |
| Otros modelos TTS de 0,5-1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base en PyTorch: la versión ONNX es 2,82× más rápida en CPU, reduce la memoria pico de 9.617,3 a 1.776,0 MiB y mejora el WER de 0,18 % a 0,00 %. No se proporcionan datos de otros modelos TTS comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: la evaluación reporta 0/46 clips con alucinación final, pero no se documenta comportamiento fuera de los idiomas y voces de referencia evaluados.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; la evaluación cubre 6 de los 10 idiomas declarados (EN, ES, ZH, JA, RU, FR), quedando KO, DE, PT e IT sin datos de rendimiento publicados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; los pesos originales son de Alibaba Qwen Team y la conversión ONNX de QWEN TTS Studio (iNdioNicarao).
- Caveats para producción: el paquete está verificado únicamente en Windows 11 x64 CPU con onnxruntime 1.24.4; no se documenta soporte en GPU ni en otros sistemas operativos. La tabla de embeddings de texto en BF16 (622,33 MB) se carga por mmap, lo que requiere acceso al sistema de archivos. El codificador de hablante limita el audio de referencia a 15 s como máximo a 24 kHz.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria adicional más allá de los benchmarks del autor.

## Enlaces

- Hugging Face: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-0.6B-Base-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
