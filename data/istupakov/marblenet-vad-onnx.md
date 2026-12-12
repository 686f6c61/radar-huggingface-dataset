# istupakov/marblenet-vad-onnx

## Resumen

MarbleNet VAD v2.0 ONNX es la exportación a formato ONNX del modelo Frame-VAD Multilingual MarbleNet v2.0 de NVIDIA, publicada por el desarrollador istupakov para su uso dentro del ecosistema onnx-asr. No se trata de un modelo de lenguaje generativo, sino de un detector de actividad de voz (VAD, voice activity detection) que recibe audio a 16 kHz y emite probabilidades de habla cada 20 ms, lo que permite segmentar grabaciones largas en intervalos de voz y silencio.

El modelo resuelve un problema concreto en pipelines de reconocimiento automático del habla: identificar qué fragmentos de una señal de audio contienen voz antes de pasarlos a un motor ASR, reduciendo cómputo innecesario y mejorando la calidad de la transcripción al evitar procesar silencios y ruido. Su relevancia actual radica en que es multilingüe (inglés, español, francés, alemán, ruso y chino), funciona sobre CPU y se integra directamente con modelos ASR como Parakeet TDT mediante la librería onnx-asr.

La arquitectura subyacente es MarbleNet, una red neuronal ligera diseñada específicamente para VAD por NVIDIA, orientada a inferencia de baja latencia. El paquete distribuido es pequeño (el repositorio ocupa 0.0 GB según los metadatos de Hugging Face, lo que indica un modelo de muy pocos parámetros) y está pensado para ejecutarse en entornos con recursos limitados, incluyendo aceleración por CUDA, TensorRT, WebGPU o MLX según la variante de exportación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MarbleNet (red neuronal para detección de actividad de voz, exportada a ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa ventanas solapadas de audio con recorte de contexto |
| Tipos de cuantización | no disponible (el modelo base aparece como quantized en los tags, pero no se detallan los tipos) |
| Idiomas soportados | en, es, fr, de, ru, zh |
| Licencia | nvidia-open-model-license |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del Frame-VAD Multilingual MarbleNet v2.0 de NVIDIA. MarbleNet es una arquitectura de red neuronal convolucional ligera diseñada para clasificación de frames de audio como voz o no voz, con una resolución temporal de 20 ms. El modelo original de NVIDIA está entrenado para operar sobre audio a 16 kHz y es multilingüe, cubriendo seis idiomas.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en tareas de VAD). La innovación destacable de esta exportación es la gestión de grabaciones largas: el audio se procesa en ventanas solapadas con recorte de contexto (context trimming), lo que permite segmentar señales de duración arbitraria manteniendo coherencia en las fronteras entre ventanas. La integración con onnx-asr permite encadenar el VAD con un modelo ASR para transcribir únicamente los segmentos con voz.

## Capacidades

- Detección de actividad de voz frame a frame con resolución de 20 ms sobre audio a 16 kHz.
- Segmentación de grabaciones largas mediante ventanas solapadas con recorte de contexto.
- Soporte multilingüe para inglés, español, francés, alemán, ruso y chino.
- Integración directa con la librería onnx-asr para encadenar VAD y ASR.
- Ejecución en CPU y aceleración opcional por CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; su función es exclusivamente la detección de voz.

## Casos de uso

- Segmentación previa a transcripción ASR: el modelo identifica los intervalos de voz en un archivo WAV y permite pasar solo esos fragmentos a un motor ASR como Parakeet TDT, reduciendo el cómputo y evitando alucinaciones sobre silencios.
- Transcripción de reuniones y conferencias largas: gracias al procesamiento por ventanas solapadas con recorte de contexto, puede manejar grabaciones de horas sin perder las fronteras entre segmentos.
- Atención al cliente y centros de contacto: permite detectar cuándo habla el cliente y cuándo el agente, facilitando el análisis de tiempos de habla y la separación de turnos en grabaciones de llamadas.
- Preprocesado en pipelines de subtitulado automático: al aislar los segmentos con voz se generan marcas temporales más limpias para la alineación de subtítulos.
- Filtrado de audio en aplicaciones de dictado o asistentes de voz: el VAD puede activar la captura solo cuando hay habla, ahorrando batería y ancho de banda en dispositivos.
- Detección de voz en entornos multilingües: al cubrir seis idiomas, es adecuado para sistemas de transcripción que atienden usuarios en inglés, español, francés, alemán, ruso o chino sin cambiar de modelo.
- Despliegue en entornos con recursos limitados: su tamaño reducido y la ejecución en CPU lo hacen apto para servidores modestos o dispositivos de borde donde no hay GPU disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0.0 GB) se trata de un modelo muy ligero que probablemente cabe en cualquier GPU consumer, pero no se confirma en la documentación.
- GPU recomendadas: no disponible; la documentación menciona aceleración por CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Cabe en GPU consumer: previsiblemente sí, dado el reducido tamaño del modelo, aunque no se especifica en la información disponible.
- Opciones de despliegue: onnx-asr con backend CPU, CUDA, TensorRT, WebGPU o MLX según la variante; instalación mediante `pip install "onnx-asr[cpu,hub]"`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| istupakov/marblenet-vad-onnx | VAD MarbleNet | en, es, fr, de, ru, zh | ONNX | nvidia-open-model-license | Hugging Face |
| nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0 | VAD MarbleNet (original) | en, es, fr, de, ru, zh | no disponible | nvidia-open-model-license | Hugging Face |
| Silero VAD | VAD | no disponible | ONNX, PyTorch | MIT (habitual) | GitHub, Hugging Face |

La comparativa con Silero VAD se ofrece como referencia de categoría; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo realiza detección de voz; no transcribe ni genera texto, por lo que debe combinarse con un motor ASR para tareas de reconocimiento.
- No se han publicado métricas de precisión, recall ni tasas de error en la información disponible, lo que dificulta evaluar su robustez frente a ruido o acentos.
- Los sesgos conocidos no están documentados; al ser un modelo multilingüe de NVIDIA, podría tener un rendimiento desigual entre los seis idiomas cubiertos.
- La licencia nvidia-open-model-license impone condiciones específicas para uso comercial; es necesario revisar sus términos antes de desplegarlo en producción.
- El tamaño del repositorio aparece como 0.0 GB en los metadatos, lo que puede indicar que los pesos se descargan por separado o que los metadatos no reflejan el tamaño real.
- No se detallan los tipos de cuantización disponibles ni las variantes de exportación concretas, lo que limita la planificación de despliegues con aceleración específica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/marblenet-vad-onnx
- Modelo base: https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de uso de onnx-asr: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD en onnx-asr: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
