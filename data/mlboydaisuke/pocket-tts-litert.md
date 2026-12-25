# mlboydaisuke/Pocket-TTS-LiteRT

## Resumen

Pocket-TTS-LiteRT es una conversión a LiteRT (grafos `CompiledModel` y `.tflite`) de Kyutai Pocket TTS, un modelo de síntesis de voz de tipo flow-matching con un LM autoregresivo de aproximadamente 100 millones de parámetros sobre latentes continuos de Mimi (32 dimensiones, 12,5 Hz). Lo publica el usuario mlboydaisuke en Hugging Face y el objetivo es ejecutar la síntesis íntegramente en el dispositivo móvil: GPU del teléfono, CPU y NPU opcional, sin nube ni postprocesado.

El proyecto reproduce el pipeline de referencia (`pocket_tts`) combinando grafos sin estado con orquestación en el host: el LM de 100M, la flow head y el vocoder SEANet se ejecutan en la GPU móvil, mientras que el pequeño transformer decodificador de Mimi (2 capas) se ejecuta en CPU por degradación numérica en Mali. Los pesos se distribuyen en fp16 junto con los estados de prompt por voz publicados por Kyutai.

Es relevante ahora porque demuestra que un TTS de calidad basada en LM puede alcanzar entre 4,3× y 5,0× tiempo real en un SoC Android de gama alta (medido en Samsung SM8850 con Snapdragon), lo que abre TTS privado y offline en aplicaciones móviles con licencia CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow-matching LM autoregresivo (transformer causal de 6 capas y 1024 de ancho) sobre latentes Mimi de 32 dimensiones + flow head AdaLN MLP de 6 bloques (LSD, 1 paso) + decodificador Mimi (2 capas transformer + SEANet) |
| Parámetros totales | ~100M en el LM; ~20M en el Mimi decodificador; total no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de atención de 513 posiciones en el grafo (`mask[1,16,1,513]`); bloqueo de texto en fragmentos de ≤50 tokens por límites de frase |
| Tipos de cuantización | fp16 (grafos LiteRT); modelo base etiquetado como `base_model:quantized` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT `.tflite` / `CompiledModel`, estados de voz en `.bin` (fp16), repositorio de 1,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Kyutai Pocket TTS: un transformer causal de 6 capas y 1024 de ancho que, por cada trama de 12,5 Hz, condiciona un MLP AdaLN de 6 bloques que transforma una muestra gaussiana (desviación típica √0,3) en el siguiente latente Mimi con un solo paso de flow matching. Los latentes de 32 dimensiones se decodifican a audio de 24 kHz mediante un Mimi de ~20M parámetros con sobremuestreo ×16, ConvTranspose, un transformer de 2 capas con atención de ventana deslizante (campo receptivo apilado de 498 posiciones) y el decodificador SEANet.

La conversión a LiteRT reescribe numéricamente todo el grafo salvo una operación: erf-GELU se sustituye por un polinomio tanh impar ajustado (error máximo de GELU de 7,1e-5, unas 15 veces menor que el tanh-GELU clásico). Los pares intercalados de RoPE se desintercalan mediante una permutación de filas incorporada en la proyección QKV (exacta en bits). La fidelidad medida frente a la referencia eager en fp32 es: paso flow-LM con correlación 1,000000 (desviación máxima 3,7e-6), flow head con 2,4e-7, bloques `dec_tx` con correlación 1,000000 y 5,2e-4, y pipeline completo libre con correlación de audio 0,997 y el mismo paso EOS. No se dispone de información sobre los datos de entrenamiento del modelo original ni sobre si hubo RLHF o DPO.

## Capacidades

