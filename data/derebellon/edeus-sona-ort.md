# derebellon/edeus-sona-ort

## Resumen

Sona (edeus-sona-ort) es un modelo de reconocimiento automático del habla (ASR) en castellano colombiano, desarrollado por David Esteban Rebellón Sánchez en el marco del proyecto SmartEpi EDEUS. Su propósito es transcribir dictado clínico de un único facultativo en entornos sanitarios, con especial énfasis en vocabulario clínico colombiano (nombres de fármacos, abreviaturas, términos de laboratorio). El repositorio distribuye la exportación a ONNX/ORT para ejecución en el propio dispositivo del clínico, de modo que el audio no abandona la sala.

El modelo no es un único entrenamiento, sino una línea de tres fine-tunes sobre bases distintas: Sona v1 sobre `openai/whisper-small`, Sona v2 sobre `moonshine-ai/moonshine-streaming-small-es` y Sona v3 sobre `nvidia/parakeet-tdt-0.6b-v3`. Sona v3 es el modelo seleccionado para producción y se distribuye cuantizado a INT8 en ONNX. El autor reporta aproximadamente un 14 % de WER y un 9 % de CER en dictado clínico de un solo hablante, con una degradación marcada en audio real con dos hablantes.

La relevancia actual radica en dos factores: la especialización en dominio clínico colombiano, donde los servicios genéricos de transcripción rinden peor, y el despliegue local con ONNX Runtime, que evita enviar voz de pacientes a la nube. La licencia es propietaria y el modelo forma parte del agente clínico Athenea de EDEUS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2Seq (v1, Whisper) y transducer TDT (v3, Parakeet); v2 streaming tipo Moonshine |
| Parametros totales | No disponible (v3 basado en Parakeet TDT de 0,6 B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (audio de entrada a 16 kHz mono) |
| Tipos de cuantizacion | INT8 (v3, exportado a ONNX); fp16 y bf16 en entrenamiento |
| Idiomas soportados | Espanol (variante colombiana, dominio clinico) |
| Licencia | Propietaria (proprietary, all rights reserved) |
| Formato de pesos | ONNX / ONNX Runtime (ORT) |

## Arquitectura y entrenamiento

Sona agrupa tres fine-tunes completos realizados por el autor sobre datos clínicos propios. Sona v1 parte de `openai/whisper-small`, un modelo seq2seq encoder-decoder, y se entrena con `training/finetune_whisper.py` (existe una variante bilingüe es+en en `training/finetune_whisper_v3.py`). El dataset es `derebellon/smartepi-clinical-asr-es`, propietario, con una capa de audio real procedente de vídeos clínicos públicos de terceros que no se publica como dato abierto. El entrenamiento usa audio a 16 kHz mono cargado con librosa, `Dataset` plano de PyTorch, idioma forzado a español, tarea `transcribe`, learning rate 1e-5, 200 pasos de warmup, 4 épocas, batch 16, precisión fp16 y longitud máxima de generación 225; la selección del mejor checkpoint se hace por WER. La exportación se realiza con `optimum-cli export onnx --task automatic-speech-recognition-with-past` para su uso con transformers.js.

Sona v2 parte de `moonshine-ai/moonshine-streaming-small-es` (MIT), un modelo de streaming que permite emitir texto mientras el facultativo aún habla. Se entrena con `training/finetune_moonshine.py` sobre `derebellon/smartepi-asr-moonshine`, usando la forma de onda cruda a 16 kHz (`input_values`) en lugar de espectrograma mel. Hiperparámetros: learning rate 3e-5, 100 pasos de warmup, 5 épocas, batch 8, acumulación de gradiente 2, precisión bf16, scheduler lineal y selección por `eval_loss` porque la clase de streaming puede romper `predict_with_generate`; el WER final se mide aparte con el benchmark del repositorio.

Sona v3, el modelo de producción, parte de `nvidia/parakeet-tdt-0.6b-v3`, un transducer token-and-duration (TDT) de 0,6 B preentrenado por NVIDIA sobre una gran cantidad de voz real, lo que le confiere robustez en audio real. Se ajusta sobre el mismo dataset `smartepi-asr-moonshine`, se publica como `derebellon/parakeet-tdt-es-clinico-v1` y se despliega cuantizado a INT8 en ONNX. El autor subraya que los tres modelos rinden de forma excelente en voz sintética y se degradan en audio real difícil, y que solo una prueba retenida sobre audio real reveló esa brecha.

## Capacidades

- Transcripción de voz a texto en español colombiano en dominio clínico (dictado de notas clínicas).
- Vocabulario clínico local: nombres de fármacos, abreviaturas, términos de laboratorio y giros colombianos.
- Ejecución en dispositivo mediante ONNX Runtime (sin envío de audio a la nube).
- Modo streaming en la variante v2 (Moonshine), con emisión de texto mientras se habla.
- Reconocimiento de un único hablante con micrófono cercano.
- No es un sistema de diarización: no separa quién dijo qué.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni razonamiento multi-paso.

## Casos de uso

- Dictado de notas clínicas en consulta: el facultativo dicta en español colombiano con micrófono cercano y el modelo transcribe con aproximadamente 14 % de WER y 9 % de CER, un nivel que un revisor corrige en segundos. Es el caso de uso principal y el que motivó el ajuste fino.
- Cumplimiento de privacidad en entorno sanitario: al ejecutarse en ONNX/ORT en el propio dispositivo, la voz del paciente no se transmite a un servicio de terceros, lo que facilita el cumplimiento de requisitos de protección de datos en instituciones sanitarias.
- Integración en el agente clínico Athenea: Sona actúa como front-end de voz del pipeline clínico de EDEUS, alimentando de texto a los pasos posteriores de orquestación (propietarios y no divulgados).
- Terminología local en informes de laboratorio: el ajuste sobre vocabulario clínico colombiano reduce errores en nombres de fármacos y abreviaturas que los servicios genéricos transcriben mal, lo que disminuye la carga de corrección manual.
- Despliegue en hardware institucional sin GPU de gran tamaño: la exportación INT8 a ONNX permite ejecutar la inferencia en equipos del centro sanitario, sin depender de infraestructura cloud.
- Transcripción diferida de grabaciones de consulta de un solo hablante: la variante v3 (Parakeet TDT) es la recomendada para producción por su robustez en audio real.
- Prototipado de interfaz de voz en navegador: la exportación de v1 con past key values permite ejecución vía transformers.js en el navegador para pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta en la model card cifras agregadas para el caso de dictado clínico de un solo hablante (aproximadamente 14 % de WER y 9 % de CER) y advierte de una degradación fuerte en audio real con dos hablantes, con colapso de la variante v2 (Moonshine), pero no se incluyen tablas comparativas con MMLU, HumanEval, GSM8K ni equivalentes de ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,5 GB y la variante v3 se distribuye en INT8, lo que sugiere huella reducida apta para CPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el diseño on-device con ONNX Runtime y cuantización INT8 apunta a ejecución en CPU o GPU modesta, pero no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (ORT), transformers.js (v1 con past key values) y exportación ONNX mediante `optimum-cli`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sona v3 (edeus-sona-ort) | Base Parakeet TDT 0,6 B | No disponible | ~14 % WER / 9 % CER en dictado clínico de un hablante (según autor) | Propietaria | Hugging Face (repo ONNX) |
| openai/whisper-small | ~244 M | No disponible | No disponible en la informacion | MIT (modelo base) | Hugging Face |
| moonshine-ai/moonshine-streaming-small-es | No disponible | No disponible | No disponible en la informacion | MIT | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | No disponible | No disponible en la informacion | No disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia propietaria con todos los derechos reservados: no es código abierto y el uso comercial requiere autorización expresa de EDEUS.
- Degradación severa en audio real con dos hablantes y ruido de fondo; la variante v2 (Moonshine) colapsa en ese escenario.
- No realiza diarización: no identifica quién habla en cada momento.
- Ajustado a español clínico colombiano; se degrada en audio fuera de dominio o con múltiples hablantes.
- Brecha documentada entre rendimiento en voz sintética y en audio real: los números de voz sintética no son representativos del despliegue.
- Riesgo de alucinación no cuantificado de forma independiente; el autor indica "casi nula fabricación" en el caso de un hablante, sin métrica publicada.
- La orquestación y el postprocesado de producción (agente Athenea) son propietarios y no se describen.
- El dataset de audio real contiene material de terceros y no se publica como dato abierto, lo que limita la reproducibilidad completa.
- No se documentan sesgos específicos ni evaluación por subgrupos demográficos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/derebellon/edeus-sona-ort
- Modelo base v1: https://huggingface.co/openai/whisper-small
- Modelo base v2: https://huggingface.co/moonshine-ai/moonshine-streaming-small-es
- Modelo base v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Fine-tune v3: https://huggingface.co/derebellon/parakeet-tdt-es-clinico-v1
- Dataset v2/v3: https://huggingface.co/datasets/derebellon/smartepi-asr-moonshine
