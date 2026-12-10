# CobuildX-AI/cbx-healthcare-speech-to-text-0.6B

## Resumen

cbx-healthcare-speech-to-text-0.6B es un adaptador LoRA sobre el modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B, desarrollado por CobuildX-AI y especializado en la transcripcion de conversaciones medico-paciente en ingles. El modelo base, de aproximadamente 0,6 mil millones de parametros, se ha ajustado sobre 28 horas de audio clinico real y sintetico para mejorar la precision en terminologia medica sin degradar el rendimiento en vocabulario cotidiano.

El problema que aborda es concreto: los sistemas ASR genericos cometen errores frecuentes con nombres de enfermedades y medicamentos, lo que compromete la utilidad de las transcripciones en entornos clinicos. Segun la model card, este adaptador reduce los errores en nombres de condiciones medicas del 16,1% al 5,4% y en nombres de medicamentos del 38,8% al 33,9% respecto al modelo base, manteniendo practicamente identico el word error rate global (6,01% frente a 6,00%).

Es relevante ahora porque demuestra que un ajuste fino ligero (LoRA) sobre un modelo compacto puede especializarse en un dominio vertical de alto valor sin necesidad de infraestructura pesada: el modelo corre en una sola GPU consumer o incluso en CPU, y se distribuye con licencia Apache-2.0. La version actual es la v0.2, publicada como tag del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (base: Qwen3-ASR-0.6B) con adaptador LoRA |
| Parametros totales | aproximadamente 0,6 mil millones (modelo base) + adaptador LoRA |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en fragmentos de hasta 30 segundos) |
| Tipos de cuantizacion | no especificados; inferencia en fp16 (GPU) y fp32 (CPU) segun la model card |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-ASR-0.6B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen3-ASR-0.6B, un sistema de reconocimiento automatico del habla de tipo transformer. El adaptador se fusiona en float32 antes de mover el modelo al dispositivo de inferencia. El procesamiento de audio convierte cualquier frecuencia de muestreo a 16 kHz mono y segmenta grabaciones largas en fragmentos de como maximo 30 segundos, cortados en momentos de silencio, para luego unir el texto resultante.

El entrenamiento utilizo 40 horas de audio divididas al 50% entre Synth-DoPaCo (visitas sinteticas de atencion primaria, licencia CC-BY-4.0) y el dataset OSCE de Fareez et al. 2022 (entrevistas medicas reales role-played, CC0). La division fue 70/20/10 por grabacion, empleandose 28 horas (10.917 clips de 1 a 30 segundos) para el entrenamiento. Cada clip paso un control de calidad con un modelo ASR de codigo abierto, descartandose aquellos cuya transcripcion divergia demasiado del audio. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Transcripcion de voz a texto en ingles para conversaciones medico-paciente.
- Reconocimiento mejorado de nombres de condiciones medicas (94,6% de acierto frente al 83,9% del base).
- Reconocimiento de nombres de medicamentos (66,1% de acierto frente al 61,2% del base).
- Procesamiento por lotes de varias grabaciones simultaneamente (`transcribe_batch`).
- Parametro opcional de contexto para sesgar el reconocimiento hacia vocabulario esperado (por ejemplo, una lista de medicamentos de la clinica).
- Manejo de audio en multiples formatos de entrada: ruta de fichero, par (muestras, frecuencia) o array a 16 kHz.
- Salida con mayusculas, puntuacion y numeros; se eliminan muletillas (um, uh).
- Segmentacion automatica de grabaciones largas en fragmentos de hasta 30 segundos.
- Ejecucion en GPU o CPU.

## Casos de uso

- Documentacion clinica automatizada: transcripcion de consultas de medicina general para generar borradores de notas clinicas, con la ventaja de que el modelo acierta terminos como "diabetes" o "eczema" en el 94,6% de las menciones, reduciendo la carga de correccion manual.
- Asistentes de dictado medico: integracion en herramientas donde el facultativo dicta hallazgos y prescripciones, usando el parametro de contexto para incluir la lista de farmacos del centro y mejorar el reconocimiento de nombres comerciales.
- Analisis de calidad asistencial: transcripcion por lotes de conjuntos de consultas grabadas para auditoria de protocolos, aprovechando `transcribe_batch` y el procesamiento de 271 minutos de audio en unos 11 minutos en una GPU T4.
- Sistemas de historia clinica electronica: generacion de transcripciones revisables antes de incorporarse al registro, dado que el modelo esta pensado para consultas medico-paciente y no para otros tipos de audio.
- Investigacion en linguistica clinica: procesamiento de corpus de entrevistas medicas para estudios de comunicacion, con la ventaja de la licencia Apache-2.0 para uso academico y comercial.
- Telemedicina: transcripcion en tiempo casi real de consultas remotas en una GPU T4 (unos 2,4 segundos por minuto de audio), o en CPU Apple M4 (10-15 segundos por minuto) para despliegues sin GPU.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 0,6B, puede ejecutarse en una unica GPU consumer o en CPU, lo que facilita su adopcion en clinicas pequenas sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados en PriMock57 (57 consultas simuladas de medicina general en Reino Unido, 4.476 enunciados, no usados en entrenamiento). Menor es mejor:

