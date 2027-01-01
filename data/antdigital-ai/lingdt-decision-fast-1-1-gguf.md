# antdigital-ai/LingDT-Decision-Fast-1.1-GGUF

## Resumen

LingDT-Decision-Fast-1.1-GGUF es la edición cuantizada en formato GGUF del modelo de decisión no autorregresivo LingDT-Decision-Fast-1.1, desarrollado por Ant Digital (antdigital-ai). Está construido sobre el backbone Ling-3.0-Tiny (familia Ling-3.0 de inclusionAI) y se orienta a tareas de predicción estructurada en lugar de generación de texto libre: elección única (single-choice), elección múltiple (multi-choice), extracción de spans (Extract), puntuación (Score), juicio binario (Noul) y enrutado de agentes.

El modelo combina una arquitectura Mixture-of-Experts con decodificación no autorregresiva: los cabezales de tarea de LingDT decodifican directamente las respuestas sobre el estado producido por el backbone, sin generar tokens secuencialmente. Con 7.894.967.459 parámetros totales y aproximadamente 1.300 millones activos, ofrece una ventana de contexto de 64K tokens y licencia Apache 2.0, lo que lo hace apto para uso comercial.

Su relevancia actual radica en que cubre un nicho poco servido: modelos de decisión estructural con soporte nativo de multi-choice y extracción de campos, pensados para routing de agentes y extracción de información en pipelines de producción, con variantes GGUF (BF16, Q8_0, Q5_K_M, Q4_K_M) que permiten despliegue local tanto en GPU como en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts no autorregresiva sobre backbone Ling-3.0-Tiny (transformer) |
| Parametros totales | 7.894.967.459 (~7,9B) |
| Parametros activos | ~1,3B |
| Longitud de contexto | 64K tokens |
| Tipos de cuantizacion | BF16 (sin cuantizar), Q8_0, Q5_K_M, Q4_K_M (formato GGUF) |
| Idiomas soportados | Inglés (en) y chino (zh); árabe (ar) aparece en los tags del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 70,7 GB en total con todas las variantes y archivos de soporte) |

## Arquitectura y entrenamiento

El modelo se apoya en el backbone Ling-3.0-Tiny, con arquitectura Mixture-of-Experts de ~7,9B parámetros totales y ~1,3B activos. Sobre ese backbone, LingDT añade cabezales de tarea que operan de forma no autorregresiva: en lugar de generar texto token a token, el modelo produce directamente decisiones estructuradas (claves seleccionadas, spans extraídos, puntuaciones) condicionadas por el estado y por las preguntas definidas en el prompt estructurado. La decodificación se realiza mediante el binario `lingdt-multi` incluido en el repositorio, que ejecuta el backbone con un backend llama.cpp empaquetado y decodifica los cabezales de LingDT; `llama-cli` estándar no puede ejecutar estas tareas.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Sí documenta una evaluación comparativa en la que el modelo base ZeroToN obtiene SetEM (Micro / MN Macro / Dom-Macro) de 65,23% / 52,90% / 53,81% y queda primero en las seis métricas de calidad evaluadas frente a 13 modelos y 14 configuraciones de inferencia. El informe técnico asociado está en arXiv (2612.26357).

## Capacidades

- Decisión estructurada no autorregresiva: single-choice, multi-choice, extracción de spans (slot filling), puntuación (Score) y juicio binario (Noul).
- Multi-label classification y multi-choice nativos, con selección de un conjunto de claves a partir de criterios descritos en el prompt.
- Extracción de información estructurada: agrupación de spans de texto por campo, con límite configurable de spans por slot (`max_spans_per_slot`).
- Enrutado de agentes (agent routing): clasificación de intenciones y selección de herramientas o servicios a partir de texto libre.
- Soporte multilingüe en inglés y chino, con árabe mencionado en los tags del Hub.
- Entrada basada en JSON con campos `state` (texto fuente) y `questions` (tipo de tarea, instrucciones y criterios), pensada para integrarse en pipelines.
- Compatibilidad con endpoints del Hub (`endpoints_compatible` en los tags).
- Sin capacidad de generación de texto libre, visión, audio ni tool calling conversacional: el modelo devuelve decisiones, no respuestas generativas.

## Casos de uso

- Enrutado de agentes en plataformas de automatización: dado un mensaje de usuario, el modelo clasifica la intención con la tarea `multi` y selecciona los servicios aplicables (por ejemplo, reserva de tren y hotel) en una sola pasada no autorregresiva, lo que reduce latencia frente a un LLM generativo.
- Extracción de información en documentos: con la tarea `slot`, se extraen campos como destino, fecha o importe de correos y formularios, agrupando los spans por campo y limitando el número de extracciones por slot.
- Clasificación multi-etiqueta de tickets de soporte: asignación de categorías y prioridades simultáneas mediante `multi`, útil en bandejas de entrada con volumen alto donde se requiere consistencia y baja latencia.
- Filtrado y moderación binaria: la tarea `Noul` permite juicios sí/no sobre contenido (por ejemplo, detección de solicitudes fuera de política) sin generar texto explicativo.
- Puntuación y ranking de candidatos: la tarea `Score` permite valorar opciones (resultados de búsqueda, respuestas candidatas, productos) y ordenarlas en pipelines de recuperación.
- Evaluación automática de respuestas en pipelines de datos: comparar una respuesta candidata contra criterios definidos y emitir una decisión estructurada para filtrar datasets de entrenamiento.
- Despliegue en entornos con CPU: las variantes GGUF Q4_K_M y Q5_K_M con el script `decide_cpu.py` permiten ejecutar las tareas de decisión en hosts Linux sin GPU, para procesos por lotes de extracción o clasificación.

