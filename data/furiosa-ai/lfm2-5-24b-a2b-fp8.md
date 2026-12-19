# furiosa-ai/LFM2.5-24B-A2B-FP8

## Resumen

LFM2.5-24B-A2B-FP8 es la versión cuantizada en FP8 del modelo LFM2.5-24B-A2B de Liquid AI, una arquitectura Mixture of Experts (MoE) de tipo "liquid" orientada a despliegue en el borde (edge) y en GPUs. El modelo original tiene 23.971.587.712 parámetros totales y, por su designación A2B, aproximadamente 2.000 millones de parámetros activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño.

Esta variante FP8 ha sido publicada por furiosa-ai y cuantiza los pesos lineales a FP8 con bloques de 128×128 y cuantización dinámica de activaciones, manteniendo en precisión original los embeddings, las compuertas de enrutamiento MoE y los pesos de convolución. El objetivo es reducir la huella de memoria y aumentar el throughput en GPUs con soporte FP8, manteniendo la calidad del modelo base.

El modelo soporta diez idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano, español, portugués e italiano), se distribuye bajo licencia LFM 1.0 y está pensado para tareas conversacionales y de generación de texto en entornos con restricciones de recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo liquid (lfm2_moe) |
| Parametros totales | 23.971.587.712 (~24B) |
| Parametros activos | ~2B (según nomenclatura A2B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (bloques 128×128, activaciones dinámicas); pesos de embedding, compuertas MoE y convolución en precisión original |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt, it |
| Licencia | LFM 1.0 (license_name: lfm1.0) |
| Formato de pesos | safetensors (compressed-tensors) |
| Modelo base | LiquidAI/LFM2.5-24B-A2B |
| Tamano del repositorio | 24,8 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts de tipo liquid (etiqueta `lfm2_moe`), con 23.971.587.712 parámetros totales y aproximadamente 2.000 millones activos por token. La cuantización FP8 aplicada en esta versión afecta a los pesos lineales, usando bloques de 128×128 y cuantización dinámica de activaciones, mientras que los embeddings, las compuertas de enrutamiento MoE y los pesos de convolución permanecen en su precisión original. Esta combinación busca preservar la estabilidad del enrutamiento y de las capas convolucionales, que son más sensibles a la cuantización.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones específicas de decodificación (como decodificación especulativa) ni mecanismos de atención lineal en la model card de esta variante.

## Capacidades

- Generación de texto conversacional en diez idiomas (en, ar, zh, fr, de, ja, ko, es, pt, it).
- Razonamiento y generación de código: el modelo base está orientado a tareas generales de lenguaje, aunque no se detallan benchmarks específicos en esta variante.
- Soporte multilingüe amplio, incluyendo árabe, chino, japonés y coreano además de lenguas europeas.
- Diseño orientado a despliegue en el borde (edge) y en GPU, gracias a su naturaleza MoE con ~2B parámetros activos.
- Compatibilidad con el ecosistema transformers y con servidores de inferencia como SGLang (según la model card).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente conversacional multilingüe en producción: el modelo cubre diez idiomas y puede gestionar diálogos multi-turno; su naturaleza MoE con ~2B parámetros activos reduce el coste por token frente a modelos densos de 24B.
- Despliegue en el borde con GPUs de gama media: al estar cuantizado en FP8 y tener pocos parámetros activos, es adecuado para inferencia en entornos con VRAM limitada donde un modelo denso de 24B no cabría.
- Generación de texto en aplicaciones de atención al cliente: la combinación de multilingüismo y eficiencia computacional permite servir peticiones concurrentes con menor huella de memoria.
- Procesamiento de documentos y resúmenes en varios idiomas: el soporte de diez idiomas facilita pipelines de extracción y síntesis de información multilingüe.
- Servicios de inferencia con SGLang: la model card incluye un comando de lanzamiento con SGLang, lo que facilita integrarlo en infraestructuras de serving existentes.
- Prototipado e investigación en arquitecturas MoE liquid: al estar disponible en transformers con safetensors, es útil para experimentar con modelos MoE eficientes en GPUs con soporte FP8.
- Aplicaciones de generación de código asistida en entornos con recursos limitados: aunque no se publican benchmarks específicos, el modelo base está orientado a tareas generales de lenguaje y puede emplearse en asistentes de código ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 24,8 GB en FP8, por lo que se necesita aproximadamente esa cantidad de VRAM para cargar los pesos completos, más overhead de activaciones y KV cache.
- GPU recomendadas: GPUs con soporte nativo FP8, como H100, H200 o L40S; también A100 (con conversión o kernels compatibles) y GPUs de gama alta con suficiente VRAM (≥32 GB).
- Cabe en consumer GPU: no en GPUs de 24 GB o menos si se carga el modelo completo en FP8; sería necesario cuantizar más agresivamente (por ejemplo, a 4 bits) para GPUs consumer de 24 GB.
- Opciones de despliegue: SGLang (documentado en la model card), transformers; no se documentan explícitamente vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-24B-A2B-FP8 | ~24B totales / ~2B activos | no disponible | LFM 1.0 | Hugging Face (furiosa-ai) |
| LiquidAI/LFM2.5-24B-A2B | ~24B totales / ~2B activos | no disponible | LFM 1.0 | Hugging Face (LiquidAI) |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del mismo autor, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto para comparar con otras alternativas MoE de forma rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo multilingüe entrenado con datos web, es probable que herede sesgos de sus datos de entrenamiento, pero no hay evidencia específica publicada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni tasas de alucinación para esta variante.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; el soporte se limita a los diez idiomas listados.
- Restricciones de licencia: la licencia LFM 1.0 es de tipo "other" y puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Caveats de producción: la cuantización FP8 con bloques de 128×128 y activaciones dinámicas puede introducir degradación de calidad respecto al modelo base; no se publican métricas comparativas entre la versión FP8 y la original. Además, el modelo está etiquetado como "edge", por lo que su rendimiento en tareas complejas de razonamiento puede ser inferior al de modelos densos de mayor tamaño.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y con poca validación comunitaria.

## Enlaces

- Hugging Face (variante FP8): https://huggingface.co/furiosa-ai/LFM2.5-24B-A2B-FP8
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Playground de Liquid AI: https://playground.liquid.ai/
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
