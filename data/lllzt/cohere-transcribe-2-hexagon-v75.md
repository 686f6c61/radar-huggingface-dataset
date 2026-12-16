# lllzt/cohere-transcribe-2-hexagon-v75

## Resumen

`lllzt/cohere-transcribe-2-hexagon-v75` es un paquete de binarios QNN precompilados para el modelo de reconocimiento automático del habla Cohere Transcribe 2 (2B), derivado de `CohereLabs/cohere-transcribe-2.0`. El paquete está orientado a la NPU Hexagon V75 de la plataforma Qualcomm Snapdragon 8 Gen 3 (SM8650) y se distribuye como un fine-tune/port del modelo base para ejecución local en dispositivos con aceleración QNN HTP.

El repositorio no contiene pesos en formato estándar (safetensors o GGUF), sino artefactos binarios QNN específicos de arquitectura (`dsp_arch: v75`, QAIRT `2.53.0.261127`): un encoder en FP16 dividido en tres particiones compartidas para ventanas de 10 s y 35 s, y un decoder cuantizado en W8A16 con grafos de prefill y step. Incluye además `assets/` con tokenizer, tabla de prompts, filtro Mel, embeddings en FP16 y tablas RoPE.

Su relevancia radica en que permite ejecutar ASR de 2B parámetros íntegramente en la NPU de un smartphone de gama alta, con un consumo de disco de 4,2 GiB y un delta de memoria de aproximadamente 4,89 GB. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (derivada de Cohere Transcribe 2.0), compilada a QNN HTP |
| Parametros totales | ~2B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 10 s y 35 s (encoder compartido) |
| Tipos de cuantizacion | Encoder FP16; decoder W8A16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios QNN context (`*.bin`) para Hexagon V75; assets auxiliares en `assets/` |
| Plataforma objetivo | Snapdragon 8 Gen 3 (SM8650), `dsp_arch: v75` |
| Runtime | Qualcomm QAIRT `2.53.0.261127` (no redistribuido) |
| Tamano en disco | 4,2 GiB |
| RAM estimada (`--bucket both`) | ~4,89 GB de delta en `MemAvailable` |
| Repo en Hugging Face | 3,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Cohere Transcribe 2.0, un sistema de reconocimiento automático del habla de aproximadamente 2B parámetros con arquitectura encoder-decoder. Este repositorio no reentrena el modelo: lo compila y particiona para ejecución en la NPU Hexagon V75 mediante QNN.

La partición del encoder en tres ficheros (`enc_p1`, `enc_p2`, `enc_p3`) con pesos compartidos FP16 (`dlbc=1`) cubre ventanas de 10 s y 35 s, lo que permite procesar audio corto con menor latencia y audio largo con mayor cobertura. El decoder se divide en dos grafos (`dec_prefill` y `dec_step`) cuantizados en W8A16, separando el procesamiento inicial de la secuencia de la generación token a token. Los assets incluyen tokenizer, tabla de prompts, banco de filtros Mel, embeddings FP16 y tablas RoPE, necesarios para reproducir el preprocesado y la decodificación del modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) en modo encoder-decoder.
- Procesamiento de audio en ventanas de 10 s y 35 s mediante pesos de encoder compartidos.
- Decodificación autorregresiva con grafos separados de prefill y step.
- Ejecución acelerada en NPU Hexagon V75 (QNN HTP) sobre Snapdragon 8 Gen 3.
- Soporte de prompts mediante tabla de prompts incluida en `assets/`.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento explícito.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Transcripción en dispositivo de notas de voz: el paquete permite transcribir grabaciones de hasta 35 s por ventana directamente en la NPU del Snapdragon 8 Gen 3, sin enviar audio a la nube y con un consumo de memoria de ~4,89 GB.
- Subtitulado en tiempo casi real de contenido corto: usando la ventana de 10 s del encoder compartido se obtiene menor latencia, adecuada para subtítulos de clips o mensajes de voz.
- Aplicaciones de accesibilidad en móvil: dictado y transcripción para usuarios con discapacidad auditiva o motora, aprovechando la ejecución local y la licencia Apache 2.0 para distribución en apps.
- Integración en asistentes de voz offline: el decoder con prefill/step separados facilita la generación incremental de tokens mientras se captura audio nuevo.
- Procesado por lotes en dispositivos edge: transcripción de grabaciones almacenadas en el terminal (entrevistas, clases, reuniones) sin coste de inferencia en servidor.
- Evaluación e investigación de ASR en NPU: el repositorio sirve como referencia reproducible (con hashes SHA-256) para medir rendimiento y precisión de un modelo de 2B en Hexagon V75 frente a ejecuciones en CPU/GPU.
- Prototipado de pipelines de voz en Android: al estar compilado con QAIRT 2.53.0.261127, se puede integrar en aplicaciones Android que usen el SDK de Qualcomm para NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: Snapdragon 8 Gen 3 (SM8650) con NPU Hexagon V75 (`dsp_arch: v75`). No es ejecutable en GPU de escritorio ni en NPU de otras generaciones sin recompilación.
- Runtime: Qualcomm QAIRT `2.53.0.261127` (las librerías no se redistribuyen en el repositorio).
- Almacenamiento: 4,2 GiB en disco para los binarios y assets (el repo en Hugging Face ocupa 3,1 GB).
- Memoria: delta de `MemAvailable` de ~4,89 GB con `--bucket both`.
- Cuantización: encoder FP16 (tres particiones) y decoder W8A16 (prefill y step).
- Despliegue: ejecución mediante el worker `qnn_worker` incluido en el repositorio y el runtime QNN HTP. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no distribuirse pesos en safetensors ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| `lllzt/cohere-transcribe-2-hexagon-v75` | ~2B | 10 s y 35 s de audio | Binarios QNN (FP16 + W8A16) | Apache 2.0 | Snapdragon 8 Gen 3 (Hexagon V75) |
| `CohereLabs/cohere-transcribe-2.0` | ~2B | no disponible | Pesos del modelo base (no especificado) | Apache 2.0 | GPU/CPU genéricas |
| Whisper large-v3 (referencia ASR) | ~1,55B | 30 s | safetensors, GGUF, etc. | MIT | GPU/CPU/NPU con conversión |
| Whisper large-v3-turbo (referencia ASR) | ~809M | 30 s | safetensors, GGUF, etc. | MIT | GPU/CPU |

Nota: los datos de Whisper se incluyen como referencia de categoría; no se dispone de comparativas de rendimiento publicadas para este paquete QNN.

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo funciona en Snapdragon 8 Gen 3 con Hexagon V75 y QAIRT `2.53.0.261127`; no es portable a otras NPU o GPU sin recompilación.
- No se distribuyen las librerías del runtime Qualcomm QAIRT; el usuario debe obtenerlas por su cuenta.
- El repositorio no incluye pesos en safetensors ni GGUF, por lo que no se puede cargar con frameworks estándar (transformers, vLLM, llama.cpp).
- Ventana de audio limitada a 10 s y 35 s por pasada; audios más largos requieren segmentación externa.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe sin verificar el modelo base.
- No hay benchmarks publicados en este repositorio; el rendimiento real en precisión (WER) no está verificado aquí.
- Riesgo de alucinación propio de modelos encoder-decoder de ASR en audio con ruido o silencios largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los assets derivados deben cumplir también la licencia de `CohereLabs/cohere-transcribe-2.0`.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia comunitaria de validación en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lllzt/cohere-transcribe-2-hexagon-v75
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Documentación de Qualcomm QAIRT / QNN: no disponible en la información proporcionada.