- Síntesis de texto a voz en inglés a 24 kHz, con decodificación después de la generación (sin streaming).
- Condicionamiento por voz mediante ficheros `pt_voice_*.bin` con estados de prompt precalculados (por ejemplo, las voces «alba» y «marius»).
- Fragmentación automática del texto en trozos de como máximo 50 tokens respetando límites de frase, con umbral de EOS fijado en −4.
- Orquestación en host con tokenizador SentencePiece unigram, búsqueda de embeddings en fp16, proyección de entrada 32→1024, coseno/seno de RoPE por paso y caché KV con máscara aditiva.
- Ejecución totalmente en el dispositivo: grafos compilados en GPU (`LITERT_CL`, sin nodos de fallback a CPU en ambos dispositivos probados) y un grafo (`pt_mimi_dec_tx`) en CPU por decisión de placement.
- Variantes de grafo: `pt_flowlm_fused` (un paso autoregresivo completo con una sola lectura), `pt_flowlm_step` + `pt_flow_head` (variante dividida), `pt_mimi_dec_tx` y `pt_mimi_deconly`.
- No dispone de tool calling, agentes, capacidades multilingües ni entrada de audio/visión.

## Casos de uso

- **Accesibilidad móvil offline**: lectores de pantalla y aplicaciones de accesibilidad que leen notificaciones o contenido en un Android sin conexión, aprovechando que el pipeline completo corre en el dispositivo a 4-5× tiempo real en SoC de gama alta.
- **Asistentes de voz integrados en apps**: respuestas habladas en inglés para asistentes locales con privacidad por diseño, ya que no se envía texto a servidores externos y el coste por paso es de milisegundos de dispatch GPU.
- **Aprendizaje de idiomas**: reproducción de frases y ejercicios en inglés con voces consistentes mediante los estados de prompt precalculados, troceando el texto por frases de hasta 50 tokens.
- **Lectura de artículos y correos**: integración en clientes de correo o lectores RSS que convierten párrafos largos en audio por fragmentos y decodifican cada bloque al terminar la generación.
- **Contenido de audio generado en lote en dispositivos**: generación de avisos o notificaciones grabadas en el propio teléfono, evitando subir texto sensible a APIs de TTS en la nube.
- **Prototipado en Python con LiteRT `CompiledModel`**: validación del pipeline en escritorio usando `pt_flowlm_step_fp16.tflite` y `pt_flow_head` antes de portarlo al sample de Android.
- **Evaluación de TTS en NPU**: como kit de referencia para medir placements alternativos (LM en CPU, decodificador Mimi en NPU, SEANet en GPU), según la experiencia reportada en Pixel 10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, WER/MOS, etc.) en la información disponible. Los únicos datos medidos son de latencia en dispositivo:

| Dispositivo / placement | Salida generada | Tiempo de síntesis | Factor tiempo real |
|---|---|---|---|
| Samsung SM-S942Q (Snapdragon SM8850, Adreno), all-GPU con grafos step+head separados | 8,2 s de audio | 1,63 s | 5,0× |
| Mismo dispositivo, 3 fragmentos | 13,0 s de audio | 3,05 s | 4,3× |
| Pixel 8a (Tensor G3, Mali-G715), placement de envío | — | — | Limitado por overhead de upload de KV y dispatch, no por aritmética |
| Pixel 10 (Tensor G5, PowerVR), medición de terceros | 28 tramas de prompt + 70 generadas | No disponible | Placement alternativo (LM en CPU, `dec_tx` en NPU, SEANet en GPU) más rápido que el de envío |

Fidelidad numérica verificada frente a referencia fp32: flow-LM 1,000000 de correlación en `cond`; flow head 2,4e-7; `dec_tx` frente a eager secuencial 1,000000 con 5,2e-4; `dec_tx` + SEANet frente a `decode_from_latent` 1,000000 con 2,0e-4; pipeline completo 0,997 de correlación de audio con el mismo ruido. Se requiere LiteRT ≥ 2.1.5 en Mali para las formas de `FULLY_CONNECTED` del paso KV; esta compilación usa 2.1.6.

## Requisitos de hardware

