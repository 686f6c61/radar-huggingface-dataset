# HYUCarchLab/MSG-Qwen2.5-1.5B-FP8

## Resumen

MSG-Qwen2.5-1.5B-FP8 es un checkpoint derivado de Qwen/Qwen2.5-1.5B-Instruct, publicado por HYUCarchLab, que combina dos modificaciones: un ajuste fino del modelo como "prefetcher" mediante destilación de acciones de búsqueda (search-action distillation, SAD) y una conversión posterior a FP8 en formato W8A8. El modelo resultante conserva la arquitectura Qwen2 de 1.5B parametros del original, pero esta especializado en predecir acciones de recuperación dentro de un pipeline de generación aumentada por recuperación (RAG) denominado MSG.

El interés de esta ficha es doble. Por un lado, documenta un caso concreto de cuantización FP8 W8A8 sobre un modelo pequeño de la familia Qwen2.5, empaquetada con `compressed-tensors` y compatible con text-generation-inference. Por otro, muestra un patrón de uso poco habitual: reutilizar un instruct model de 1.5B como componente auxiliar de un sistema RAG, en lugar de como generador final. El repositorio ocupa 2.3 GB y acumula 24 descargas en el momento de la consulta.

La información publicada por el autor es muy escasa: la model card se limita a indicar el entrenamiento con SAD, la conversión a FP8 y que el checkpoint acompaña a los experimentos MSG RAG. No se detallan hiperparámetros, composición del dataset de destilación ni resultados de evaluación, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivado de Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero el autor no lo confirma para este checkpoint) |
| Tipos de cuantizacion | FP8 W8A8 (pesos y activaciones), empaquetado con compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2.3 GB) |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de la familia Qwen2, con 1.777 millones de parametros en precisión original (probablemente bf16 antes de la cuantización). Sobre esa base, el autor aplica un proceso de ajuste fino descrito como "search-action distillation" (SAD): el modelo se entrena como prefetcher, es decir, para emitir acciones de búsqueda o recuperación que alimentan un pipeline RAG. La model card no especifica el número de tokens de entrenamiento, la composición del dataset de destilación, ni si se emplearon técnicas adicionales como RLHF o DPO sobre el modelo original.

Tras el ajuste, el checkpoint se convierte a FP8 en esquema W8A8, lo que implica cuantizar tanto pesos como activaciones a 8 bits en coma flotante. El empaquetado usa la librería `compressed-tensors`, lo que permite cargarlo con transformers y desplegarlo con text-generation-inference. No se documentan innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa ni capas SSM); se trata de una modificación funcional y de precisión sobre un transformer estándar.

## Capacidades

- Generación de texto conversacional, heredada del instruct model original.
- Predicción de acciones de búsqueda (prefetching) dentro de un pipeline RAG, que es la función específica para la que fue ajustado.
- Razonamiento multi-paso orientado a la selección de consultas o documentos de recuperación.
- Soporte de tool calling y function calling heredado de Qwen2.5-Instruct (no verificado específicamente tras el ajuste SAD).
- Capacidades multilingües del modelo base (Qwen2.5 cubre decenas de idiomas), aunque el autor no las declara para este checkpoint.
- Inferencia en FP8 W8A8 con `compressed-tensors` y compatibilidad con text-generation-inference.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Prefetching en sistemas RAG: el modelo emite la siguiente acción de búsqueda (consulta, selección de fuente o descarte) antes de que el generador principal la necesite, reduciendo la latencia percibida del pipeline al solapar recuperación y generación.
- Orquestación de agentes de recuperación: al estar entrenado con destilación de acciones, puede actuar como planificador ligero que decide cuándo consultar el índice, cuándo reformular y cuándo responder con el contexto ya recuperado.
- Enrutamiento de consultas en buscadores internos: clasifica y reformula preguntas de usuario en consultas de recuperación más efectivas, con un coste computacional bajo gracias a sus 1.5B parámetros y a la cuantización FP8.
- Componente auxiliar en pipelines de atención al cliente: dado su tamaño reducido, puede desplegarse junto al generador principal para decidir qué fragmentos de la base de conocimiento recuperar en cada turno de una conversación multi-turno.
- Prototipado e investigación en RAG: sirve como checkpoint de referencia para reproducir o comparar los experimentos MSG, con la ventaja de que el formato FP8 reduce el espacio en disco y la memoria frente al modelo en bf16.
- Despliegue en entornos con GPU de gama media: al ocupar aproximadamente 2.3 GB en FP8, cabe en GPUs consumer con 8 GB o más, lo que permite montar un servidor de recuperación dedicado en paralelo al modelo generador.
- Evaluación de técnicas de cuantización: útil para estudiar la degradación de un modelo pequeño tras aplicar W8A8 en una tarea especializada (predicción de acciones) frente a generación abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2.5-3.5 GB con pesos FP8 W8A8 y overhead de activaciones y KV cache; el repo pesa 2.3 GB.
- GPU recomendadas: cualquier GPU con soporte de FP8 nativo (H100, H200, L40S, RTX 4090, RTX 4080) o GPUs Ampere en adelante con kernels de cuantización compatibles.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090).
- Opciones de despliegue: transformers con `compressed-tensors`, text-generation-inference (el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints); no se confirma soporte de llama.cpp, Ollama ni vLLM para este checkpoint FP8 concreto.
- Latencia y throughput: no disponibles; para un modelo de 1.5B en FP8 se espera un throughput alto en GPUs modernas, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSG-Qwen2.5-1.5B-FP8 | 1.777 M | no disponible | FP8 W8A8 | Apache 2.0 | Hugging Face (24 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B aprox. | 32.768 tokens | bf16 (original) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B (base) | 1.5B aprox. | 32.768 tokens | bf16 | Apache 2.0 | Hugging Face |
| Modelos prefetcher RAG especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más útil es con el modelo base: MSG-Qwen2.5-1.5B-FP8 añade el ajuste SAD y la cuantización FP8, pero no publica métricas que demuestren la mejora en tareas de recuperación ni el coste en calidad de la cuantización. No se conocen otros prefetchers RAG públicos de tamaño comparable en la información disponible.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no documenta dataset, hiperparámetros, evaluación ni el pipeline MSG completo, lo que dificulta reproducir o validar el ajuste.
- No se han publicado métricas de calidad tras la cuantización FP8; es posible degradación en tareas sensibles a precisión, especialmente en la predicción fina de acciones.
- El modelo está especializado como prefetcher; su uso como generador conversacional general puede rendir por debajo del Qwen2.5-1.5B-Instruct original.
- Riesgo de alucinación inherente a los modelos de 1.5B, agravado si se usa fuera del pipeline RAG para el que fue entrenado.
- Idiomas soportados no declarados; aunque el base es multilingüe, el ajuste SAD podría haber sesgado el comportamiento hacia el idioma de los datos de destilación (no especificado).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos upstream de Qwen2.5 y la licencia incluida en el repo.
- Sin datos de sesgos conocidos ni de evaluaciones de seguridad.
- El tag `endpoints_compatible` no garantiza que el checkpoint funcione sin ajustes en todos los proveedores de inferencia; verificar compatibilidad de `compressed-tensors` con la versión de TGI desplegada.

## Enlaces

- Hugging Face: https://huggingface.co/HYUCarchLab/MSG-Qwen2.5-1.5B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del autor en Hugging Face: https://huggingface.co/HYUCarchLab
- Licencia del repo: https://huggingface.co/HYUCarchLab/MSG-Qwen2.5-1.5B-FP8/blob/main/LICENSE
