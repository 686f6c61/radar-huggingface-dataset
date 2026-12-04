# internlm/Sage-Interaction

## Resumen

Sage-Interaction es un modelo de interacción ómnibus (any-to-any) de 9.371.795.858 parámetros (~9B) desarrollado por InternLM (Shanghai Artificial Intelligence Laboratory). Se construye sobre MiniCPM-o 4.5 y está diseñado específicamente para interacción en tiempo real: procesa audio y vídeo en streaming y genera voz de forma simultánea, con capacidad de reaccionar a interrupciones, reanudar el habla tras breves confirmaciones del usuario y responder a cambios en un flujo de vídeo en directo.

Su característica diferencial es la delegación agéntica de tareas: el modelo actúa como frontend conversacional en tiempo real mientras delega tareas de razonamiento largo o con uso de herramientas a un backend (API compatible con `/chat/completions`), que devuelve el resultado para incorporarlo a la conversación en curso. Resuelve así el compromiso entre baja latencia conversacional y profundidad de razonamiento, un problema habitual en asistentes de voz.

La relevancia actual radica en su enfoque full-duplex con streaming multimodal nativo, una categoría aún poco cubierta por modelos abiertos. El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y ONNX, y un paper asociado (arXiv:2612.02084).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en MiniCPM-o 4.5 (multimodal any-to-any, full-duplex); detalles internos no disponibles |
| Parametros totales | 9.371.795.858 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y ONNX; la demo usa BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Sage-Interaction parte de MiniCPM-o 4.5, un modelo multimodal ómnibus, y le añade capacidades de interacción full-duplex sobre audio y vídeo en streaming, síntesis de voz (integrando componentes de Qwen3-TTS y Qwen3-ASR, según los agradecimientos de la model card) y un mecanismo de delegación de tareas hacia un backend externo. La arquitectura concreta (número de capas, atención, mecanismo de streaming) no se detalla en la información disponible.

No se especifican en la model card el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La innovación técnica destacable es el esquema frontend/backend: el modelo mantiene la conversación en tiempo real y, cuando detecta una tarea que excede su latencia objetivo, la deriva a un servicio backend compatible con la API de chat completions, cuyos resultados reintegra en el diálogo. También se menciona soporte de structured JSON output en el backend.

## Capacidades

- Interacción de voz full-duplex en tiempo real con generación de habla simultánea a la escucha.
- Gestión de interrupciones: el modelo se detiene y reanuda el turno según el comportamiento del usuario.
- Comprensión de vídeo en streaming y respuesta proactiva ante cambios en el flujo visual.
- Delegación agéntica de tareas a un backend con razonamiento largo y uso de herramientas.
- Recordatorios temporizados (benchmark Time Speak) y gestión de delegaciones diarias (Daily Delegation).
- Síntesis de voz con referencia de voz (prompt WAV de referencia para el timbre).
- Reconocimiento de voz integrado (componentes ASR).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia por voz en tiempo real: el modelo mantiene una conversación hablada continua con latencia de turno de 1,29 s (FD-Bench v1) y permite interrupciones naturales, adecuado para interfaces de voz de baja fricción.
- Atención al cliente telefónica: gestiona diálogos multi-turno con audio en streaming y puede delegar consultas complejas (por ejemplo, comprobación de pedidos) a un backend con acceso a herramientas.
- Recordatorios y agenda: el rendimiento en Time Speak (85,96 F1) lo hace apto para asistentes que fijan y disparan recordatorios por voz mientras conversan.
- Asistencia en laboratorio o entornos manos libres: la model card ilustra escenarios de asistencia de laboratorio con vídeo en directo y respuesta proactiva ante eventos visuales.
- Alertas de seguridad en vídeo: con comprensión de vídeo en streaming y respuesta proactiva, puede detectar y avisar de cambios relevantes en una cámara en directo.
- Planificación de viajes conversacional: delega la búsqueda y composición de itinerarios al backend mientras mantiene el diálogo hablado con el usuario.
- Cálculo científico y consultas de información: escenarios mostrados en la model card donde el frontend conversa y el backend resuelve el cómputo o la recuperación de datos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| FD-Bench v1 | Latencia de turno | 1,29 s |
| FD-Bench v1.5 | Puntuacion | 80,73 |
| Daily Delegation | F1 | 80,47 |
| Time Speak | F1 | 85,96 |
| Charades | mIoU | no disponible (valor no incluido en el texto) |
| ProactiveQA | PAUC | no disponible (valor no incluido en el texto) |
| StreamingBench | Accuracy | no disponible (valor no incluido en el texto) |
| DailyOmni | Accuracy | no disponible (valor no incluido en el texto) |
| OmniVideoBench | Accuracy | no disponible (valor no incluido en el texto) |
| LVOmniBench | Accuracy | no disponible (valor no incluido en el texto) |

