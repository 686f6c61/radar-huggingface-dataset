# manateelazycat/Nemotron-3-Diarization-AIPod-HF

## Resumen

Nemotron-3-Diarization-AIPod-HF es un paquete de pesos en formato GGUF (cuantización Q8_0) derivado del modelo nvidia/Nemotron-3-Diarization, publicado por el desarrollador manateelazycat. Su propósito no es la generación de texto, sino la diarización de hablantes: identificar quién habla y en qué intervalos temporales dentro de un audio, complementado con detección de actividad de voz (voice activity detection, VAD). El modelo se distribuye como parte de un paquete de despliegue mayor denominado AI Pod, orientado a dispositivos NVIDIA Jetson (en concreto, una placa Thor), con un servicio HTTP que expone endpoints de diarización.

El modelo base pertenece a la familia Nemotron de NVIDIA y está pensado para procesamiento de habla. El autor ha portado la implementación a NeMo-Speech.cpp con soporte CUDA nativo, ha empaquetado los pesos oficiales en Q8_0 y ha construido una capa de servicio con puerto de negocio 18036, verificación de integridad de pesos, aislamiento por usuario y métricas Prometheus. La relevancia actual reside en que permite ejecutar diarización de hablantes en hardware de borde (edge) sin depender de servicios en la nube, algo útil para transcripción de reuniones, podcasts y sistemas de transcripción en local.

