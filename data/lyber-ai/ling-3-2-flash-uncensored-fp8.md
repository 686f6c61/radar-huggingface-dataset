# lyber-ai/Ling-3.2-flash-UNCENSORED-FP8

## Resumen

Ling-3.2-flash-UNCENSORED-FP8 es una versión afinada y cuantizada a FP8 del modelo inclusionAI/Ling-3.2-flash, publicada por el usuario lyber-ai. Se trata de un modelo de lenguaje multimodal (image-text-to-text) de arquitectura MoE con aproximadamente 572.500 millones de parámetros totales, orientado a generación de texto, razonamiento, código, tool calling y flujos agénticos. La variante "UNCENSORED" indica que se ha retirado o relajado el alineamiento de seguridad del modelo base, y el sufijo FP8 señala que los pesos se distribuyen en precisión de 8 bits para reducir el espacio en disco y los requisitos de memoria.

El modelo base, Ling-3.2-flash, pertenece a la familia Ling de inclusionAI y emplea la arquitectura bailing_moe_v3_vl, una variante MoE con capacidades de visión. Según las etiquetas del repositorio, soporta contexto de hasta 1 millón de tokens y decodificación especulativa. Los idiomas declarados son inglés y chino.

La relevancia de esta ficha es doble: por un lado documenta una alternativa abierta de gran escala con licencia MIT para tareas multimodales y agénticas; por otro, advierte de que se trata de un modelo sin censura, con acceso restringido en Hugging Face y con implicaciones claras para su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (MoE multimodal, vision-language) |
| Parametros totales | 572.572.234.288 (~572,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (según etiqueta 1m-context) |
| Tipos de cuantizacion | FP8 (única variante publicada en este repo); otras cuantizaciones del base no confirmadas |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura bailing_moe_v3_vl, un transformer con mezcla de expertos (MoE) extendido con capacidades de visión, según indican las etiquetas del repositorio. El pipeline declarado es image-text-to-text, lo que confirma la entrada conjunta de imágenes y texto. El repositorio incluye código personalizado (custom_code), lo que implica que la carga del modelo requiere confiar en módulos de modelado provistos por el autor y no solo en transformers estándar.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron fases de RLHF o DPO en el modelo base. Las etiquetas mencionan razonamiento, coding, tool-calling y agentic, además de decodificación especulativa, pero no se aportan cifras concretas. La variante publicada aquí es un fine-tune "uncensored" del base inclusionAI/Ling-3.2-flash, cuantizado a FP8; no se documentan en la información disponible los detalles del proceso de fine-tuning ni del alineamiento retirado.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento (etiquetas think según la model card del base, no verificable aquí).
- Generación y asistencia de código.
- Tool calling / function calling.
- Flujos agénticos y razonamiento multi-paso (etiqueta agentic).
- Procesamiento de imágenes junto con texto (image-text-to-text).
- Contexto largo de hasta 1M tokens (según etiqueta).
- Soporte multilingüe limitado a inglés y chino.
- Decodificación especulativa para acelerar inferencia (según etiqueta).
- Variante sin censura: no aplica filtros de seguridad del modelo base.

## Casos de uso

- Análisis de documentos extensos con imágenes: gracias a su ventana de hasta 1M tokens, puede procesar informes, contratos o manuales completos junto con figuras y tablas en una sola pasada, sin trocear el contenido.
- Asistencia de código en pipelines de CI/CD: el soporte de tool calling permite integrarlo en herramientas que consultan repositorios, ejecutan tests o generan parches automáticos.
- Agentes autónomos multi-paso: la combinación de razonamiento, tool calling y contexto largo lo hace adecuado para orquestar tareas que requieren varias llamadas a APIs y mantener el estado de la conversación.
- Atención al cliente técnica: conversaciones multi-turno con historial amplio, incluyendo capturas de pantalla o diagramas enviados por el usuario, gracias a la entrada multimodal.
- Investigación sobre alineamiento y seguridad: al ser una variante sin censura, sirve para estudiar comportamientos del modelo base sin filtros, comparar respuestas y evaluar riesgos de forma controlada.
- Extracción de información de documentación técnica: procesamiento de manuales con diagramas para responder preguntas concretas o generar resúmenes estructurados.
- Prototipado de asistentes multimodales en investigación: su licencia MIT y su naturaleza abierta facilitan experimentación académica, siempre que se asuma la responsabilidad sobre el contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP8 y ~572,5 B de parámetros, el peso del modelo ronda los 570 GB; se necesita al menos esa cantidad de memoria agregada, más overhead de activaciones y KV cache.
- GPU recomendadas: clústeres de H100 (80 GB) o H200 (141 GB) en número suficiente (del orden de 8 o más por nodo según paralelismo); A100 de 80 GB también podría servir con tensor parallelism amplio, aunque con menor margen.
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090 con 24 GB, etc.) sin cuantizaciones mucho más agresivas que no se distribuyen en este repositorio.
- Opciones de despliegue: transformers con custom_code (requerido por la arquitectura), vLLM o TGI si soportan bailing_moe_v3_vl (no confirmado), llama.cpp/Ollama no aplicables por tamaño y por formato FP8.
- Latencia y throughput: no disponibles; dependen fuertemente del hardware, del paralelismo y de si se activa decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ling-3.2-flash-UNCENSORED-FP8 | ~572,5 B (MoE) | 1M | MIT | Variante sin censura y FP8 del base |
| inclusionAI/Ling-3.2-flash | no disponible | 1M (según etiquetas del base) | no disponible en esta ficha | Modelo base con alineamiento |
| Otros MoE abiertos de escala similar | no disponible | no disponible | no disponible | Sin datos verificables en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: no aplica los filtros de seguridad del base; puede generar contenido dañino, ofensivo o ilegal. Requiere moderación externa en cualquier despliegue.
- Riesgo de alucinación: inherente a los modelos de lenguaje de gran escala; no hay datos específicos de evaluación en esta variante.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Licencia MIT declarada, pero el acceso está restringido (gated) en Hugging Face: es necesario aceptar condiciones antes de descargar.
- El repositorio usa custom_code: la carga implica ejecutar código del autor, con el riesgo de seguridad asociado.
- Tamaño muy elevado (~574,7 GB en el repo): inviable en hardware de consumo y costoso en infraestructura cloud.
- No se documentan detalles del fine-tuning ni del proceso de eliminación de alineamiento; la calidad y estabilidad del modelo respecto al base no están verificadas.
- Uso comercial: la licencia MIT lo permite en principio, pero la ausencia de censura traslada toda la responsabilidad legal y ética al desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Ling-3.2-flash-UNCENSORED-FP8
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
