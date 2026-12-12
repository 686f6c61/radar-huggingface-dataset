# Framewise/BhashaLID

## Resumen

BhashaLID es un modelo de identificacion de idioma hablado (spoken language identification, LID) desarrollado por Framewise AI, disenado especificamente para distinguir entre 23 idiomas de la India. El modelo resuelve el problema de determinar automaticamente en que idioma se esta hablando a partir de una muestra de audio, una tarea critica para sistemas de atencion al cliente, enrutamiento de llamadas y pipelines de transcripcion multilingue en el subcontinente indio, donde la mezcla de lenguas es habitual.

El modelo se distribuye como un clasificador de audio basado en arquitectura Conformer, con 115,7 millones de parametros totales. Framewise lo empaqueta en multiples formatos: pesos nativos de Transformers/PyTorch en safetensors, exportaciones ONNX (fp32 e int8 para CPU movil, y variantes para NPU/NNAPI), un checkpoint NeMo y dependencias de VAD (Silero) para el servicio. Esta variedad de backends lo hace apto tanto para despliegue en servidor como en dispositivos moviles.

La relevancia actual del modelo radica en su enfoque practico: no es un modelo generativo, sino un clasificador especializado y ligero (apenas 116 M de parametros) que puede ejecutarse en CPU movil con cuantizacion int8. Cubre idiomas frecuentemente infrarrepresentados en modelos multilingues generales, como bodo, dogri, konkani, maithili, manipuri, santali y sindhi, ademas de los mayoritarios hindi, bengali, tamil, telugu, etc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (clasificador de audio) |
| Parametros totales | 115.685.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; el modelo card menciona clips de varios segundos como mas fiables) |
| Tipos de cuantizacion | fp32, int8 (ONNX); pesos safetensors sin cuantizar |
| Idiomas soportados | 23 idiomas de la India: assamese, bengali, bodo, dogri, english, gujarati, hindi, kannada, kashmiri, konkani, maithili, malayalam, manipuri, marathi, nepali, odia, punjabi, sanskrit, santali, sindhi, tamil, telugu, urdu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (fp32, int8, NPU/NNAPI), NeMo (.nemo) |

## Arquitectura y entrenamiento

BhashaLID emplea una arquitectura Conformer, que combina capas de atencion (transformer) con convoluciones, un diseno habitual en tareas de reconocimiento de voz por su capacidad de capturar dependencias locales y globales en la senal acustica. El modelo actua como clasificador de audio: recibe una entrada de audio a 16 kHz mono y produce logits sobre las 23 etiquetas de idioma. La implementacion se expone mediante `AutoModelForAudioClassification` de Transformers con `trust_remote_code=True`, lo que indica que incluye codigo de modelado propio (`modeling_bhashalid.py`, `configuration_bhashalid.py`).

No se dispone de informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado mas alla del entrenamiento de clasificacion. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El modelo card unicamente indica que los clips cortos son menos fiables que el habla de varios segundos, lo que sugiere que el entrenamiento se realizo con segmentos de audio de duracion suficiente para contener evidencia linguistica.

## Capacidades

- Identificacion de idioma hablado entre 23 lenguas de la India a partir de audio a 16 kHz mono.
- Clasificacion de audio con salida de 23 clases (logits por idioma).
- Despliegue multiplataforma: PyTorch/Transformers, ONNX (CPU y NPU/NNAPI movil), NeMo y Triton.
- Integracion con deteccion de actividad de voz (Silero VAD) como dependencia de servicio.
- Ejecucion en CPU movil mediante cuantizacion int8.
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas a los 23 idiomas listados; no cubre idiomas fuera de ese conjunto.

## Casos de uso

