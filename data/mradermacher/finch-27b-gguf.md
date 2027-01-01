# mradermacher/Finch-27B-GGUF

## Resumen

Finch-27B-GGUF es la colección de cuantizaciones en formato GGUF de Finch-27B, un modelo de lenguaje de 26.896 millones de parámetros (aproximadamente 27B) desarrollado por el grupo minnesotanlp y cuantizado por mradermacher. El modelo base está orientado a tareas de descubrimiento científico, optimización de código y búsqueda evolutiva, según las etiquetas de la model card: evolution-fine-tuning, evolutionary-search, mutation-operator y mid-training. Se distribuye con licencia Apache 2.0.

Esta ficha se centra en la versión GGUF, que permite ejecutar el modelo en hardware de consumo y en entornos con llama.cpp, Ollama y otros motores compatibles con GGUF, algo inviable con los pesos completos de un modelo de 27B. La colección incluye 11 cuantizaciones estáticas (desde Q2_K de 11,2 GB hasta Q8_0 de 28,7 GB) más dos ficheros mmproj (multi-modal supplement), lo que sugiere soporte de entrada multimodal en el modelo base.

El repositorio fue creado el 29 de diciembre de 2026 y acumula 839 descargas y 1 like en el momento de redactar esta ficha. No se dispone de datos sobre longitud de contexto, arquitectura interna detallada ni resultados de benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer según la librería transformers; detalles internos no disponibles) |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de la arquitectura interna detallada del modelo base Finch-27B en la información proporcionada. Las etiquetas de la model card indican que fue entrenado con técnicas de evolution-fine-tuning, evolutionary-search y mid-training, con un operador de mutación (mutation-operator) y un conjunto de datos propio llamado minnesotanlp/Finch-Collection. Esto sugiere un enfoque de ajuste fino evolutivo orientado a descubrimiento y optimización de código, aunque no se detallan el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

Las cuantizaciones de este repositorio son estáticas (no imatrix/weighted), generadas por mradermacher con convert_type hf y output_tensor_quantised. El tamaño del repositorio completo es de 189,8 GB. La presencia de ficheros mmproj (Q8_0 y f16) indica que el modelo base incluye alguna capacidad multimodal, aunque no se especifica de qué tipo.

## Capacidades

- Generación de texto conversacional (etiqueta conversational en el Hub).
- Tareas de descubrimiento científico y búsqueda evolutiva (según etiquetas de la model card).
- Optimización de código y operadores de mutación para búsqueda evolutiva.
- Capacidad multimodal indicada por la presencia de ficheros mmproj (tipo concreto no disponible).
- Soporte de endpoints compatible (etiqueta endpoints_compatible en el Hub).
- Soporte multilingüe: solo inglés declarado.
- Tool calling, agentes y modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Optimización automática de código: el modelo puede emplearse en bucles de búsqueda evolutiva donde genera y muta variantes de código para optimizar métricas de rendimiento, dado su entrenamiento con evolutionary-search y mutation-operator.
- Descubrimiento científico asistido: generación y evaluación de hipótesis o expresiones candidatas en pipelines de descubrimiento, aprovechando el ajuste fino en Finch-Collection.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (16,9 GB) y Q4_K_S (15,7 GB) permiten ejecutar un modelo de 27B en GPUs de 24 GB como la RTX 4090, algo imposible con los pesos completos.
- Prototipado local con Ollama o llama.cpp: la colección GGUF facilita pruebas rápidas de un modelo de 27B en portátiles o equipos con 16-32 GB de RAM/VRAM usando Q2_K a Q5_K.
- Investigación reproducible en entornos limitados: investigadores sin acceso a clústeres pueden experimentar con el modelo usando Q8_0 (28,7 GB) en una única GPU de 40-48 GB o en CPU con suficiente RAM.
- Integración en servicios compatibles con endpoints: la etiqueta endpoints_compatible permite servir el modelo a través de infraestructuras de inferencia estándar para aplicaciones conversacionales en inglés.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantización para medir el compromiso calidad/tamaño en tareas de código y descubrimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~11,2 GB; Q3_K_S ~12,2 GB; Q3_K_M ~13,6 GB; Q3_K_L ~14,9 GB; IQ4_XS ~15,6 GB; Q4_K_S ~15,7 GB; Q4_K_M ~16,9 GB; Q5_K_S ~18,8 GB; Q5_K_M ~19,5 GB; Q6_K ~22,2 GB; Q8_0 ~28,7 GB. Añadir ~1 GB si se usa el mmproj multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M/Q6_K; A100 40 GB o L40S 48 GB para Q8_0; H100 80 GB para Q8_0 con margen amplio y contexto largo.
- Cabe en GPU de consumo: sí, desde Q2_K hasta Q6_K en GPUs de 16-24 GB (RTX 4080, 4090, 3090); Q8_0 requiere 32 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y servidores compatibles con GGUF; el modelo base (safetensors) puede servirse con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Finch-27B-GGUF (este) | ~26,9B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas, enfoque en descubrimiento y optimización de código |
| Finch-27B (base) | ~26,9B | no disponible | Apache 2.0 | safetensors | Pesos completos, requiere más VRAM |
| Otros modelos de ~27B cuantizados | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está entrenado principalmente en inglés y sobre un dataset específico de descubrimiento, lo que puede limitar su generalidad.
- Riesgo de alucinación: no evaluado en la información proporcionada; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en dominios científicos.
- Limitaciones de contexto o idioma: solo se declara inglés; la longitud de contexto no está especificada, por lo que no debe asumirse una ventana amplia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset Finch-Collection.
- Las cuantizaciones estáticas (no imatrix) pueden degradar más la calidad en niveles bajos (Q2_K, Q3_K_M) que las versiones ponderadas; se recomienda Q4_K_M o superior para producción.
- El tamaño del repositorio (189,8 GB) implica descargas y almacenamiento considerables si se quieren todas las cuantizaciones.
- No hay datos publicados de benchmarks ni de latencia, lo que dificulta la comparación objetiva con alternativas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Finch-27B-GGUF
- Modelo base: https://huggingface.co/minnesotanlp/Finch-27B
- Dataset: https://huggingface.co/datasets/minnesotanlp/Finch-Collection
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#Finch-27B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