| Metrica | cbx-healthcare v0.1 | Qwen3-ASR-0.6B (base) |
|---|---|---|
| Word error rate | 6,01% | 6,00% |
| Nombres de condiciones incorrectos (168 menciones) | 5,4% | 16,1% |
| Nombres de medicamentos incorrectos (121 menciones) | 33,9% | 38,8% |

Resultados en conjuntos de test retenidos de las dos fuentes de entrenamiento:

| Conjunto | cbx-healthcare v0.1 | Qwen3-ASR-0.6B (base) |
|---|---|---|
| Synth-DoPaCo, 895 clips | 3,08% | 4,15% |
| Fareez OSCE, 719 clips | 4,15% | 4,54% |

Rendimiento de velocidad segun la model card:

| Escenario | Apple M4 CPU | NVIDIA T4 GPU |
|---|---|---|
| 1 minuto de audio | 10-15 s | 2,4 s |
| Consulta de 10 minutos | aproximadamente 2 minutos | aproximadamente 25 s |

Las cifras de GPU corresponden a fp16 con lotes de 16 clips; las de CPU a fp32 con 4 hilos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un modelo de 0,6B en fp16, la huella es reducida y cabe en GPUs consumer.
- GPU recomendadas: NVIDIA T4 (referencia medida en la model card); cualquier GPU consumer moderna es suficiente por el tamano del modelo.
- Cabe en GPU consumer: si, dado el reducido numero de parametros.
- CPU: funciona en CPU (medido en Apple M4 a fp32 con 4 hilos).
- Opciones de despliegue: el repositorio incluye el modulo `stt.py` con la clase `SpeechToText`; se instala via `pip install -r requirements.txt` y se descarga con `hf download`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: aproximadamente 2,4 s por minuto de audio en T4 (271 minutos en 11 minutos con lotes de 16); 10-15 s por minuto en CPU M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (PriMock57) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-healthcare-speech-to-text-0.6B | aproximadamente 0,6B + LoRA | fragmentos de 30 s | 6,01% | Apache-2.0 | Hugging Face |
| Qwen3-ASR-0.6B (base) | aproximadamente 0,6B | fragmentos de 30 s | 6,00% | Apache-2.0 | Hugging Face |
| Otros ASR medicos especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa solo es posible con el modelo base, ya que la informacion proporcionada no incluye datos de otros sistemas ASR especializados en dominio medico.

## Limitaciones y advertencias

- Revision humana obligatoria: para registros clinicos, las transcripciones deben revisarse antes de su uso.
- Acentos: el audio de entrenamiento es de base estadounidense; la precision en otros acentos no se ha medido por completo.
- Solo ingles: el modelo no soporta otros idiomas.
- Ambito restringido: esta disenado para consultas medico-paciente; para otros tipos de habla (conferencias, frases cortas aisladas) el modelo base es actualmente mas preciso.
- Medicamentos: aun falla aproximadamente una de cada tres menciones de farmacos; los nombres comerciales britanicos raros (Clenil, Implanon, Dioralyte) concentran la mayoria de errores por no aparecer en los datos de entrenamiento.
- Riesgo de alucinacion en la transcripcion: como todo sistema ASR, puede producir texto plausible pero incorrecto, especialmente en audio con ruido o terminos fuera de dominio.
- Datos de entrenamiento parcialmente sinteticos (Synth-DoPaCo), lo que puede introducir sesgos respecto al habla clinica real.
- La version debe fijarse explicitamente (`--revision v0.2`) para reproducibilidad, ya que cada release es un tag del repositorio.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los datos de entrenamiento (CC-BY-4.0 y CC0) en caso de redistribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-healthcare-speech-to-text-0.6B
- Modelo base Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Dataset Synth-DoPaCo: https://huggingface.co/datasets/Play-Your-Part/Synth-DoPaCo
- Dataset OSCE de Fareez et al. 2022: https://doi.org/10.6084/m9.figshare.16550013
- PriMock57 (conjunto de evaluacion): https://github.com/babylonhealth/primock57