## Benchmarks y rendimiento

Resultados de cuantización publicados en la model card (medias por familia de tarea):

| Version | Single-choice (15 benchmarks) | Multi-choice (13 benchmarks) | Extract (10 benchmarks) |
|---|---|---|---|
| FP8 | 85,36 | 71,52 | 68,97 |
| INT8 | 85,55 | 71,37 | 68,76 |
| INT4 | 85,19 | 71,45 | 68,10 |
| GGUF BF16 | 85,45 | 71,64 | 69,33 |
| GGUF Q8_0 | 85,40 | 71,71 | 69,31 |
| GGUF Q5_K_M | 85,21 | 71,52 | 68,62 |
| GGUF Q4_K_M | 84,85 | 71,38 | 68,35 |

Otros datos de rendimiento del modelo base:

| Metrica | Resultado |
|---|---|
| ZeroToN SetEM Micro | 65,23% |
| ZeroToN SetEM MN Macro | 52,90% |
| ZeroToN SetEM Dom-Macro | 53,81% |
| Multi-choice SetEM medio (13 benchmarks) | 71,39% (primero entre 24 modelos, +25,77 pp) |
| Extract Typed F1 macro (10 benchmarks) | 68,92% |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otras métricas de generación, ya que el modelo no es generativo. La model card indica que ZeroToN quedó primero en las seis métricas de calidad frente a 13 modelos y 14 configuraciones de inferencia, pero no detalla los modelos comparados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la model card. Como referencia por tamaño de archivo, BF16 de ~7,9B parámetros ronda los 16 GB; Q8_0 ronda los 8 GB; Q5_K_M y Q4_K_M se sitúan entre 5 y 6 GB aproximadamente, más overhead del backend llama.cpp.
- GPU recomendadas: la guía de inicio rápido se ha validado en Linux x86-64, Python 3.12, CUDA 12.9 y GPU NVIDIA Hopper (H100/H200). No se documentan pruebas en A100, RTX 4090 ni otras GPU.
- GPU de consumo: no hay confirmación oficial, pero por tamaño de pesos las variantes Q4_K_M y Q5_K_M son candidatas razonables para GPU de consumo con 8 GB o más de VRAM; el soporte no está verificado en la documentación.
- CPU: soportado oficialmente en hosts Linux mediante `decide_cpu.py` con dependencias de PyTorch CPU y la variante Q4_K_M.
- Opciones de despliegue: backend llama.cpp empaquetado con el binario `lingdt-multi`; la guía de inferencia (USAGE.md) cubre despliegue local con vLLM o SGLang. `llama-cli` estándar no ejecuta las tareas de decisión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.1-GGUF | ~7,9B totales, ~1,3B activos (MoE) | 64K | Decisión estructurada no autorregresiva (multi-choice, extracción, scoring) | Apache 2.0 | GGUF en Hugging Face; base en formato original |
| Ling-3.0-Tiny (inclusionAI) | No disponible | No disponible | Backbone generativo sobre el que se construye LingDT | No disponible | Hugging Face |
| Alternativas de clasificación/extracción con LLM generativos (p. ej., modelos instruct de 7-8B) | ~7-8B | Variable | Generación autorregresiva con prompt para clasificar o extraer | Variable | Amplia |

No se dispone de una comparativa directa publicada con modelos concretos de la misma categoría (modelos de decisión estructurada); la model card solo indica que ZeroToN superó a 13 modelos en 14 configuraciones de inferencia sin nombrarlos.

## Limitaciones y advertencias

- El modelo no genera texto libre: no sirve para tareas conversacionales ni de redacción; devuelve decisiones estructuradas.
- `llama-cli` estándar no puede ejecutar las tareas: es obligatorio usar el binario `lingdt-multi` y mantener los cabezales de tarea y la estructura de directorios del repositorio.
- El presupuesto de tokens incluye el texto fuente, las instrucciones, las opciones o descripciones de campos y los tokens especiales; entradas largas con muchas opciones pueden agotar el contexto de 64K.
- Idiomas documentados: inglés y chino (árabe en tags); no hay evaluación publicada en castellano.
- Riesgo de alucinación en la extracción de spans: al tratarse de extracción sobre el texto fuente el riesgo es menor que en generación, pero no hay datos publicados sobre tasas de error por dominio.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- La cuantización Q4_K_M reduce ligeramente las métricas (84,85 / 71,38 / 68,35 frente a 85,45 / 71,64 / 69,33 en BF16); para máxima calidad usar BF16 o Q8_0.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del backbone Ling-3.0-Tiny, cuya licencia no está detallada en la información disponible.
- El repositorio ocupa 70,7 GB por incluir todas las variantes; descargar solo el GGUF necesario y los archivos de soporte.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1-GGUF
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Backbone Ling-3.0-Tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- ModelScope (colección): https://www.modelscope.cn/collections/antdigital/LingDT-Decision-Fast-11
- Repositorio ZeroToN: https://github.com/antdigital-ai/ZeroToN
- Informe técnico (arXiv): https://arxiv.org/abs/2612.26357
- Guía de inferencia: ./USAGE.md (en el repositorio del modelo)
