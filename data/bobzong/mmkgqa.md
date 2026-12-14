# Bobzong/MMKGQA

## Resumen

MMKGQA es un conjunto de checkpoints de ajuste fino sobre Qwen2.5-VL-7B-Instruct orientado a la tarea de respuesta de preguntas sobre grafos de conocimiento multimodales (MM-KGQA) mediante un agente multiturno. Lo desarrolla el usuario Bobzong y se entrena con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo, en un entorno de 4 GPU GH200 durante 320 pasos con un máximo de 8 llamadas a herramientas por episodio.

El modelo parte de la arquitectura Qwen2.5-VL-7B-Instruct (un transformer multimodal de 7.000 millones de parámetros que procesa texto e imágenes) y añade capacidad de razonamiento agéntico multiturno para consultar grafos de conocimiento y responder preguntas que combinan información visual y estructurada. Se publican cinco ramas (step-64 a step-320), siendo step-256 el checkpoint principal recomendado por su mejor Macro F1 en el conjunto de validación valid768 (66,59 %).

Es relevante porque demuestra la aplicación de RL con GRPO a tareas de QA multimodal sobre grafos de conocimiento, un nicho poco cubierto por los modelos generalistas, y porque publica métricas de validación detalladas por dominio (MKG-G, MKG-M, ReasonVQA, FVQA 2.0) que permiten evaluar la progresión del entrenamiento. El repositorio ocupa 165,9 GB, coherente con múltiples checkpoints de un modelo de 7B en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL-7B-Instruct) con ajuste GRPO para agente multiturno |
| Parametros totales | 7.000 millones (heredados del modelo base Qwen2.5-VL-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato estándar de Transformers; inferido del uso de `from_pretrained`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje de 7B parámetros. Sobre esta base se aplica un ajuste fino con GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo que optimiza políticas mediante comparación de grupos de respuestas. El entrenamiento se ejecutó en un job de Slurm (3939132) sobre 4 GPU GH200 durante 320 pasos, con un límite de `max_calls=8` llamadas a herramientas por episodio y el conjunto de datos `mixed_v2/train_a`.

La innovación principal es el enfoque agéntico multiturno: el modelo aprende a interaccionar con un grafo de conocimiento multimodal mediante llamadas a herramientas, razonando en varios pasos antes de emitir una respuesta final. Se publican cinco checkpoints intermedios (step-64, step-128, step-192, step-256 y step-320) que muestran una progresión monotónica en la mayoría de métricas de validación, con step-256 como mejor checkpoint por Macro F1 de benchmark (60,97 %) y Macro F1 de dominio (66,59 %). No se detalla la composición exacta del dataset de entrenamiento ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Respuesta de preguntas sobre grafos de conocimiento multimodales (MM-KGQA), combinando información visual y estructurada.
- Razonamiento agéntico multiturno con hasta 8 llamadas a herramientas por episodio.
- Procesamiento multimodal de texto e imágenes (heredado de Qwen2.5-VL-7B-Instruct).
- Generación de respuestas con formato estructurado (tasa de formato del 99,9-100 % en validación).
- Recuperación de evidencia en grafos de conocimiento (Recall@5 de hasta 52,92 % en step-320).
- Razonamiento visual y respuesta a preguntas visuales (evaluado en ReasonVQA y FVQA 2.0).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: implícito en el diseño agéntico multiturno, aunque no se detalla la interfaz exacta.

## Casos de uso

- Respuesta a preguntas sobre grafos de conocimiento empresariales: el modelo puede consultar entidades y relaciones en un KG multimodal para responder consultas complejas que requieren múltiples saltos, gracias a su entrenamiento específico en MM-KGQA con hasta 8 llamadas a herramientas.
- Asistentes de búsqueda visual aumentada: en aplicaciones donde el usuario aporta una imagen y pregunta por información estructurada asociada (productos, lugares, entidades), el modelo combina el análisis visual con la consulta al grafo.
- Sistemas de QA sobre documentación técnica con imágenes: integración en pipelines de soporte donde las preguntas requieren localizar figuras, diagramas o tablas y cruzarlas con una base de conocimiento estructurada.
- Evaluación de razonamiento multimodal en investigación: el checkpoint step-256 sirve como referencia reproducible para estudiar el efecto de GRPO en tareas de QA multimodal sobre grafos, con métricas por dominio publicadas.
- Automatización de consultas sobre bases de conocimiento científicas: el modelo puede formular consultas iterativas a un KG para responder preguntas de dominio (evaluado en ReasonVQA y FVQA 2.0), útil en flujos de revisión bibliográfica asistida.
- Prototipado de agentes multimodales con tool calling: al estar basado en Qwen2.5-VL-7B-Instruct, se integra con el ecosistema Transformers y puede servir como punto de partida para agentes que combinen visión y consulta a APIs estructuradas.
- Generación de respuestas con trazabilidad de evidencia: el Recall@5 de hasta 52,92 % permite recuperar pasajes del grafo que respaldan la respuesta, útil en escenarios donde se requiere justificar la respuesta con fuentes.

## Benchmarks y rendimiento

Resultados de validación en el conjunto `valid768` publicados en la model card:

| Rama | Paso | Macro F1 | Bench Macro F1 | MKG-G F1 | MKG-M F1 (M\|mm) | ReasonVQA F1 | FVQA 2.0 F1 | Recall@5 | Formato |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| step-64 | 64 | 54,77 % | 50,94 % | 78,40 % | 54,15 % | 36,63 % | 49,91 % | 38,49 % | 100,0 % |
| step-128 | 128 | 61,52 % | 56,87 % | 84,00 % | 66,94 % | 40,75 % | 54,39 % | 48,78 % | 100,0 % |
| step-192 | 192 | 64,05 % | 58,92 % | 84,82 % | 74,04 % (84,98 %) | 42,13 % | 55,21 % | 50,32 % | 99,7 % |
| step-256 (recomendado) | 256 | 66,59 % | 60,97 % | 86,16 % | 80,73 % (87,70 %) | 41,10 % | 58,37 % | 52,20 % | 99,9 % |
| step-320 | 320 | 66,15 % | 60,84 % | 86,66 % | 77,46 % (83,07 %) | 41,55 % | 58,92 % | 52,92 % | 100,0 % |

No se han publicado resultados de benchmarks en la información disponible más allá de los datos de validación anteriores. No hay comparación con modelos externos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del modelo base Qwen2.5-VL-7B-Instruct, en precisión fp16 se requieren aproximadamente 15-16 GB de VRAM, y en cuantización de 4 bits alrededor de 5-6 GB, aunque estos valores no están confirmados para estos checkpoints.
- GPU recomendadas: no disponible en la información proporcionada. El entrenamiento se realizó en 4 GPU GH200, lo que indica que la inferencia puede ejecutarse en GPU de gama alta como A100, H100 o GH200.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; por el tamaño del modelo base (7B), es plausible su ejecución en RTX 4090 (24 GB) en fp16 o en GPU con 8-12 GB mediante cuantización, pero no está confirmado.
- Opciones de despliegue: Transformers con `Qwen2_5_VLForConditionalGeneration` y `AutoProcessor` (según el ejemplo de la model card). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están mencionadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo se basa en Qwen2.5-VL-7B-Instruct, por lo que comparte arquitectura y tamaño con este, pero no se han publicado métricas comparativas frente a otros modelos de MM-KGQA en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MMKGQA (step-256) | 7B | no disponible | Macro F1 66,59 % en valid768 | no disponible | Hugging Face (Bobzong/MMKGQA) |
| Qwen2.5-VL-7B-Instruct (base) | 7B | no disponible | no disponible en esta ficha | no disponible | Hugging Face (Qwen/Qwen2.5-VL-7B-Instruct) |
| Alternativas MM-KGQA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el modelo base Qwen2.5-VL-7B-Instruct, es probable que arrastre sesgos de este, pero no se documentan.
- Riesgo de alucinación: no se documenta explícitamente; el enfoque agéntico con recuperación (Recall@5 de hasta 52,92 %) mitiga parcialmente este riesgo, pero el Recall@5 no es completo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles. Las métricas de validación son específicas de la tarea MM-KGQA y no garantizan rendimiento general.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si se permite uso comercial. Es un caveat importante para producción.
- El checkpoint recomendado es step-256; usar otras ramas puede degradar el rendimiento en Macro F1 de benchmark.
- El repositorio ocupa 165,9 GB, lo que implica un coste de almacenamiento y descarga elevado.
- La tasa de formato del 99,7-100 % indica que en algunos casos el modelo puede no emitir la respuesta en el formato esperado.
- No se documentan requisitos de hardware ni opciones de cuantización, lo que dificulta planificar despliegues en producción.
- El modelo está especializado en MM-KGQA; su rendimiento fuera de ese dominio no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/Bobzong/MMKGQA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
