# AXERA-TECH/EdgeIn-Omni-2B-AX650

## Resumen

EdgeIn-Omni-2B-AX650 es un paquete de despliegue autocontenido del modelo omni-modal EdgeInstant/EdgeIn-Omni-2B, adaptado por AXERA-TECH para ejecutarse íntegramente en el NPU3 de los SoC AX650 y AX650N mediante el compilador Pulsar2. Cubre texto, voz de entrada, imagen, vídeo y salida de voz en streaming a 24 kHz, incluyendo conversación full-duplex con interrupción en tiempo real (barge-in).

La relevancia radica en que demuestra un pipeline any-to-any completo en hardware de borde sin GPU: 32 modelos compilados que ocupan 2,50 GB de CMM, arranque en frío de 6,94 s y una latencia media de 59,21 ms por frame en la cadena de voz, por debajo del presupuesto de 80 ms/frame para audio en tiempo real. El backbone es un Qwen3.5-2B de 24 capas con atención híbrida (18 capas GatedDeltaNet y 6 capas GQA), cuantizado a W4A16.

El repositorio no distribuye pesos en safetensors ni GGUF: contiene artefactos `.axmodel` específicos de AX650 junto con pesos BF16 para el embedding y ficheros NumPy auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido lineal/global: 24 capas (18 GatedDeltaNet + 6 GQA); audio 24 capas Qwen3OmniMoeAudioEncoder; visión 24 capas Qwen3.5-ViT; Talker 12 capas KV-cached; ResidualPredictor 2 capas; CodecStream con 21 convoluciones causales y 8 capas de KV deslizante |
| Parametros totales | 2B en el backbone (etiqueta del modelo); total del sistema omni no disponible |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | 2048 tokens en el Thinker; prefill máximo 1024 tokens con paso p128; ventanas estáticas de audio de 8 s (800 frames Mel, 104 tokens) |
| Tipos de cuantizacion | Thinker W4A16 (INT4 GPTQ, group_size=128, activaciones BF16); encoders audio y visión U16 MinMax; Talker, RP y Codec U16 con cabezas FP32; estado acústico FP32 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | `.axmodel` (AX650 NPU3), binario BF16 (`model.embed_tokens.weight.bfloat16.bin`), `.npz` para el estado acústico |

## Arquitectura y entrenamiento

El núcleo lingüístico es un Qwen3.5 de 2B parámetros con 24 capas, 18 de ellas GatedDeltaNet (atención lineal) y 6 de GQA, lo que reduce el coste computacional frente a un transformer puramente estándar. La posición se codifica con mRoPE 3D implementado en NumPy, lo que permite manejar secuencias de vídeo con marcas temporales. El `lm_head` se cuantiza con GPTQ INT4 y una calibración con `argmax_agree=0.9883`; el Thinker se compila en tres núcleos NPU3 con prefill de 128 tokens y ventana de contexto de 2048.

La parte multimodal añade un encoder de audio de 24 capas (`Qwen3OmniMoeAudioEncoder` con `AudioProjector`, 104 tokens por ventana de 8 s), un encoder de visión de 24 capas (`Qwen3.5-ViT` a 384x384, 144 tokens por frame) y una cabeza de estado acústico de 2 capas que clasifica en 6 clases el fin de turno y la interrupción. La generación de voz combina Talker (12 capas, KV256, cabecera `read_head` de ritmo dinámico con muestreo Top-K), ResidualPredictor (dos etapas, predicción agrupada de 16 codebooks RVQ) y CodecStream con estado causal completo (21 colas de convolución y 8 capas de KV deslizante de 71 posiciones). Se aplica precisión FP32 a la función seno de las 29 capas SnakeBeta y a la capa final de síntesis para evitar artefactos. No consta información sobre volúmenes de entrenamiento, composición del dataset ni uso de RLHF o DPO en el material disponible.

## Capacidades

- Generación de texto en chinés e inglés con razonamiento de varios pasos en contexto de 2048 tokens.
- Comprensión de voz en cualquier duración: segmentación automática por ventanas de 8 s con front-end RunningWhisper en NumPy.
- Comprensión de imagen y de vídeo con secuencias temporales codificadas por mRoPE 3D.
- Salida de voz en streaming a 24 kHz con decodificación continua sin fragmentación entre bloques.
- Conversación full-duplex con detección de turno e interrupción en menos de 1,5 ms (cabeza de estado acústico de 6 clases).
- Orquestación de NPU con cadencia adaptada al buffer de reproducción, documentada con 0 eventos de underrun.
- Servicio HTTP y WebSocket listo para usar mediante `./start.sh`; cliente `client.py` en Python estándar.
- No se documenta tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente de voz embebido en dispositivos de borde: el modelo atiende texto y voz con salida de audio a 24 kHz y detección de interrupción en 3,42 ms, pensado para cajas inteligentes, terminales de atención o robots de bajo consumo.
- Interacción manos libres en automóvil o en entorno industrial: la ventana de 2048 tokens, el audio por ventanas de 8 s y el soporte full-duplex permiten consultas conversacionales sin pulsar botón.
- Preguntas y respuestas sobre imágenes en cámaras inteligentes: el encoder de visión procesa 384x384 en 151,1 ms por imagen y devuelve 144 tokens, adecuado para inspección visual o accesibilidad.
- Análisis de vídeo corto con marcas temporales: el mRoPE 3D soporta tramos de varios frames; puede usarse para resumir escenas de vigilancia o revisar clips de vigilancia en el propio dispositivo.
- Traducción o transcripción inglés-chino en tiempo real: el encoder de audio consume 35,6 ms por cada 8 s (más de 220x tiempo real) y el Thinker puede generar la respuesta o su transcripción.
- Despliegue en kioscos o paneles interactivos sin GPU: el paquete completo ocupa 2,50 GB de CMM, arranca en 6,94 s y no requiere torch, transformers ni scipy en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se recogen métricas internas de hardware en placa AX650:

