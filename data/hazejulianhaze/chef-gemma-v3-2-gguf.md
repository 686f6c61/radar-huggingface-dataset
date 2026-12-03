# hazejulianhaze/chef-gemma-v3.2-GGUF

## Resumen

Chef Gemma V3.2 es un ajuste fino (fine-tune) del modelo multimodal Google Gemma 4 26B-A4B-IT, un transformer con arquitectura Mixture-of-Experts (MoE) de 25.233.142.046 parámetros totales. Lo desarrolla el usuario hazejulianhaze y está especializado en el procesamiento determinista de recetarios y libros de cocina. Se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_S, aproximadamente 14 GB) para su uso local con Ollama, y está pensado como motor de inferencia de la aplicación de código abierto Beebo: Culinary Library.

El modelo no es un asistente culinario conversacional genérico: está entrenado para ejecutar cuatro tareas estructuradas con etiquetas explícitas (segmentación de ventanas multipágina de recetas, categorización según una taxonomía culinaria de tres listas de verificación, compilación de fichas estructuradas de 14 claves y auditoría de calidad "Second Look"). Esto lo convierte en una pieza de un pipeline de ingesta de documentos, no en un chatbot.

Su relevancia actual reside en que demuestra un patrón de especialización vertical sobre un MoE grande: en lugar de competir en benchmarks generales, optimiza una tarea de extracción de información con formato fijo y la empaqueta en un GGUF que cabe en GPUs de consumo. La licencia Apache 2.0 y la integración directa con Ollama facilitan su adopción, aunque la información publicada sobre el proceso de entrenamiento es muy escasa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivada de google/gemma-4-26b-a4b-it |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~4B activos, sin confirmar en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S (única publicada en el repo, ~14 GB); uso de imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con Ollama) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B-IT de Google, un transformer con capas Mixture-of-Experts: de los 25.233 millones de parámetros totales solo se activa un subconjunto por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El fine-tune de hazejulianhaze se ha realizado sobre la variante instruida (IT) y se distribuye únicamente como GGUF Q4_K_S generado con imatrix, lo que indica una cuantización calibrada con matriz de importancia para preservar las capas más sensibles.

El entrenamiento está orientado a cuatro tareas con marcadores de tarea explícitos: `[TASK: SEGMENT_WINDOW]` para segmentar ventanas solapadas de recetas a través de varias páginas, `[TASK: CATEGORIZE_BATCH]` para clasificar según una taxonomía de tres listas de verificación, `[TASK: STRUCTURE_CARD_OMNI]` para compilar fichas estructuradas de 14 claves y `[TASK: SECOND_LOOK_JUDGE]` para auditar la calidad de las salidas. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO. Tampoco hay información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de la propia arquitectura MoE heredada del modelo base.

## Capacidades

- Procesamiento determinista de recetarios: segmentación de recetas que ocupan varias páginas mediante ventanas solapadas (`[TASK: SEGMENT_WINDOW]`).
- Clasificación culinaria estructurada según una taxonomía de tres listas de verificación (`[TASK: CATEGORIZE_BATCH]`).
- Extracción y estructuración de fichas de receta con 14 claves fijas (`[TASK: STRUCTURE_CARD_OMNI]`).
- Auditoría de calidad de las salidas generadas mediante un juez interno (`[TASK: SECOND_LOOK_JUDGE]`).
- Conversación: el tag del repo incluye `conversational`, aunque la model card no detalla el comportamiento conversacional general.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas como tales; el pipeline de cuatro tareas actúa como flujo por etapas.
- Capacidades multilingües: no disponible.
- Capacidades de visión: no disponible, pese a que el modelo base es una variante IT de Gemma 4.

## Casos de uso

