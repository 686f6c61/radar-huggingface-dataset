# joamCriff123/zils-flash-f1128c

## Resumen

zils-flash-f1128c es un modelo de decisión publicado por el usuario joamCriff123 en Hugging Face, construido como un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B. Según la model card, se trata de un "d3-flash decision body" destinado al "pool flash" de la subred Zils 127, un contexto de despliegue que no está documentado en la información disponible. El modelo cuenta con 8.392.695.024 parámetros totales según los pesos en safetensors, lo que lo sitúa en la franja de los 9.000 millones de parámetros, coherente con su base.

El modelo se distribuye bajo licencia Apache-2.0, emplea la librería transformers y se etiqueta con el pipeline de feature-extraction, lo que sugiere un uso orientado a la extracción de representaciones o a la toma de decisiones más que a la generación de texto libre. Incorpora código personalizado (custom_code), lo que implica que su carga requiere confiar en implementaciones remotas definidas por el autor.

La relevancia de esta ficha es limitada: se trata de un modelo con 2 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica sustantiva. La información disponible no permite verificar sus capacidades reales, su proceso de entrenamiento ni su calidad, por lo que cualquier evaluación debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según base_model); detalles no disponibles |
| Parametros totales | 8.392.695.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | feature-extraction |
| Tamano del repo | 16,8 GB |
| Modelo base | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

La información disponible indica únicamente que el modelo deriva de Qwen/Qwen3.5-9B mediante un ajuste fino, y que se trata de un "d3-flash decision body" para el pool flash de la subred Zils 127. No se especifican detalles sobre la arquitectura interna del modelo base (número de capas, dimensiones ocultas, mecanismo de atención, uso de atención lineal o decodificación especulativa), ni sobre el número de tokens de entrenamiento, la composición del dataset o si se emplearon técnicas de RLHF o DPO.

El modelo incluye la etiqueta custom_code, lo que implica que su implementación depende de código publicado por el autor y no únicamente de módulos estándar de transformers. No hay información sobre el proceso de ajuste fino, las tareas de entrenamiento ni las innovaciones técnicas aplicadas.

## Capacidades

- Extracción de características (feature-extraction) según el pipeline declarado.
- Modelo de decisión ("decision-model") según la model card, sin especificación de qué tipo de decisión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- No se documenta generación de texto, código ni matemáticas, aunque al derivar de Qwen3.5-9B podría heredar capacidades del base, sin confirmación.

## Casos de uso

- Extracción de embeddings para sistemas de recuperación: el pipeline declarado es feature-extraction, por lo que podría emplearse para generar representaciones vectoriales de texto, aunque no se documenta la calidad de dichas representaciones.
- Clasificación o filtrado dentro de un pipeline de decisión: la etiqueta decision-model sugiere su uso como componente de decisión en un sistema mayor, sin que se detalle el mecanismo.
- Integración en el pool flash de la subred Zils 127: el modelo se publica explícitamente para ese contexto, por lo que su uso previsto es la participación en dicho pool, cuyas reglas no están documentadas.
- Prototipado experimental de ajustes finos sobre Qwen3.5-9B: sirve como ejemplo de finetune con código personalizado para quienes estudien dicho flujo.
- Evaluación comparativa de finetunes comunitarios: puede usarse como caso de estudio de modelos con poca documentación y métricas ausentes.
- Investigación sobre modelos de decisión: útil para analizar cómo se etiqueta y distribuye un modelo de este tipo, no para producción sin validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16,8 GB solo para pesos, más overhead de activaciones y contexto; se recomienda al menos 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB para pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: en torno a 4-5 GB para pesos, más overhead.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para fp16; RTX 3090/4090 o superiores para cuantización.
- Cabe en GPU de consumo (RTX 3090, 4090, 4080) si se cuantiza, aunque no se publican variantes GGUF oficiales.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-flash-f1128c | 8.392.695.024 | no disponible | Apache-2.0 | Hugging Face, 2 descargas |
| Qwen/Qwen3.5-9B (base) | ~9B (no confirmado) | no disponible | no disponible | Hugging Face |
| Alternativas de ~9B de la familia Qwen | ~9B | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas de la misma categoría.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, entrenamiento, datos ni evaluación.
- Sin benchmarks publicados: no es posible verificar calidad ni comparar con alternativas.
- Riesgo de alucinación: no evaluado; al derivar de un modelo de lenguaje, es esperable, pero no hay datos.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Longitud de contexto: no disponible; limita el diseño de aplicaciones que dependan de ventanas largas.
- Uso de custom_code: requiere ejecutar código remoto del autor, lo que implica un riesgo de seguridad y de reproducibilidad.
- Licencia Apache-2.0 permite uso comercial, pero las atribuciones del modelo base Qwen deben verificarse en LICENSE y NOTICE del repositorio.
- Modelo con 2 descargas y 0 likes: sin validación comunitaria; no recomendable para producción sin evaluación propia.
- Contexto de despliegue ("Zils subnet 127 flash pool") no documentado: no se conocen los requisitos ni el propósito exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joamCriff123/zils-flash-f1128c
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del autor: https://huggingface.co/joamCriff123
