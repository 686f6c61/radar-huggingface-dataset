# Knorrr/nemotron3-diarization-litert-npu

## Resumen

Nemotron 3 Diarization LiteRT NPU es una conversión del modelo de diarización de hablantes `nvidia/Nemotron-3-Diarization` de NVIDIA a formato LiteRT/TFLite compilado para las NPU Hexagon de Qualcomm. Lo desarrolla el usuario Knorrr como artefacto de despliegue para su aplicación Android LineProbe, no como un modelo nuevo entrenado desde cero: se trata de un fine-tune de conversión que preserva los pesos del modelo original y los empaqueta para ejecución acelerada en dispositivos móviles.

El modelo resuelve un problema concreto: ejecutar diarización de hablantes (identificar quién habla en cada momento de una señal de audio) de forma totalmente offline en un teléfono con chip Snapdragon, sin depender de la nube. Para ello se ha extraído un único paso del bucle de inferencia del modelo original con formas fijas, lo que permite compilarlo ahead-of-time para la NPU.

La relevancia es doble: por un lado demuestra la viabilidad de llevar modelos de audio de NVIDIA a NPU móviles con LiteRT; por otro, el repositorio incluye scripts de verificación numérica y binarios compilados para cinco generaciones de Snapdragon (8 Gen 1 a 8 Elite Gen 5), lo que lo convierte en una referencia práctica para quien quiera replicar el flujo. El repo ocupa 1,1 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de audio (encoder) con memoria de hablantes y upsampler kernel-3; un paso fijo del bucle offline de Nemotron 3 Diarization |
| Parametros totales | no disponible (el repo empaqueta un subgrafo del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa chunks de 340 frames de encoder + 40 de look-ahead (3040x128 log-mel) |
| Tipos de cuantizacion | Grafo en FP32, ejecutado en FP16 por la NPU; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (la tarea es diarización, independiente del idioma en principio) |
| Licencia | OpenMDW License Agreement 1.1 (openmdw-1.1) |
| Formato de pesos | TFLite compilado para NPU Qualcomm (un fichero por chip); incluye `silence.f32` con el parámetro `silence_embeds` (512 float32) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/Nemotron-3-Diarization`, un sistema de diarización de hablantes de NVIDIA. La conversión no reentrena: parte de `model.safetensors` en la revisión `52a432672732425e4c19765b9fec9b5810e6f4ba` (SHA-256 `c074d86335b3b794f8fa5edc25594558f128bdb3914d27806a3a5a2e44963cb6`) y extrae un paso del bucle de inferencia con tamaños fijos para poder compilarlo ahead-of-time. Las características de audio (log-mel) y la memoria de hablantes entre pasos no forman parte del grafo: la aplicación las calcula externamente igual que lo hace transformers 5.27.

El grafo tiene cuatro entradas: `args_0` con features log-mel de un chunk `[1, 3040, 128]` (340 frames de encoder más 40 de look-ahead, con padding a cero al final); `args_1` con la memoria de hablantes más FIFO `[1, 304, 512]` (hasta 304 filas, padding a cero al principio); `args_2` como máscara de claves `[1, 684]` (1 = atender a esa fila); y `args_3` como máscara de existencia `[1, 684]` (1 = fila real, se pone a cero antes del upsampler). Produce `output_0` con logits de hablante `[1, 5472, 8]` (8 por frame de 10 ms sobre las 684 filas) y `output_1` con las entradas del encoder del chunk `[1, 380, 512]` para añadir a la memoria de hablantes.

La conversión se verificó numéricamente: `check.py` compara el paso fijo contra el paso original del bucle de transformers con tolerancia de 1e-5 en cada paso de una llamada de 154 s; `convert.py` (litert-torch 0.11.1) produce el TFLite FP32 con desviación máxima de 8e-6 respecto a PyTorch; y `aot.py` compila para cada chip. Los binarios se generaron con `ai-edge-litert-sdk-qualcomm` 2.4.1 (QAIRT 2.52.0) y cada uno es un único DISPATCH_OP, es decir, se ejecuta íntegramente en la NPU. Se validó además contra el simulador HTP x86 de Qualcomm (context binary SM8650), realimentando las salidas del simulador en la memoria de hablantes.

## Capacidades

- Diarización de hablantes offline: identifica y separa hablantes en una señal de audio frame a frame (resolución de 10 ms).
- Procesamiento por chunks con memoria de hablantes persistente entre pasos, lo que permite cubrir llamadas largas (la verificación se hizo sobre 154 s).
- Clasificación de audio como pipeline principal (`audio-classification`).
- Ejecución íntegra en NPU Hexagon de Qualcomm (un solo DISPATCH_OP por fichero).
- Soporte de cinco plataformas Snapdragon: SM8450 (8 Gen 1), SM8550 (8 Gen 2), SM8650 (8 Gen 3), SM8750 (8 Elite) y SM8850 (8 Elite Gen 5).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio generativo; el modelo es exclusivamente de diarización.

## Casos de uso

- Transcripción con etiquetado de hablante en apps Android: combinado con un ASR local, el modelo asigna cada segmento a un hablante, todo en el dispositivo y sin enviar audio a la nube.
- Actas de reuniones en tiempo real: la memoria de hablantes entre chunks permite mantener la identidad de los participantes durante sesiones largas, útil en apps de notas corporativas.
- Subtitulado de entrevistas y podcasts: separar entrevistador y entrevistado para generar subtítulos con etiquetas de quién habla.
- Análisis de llamadas de atención al cliente: cuantificar tiempos de habla por agente y cliente en grabaciones, con procesamiento local que evita problemas de privacidad y RGPD.
- Investigación de campo con grabaciones sensibles: diarización en un teléfono sin conectividad en entornos con requisitos de confidencialidad (clínico, legal, periodismo).
- Integración en apps de accesibilidad: identificación de interlocutores en conversaciones para personas con dificultades auditivas, aprovechando la NPU para bajo consumo.
- Evaluación y prototipado de despliegues LiteRT: el repo sirve de plantilla para convertir otros modelos de audio de NVIDIA a NPU Qualcomm con verificación numérica incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de fidelidad de la conversión: desviación máxima de 1e-5 frente al bucle original de transformers en cada paso de una llamada de 154 s, y de 8e-6 frente a PyTorch en el TFLite FP32. La velocidad en teléfono no se ha medido según el autor.

## Requisitos de hardware

- VRAM: no aplica; el destino es NPU móvil Qualcomm Hexagon.
- Chips soportados: Snapdragon 8 Gen 1 (SM8450), 8 Gen 2 (SM8550), 8 Gen 3 (SM8650), 8 Elite (SM8750) y 8 Elite Gen 5 (SM8850). Cada chip requiere su propio fichero TFLite.
- No cabe en GPU de escritorio mediante este artefacto: los binarios son específicos de NPU Qualcomm; para ejecución en GPU/CPU habría que usar el modelo base `nvidia/Nemotron-3-Diarization` con transformers.
- Despliegue: `ai-edge-litert-sdk-qualcomm` 2.4.1 (QAIRT 2.52.0) para compilación AOT; la app LineProbe como referencia de integración Android. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles; el autor indica explícitamente que la velocidad en teléfono no se ha medido. El tamaño del repo es de 1,1 GB, repartido entre los cinco binarios y los scripts de conversión.

## Comparativa con modelos similares

| Modelo | Tipo | Plataforma | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Knorrr/nemotron3-diarization-litert-npu | Diarización, paso fijo compilado | NPU Qualcomm (5 chips) | chunk de 3040x128 log-mel; memoria de 304 filas | OpenMDW 1.1 | Hugging Face, 0 descargas |
| nvidia/Nemotron-3-Diarization | Diarización, modelo completo | GPU/CPU vía transformers | bucle offline variable | no disponible en esta ficha | Hugging Face (modelo base) |
| pyannote/speaker-diarization (familia) | Diarización | GPU/CPU | pipeline por segmentos | no disponible en esta ficha | Hugging Face |
| Modelos de diarización en LiteRT para Android | Diarización móvil | NPU/CPU Android | variable | variable | no disponible |

La comparativa se limita a categorías porque no se dispone de parámetros ni benchmarks del modelo base en la información proporcionada. La diferencia clave de esta conversión frente al modelo original es la ejecución offline en NPU móvil a cambio de fijar las formas y externalizar el cálculo de features y la gestión de la memoria de hablantes.

## Limitaciones y advertencias

- No es un modelo autónomo: solo contiene un paso del bucle de inferencia. La app debe calcular las features log-mel y gestionar la memoria de hablantes exactamente como transformers 5.27, o los resultados divergirán.
- Formas fijas: el chunk es de 3040x128 y la memoria de 304 filas; los audios más largos requieren iterar el paso y los más cortos requieren padding, con las máscaras `args_2` y `args_3` correctamente rellenadas.
- Dependencia de hardware: cada binario está compilado para un chip concreto; no hay binario genérico ni fallback documentado a CPU.
- Sin medición de rendimiento real en dispositivo: la validación es numérica y contra el simulador HTP, no contra teléfonos físicos.
- Sesgos y alucinación: no se documentan sesgos del modelo base en la información disponible; en diarización el riesgo típico es la confusión de hablantes con voces similares o solapamientos, pero no hay datos específicos publicados aquí.
- Licencia OpenMDW 1.1: conviene revisar el texto de `LICENSE` antes de uso comercial; la model card indica que tanto el modelo como los ficheros se rigen por dicha licencia y conserva la model card de NVIDIA como `NVIDIA_MODEL_CARD.md`.
- Repositorio sin tracción: 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-13), por lo que no hay evidencia de uso en producción.
- Idiomas: no se especifican; la diarización no depende del idioma, pero no hay validación multilingüe publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Knorrr/nemotron3-diarization-litert-npu
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Repositorio LineProbe (validación en `validation/nemotron1320/`): mencionado en la model card, sin URL directa disponible
- LiteRT: https://ai.google.dev/edge/litert
- LiteRT para Qualcomm: https://ai.google.dev/edge/litert/android/npu
- Repositorio litert-torch: https://github.com/google-ai-edge/litert-torch
- Repositorio transformers: https://github.com/huggingface/transformers