- Enrutamiento de llamadas en centros de atencion al cliente: el modelo identifica el idioma del interlocutor en los primeros segundos de la llamada y dirige la misma al agente o cola correspondiente. Su ligereza (116 M de parametros) permite ejecutarlo en tiempo real junto al VAD de Silero.
- Preprocesado en pipelines de transcripcion (ASR): antes de invocar un modelo de reconocimiento de voz, BhashaLID determina el idioma para seleccionar el modelo ASR adecuado, evitando cargar todos los modelos simultaneamente.
- Analitica de contact center multilingue: clasificar grandes volumenes de grabaciones por idioma para segmentar audios, generar estadisticas de demanda linguistica y priorizar la cobertura de idiomas en la plantilla.
- Despliegue en dispositivos moviles: con las exportaciones ONNX int8 y NPU/NNAPI, el modelo puede ejecutarse en telefono sin conexion para aplicaciones de accesibilidad o asistentes locales que necesiten saber el idioma del usuario.
- Moderacion y cumplimiento en plataformas de contenido: detectar el idioma de audios subidos por usuarios para aplicar politicas de moderacion o requisitos regulatorios por region linguistica.
- Sistemas de traduccion voz a voz: como primer eslabon de una cadena ASR -> traduccion -> TTS, el LID permite seleccionar el par de idiomas correcto sin intervencion del usuario.
- Investigacion linguistica y creacion de corpus: etiquetar automaticamente grabaciones de campo por idioma para construir datasets anotados de lenguas minoritarias como santali, bodo o dogri.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 115,7 M de parametros, los pesos en fp32 ocupan aproximadamente 0,46 GB; en int8, unos 0,12 GB. La VRAM real depende del tamano de lote y de la duracion del audio, pero es inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja (GTX 1650, T4) pueden ejecutarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime (CPU y NPU/NNAPI), NeMo, Triton (grafo ONNX), y despliegue movil mediante los binarios ONNX incluidos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano del modelo y la ventana de audio requerida (varios segundos), se espera una latencia baja en CPU movil con int8, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BhashaLID (Framewise) | 115,7 M | clips de varios segundos (no especificado) | 23 idiomas de la India | Apache-2.0 | safetensors, ONNX, NeMo |
| Modelos LID genericos (p. ej. VoxLingua107-based) | variable (no disponible) | no disponible | decenas de idiomas, cobertura india parcial | variable | variable |
| Whisper (deteccion de idioma integrada) | 39 M - 1,55 B | 30 s | ~99 idiomas | MIT | safetensors, GGUF |
| MMS-LID (Meta) | no disponible | no disponible | > 1000 idiomas | CC-BY-NC | safetensors |

Nota: los datos de los modelos comparables no provienen de la informacion proporcionada y pueden requerir verificacion. BhashaLID se distingue por su especializacion en lenguas indias minoritarias y por ofrecer exportaciones moviles (int8, NPU) listas para produccion, algo que los modelos LID genericos no suelen incluir.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse presumiblemente con datos de habla india, el rendimiento puede degradarse con acentos no indios o con habla code-switching (mezcla de idiomas en una misma frase).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea, especialmente con clips cortos, que el propio autor advierte como menos fiables.
- Limitaciones de contexto o idioma: solo cubre 23 idiomas; no detecta idiomas fuera de esa lista. El audio debe ser 16 kHz mono; otras frecuencias requieren remuestreo previo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse los avisos de terceros (`THIRD_PARTY_NOTICES.md`), en particular la licencia de Silero VAD incluida como dependencia.
- Caveats para produccion: el modelo card no reporta metricas de precision, recall ni F1 por idioma, por lo que es necesario evaluar el rendimiento en el dominio concreto antes de desplegarlo. La dependencia de `trust_remote_code=True` implica ejecutar codigo del autor, lo que debe auditarse en entornos de seguridad estricta. El repo incluye multiples binarios (4,5 GB en total), por lo que conviene descargar solo el backend necesario mediante los scripts del repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/Framewise/BhashaLID
- GitHub (serving, SDKs, Triton/mobile kits, tests y docs): https://github.com/Framewise-AI/BhashaLID
- Model card y layout del repositorio: https://huggingface.co/Framewise/BhashaLID#repository-layout
- Silero VAD (dependencia de servicio): incluido en el repositorio bajo `vad/silero_vad_*.onnx`