| Medición | Resultado |
|---|---|
| Memoria CMM total con 32 modelos NPU3 cargados | 2832,6 MB (2,50 GB de incremento) |
| Arranque en frío | 6,94 s |
| Thinker W4A16 en NPU3 | 108,5 ms/token; prefill p128 ~345 ms |
| Acierto de calibración GPTQ del `lm_head` | argmax_agree = 0,9883 |
| Calidad de waveform CodecStream (512 frames) | SNR 28,4 dB; coseno 0,9992; salto en frontera 0,938x |
| Decodificación N4 del CodecStream | 8,59 ms/frame (RTF 0,107) |
| Cadena Talker + RP + Codec | 59,21 ms/frame de media (p90 59,78 ms) frente a 80 ms/frame de presupuesto |
| Audio encoder 8 s | Cosino 0,9976; SNR 23,65 dB; 35,6 ms por 8 s |
| Vision encoder 384x384 | Cosino 0,9914; 151,1 ms por imagen o por par de frames |
| Interrupción full-duplex por WebSocket | 3,42 ms |
| Underruns en reproducción continua | 0 en todos los escenarios probados |

## Requisitos de hardware

- Ejecución documentada únicamente sobre AX650 o AX650N con NPU3; no se ofrecen instrucciones para GPU estándar.
- Memoria en chip: 2,50 GB de CMM para los 32 modelos NPU3, más el embedding BF16 de 1,017 GB mapeado con `mmap` desde CPU.
- No hay datos de VRAM para ejecución en A100, H100 o RTX 4090; este paquete no es portable a esas plataformas sin recompilación.
- No se publican estimaciones de throughput en GPU consumer.
- Despliegue mediante `./start.sh`, con servidor HTTP y WebSocket basado en `axengine` y `aiohttp`; el cliente puede ejecutarse en cualquier Python 3.9+ sin dependencias externas.
- Latencia y tasa de bits: 108,5 ms/token en texto, 59,21 ms/frame en voz (24 kHz), 151,1 ms por imagen 384x384 y 35,6 ms por cada 8 s de audio de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma | Licencia | Estado |
|---|---|---|---|---|---|
| EdgeIn-Omni-2B-AX650 | 2B (backbone) | 2048 | NPU3 AX650/AX650N | apache-2.0 | Disponible |
| EdgeInstant/EdgeIn-Omni-2B | 2B | No disponible | GPU o NPU genérica | No disponible | Modelo base |
| Qwen3.5-2B | No disponible | No disponible | GPU | No disponible | No disponible |
| Qwen3-VL / Qwen2.5-Omni equivalentes | No disponible | No disponible | GPU | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoría; las cifras de rendimiento publicadas corresponden únicamente al paquete AX650.

## Limitaciones y advertencias

- Cobertura multilingüe limitada a chino e inglés; no hay información sobre otros idiomas.
- Contexto corto (2048 tokens) y prefill máximo de 1024 tokens: las conversaciones largas o los documentos extensos quedan fuera del alcance del modelo.
- Riesgo de alucinación inherente a los modelos de 2B parámetros; no se publican evaluaciones de fidelidad.
- Los pesos están compilados para AX650/AX650N; no son utilizables en GPU, CPU o NPU de otros fabricantes.
- La cuantización W4A16 y U16 de encoders introduce pérdida no medida frente al modelo base.
- La licencia apache-2.0 cubre los artefactos del repositorio, pero no consta licencia explícita del modelo base EdgeInstant/EdgeIn-Omni-2B en la información proporcionada; conviene verificar antes de un uso comercial.
- El repositorio tiene escaso historial público (184 descargas y 1 me gusta) y la documentación está únicamente en chino.
- No se documenta soporte de tool calling ni de agentes; los flujos que dependan de llamadas a funciones deberán resolverse fuera del modelo.
- El estado acústico se ejecuta en CPU y con precisión FP32; otros cambios de hardware o de fusión de modelos pueden alterar las latencias medidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/EdgeIn-Omni-2B-AX650
- Modelo base: https://huggingface.co/EdgeInstant/EdgeIn-Omni-2B
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