El repositorio tiene un tamaño de 3,9 GB y los pesos en safetensors declaran 99.260.363 parámetros, lo que sitúa al modelo en la franja de ~100 millones de parámetros, coherente con un modelo acústico de diarización y no con un LLM generativo. La licencia es OpenMDW-1.1, una licencia abierta de pesos de modelo promovida por NVIDIA. El pipeline declarado en Hugging Face es voice-activity-detection.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo acústico de diarización de hablantes; implementación de inferencia NeMo-Speech.cpp con CUDA) |
| Parametros totales | 99.260.363 (~99,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | Q8_0 (GGUF); pesos safetensors del modelo base |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (Q8_0) y safetensors; repositorio de 3,9 GB |
| Pipeline declarado | voice-activity-detection |
| Modelo base | nvidia/Nemotron-3-Diarization |
| Puerto de servicio | 18036 |
| Endpoints | /ready, /v1/models, /v1/audio/diarizations, /metrics |
| Plataforma objetivo | NVIDIA Jetson (validado en placa Thor, 192.168.1.104) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un modelo de diarización de hablantes de NVIDIA dentro de la familia Nemotron, ejecutado mediante NeMo-Speech.cpp con aceleración CUDA. El recuento de parámetros (~99,3 M) es consistente con un modelo acústico especializado en tareas de segmentación y agrupación de hablantes, no con un transformer generativo de gran escala. No se especifican en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de audio y no de lenguaje.

La innovación técnica destacable de este repositorio no está en el entrenamiento, sino en el empaquetado y despliegue: cuantización Q8_0 en GGUF para reducir huella en dispositivos Jetson, verificación exacta de pesos e imágenes con doble fuente y comprobación anónima byte a byte, montaje de pesos en solo lectura, aislamiento por usuario, cancelación y reintento de trabajos, y conservación de datos por defecto. El autor documenta diez rondas de perfilado, optimización y remedición sobre la placa Thor, con informes de rendimiento y evidencias de aceptación en el propio repositorio.

## Capacidades

- Diarización de hablantes: devuelve identificadores de hablante junto con marcas de inicio y fin de cada intervención.
- Detección de actividad de voz (VAD), declarada como pipeline principal del modelo.
- Procesamiento de audio en local sobre hardware NVIDIA Jetson, sin dependencia de servicios en la nube.
- Exposición como servicio HTTP con endpoints /ready, /v1/models, /v1/audio/diarizations y /metrics.
- Métricas Prometheus para monitorización de latencia y estado del servicio.
- Gestión de trabajos con cancelación y reintento, y aislamiento por usuario.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso; no es un modelo de lenguaje.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Transcripción de reuniones con atribución de hablante: el servicio recibe un audio y devuelve segmentos con identificador de hablante y tiempos, lo que permite etiquetar automáticamente las actas por participante.
- Indexación de podcasts y entrevistas: la diarización permite separar las voces del presentador y los invitados para generar capítulos, resúmenes o búsquedas por interlocutor.
- Sistemas de subtitulado en local: al ejecutarse en Jetson, puede alimentar pipelines de subtítulos en tiempo casi real sin enviar audio a terceros, algo relevante por privacidad.
- Análisis de llamadas de atención al cliente: la separación agente/cliente y los intervalos de habla permiten calcular tiempos de respuesta y proporción de intervención.
- Investigación en ciencias sociales y lingüística: la salida temporal estructurada facilita el análisis cuantitativo de turnos de palabra en corpus de audio.
- Despliegue en entornos con conectividad limitada o requisitos de soberanía de datos: el empaquetado AI Pod está diseñado para no descargar pesos ni instalar dependencias en producción, lo que encaja en instalaciones aisladas.
- Integración en plataformas de videoconferencia autoalojadas: el endpoint /v1/audio/diarizations puede consumirse desde un servicio interno que enriquezca las grabaciones con metadatos de hablante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (DER, MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí referencia un informe de rendimiento propio con diez rondas de perfilado y remedición sobre la placa Thor, pero los valores numéricos no se incluyen en la documentación proporcionada, por lo que no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~99,3 M de parámetros en Q8_0, la huella de pesos ronda 100 MB, aunque el repositorio completo ocupa 3,9 GB (incluye artefactos de empaquetado).
- GPU recomendadas: validado en NVIDIA Jetson Thor; el autor menciona portabilidad pendiente a otra máquina (192.168.1.50) sin confirmar disponibilidad.
- ¿Cabe en GPU de consumo? Por tamaño de parámetros, sí es plausible en GPUs de consumo con suficiente memoria, pero no se documenta una validación en RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: paquete AI Pod con servicio HTTP propio (puerto 18036), NeMo-Speech.cpp con CUDA; no se documenta soporte de vLLM, llama.cpp genérico, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el autor remite a su informe de rendimiento interno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Diarization-AIPod-HF (este) | ~99,3 M | no aplica | Diarización + VAD | openmdw-1.1 | GGUF Q8_0, paquete AI Pod para Jetson |
| nvidia/Nemotron-3-Diarization (base) | no disponible | no aplica | Diarización | openmdw-1.1 | Pesos originales en Hugging Face |
| pyannote/speaker-diarization (referencia de la categoría) | no disponible en esta ficha | no aplica | Diarización | no disponible | Pesos y pipeline en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato de distribución.

## Limitaciones y advertencias

- La model card está redactada principalmente en chino e incluye instrucciones de despliegue específicas del autor; no es una model card estándar de Hugging Face.
- El modelo está validado únicamente en una placa Jetson Thor concreta (192.168.1.104); el propio autor indica que la portabilidad a otras máquinas está pendiente y no debe asumirse.
- El paquete incluye rutas absolutas y scripts de mantenimiento propios del entorno del autor; no es un artefacto genérico listo para cualquier infraestructura.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de error de diarización (DER), lo que impide evaluar su calidad objetiva.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de asignación errónea de hablantes o de segmentación incorrecta en audio con solapamiento de voces o ruido.
- Licencia OpenMDW-1.1: es una licencia abierta, pero conviene revisar sus términos antes de uso comercial, especialmente en lo relativo a atribución y redistribución de pesos derivados.
- El repositorio mezcla pesos del modelo con artefactos de empaquetado (LPK, evidencias, scripts), lo que complica su reutilización fuera del ecosistema AI Pod.
- No se documenta soporte de tool calling, agentes ni generación de texto; no debe confundirse con un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/manateelazycat/Nemotron-3-Diarization-AIPod-HF
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Informe de rendimiento (referenciado en la model card): docs/performance-report.md (dentro del repositorio)
- Contrato de benchmark (referenciado): docs/benchmark-contract.md (dentro del repositorio)
- Evidencias de aceptación (referenciadas): docs/evidence/final-lpk-acceptance.json y docs/evidence/migration-state.json (dentro del repositorio)
- Paquete LPK (referenciado): lpk/cloud.lazycat.aipod.nemotron3diar-v0.1.0.lpk (dentro del repositorio)
- Repositorio de referencia del autor (mencionado en la model card): lzc-aipod-nemotron-3.5-transcribe (ruta local del autor, sin URL pública confirmada)
