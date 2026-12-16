# anonytc/voxflow-prototype-ovaic-models

## Resumen

VoxFlow Prototype Edge Model Bundle es un paquete de pesos precompilados y cuantizados para ejecutar un pipeline completo de traducción voz a voz (speech-to-speech translation) íntegramente en dispositivo (on-device), sin depender de la nube. Lo publica el usuario anonytc en Hugging Face como parte del proyecto VoxFlow, una aplicación Android de traducción en tiempo real orientada a hardware Qualcomm Snapdragon.

El bundle no es un único modelo, sino un conjunto de cinco componentes empaquetados en formatos específicos para aceleradores móviles: Qwen3-ASR-0.6B (reconocimiento automático de voz, podado a 4 idiomas) en QNN HTP v73 y v68, HY-MT2-1.8B (traducción automática, MNN HQQ INT4), Supertonic-3 (síntesis de voz, QNN HTP y ONNX Runtime INT8), VITS-AISHELL3 (TTS en mandarín, ONNX + OpenFST) y Silero VAD v5 (detección de actividad de voz, ONNX).

Su relevancia radica en que demuestra un despliegue real de extremo a extremo sobre NPU Hexagon (HTP) de Qualcomm en un Snapdragon 8 Gen 2 (SM8550, Galaxy S23 Ultra) y en QCS6490 (RB3 Gen 2 Linux), con pesos cuantizados a INT4/INT8/A16W8 y licencias permisivas sin componentes GPL. El repositorio ocupa 3,5 GB y se distribuye como material de prototipo para un hackathon o evaluación técnica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline multi-componente: ASR (Qwen3-ASR-0.6B, transformer), MT (HY-MT2-1.8B, transformer), TTS (Supertonic-3 y VITS-AISHELL3), VAD (Silero VAD v5) |
| Parámetros totales | No disponible como cifra agregada; por componente: 0.6B (ASR), 1.8B (MT), tamaño de TTS/VAD no disponible |
| Parámetros activos | No disponible (no se indica que los componentes sean MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | QNN HTP: A16W8, W8A16_FP; MNN HQQ INT4; ONNX Runtime INT8 y Q4; binarios estáticos HTP v68/v73 |
| Idiomas soportados | ASR: 4 idiomas (podado, no se listan todos); MT: VI<->EN, VI<->ZH, VI<->KO; TTS: vi, en, ko (Supertonic-3) y zh (VITS-AISHELL3) |
| Licencia | Other (mixta): Apache-2.0, MIT, OpenRAIL-M; sin componentes GPL |
| Formato de pesos | ONNX, QNN HTP (v68, v73), MNN, OpenFST, binarios estáticos |

## Arquitectura y entrenamiento

El bundle integra cinco modelos independientes en una cadena de procesamiento de voz: Silero VAD v5 segmenta los puntos de fin de habla en audio continuo; Qwen3-ASR-0.6B transcribe la señal (en QNN HTP v73 para SM8550 y en HTP v68 con decodificador ORT Q4 en CPU para QCS6490, con una corrección de encoder de +9,41 dB SNR); HY-MT2-1.8B traduce el texto en MNN 3.6.2 con cuantización HQQ INT4 sobre OpenCL o CPU de 4 hilos; y Supertonic-3 o VITS-AISHELL3 sintetizan la voz de salida. Supertonic-3 se exporta con un estimador de vectores y dos vocoders (l32 y l16) en QNN HTP W8A16_FP, mientras que su variante ONNX Runtime INT8 aporta el DP/TE y actúa como respaldo en CPU.

No se proporcionan detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) para ninguno de los componentes. La innovación técnica destacable es la compilación de los grafos a binarios estáticos QNN HTP para dos generaciones de Hexagon (v68 y v73), el uso de HQQ INT4 para el modelo de traducción y la separación de `android_s23u/` y `edge_qnn_extras/` para evitar copiar binarios de SoC innecesarios al teléfono.

## Capacidades

- Reconocimiento automático de voz offline y en streaming sobre NPU Hexagon, con poda a 4 idiomas.
- Traducción automática directa entre vietnamita e inglés, chino y coreano (bidireccional).
- Síntesis de voz neuronal multilingüe (vietnamita, inglés, coreano) con Supertonic-3 y en mandarín con VITS-AISHELL3.
- Segmentación automática de puntos de fin de habla con Silero VAD v5.
- Ejecución completamente on-device, sin llamadas a servicios externos.
- Aceleración específica en NPU Qualcomm (HTP v68 y v73) y respaldo en CPU con ONNX Runtime y MNN.
- Normalización de texto para TTS en mandarín mediante transductores OpenFST (fechas, números, teléfonos).
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido.

## Casos de uso