Los resultados de Charades, ProactiveQA, StreamingBench, DailyOmni, OmniVideoBench y LVOmniBench se presentan en la model card únicamente como figuras, sin cifras textuales en la información disponible. Tampoco se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- La demo de voz requiere Linux, GPU NVIDIA con soporte BF16, Python 3.12 y CUDA 12.8.
- VRAM estimada: no disponible de forma explícita; con ~9,4B parámetros en BF16 los pesos ocupan aproximadamente 18,7 GB, por lo que se necesita una GPU con al menos 24 GB (por ejemplo, RTX 4090, A100 40 GB, H100) para inferencia BF16 con margen para el resto del pipeline.
- Cabe en GPU de consumo de gama alta (RTX 4090 de 24 GB) en BF16; no se confirma soporte de cuantización para GPUs de menor VRAM.
- Opciones de despliegue: scripts de demo del repositorio oficial (start_demo.sh), transformers, ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requiere además un backend compatible con `/models`, `/chat/completions` y structured JSON output para la delegación de tareas.
- Latencia de turno medida: 1,29 s (FD-Bench v1). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Sage-Interaction | ~9,4B | no disponible | Omni full-duplex + delegacion agéntica | Apache 2.0 |
| MiniCPM-o 4.5 | no disponible | no disponible | Omni multimodal (base de Sage) | no disponible |
| JoyAI-VL-Interaction | no disponible | no disponible | Interaccion VL (citado como referencia) | no disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada. Las alternativas citadas en la model card (MiniCPM-o 4.5, JoyAI-VL-Interaction) se mencionan como base y trabajo relacionado, no como comparativa de benchmarks.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de sesgo en la información disponible.
- Riesgo de alucinación inherente a modelos generativos; la delegación a backend no elimina errores del frontend conversacional.
- Idiomas soportados no especificados; no se garantiza calidad multilingüe.
- Longitud de contexto no disponible, lo que dificulta planificar conversaciones o vídeos de larga duración.
- La delegación de tareas depende de un backend externo con API compatible; sin él, se pierden las capacidades agénticas.
- La demo exige un stack concreto (Linux, CUDA 12.8, flash-attn 2.8.3, Python 3.12) y utilidad `patch` del sistema, lo que añade complejidad de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los componentes subyacentes (MiniCPM-o, Qwen3-TTS/ASR, Whisper) antes de producción.
- No se publican cifras de benchmarks de vídeo en texto, solo en figuras, lo que limita la verificación reproducible.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-Interaction
- Paper: https://huggingface.co/papers/2612.02084
- GitHub: https://github.com/InternLM/Sage-Interaction
- Guía de despliegue: https://github.com/InternLM/Sage-Interaction/tree/main/demo#readme
- Página del proyecto: https://internlm.github.io/Sage-Interaction/
- MiniCPM-o 4.5: https://github.com/OpenBMB/MiniCPM-V
- Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR
- Whisper: https://github.com/openai/whisper
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- JoyAI-VL-Interaction: https://github.com/jd-opensource/JoyAI-VL-Interaction
