# Ameame1002/CRAFT

## Resumen

CRAFT es una familia de ajustes finos (fine-tunes) sobre Qwen2.5-Instruct orientada a respuesta de preguntas multi-salto (multi-hop QA) sobre documentos recuperados, es decir, en el contexto de pipelines de generación aumentada por recuperación (RAG). Lo desarrolla el usuario Ameame1002 (repositorio GitHub Ameame1/CRAFT) y se publica con el artículo asociado arXiv 2602.01348, aceptado en EMNLP 2026 Main.

El modelo no es una arquitectura nueva: parte de los pesos de Qwen2.5-Instruct en cuatro tamanos (0.5B, 1.5B, 3B y 7B) y aplica entrenamiento con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo, para ensenar al modelo a razonar paso a paso y citar las fuentes recuperadas. Se publican veinte checkpoints (cuatro tamanos por cinco variantes, v1 a v5): las variantes v1 a v4 piden razonamiento con citas y la v5 pide directamente la respuesta.

Su relevancia radica en que aborda un cuello de botella concreto de los sistemas RAG en producción: la capacidad del generador de encadenar evidencia dispersa en varios documentos y justificar cada afirmación con citas verificables. El repositorio ocupa 132,8 GB porque agrupa los veinte checkpoints; el modelo base de menor tamano es de 0,5B parámetros y el mayor de 7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Instruct como base, ajuste fino) |
| Parametros totales | 0,5B, 1,5B, 3B y 7B segun el checkpoint |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors; no se detallan formatos cuantizados) |
| Idiomas soportados | Ingles (campo `language: en` de la model card) |
| Licencia | Apache 2.0 para 0.5B, 1.5B y 7B; Qwen Research License para 3B (investigacion y evaluacion no comercial) |
| Formato de pesos | Safetensors |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct, 1.5B-Instruct, 3B-Instruct, 7B-Instruct |
| Variantes | 5 por tamano (v1-v4 con razonamiento y citas; v5 solo respuesta), 20 checkpoints en total |
| Inferencia | `inference: false` en la model card (no hay endpoint gestionado) |

## Arquitectura y entrenamiento

CRAFT reutiliza la arquitectura Transformer decoder-only de Qwen2.5-Instruct sin cambios estructurales. El ajuste se realiza mediante GRPO, un metodo de refuerzo que optimiza la política del modelo frente a grupos de respuestas generadas, y que aqui se emplea para recompensar el razonamiento multi-salto correcto y la presencia de citas en las variantes v1 a v4.

El entrenamiento esta especializado en dos tareas etiquetadas en el repositorio: `multi-hop-question-answering` y `retrieval-augmented-generation`. Las variantes se diferencian por el formato de prompt y respuesta esperado: v1 a v4 solicitan razonamiento intermedio con citas a los fragmentos recuperados, mientras que v5 solicita unicamente la respuesta final. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas adicionales de RLHF o DPO más alla del propio GRPO.

## Capacidades

- Generación de texto en ingles con formato conversacional (hereda el comportamiento Instruct de Qwen2.5).
- Respuesta a preguntas multi-salto: encadena evidencia de varios fragmentos para llegar a una respuesta.
- Razonamiento con citas en las variantes v1 a v4: justifica cada paso indicando el documento o fragmento de origen.
- Modo directo de respuesta en la variante v5, orientado a latencia minima y salida limpia.
- Integración en pipelines RAG: el modelo esta disenado para consumir contexto recuperado y producir respuestas fundamentadas.
- Razonamiento multi-paso basado en el entrenamiento GRPO.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo de texto).
- Soporte multilingüe: limitado a ingles segun la model card.

## Casos de uso

- Sistemas RAG corporativos: CRAFT 7B_v1-v4 puede recibir fragmentos recuperados de una base documental y responder preguntas que requieren combinar informacion de varios documentos (por ejemplo, politicas internas distribuidas en varias actas), citando cada fuente para auditar la respuesta.
- Verificación de hechos con trazabilidad: las variantes con citas permiten mostrar al usuario el fragmento exacto que sustenta cada afirmación, lo que reduce el coste de revision manual en flujos de compliance o analisis legal.
- Asistentes de documentacion tecnica: integrado en un buscador interno, el modelo responde preguntas sobre APIs o arquitecturas cruzando informacion de guias y repositorios, y devuelve citas para que el desarrollador verifique.
- Investigacion academica con corpus locales: en aplicaciones de busqueda cientifica sobre papers, el modelo encadena metacitas de varios articulos para sintetizar respuestas con referencias.
- Atencion al cliente en bases de conocimiento: las variantes v5 pueden usarse en producción cuando solo se necesita la respuesta final y la ventana de contexto (heredada de Qwen2.5) permite incluir varios articulos recuperados simultáneamente.
- Evaluación de pipelines RAG: los checkpoints v1-v5 permiten comparar configuraciones de razonamiento verboso frente a respuesta directa, y servir de referencia en pruebas de calidad del recuperador.
- Entrenamiento y destilacion: los checkpoints 0.5B/1.5B pueden servir como modelos generadores de datos sinteticos de razonamiento con citas en dominios donde no se dispone de anotaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas específicas de multi-hop QA (HotpotQA, MuSiQue, etc.).