- Digitalización de recetarios impresos: el modelo segmenta páginas escaneadas en recetas individuales mediante ventanas solapadas, resolviendo el problema de recetas que continúan en la página siguiente.
- Construcción de una base de datos culinaria estructurada: con `[TASK: STRUCTURE_CARD_OMNI]` genera fichas de 14 claves (ingredientes, pasos, tiempos, etc.) listas para insertar en una base de datos relacional o un índice de búsqueda.
- Catalogación automática de fondos editoriales de cocina: la tarea `[TASK: CATEGORIZE_BATCH]` permite etiquetar lotes de recetas según la taxonomía de tres listas de verificación, útil para bibliotecas y editoriales.
- Control de calidad en pipelines de extracción: `[TASK: SECOND_LOOK_JUDGE]` actúa como paso de auditoría que detecta fichas mal estructuradas antes de publicarlas, reduciendo la revisión manual.
- Despliegue local en la aplicación Beebo: el GGUF Q4_K_S (~14 GB) se ejecuta con Ollama en una estación de trabajo con GPU de consumo, sin enviar recetarios a servicios en la nube, lo que es relevante para material con derechos de autor.
- Prototipado de asistentes culinarios especializados: al ser un fine-tune sobre un MoE de 26B con licencia Apache 2.0, sirve como base para experimentar con prompts de tarea y evaluar la calidad de extracción antes de escalar a infraestructura mayor.
- Investigación sobre especialización vertical de MoE: permite estudiar cómo un fine-tune de tarea fija sobre un MoE grande se comporta tras cuantización agresiva (Q4_K_S) en términos de fidelidad de formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14 GB con la cuantización Q4_K_S publicada (según la model card), más overhead de contexto KV.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en GPUs con 16 GB o más de VRAM; para el modelo base sin cuantizar se requeriría hardware de gama alta (A100/H100) o mayor.
- ¿Cabe en GPU de consumo? Sí, en teoría, en tarjetas con al menos 16 GB (por ejemplo, RTX 4080/4090 o equivalentes), aunque el autor no lo confirma explícitamente.
- Opciones de despliegue: Ollama (soporte oficial vía `ollama pull hf.co/hazejulianhaze/chef-gemma-v3.2-GGUF`); al ser GGUF, también es compatible con llama.cpp y otros runners GGUF, aunque no se documentan en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Chef Gemma V3.2 (este) | 25,2B totales (MoE) | no disponible | GGUF Q4_K_S | Apache 2.0 | Fine-tune culinario de tarea fija |
| google/gemma-4-26b-a4b-it (base) | 25,2B totales (MoE) | no disponible | safetensors y otros | Gemma (términos de Google) | Modelo general instruido |
| Alternativas culinarias de código abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros fine-tunes culinarios comparables ni de resultados de benchmarks que permitan una comparación cuantitativa con el modelo base.

## Limitaciones y advertencias

- Información de entrenamiento ausente: no se documentan dataset, número de tokens, método de alineación ni evaluación, lo que impide auditar la calidad del fine-tune.
- Especialización estrecha: el modelo está entrenado para cuatro tareas con marcadores explícitos; su rendimiento fuera de ese formato (conversación libre, otras lenguas, otras tareas) es incierto.
- Idiomas no declarados: no hay garantía de comportamiento correcto en castellano u otros idiomas distintos del usado en el entrenamiento.
- Riesgo de alucinación en la extracción: al compilar fichas estructuradas puede inventar ingredientes, cantidades o pasos ausentes en el texto original; la tarea `[TASK: SECOND_LOOK_JUDGE]` mitiga pero no elimina este riesgo.
- Cuantización única: solo se publica Q4_K_S, por lo que no es posible elegir entre mayor fidelidad (Q8, FP16) o menor huella (Q2/Q3) desde este repo.
- Licencia: el repo declara Apache 2.0, pero al derivar de Gemma 4 conviene verificar que los términos de uso del modelo base de Google no impongan restricciones adicionales al uso comercial.
- Autoría individual y escasa tracción: 793 descargas y 1 like en el momento de la consulta; no hay evidencia de validación por terceros.
- Fecha de creación futura en los metadatos (2026-11-30): conviene tratar las fechas del repo con cautela al citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hazejulianhaze/chef-gemma-v3.2-GGUF
- Aplicación Beebo: Culinary Library (GitHub): https://github.com/hazejulianhaze/beebo-culinary-library
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
