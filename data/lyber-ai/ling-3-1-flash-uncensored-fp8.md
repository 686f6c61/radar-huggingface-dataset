# lyber-ai/Ling-3.1-flash-UNCENSORED-FP8

## Resumen

Ling-3.1-flash-UNCENSORED-FP8 es un ajuste fino del modelo base inclusionAI/Ling-3.1-flash, publicado por el usuario lyber-ai en Hugging Face. Se trata de una variante "uncensored" (sin las capas de rechazo o alineamiento de seguridad del modelo original) cuantizada en FP8 y con arquitectura híbrida MoE identificada como `bailing_hybrid` / `bailing-moe-v3`. El modelo conserva las capacidades del original: razonamiento, tool calling y una ventana de contexto de hasta 1M de tokens según los tags del repositorio.

El modelo cuenta con 572.120.680.768 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos masivos tipo MoE (probablemente con un número mucho menor de parámetros activos por token, aunque ese dato no está disponible). El repositorio ocupa 573,8 GB y requiere código personalizado (`custom_code`) para cargarse con transformers, lo que indica que la arquitectura no es un transformer estándar.

La relevancia de esta ficha es doble: por un lado documenta una variante sin restricciones de contenido de un modelo de contexto extremadamente largo; por otro, advierte de que se trata de un modelo con acceso restringido (gated), con cero descargas y publicado por un autor no oficial, lo que implica riesgos de procedencia y reproducibilidad que deben considerarse antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE (`bailing_hybrid`, `bailing-moe-v3`) |
| Parametros totales | 572.120.680.768 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (según tag `1m-context`) |
| Tipos de cuantizacion | FP8 (variante publicada); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | inclusionAI/Ling-3.1-flash |
| Acceso | restringido (gated) |
| Tamano del repositorio | 573,8 GB |
| Libreria | transformers (requiere `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura se etiqueta como `bailing_hybrid` con variante `bailing-moe-v3`, lo que sugiere una mezcla de expertos con componentes híbridos (posiblemente combinando atención con capas de estado recurrente o atención lineal, aunque el detalle exacto no está disponible). El modelo base es inclusionAI/Ling-3.1-flash, del que hereda el diseño y el entrenamiento original. Esta variante concreta es un fine-tune del base, cuantizado a FP8 para reducir el espacio en disco y memoria, y modificado para eliminar los mecanismos de rechazo ("uncensored").

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o similares en el ajuste fino. Tampoco se documentan innovaciones técnicas específicas de esta variante más allá de la cuantización FP8 y la eliminación de alineamiento. El tag `reasoning` sugiere que el modelo conserva modos de razonamiento explícito del original, pero no hay detalles verificables en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito (tag `reasoning`), presumiblemente con modo de pensamiento heredado del base.
- Tool calling / function calling (tag `tool-calling`).
- Soporte de contexto extremadamente largo (hasta 1M tokens según tag).
- Capacidades multilingües limitadas a inglés y chino.
- Variante "uncensored": no aplica las capas de rechazo del modelo original, responde a peticiones que el base rechazaría.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Análisis de documentación extensa: con hasta 1M tokens de contexto, el modelo puede procesar manuales técnicos, expedientes legales o bases de código completas en una sola pasada, algo útil para auditorías y resúmenes de corpus largos.
- Investigación sobre alineamiento y seguridad: al ser una variante "uncensored", sirve como objeto de estudio para comparar comportamientos entre un modelo alineado y su versión sin restricciones en entornos controlados de laboratorio.
- Generación de código con contexto de repositorio: el soporte de tool calling y la ventana larga permiten integrarlo en pipelines que necesitan referenciar múltiples ficheros simultáneamente, aunque la falta de benchmarks obliga a validación previa.
- Agentes autónomos multi-paso: el tag `tool-calling` y el razonamiento explícito lo hacen candidato para orquestación de tareas con llamadas a herramientas, siempre que se añada una capa de moderación externa.
- Procesamiento de documentación bilingüe inglés-chino: útil en entornos de traducción técnica o atención al cliente en esos dos idiomas.
- Experimentación con cuantización FP8: el formato publicado permite estudiar el impacto de FP8 en un MoE de gran tamaño sobre hardware con soporte nativo (H100, H200), como referencia para pipelines de despliegue.
- Fine-tuning posterior: al estar bajo licencia MIT y en safetensors, puede servir como punto de partida para ajustes específicos de dominio, aunque el tamaño (573,8 GB) exige infraestructura considerable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 572 GB solo para pesos, más overhead de activaciones y caché KV; se necesitan múltiples GPUs de 80 GB (por ejemplo, 8x H100 80GB como mínimo para pesos, con margen adicional para contexto largo).
- El contexto de 1M tokens dispara el consumo de caché KV de forma significativa; el despliegue práctico requerirá técnicas de atención eficiente y probablemente sharding multi-nodo.
- No cabe en GPUs de consumo (RTX 4090, 3090, etc.) en ningún formato razonable.
- Opciones de despliegue: al requerir `custom_code` y arquitectura no estándar, vLLM, TGI o llama.cpp pueden no soportarlo sin adaptaciones; se recomienda verificar compatibilidad antes de planificar el despliegue. Ollama queda descartado por tamaño.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Ling-3.1-flash-UNCENSORED-FP8 | 572B (MoE) | 1M | MIT | Gated | Variante sin alineamiento, FP8 |
| inclusionAI/Ling-3.1-flash (base) | no disponible en esta ficha | 1M (heredado) | no disponible | no disponible | Modelo original alineado |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos de la misma categoría en la información proporcionada |

## Limitaciones y advertencias

- Variante "uncensored": no aplica rechazos de seguridad, por lo que puede generar contenido dañino, ilegal o sesgado; requiere moderación externa obligatoria en cualquier despliegue público.
- Procedencia no oficial: publicado por un usuario (`lyber-ai`) y no por inclusionAI; cero descargas y solo 2 likes en el momento de la ficha, lo que impide verificar calidad o integridad del ajuste.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que añade fricción y puede limitar la reproducibilidad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación no cuantificado: sin benchmarks publicados no hay evidencia del comportamiento del modelo en tareas de razonamiento o código.
- Requiere `custom_code` con transformers: posibles problemas de compatibilidad con frameworks de inferencia estándar.
- Licencia MIT declarada, pero al ser un derivado de un modelo base cuya licencia original no se detalla en esta ficha, conviene verificar los términos del modelo base antes de uso comercial.
- Tamaño de 573,8 GB: inviable para la mayoría de equipos; el coste de almacenamiento y despliegue es elevado.
- Sin garantías de mantenimiento: el autor no ofrece documentación técnica, paper ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Ling-3.1-flash-UNCENSORED-FP8
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.1-flash