Los tres tamanos menores (0.5B, 1.5B y 7B) se distribuyen bajo Apache 2.0; el 3B bajo Qwen Research License. Si el uso de un checkpoint requiere datos concretos de rendimiento, habria que consultar el paper arXiv 2602.01348 o el repositorio GitHub, no incluidos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 1 GB para 0.5B, 3 GB para 1.5B, 6 GB para 3B y 14-15 GB para 7B, incluyendo overhead de KV cache.
- Para el tamano 7B, cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16; los tamanos 0.5B/1.5B/3B caben en RTX 3080/4080 con margen.
- GPU recomendadas para producción: A100 40/80 GB o H100 para 7B con batch alto; L4 o A10G para 1.5B/3B.
- Despliegue: la model card indica que los checkpoints pueden cargarse con Transformers o vLLM tras ejecutar `python scripts/prepare_checkpoint.py <variante>`.
- El repo marca `inference: false`, por lo que no hay endpoint gestionado en Hugging Face; el despliegue es autoalojado.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Nota de almacenamiento: el repositorio completo pesa 132,8 GB al incluir los veinte checkpoints; en despliegue solo hay que descargar la variante elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRAFT (0.5B-7B) | 0,5B a 7B, 5 variantes | no disponible | Multi-hop QA y RAG con citas | Apache 2.0 / Qwen Research License (3B) | Hugging Face, autoalojado |
| Qwen2.5-Instruct (base) | 0,5B a 72B | 128K tokens (segun documentacion publica de Qwen2.5) | Instruction following general | Apache 2.0 / Qwen Research License (3B) | Hugging Face |
| Modelos RAG instruction-tuned comparables | no disponible | no disponible | Multi-hop QA | no disponible | no disponible |

La comparación tecnica directa con modelos especializados equivalentes no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-Instruct es la referencia natural en cuanto a tamano y licencia.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se garantiza calidad en castellano u otros idiomas.
- El entrenamiento especifico en multi-hop QA no elimina el riesgo de alucinacion: el modelo puede inventar citas o afirmar contenido no presente en los documentos recuperados.
- La licencia del checkpoint 3B es Qwen Research License (uso no comercial para investigacion y evaluacion); los demas pesos (0.5B, 1.5B, 7B) son Apache 2.0, lo que debe tenerse en cuenta al seleccionar tamano para producción.
- No hay datos publicados de benchmarks ni de evaluaciones de robustez en la informacion disponible.
- El repositorio pesa 132,8 GB por la acumulacion de 20 checkpoints; debe evitarse descargar el repo completo si solo se necesita una variante.
- La model card indica `inference: false`, sin endpoint gestionado; la infraestructura de inferencia corre a cargo del usuario.
- La calidad de la respuesta depende fuertemente de la calidad del recuperador; con contexto ruidoso o recuperaciones incompletas el razonamiento multi-salto puede degradarse.
- No se documentan mecanismos de mitigacion de sesgos; al derivar de Qwen2.5-Instruct hereda los sesgos del corpus de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ameame1002/CRAFT
- Listado de los 20 checkpoints: https://huggingface.co/Ameame1002/CRAFT/tree/main
- Paper en arXiv: https://arxiv.org/abs/2602.01348
- Articulo ACL Anthology (EMNLP 2026 Main): https://aclanthology.org/2026.emnlp-main.1447/
- Pagina del proyecto: https://ameame1.github.io/CRAFT/
- Repositorio GitHub: https://github.com/Ameame1/CRAFT
- Logo del proyecto: https://raw.githubusercontent.com/Ameame1/CRAFT/main/docs/assets/craft-logo.svg
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia Qwen Research License (aplicable al 3B): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