- Traducción simultánea en conversaciones presenciales: la app captura audio con Silero VAD, transcribe con Qwen3-ASR y traduce con HY-MT2 en menos de un segundo por turno, sintetizando la respuesta con Supertonic-3; todo ocurre en el teléfono sin conexión.
- Atención al cliente en mostrador o recepción multilingüe: el pipeline permite atender a hablantes de vietnamita, inglés, chino o coreano sin infraestructura de servidor, útil en entornos con conectividad limitada.
- Asistencia a viajeros en zonas sin cobertura: al ejecutarse íntegramente en el dispositivo, el bundle funciona en modo avión, lo que lo hace adecuado para aeropuertos, trenes o zonas rurales.
- Evaluación de aceleradores NPU en prototipos de hardware: los binarios HTP v68 y v73 permiten comparar latencia y precisión entre Snapdragon 8 Gen 2 y QCS6490 en condiciones controladas.
- Integración en dispositivos IoT o industriales basados en QCS6490 (RB3 Gen 2 Linux): el subdirectorio `edge_qnn_extras/` incluye los pesos necesarios para desplegar el pipeline en equipos embebidos con Linux.
- Investigación en cuantización on-device: el bundle sirve como referencia reproducible de combinaciones HQQ INT4, W8A16_FP y A16W8 sobre el mismo pipeline de voz.
- Accesibilidad para personas con discapacidad auditiva o del habla: la transcripción y síntesis en tiempo real permiten convertir voz en texto traducido y viceversa en un único dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente una mejora de +9,41 dB SNR en el encoder de Qwen3-ASR para HTP v68, sin cifras de precisión (WER), latencia o throughput.

## Requisitos de hardware

- VRAM/RAM estimada: el subconjunto `android_s23u/` ocupa 2.424 GiB y el conjunto completo 3,5 GB; el modelo de traducción HY-MT2-1.8B en INT4 requiere aproximadamente 1 GB de memoria, y Qwen3-ASR-0.6B en W8A16_FP alrededor de 0,6-0,8 GB.
- GPU/NPU recomendadas: Qualcomm Snapdragon 8 Gen 2 (SM8550, HTP v73) para el paquete Android; Qualcomm QCS6490 (HTP v68, RB3 Gen 2 Linux) para el paquete de borde.
- Compatibilidad con GPU de consumo: no está previsto para GPUs de escritorio (NVIDIA/AMD); el bundle está compilado para Hexagon HTP y CPU ARM, no para CUDA.
- Opciones de despliegue: aplicación Android VoxFlow 0.4.0 (APK en GitHub Releases), QNN HTP en Android y Linux, ONNX Runtime (INT8/Q4) y MNN 3.6.2 (OpenCL/CPU4) como respaldos.
- Latencia y throughput: no disponibles en la documentación proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxFlow Prototype Edge Bundle | Pipeline ASR+MT+TTS on-device | 0.6B + 1.8B + TTS/VAD | No disponible | Mixta (Apache-2.0, MIT, OpenRAIL-M) | Hugging Face + APK GitHub |
| Whisper large-v3 | ASR | 1.55B | 30 s de audio | MIT | Hugging Face |
| SeamlessM4T v2 | Speech-to-speech translation | 2.3B | No disponible | CC-BY-NC-4.0 (no comercial) | Hugging Face |
| NLLB-200 distilled 1.3B | Traducción de texto | 1.3B | 512 tokens | CC-BY-NC-4.0 | Hugging Face |

La diferencia clave frente a Whisper y SeamlessM4T es que VoxFlow está precompilado para NPU Hexagon y no requiere GPU, mientras que los modelos de Meta están orientados a servidor y, en el caso de SeamlessM4T y NLLB, con licencias no comerciales.

## Limitaciones y advertencias

- El bundle está etiquetado como prototipo y orientado a un hackathon; no hay evidencia de pruebas en producción ni de mantenimiento continuado.
- La licencia es "other" con detalles mixtos; aunque se declara ausencia de componentes GPL, es necesario revisar cada componente (Supertonic-3 usa OpenRAIL-M con restricciones de uso) antes de un despliegue comercial.
- El ASR está podado a 4 idiomas; no se listan cuáles, lo que limita su uso fuera de los idiomas previstos.
- La traducción cubre únicamente pares con vietnamita como pivote (VI<->EN, VI<->ZH, VI<->KO); no hay traducción directa entre inglés, chino y coreano.
- No se publican métricas de calidad (WER, BLEU, MOS) ni benchmarks, por lo que el rendimiento real es desconocido.
- Dependencia fuerte de hardware Qualcomm; en CPUs ARM genéricas solo funcionan los respaldos ONNX Runtime y MNN, con latencia presumiblemente mayor.
- Riesgo de alucinación y errores de transcripción en audio ruidoso no cuantificado en la documentación.
- La fecha de creación del repositorio (2026-11-25) y la ausencia de descargas o likes sugieren un proyecto reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/anonytc/voxflow-prototype-ovaic-models
- GitHub Releases v0.4.0 (APK): https://github.com/voxflow-team/voxflow-prototype/releases/tag/v0.4.0