- **VRAM / memoria**: repositorio de 1,1 GB con grafos fp16; el LM (~100M) y el Mimi (~20M) caben en memoria de móvil de gama alta sin cuantización adicional.
- **GPU recomendadas**: Mali-G715 (Tensor G3, Pixel 8a) con placement split y cuello de botella en sincronización; Adreno en Snapdragon SM8850 (Samsung SM-S942Q) con placement all-GPU y 4,3-5,0× tiempo real; PowerVR en Tensor G5 (Pixel 10) donde conviene más LM en CPU, `dec_tx` en NPU y SEANet en GPU.
- **Consumer GPU**: no aplica de forma directa; el destino es Android. En escritorio, la ruta de validación es Python con LiteRT `CompiledModel`.
- **Opciones de despliegue**: LiteRT 2.1.6 con `CompiledModel`/`.tflite`, sample Android en Kotlin (orquestación en host, sin FFT), y Python con `ai-edge-litert`, `sentencepiece`, `numpy` y `huggingface_hub`. vLLM, llama.cpp, Ollama y TGI no son aplicables a este formato.
- **Latencia y throughput**: 5,0× tiempo real para una locución de 8,2 s en Snapdragon SM8850; 4,3× para 13,0 s en 3 fragmentos. En Mali el coste por paso lo marcan el upload de KV y el dispatch, no la aritmética. Los números varían con dispositivo, temperatura y longitud del texto; el autor los presenta como un punto medido, no como benchmark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket-TTS-LiteRT | ~100M LM + ~20M Mimi | 513 posiciones de atención; fragmentos de ≤50 tokens | On-device (GPU/CPU/NPU móvil) | CC-BY-4.0 | Hugging Face, 389 descargas, 7 likes |
| kyutai/pocket-tts (modelo base) | ~100M | Referencia eager en fp32 | Servidor/escritorio | No disponible en la información | Hugging Face (Kyutai) |
| Otros TTS on-device de la misma categoría | No disponible | No disponible | On-device | No disponible | No disponible en la información |

## Limitaciones y advertencias

- Solo admite inglés (`en`); no hay capacidades multilingües.
- La generación es no streaming: la decodificación se hace tras la generación completa; en Mali el coste por paso está dominado por el dispatch y la sincronización.
- Limitación de fidelidad numérica conocida: sustitución de erf-GELU por polinomio tanh (error máximo 7,1e-5) y transporte de la caché KV en el host.
- En Mali-G715 (Pixel 8a) la salida GPU de `pt_mimi_dec_tx` degrada la voz (HNR de 0,9 dB en GPU frente a 2,8 dB en CPU); pedir precisión FP32 no lo corrige, de ahí el placement en CPU.
- La licencia CC-BY-4.0 exige atribución, incluso en uso comercial; conviene verificar las obligaciones del modelo base `kyutai/pocket-tts`.
- Los estados de voz incluidos proceden de los prompts publicados por Kyutai, por lo que la disponibilidad de voces está limitada a los ficheros `pt_voice_*.bin` redistribuidos.
- Los datos de latencia son puntos medidos aislados y dependen de dispositivo, temperatura y longitud del texto; no deben interpretarse como benchmark.
- Los detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO) no están disponibles y no se han verificado de forma independiente.
- Riesgo de artefactos en salida de audio y de divergencia si se modifica el umbral de EOS (−4) o la desviación del ruido gaussiano (√0,3).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Pocket-TTS-LiteRT
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Discusión con mediciones en Pixel 10: https://huggingface.co/mlboydaisuke/Pocket-TTS-LiteRT/discussions/1
- Muestra de audio (voz alba, Pixel 8a): https://huggingface.co/mlboydaisuke/Pocket-TTS-LiteRT/resolve/main/samples/alba_device.wav
- Muestra de audio (voz marius, Pixel 8a): https://huggingface.co/mlboydaisuke/Pocket-TTS-LiteRT/resolve/main/samples/marius_device.wav
