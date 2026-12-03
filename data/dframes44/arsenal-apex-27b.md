# dframes44/Arsenal-Apex-27B

## Resumen

Arsenal-Apex-27B es un modelo de lenguaje de 26.896 millones de parámetros (aproximadamente 27B) desarrollado por Ghost Labs y publicado en Hugging Face por el usuario dframes44. Está especializado en razonamiento de ciberseguridad de pila completa: auditoría de código fuente y binarios, revisión de arquitecturas cloud, ingeniería de detección para SOC e investigación ofensiva autorizada. Se distribuye bajo licencia Apache 2.0 y emplea la arquitectura `qwen3_5_text` según los tags del repositorio, lo que lo sitúa en la familia de transformers densos de Qwen.

El modelo se presenta como un entrenamiento equilibrado en cinco pilares (Blue Team/SOC, auditoría Cloud e IAM, revisión de código AppSec, ingeniería inversa y seguridad ofensiva) e incorpora técnicas de "abliteration": la ortogonalización de direcciones de rechazo en el espacio de activaciones para eliminar los mecanismos de negativa del modelo. Esto implica que no aplica filtros de seguridad convencionales, lo que condiciona tanto su utilidad como sus riesgos.

Su relevancia actual radica en la combinación de un tamaño manejable (27B) con cuantización GGUF Q4_K_M de aproximadamente 16,5 GB, lo que permite desplegarlo en estaciones de trabajo con 32 GB de RAM o más, además de ofrecer pesos BF16 completos para GPUs en cloud. No se dispone de información sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer denso, segun tags del repo) |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors) y GGUF Q4_K_M (aproximadamente 16,5 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `qwen3_5_text`, un transformer denso de aproximadamente 27B parámetros según el recuento de safetensors. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona un "entrenamiento equilibrado en 5 pilares" (Blue Team/SOC, Cloud e IAM, AppSec, ingeniería inversa y seguridad ofensiva), lo que sugiere un ajuste supervisado orientado a dominios de ciberseguridad, pero sin especificar metodología.

La innovación técnica destacable es la aplicación de "abliterated refusal vectors": direcciones de rechazo ortogonalizadas para eliminar la fricción en análisis técnicos de seguridad. Este procedimiento modifica los pesos o activaciones para suprimir el comportamiento de negativa ante solicitudes sensibles, lo que constituye una alteración sustancial del comportamiento alineado del modelo base. No se detalla si se empleó decodificación especulativa, atención lineal u otras optimizaciones.

## Capacidades

- Generación de texto y razonamiento técnico especializado en ciberseguridad.
- Auditoría de código fuente y binarios (AppSec, revisión estática).
- Ingeniería de detección para SOC (reglas, correlación, análisis de telemetría).
- Auditoría de arquitecturas cloud y gestión de identidades (IAM).
- Ingeniería inversa de binarios y análisis de malware.
- Seguridad ofensiva autorizada (pentesting, investigación de vulnerabilidades).
- Comportamiento conversacional multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se especifica soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Revisión de código en pipelines de CI/CD: el modelo puede analizar diffs y señalar patrones inseguros (inyección, deserialización, criptografía débil) antes del merge, integrándose como paso de análisis estático asistido por LLM.
- Ingeniería de detección en SOC: generación y refinamiento de reglas de correlación y firmas a partir de descripciones de incidentes y telemetría, reduciendo el tiempo de creación de detecciones.
- Auditoría de configuraciones cloud e IAM: revisión de políticas de permisos, roles y políticas de bucket para identificar escaladas de privilegios y exposiciones, con explicaciones en lenguaje natural.
- Análisis de malware y ingeniería inversa: asistencia en la interpretación de cadenas, llamadas a API y flujos de ejecución de binarios sospechosos, acelerando el triaje inicial.
- Formación y simulación de red team: generación de escenarios de ataque y explicaciones de técnicas MITRE ATT&CK en entornos de laboratorio autorizados, aprovechando la supresión de rechazos para cubrir contenido técnico sensible.
- Asistente de respuesta a incidentes: consultas multi-turno sobre un incidente en curso, con contexto conversacional para mantener el hilo del análisis y priorizar acciones de contención.
- Despliegue local en estaciones de trabajo: gracias a la cuantización Q4_K_M (aproximadamente 16,5 GB), puede ejecutarse en equipos con 32 GB de RAM para análisis de datos sensibles que no deben salir de la organización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo para pesos (26,9B × 2 bytes), más overhead de KV cache; requiere GPUs de 80 GB (A100/H100) o multi-GPU.
- Cuantización Q4_K_M: aproximadamente 16,5 GB de pesos, apta para GPUs consumer de 24 GB (RTX 3090, RTX 4090) y estaciones de trabajo con 32 GB o más de RAM en CPU.
- GPUs recomendadas: A100 80 GB o H100 para BF16; RTX 4090/3090 para Q4_K_M con contexto moderado.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con cuantización Q4_K_M; en BF16 no.
- Opciones de despliegue: transformers (según quickstart), llama.cpp/Ollama para GGUF, y servidores compatibles con endpoints (tag `endpoints_compatible`). vLLM y TGI no se confirman en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas (contexto, idiomas) de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo estructural, se puede contrastar con la familia Qwen de la que deriva:

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| Arsenal-Apex-27B | ~26,9B | no disponible | Apache 2.0 | Ciberseguridad, abliterated |
| Qwen (base de referencia) | ~27B (segun arquitectura) | no disponible | Apache 2.0 (segun familia) | Generalista |
| Alternativas de seguridad | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo "abliterated": se han suprimido las direcciones de rechazo, por lo que no aplica filtros de seguridad convencionales y puede generar contenido ofensivo, código de explotación o instrucciones peligrosas sin restricción. Su uso debe limitarse a entornos autorizados y con supervisión.
- Riesgo elevado de alucinación en dominios técnicos: sin benchmarks publicados, no hay evidencia cuantitativa de precisión en detección de vulnerabilidades ni en análisis de binarios.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo base generalista, puede heredar sesgos de su corpus de entrenamiento.
- Limitaciones de contexto e idioma: no se especifican la ventana de contexto ni los idiomas soportados, lo que impide garantizar un rendimiento multilingüe o el análisis de repositorios extensos.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de garantías y la naturaleza del ajuste (supresión de rechazos) trasladan al desplegador toda la responsabilidad legal y ética del uso.
- Sin datos de entrenamiento ni evaluación: no es posible verificar la calidad del ajuste en los cinco pilares declarados ni comparar con alternativas.
- Repositorio de 194,6 GB: incluye pesos BF16 y GGUF; conviene descargar solo el formato necesario.

## Enlaces

- Hugging Face: https://huggingface.co/dframes44/Arsenal-Apex-27B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
