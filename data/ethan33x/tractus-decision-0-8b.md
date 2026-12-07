# Ethan33X/Tractus-decision-0.8B

## Resumen

Tractus-decision-0.8B es un modelo de decisión de un solo paso (single-pass) de 1.006 millones de parámetros, desarrollado por Ethan33X y post-entrenado a partir de Qwen/Qwen3.5-0.8B-Base. Su funcionamiento consiste en recibir un estado de entrada (texto, JSON estructurado o contexto multimodal) junto con un conjunto de opciones candidatas y devolver probabilidades calibradas para cada opción en un único forward pass, sin generar tokens. Esto lo sitúa en la categoría de modelos de "sistema uno": rápidos, deterministas y orientados a la clasificación y el enrutamiento.

El modelo se presenta como la variante pequeña de la familia Tractus, descrita en el paper arXiv:2611.40633, que propone modelos de decisión de doble modo con deliberación guiada por temperatura. Frente a los modelos generativos que razonan paso a paso, Tractus-decision apuesta por resolver la decisión directamente en el prefill, lo que reduce drásticamente la latencia y elimina los fallos de parseo asociados a la decodificación libre.

Su relevancia actual radica en el nicho que ocupa: tareas de clasificación, calibración y routing donde no se necesita texto generado, sino una distribución de probabilidad sobre opciones. Con 463 descargas y licencia modified-mit, es un modelo de investigación con soporte declarado únicamente para inglés y un conjunto de benchmarks propio definido por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.006.672.704 (≈1,0B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el paper de la familia menciona 262.144 tokens para el flagship 9B, no confirmado para 0.8B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; repo de 2,0 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | modified-mit (licencia "other" con nombre modified-mit) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5 en su variante de texto (tag `qwen3_5_text`), un transformer decoder-only, y se post-entrena mediante fine-tuning supervisado sobre el modelo base Qwen/Qwen3.5-0.8B-Base. La innovación principal no está en la arquitectura sino en el régimen de inferencia: el modelo está diseñado para operar en modo "decisión" por debajo de 4B parámetros, devolviendo probabilidades sobre opciones candidatas en un único forward pass con 0 tokens generados. La model card menciona además un modo "dual" con deliberación (System 2, `max_new_tokens=8192`) y un mecanismo de calibración denominado Thermostasis, con escalado de temperatura opcional mediante validación cruzada out-of-fold.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí referencia un dataset propio de evaluación, Ethan33X/tractus-decision-index-0.3, y describe etiquetas de decisión tipadas (typed-decisions) y capacidades multimodales, aunque los detalles de cómo se incorporan las modalidades de imagen no están especificados en la información disponible.

## Capacidades

- Clasificación y decisión de un solo paso: devuelve probabilidades calibradas sobre un conjunto de opciones candidatas sin generar texto.
- Razonamiento causal: evaluado en el benchmark JevBench 231 con una precisión global del 72,73% en modo single-pass.
- Routing y enrutamiento: pensado para decidir a qué modelo, herramienta o rama derivar una consulta (tags `routing`).
- Calibración de confianza: incorpora el mecanismo Thermostasis y métricas de error de calibración (ECE) en su evaluación.
- Soporte multimodal declarado en los tags (`multimodal`), aunque sin detalles técnicos disponibles en la información proporcionada.
- Manejo de entradas estructuradas: JSON y tablas, según la descripción de la model card.
- Capacidades conversacionales (tag `conversational`) y compatibilidad con endpoints (`endpoints_compatible`).
- Idioma: únicamente inglés declarado.

## Casos de uso

- Enrutamiento de consultas en sistemas multi-modelo: dado un prompt de usuario, el modelo devuelve la probabilidad de cada ruta candidata (modelo pequeño, modelo grande, herramienta externa) en un único forward pass, lo que permite decidir en milisegundos sin coste de decodificación.
- Clasificación de tickets de soporte: con entradas de texto estructurado, asigna probabilidades calibradas a categorías de incidencia, aprovechando la calibración para fijar umbrales de escalado a agentes humanos.
- Moderación y filtrado de contenido: clasificación binaria o multiclase de mensajes con probabilidades interpretables, útil para pipelines que necesitan umbrales auditables.
- Decisión sobre invocación de herramientas (function calling routing): el modelo puede decidir si una consulta requiere llamar a una API y cuál, sustituyendo a un LLM generativo en esa capa intermedia.
- Evaluación de opciones en sistemas de recomendación: dado un contexto y un conjunto de candidatos, devuelve la probabilidad relativa de cada uno, con la ventaja de que el coste es proporcional al tamaño del prefill y no a la longitud de la respuesta.
- Clasificación de documentos médicos o científicos: la model card reporta evaluación en PubMedQA, lo que sugiere uso en tareas de pregunta-respuesta con opciones cerradas en dominios especializados.
- Enrutamiento multimodal: con contexto de imagen y texto, decidir la acción siguiente en un agente, aunque esta capacidad está declarada sin detalles técnicos verificables.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| Decision Index 0.3 | Balanced Skill | 18,07 |
| Decision Index 0.3 | Balanced Raw Accuracy | 37,66 |
| JevBench 231 | Overall Accuracy (single-pass) | 72,73 |

No se han publicado en la información disponible resultados de este modelo de 0.8B en benchmarks estándar como MMLU, HumanEval o GSM8K. Los datos comparativos de la model card corresponden a las variantes 9B y 4B de la familia, no a esta variante de 0.8B.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,0 GB de pesos más overhead de activaciones y caché KV, en torno a 3-4 GB en total para contextos moderados.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, así como en GPUs de datacenter (A100, H100) sin problema.
- Posible ejecución en CPU con llama.cpp u Ollama si se generan pesos GGUF, aunque el repositorio solo publica safetensors.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servir en producción, y potencialmente llama.cpp/Ollama previa conversión.
- Latencia: la model card reporta 47,4 ms de mediana en el flagship 9B con batch=1 en GPU equivalente; para el 0.8B se espera una latencia menor, aunque no se proporcionan cifras específicas para esta variante.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tractus-decision-0.8B | ≈1,0B | no disponible | Decisión single-pass calibrada | modified-mit | Hugging Face |
| Qwen3.5-0.8B-Base | ≈0,8B | no disponible | Generación de texto | según Qwen | Hugging Face |
| Tractus-decision-4B | ≈4B | no disponible | Decisión single-pass calibrada | modified-mit | Hugging Face (familia) |
| Tractus-decision-9B | ≈9B | 262.144 (según paper) | Decisión single-pass calibrada | modified-mit | Hugging Face (familia) |

La comparación directa con modelos de decisión comerciales (Gemini Decision 1, TypeSafe Jev 1.14, GPT-6 Luna) solo está documentada para las variantes 9B y 4B en la model card, no para esta variante de 0.8B.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Benchmarks no verificados: todos los resultados del model-index tienen `verified: false` y proceden del propio autor.
- Métricas modestas: en Decision Index 0.3 el Balanced Skill es de 18,07 y la precisión bruta del 37,66%, lo que indica margen de mejora considerable en tareas de decisión general.
- Sesgos: no se documenta ninguna evaluación de sesgos; al derivar de Qwen3.5 hereda los sesgos del corpus de entrenamiento del modelo base.
- Riesgo de alucinación: menor que en modelos generativos al no producir texto libre, pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento.
- Licencia modified-mit: no es MIT estándar; es necesario revisar el archivo LICENSE antes de uso comercial, ya que puede contener restricciones adicionales.
- Contexto máximo no confirmado para esta variante: el dato de 262.144 tokens corresponde al flagship 9B según la model card y no debe asumirse para el 0.8B.
- Capacidad multimodal declarada sin documentación técnica: no hay detalles sobre el codificador visual ni sobre cómo se procesan las imágenes.
- Madurez: 463 descargas y 0 likes sugieren un modelo reciente y con poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ethan33X/Tractus-decision-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Paper: https://arxiv.org/abs/2611.40633
- Repositorio GitHub: https://github.com/XieShaocong33Ethan/Tractus
- Dataset de evaluación: https://huggingface.co/datasets/Ethan33X/tractus-decision-index-0.3
- Referencia de scores comerciales citada en la model card: https://www.datacamp.com/blog/gemini-decision-1
