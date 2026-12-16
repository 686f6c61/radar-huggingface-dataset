# iNdioNicarao/Qwen3-TTS-12Hz-1.7B-Base-ONNX

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-ONNX es un paquete de inferencia en formato ONNX Runtime del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-Base, desarrollado originalmente por el equipo Qwen de Alibaba. La conversión y el empaquetado los firma el usuario iNdioNicarao (QWEN TTS Studio) bajo licencia Apache 2.0. El modelo resuelve la generación de voz sintética de alta calidad a partir de texto, incluyendo clonación de voz zero-shot en dos modos (x-vector-only e ICL) y perfiles de voz precalculados.

La relevancia de esta ficha radica en que se trata de una exportación cuantizada a Q8 (MatMulNBits, block_size=128, is_symmetric=True, accuracy_level=4) pensada para ejecución en CPU, con soporte explícito para ARM64 y Snapdragon, y sin dependencia de PyTorch en tiempo de ejecución. El paquete ocupa 3.113,41 MB (2,900 GiB) repartidos en 32 archivos, con un decodificador de voz de 12 Hz que produce PCM a 24 kHz y un codificador de hablante ECAPA-TDNN con embeddings de 2048 dimensiones. La ventana de contexto y el número exacto de parámetros del modelo base no están detallados en la información disponible más allá del tamaño nominal de 1,7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS basado en transformer (Talker de 28 capas + Code Predictor de 5 capas con KV-cache + decodificador de voz 12 Hz + codificador de hablante ECAPA-TDNN + codificador Mimi 12 Hz) |
| Parametros totales | 1,7B (según nombre del modelo base; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 MatMulNBits (block_size=128, is_symmetric=True, accuracy_level=4); RMSNorms y codec_head en FP32; tablas de embeddings en BF16; decodificador y codificadores en FP32 |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (Q8 MatMulNBits) + tablas .npy/.npz (BF16/FP32) + tokenizer.json y configuración JSON |

## Arquitectura y entrenamiento

La arquitectura se compone de varios módulos orquestados por ONNX Runtime: un Talker de 28 capas cuantizado a Q8 que genera tokens de códigoc de voz, un Code Predictor de 5 capas con KV-cache que predice los códigos acústicos (con 15 cabeceras LM planas de una sola operación para evitar la sobrecarga de subgrafos `If` en ORT), un decodificador de voz dinámico de 12 Hz que emite PCM a 24 kHz, un codificador de hablante ECAPA-TDNN que extrae embeddings de 2048 dimensiones a partir de espectrogramas log-mel de 128 bandas, y un codificador Mimi de 12 Hz que convierte audio de entrada en códigos acústicos de 16 codebooks. Las tablas de embeddings de texto (622,33 MB) y de códigos (125,83 MB) se cargan mediante memory-mapping en BF16, manteniendo un RSS inferior a 1 MB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable del paquete es la exportación calibrada a Q8 MatMulNBits con preservación en FP32 de las RMSNorms y de la cabeza del códec, lo que permite ejecución en CPU con una reducción de memoria pico de aproximadamente 4,6 veces (de 13.072,7 MiB en PyTorch a 2.833,3 MiB en ONNX) y una aceleración de 2,79× en RTF global.

## Capacidades

- Generación de voz sintética a partir de texto en 10 idiomas (en, zh, ja, ko, de, fr, ru, pt, es, it).
- Clonación de voz zero-shot en modo x-vector-only (solo embedding de hablante) y modo ICL (in-context learning con audio de referencia).
- Soporte de perfiles de voz precalculados en formato `.pt` (Deep Clone) sin necesidad de PyTorch en tiempo de ejecución.
- Inferencia en CPU con ONNX Runtime, incluyendo ARM64 y Snapdragon.
- Extracción de embeddings de hablante mediante ECAPA-TDNN (entrada log-mel de 128 bandas, hasta 15 s de audio a 24 kHz).
- Codificación de audio a códigos acústicos mediante Mimi de 12 Hz (16 codebooks).
- Salida de audio PCM a 24 kHz con longitud dinámica.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni modo thinking.

## Casos de uso

- Atención al cliente automatizada: el modelo puede sintetizar respuestas de voz en 10 idiomas con clonación de la voz corporativa mediante un perfil precalculado, ejecutándose en CPU sin GPU dedicada, lo que reduce el coste de despliegue en centros de contacto.
- Audiolibros y narración de contenidos: la generación de voz a 24 kHz con control de hablante permite producir narraciones multi-idioma de forma local, usando el modo ICL para mantener consistencia de timbre entre capítulos.
- Accesibilidad y lectura de pantalla: integración en aplicaciones de escritorio o móviles ARM64/Snapdragon para leer texto en voz alta con voces clonadas del usuario, aprovechando el bajo consumo de memoria (2,6-2,8 GiB pico) y la ausencia de dependencia de PyTorch.
- Doblaje y localización de vídeo: síntesis de voz en los 10 idiomas soportados con clonación del hablante original en modo x-vector-only, adecuado para prototipado rápido de doblajes antes de la producción final.
- Asistentes de voz embebidos: despliegue en dispositivos edge con ARM64 mediante ONNX Runtime, donde el RTF de 2,90×-3,78× en CPU permite generación más rápida que tiempo real sin acelerador.
- Generación de voces para videojuegos y prototipos: creación de diálogos con perfiles de voz precalculados (`.pt`) que evitan la carga de PyTorch y permiten iterar guiones con distintos personajes.
- Evaluación y benchmarking de pipelines TTS: el paquete incluye métricas verificadas (WER con whisper-large-v3-turbo, similitud de hablante) que facilitan la comparación reproducible frente a otras implementaciones.

## Benchmarks y rendimiento

Evaluado en Windows 11 x64 CPU con onnxruntime 1.24.4, 3 voces de referencia (EN_ryan, ES_serena, ZH_vivian), 6 idiomas (EN, ES, ZH, JA, RU, FR), semillas emparejadas y 3 rutas de clonación de voz:

| Modo | Clips | PT RTF | ONNX RTF | Aceleración | PT WER (turbo) | ONNX WER (turbo) | Sim (PT / ONNX / Δ) | Pico WS (PT / ONNX) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| x_vector_only | 20 | 8,48× | 2,90× | 2,93× | 0,41% | 0,00% | 0,9830 / 0,9831 (+0,0001) | 11.481,2 / 2.639,4 MiB |
| icl | 20 | 9,91× | 3,73× | 2,66× | 0,82% | 1,23% | 0,9856 / 0,9849 (-0,0007) | 13.072,7 / 2.833,3 MiB |
| pt_profile | 6 | 11,18× | 3,78× | 2,96× | 1,43% | 1,43% | 0,9837 / 0,9843 (+0,0006) | 11.480,2 / 2.679,6 MiB |
| Global | 46 | 9,41× | 3,37× | 2,79× | 0,72% (4/556) | 0,72% (4/556) | 0,9842 / 0,9840 (-0,0002) | 13.072,7 / 2.833,3 MiB |

Equivalencia de codificadores: `speaker_encoder.onnx` con diferencia absoluta máxima de 6,85e-07 (coseno = 1,00000000); `speech_encoder_12hz.onnx` con 100,00% de acuerdo de tokens en los 16 codebooks; prefill con diferencia máxima de 6,85e-07. Artefactos: 0/46 `hit_max_tokens`, 0/46 `is_degenerate_codec_waveform`, 0/46 `trailing_hallucination`, fracción máxima de clip de 0,000000.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: memoria pico de 2.639,4 MiB (x_vector_only), 2.833,3 MiB (icl) y 2.679,6 MiB (pt_profile) en CPU, según los benchmarks del autor.
- GPU recomendadas: no se especifican; el paquete está orientado a CPU con ONNX Runtime. No hay datos de rendimiento en GPU.
- Cabe en consumer GPU: no hay datos específicos de GPU; el paquete está diseñado para CPU x64 y ARM64/Snapdragon.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.24.4), con soporte para Windows 11 x64 y ARM64/Snapdragon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF global de 3,37× en ONNX frente a 9,41× en PyTorch (aceleración de 2,79×); RTF por modo entre 2,90× y 3,78×.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-ONNX (este) | 1,7B | No disponible | RTF 3,37× CPU; WER 0,72% | Apache 2.0 | ONNX en HF |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base (original) | 1,7B | No disponible | RTF 9,41× (PyTorch); WER 0,72% | Apache 2.0 | PyTorch en HF |
| Otras alternativas TTS open source | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos TTS comparables en la información proporcionada. La única comparación directa disponible es frente al modelo base original en PyTorch, cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni del paquete ONNX.
- Riesgo de alucinación: los benchmarks reportan 0/46 casos de `trailing_hallucination`, pero no se detallan tasas de error en dominios fuera de los evaluados.
- Limitaciones de contexto: la longitud de contexto del modelo no está disponible; el codificador de hablante acepta audio de hasta 15 s a 24 kHz.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; se debe mantener la atribución al equipo Qwen de Alibaba y a QWEN TTS Studio.
- Caveats para producción: el paquete está verificado en Windows 11 x64 con onnxruntime 1.24.4; no hay datos de rendimiento en Linux, macOS ni GPU. La clonación de voz implica consideraciones éticas y legales sobre consentimiento y uso de voces de terceros.
- El modelo no incluye capacidades de tool calling, agentes, visión ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-Base-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
