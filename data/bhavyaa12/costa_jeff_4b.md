# bhavyaa12/CoSTA_Jeff_4B

## Resumen

CoSTA Jeff-4B es un ajuste fino (fine-tune) de tipo LoRA del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario bhavyaa12. Su propósito es actuar como un clasificador de enrutamiento (routing) que, a partir de una conversación con contexto, asigna la petición a una de cuatro etiquetas de dificultad: simple, medium, complex o reasoning. El modelo no añade una cabeza de clasificación separada, sino que utiliza la propia generación de tokens del modelo causal con una lectura del token de etiqueta.

El modelo está pensado para sistemas de enrutamiento de conversaciones (Conversation State Aware Routing, CoSTA), donde un coordinador decide a qué modelo o pipeline derivar cada solicitud según su complejidad. Es relevante porque permite separar consultas triviales de consultas que requieren razonamiento profundo, optimizando coste y latencia en despliegues multi-modelo. El repositorio incluye un checkpoint fusionado en NF4 de 4 bits para inferencia con BitsAndBytes y el adaptador LoRA original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (base Qwen3-4B-Instruct-2507) con lectura de token de etiqueta; sin cabeza de clasificación separada |
| Parámetros totales | 4B (heredados del modelo base Qwen3-4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 4.096 tokens de longitud máxima de entrenamiento; contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantización | NF4 4-bit (checkpoint `merged_4bit/`) y 16-bit con adaptador LoRA |
| Idiomas soportados | No disponible (el entrenamiento se realizó sobre ejemplos sintéticos en inglés según la model card) |
| Licencia | Apache 2.0 (sujeta a la licencia original de Qwen3) |
| Formato de pesos | Safetensors (Transformers); no se incluye GGUF |
| Tamaño del repositorio | 2,8 GB |
| Pipeline | text-generation (etiquetado como text-classification en tags) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se ajusta mediante LoRA con rango 16, alpha 32 y dropout 0,05. Los módulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizó en precisión bf16, con tasa de aprendizaje 1e-4, 3 épocas, micro-batch de 4 y acumulación de gradientes de 4 (batch global de 16), con una longitud máxima de secuencia de 4.096 tokens. Se aplicó early stopping con paciencia 1, seleccionándose la época 3.

El conjunto de datos es el Conversation State Aware Routing Dataset (split sintético), con 4.192 filas de entrenamiento, 908 de validación y 900 de test reservado. El prompt se formatea con la plantilla de chat de Qwen y la salida se interpreta como un valor de dificultad. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación adicionales en la información disponible. La innovación principal es el enfoque de enrutamiento consciente del estado de la conversación, que tiene en cuenta el contexto previo para clasificar la petición actual.

## Capacidades

- Clasificación de peticiones en cuatro etiquetas de dificultad: simple, medium, complex y reasoning.
- Enrutamiento consciente del contexto de conversación (conversation-aware routing).
- Generación de texto causal subyacente heredada del modelo base Qwen3-4B-Instruct-2507.
- Lectura de etiqueta mediante token generado, sin cabeza de clasificación adicional.
- Inferencia determinista recomendada (`do_sample=False`) para el enrutamiento.
- Capacidades multilingües del modelo base no confirmadas para esta tarea; el entrenamiento se realizó sobre ejemplos sintéticos en inglés.
- Soporte de tool calling, agentes o razonamiento multi-paso no documentado específicamente para este fine-tune.

## Casos de uso

- Enrutamiento de consultas en sistemas multi-modelo: el modelo clasifica cada petición entrante como simple, medium, complex o reasoning para derivarla al modelo o pipeline más adecuado, reduciendo coste y latencia al evitar invocar modelos grandes en consultas triviales.
- Atención al cliente automatizada: al ser consciente del contexto de la conversación, puede clasificar el turno actual teniendo en cuenta el historial previo, permitiendo escalar conversaciones complejas a agentes humanos o a modelos más capaces.
- Optimización de costes en producción: en un despliegue con varios modelos (por ejemplo, un modelo pequeño para consultas simples y uno grande para razonamiento), este clasificador actúa como coordinador previo que decide qué modelo atenderá cada solicitud.
- Filtrado de consultas para pipelines de razonamiento: las peticiones etiquetadas como reasoning se dirigen a modelos con modo de pensamiento extendido, mientras que las simples se resuelven con generación directa.
- Análisis de tráfico conversacional: el modelo puede etiquetar volúmenes de conversaciones para estudiar la distribución de dificultad y dimensionar la infraestructura de inferencia en función de la proporción de consultas complejas.
- Integración en agentes conversacionales: como paso previo a la ejecución de herramientas o cadenas de razonamiento, el modelo decide si la petición requiere un flujo complejo o una respuesta directa.
- Evaluación de calidad de datasets: puede utilizarse para etiquetar y auditar conversaciones sintéticas o reales según su nivel de dificultad, ayudando a construir conjuntos de entrenamiento balanceados.

## Benchmarks y rendimiento

Resultados sobre el split de test reservado, balanceado y sintético, de 900 filas:

| Artefacto | Accuracy | Macro-F1 | Etiquetas desconocidas |
|---|---:|---:|---:|
| Base 16-bit + adaptador LoRA | 90,11% | 0,901 | 0 |
| NF4 4-bit fusionado (`merged_4bit/`) | 89,89% | 0,898 | 0 |

Validación (908 filas, época 3 seleccionada): accuracy 86,23%, macro-F1 0,862.

Estos resultados proceden de datos sintéticos y no deben interpretarse como rendimiento sobre tráfico real. No se han publicado comparativas con otros modelos de enrutamiento en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en NF4 4-bit (checkpoint `merged_4bit/`); en 16-bit con adaptador LoRA, alrededor de 8-9 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para la versión NF4; para 16-bit se recomienda una GPU con 8 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB); la versión NF4 puede ejecutarse en GPUs de 4-6 GB.
- Opciones de despliegue: Transformers con BitsAndBytes para el checkpoint NF4; PEFT para cargar el adaptador LoRA sobre el modelo base en 16-bit. No se incluye GGUF, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con otros modelos de enrutamiento en la información proporcionada. Como referencia estructural, el modelo se basa en Qwen3-4B-Instruct-2507 (4B parámetros, licencia Apache 2.0), pero no se han encontrado alternativas directamente comparables de la misma categoría (clasificadores de dificultad de conversación) en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoSTA Jeff-4B | 4B | 4.096 tokens (entrenamiento) | Accuracy 89,89-90,11% en test sintético | Apache 2.0 | Hugging Face |
| Alternativas de enrutamiento | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente sobre ejemplos sintéticos en inglés; el rendimiento sobre tráfico real no está validado.
- Las etiquetas representan los cuatro buckets de dificultad del dataset, no una definición universal de dificultad de tarea.
- Riesgo de sesgo derivado de la distribución sintética del dataset de entrenamiento.
- Riesgo de alucinación en la etiqueta generada si el prompt no se formatea correctamente con la plantilla de chat de Qwen.
- No se incluye GGUF; el despliegue con llama.cpp u Ollama requiere conversión manual.
- La licencia Apache 2.0 está sujeta a la licencia y avisos originales de Qwen3; el dataset de fine-tuning tiene su propia licencia documentada en su repositorio asociado.
- Se recomienda validar el modelo sobre tráfico representativo de la aplicación antes de usarlo en enrutamiento en producción.
- El uso de decodificación determinista (`do_sample=False`) es recomendable para el enrutamiento; la decodificación estocástica puede producir etiquetas inconsistentes.

## Enlaces

- Hugging Face: https://huggingface.co/bhavyaa12/CoSTA_Jeff_4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
