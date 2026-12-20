# lopicci255/FreeBits-FRAM-4B-v0.3-GGUF-OLD

## Resumen

FreeBits FRAM 4B v0.3 es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario lopicci255. Se trata de un asistente de investigación bilingüe (inglés e italiano) diseñado específicamente para la redacción de FreeBits: selecciona herramientas de investigación, lee extractos archivados y extrae hechos estructurados en formato JSON, preservando matices como "hasta" (up to) y distinguiendo resultados de búsqueda de evidencia recuperada.

El modelo se entrenó con LoRA en Unsloth Studio y el adaptador del paso 400 se fusionó (merged) con el modelo base y se cuantizó a Q6_K en formato GGUF. El modelo completo se distribuye como un único archivo GGUF que funciona sin adaptador separado. Con 4.022.468.096 parámetros, está pensado para ejecutarse localmente con llama.cpp y soporte nativo de tool calling.

Su relevancia radica en que demuestra un caso de uso muy concreto: la extracción de información estructurada y la orquestación de herramientas en un dominio acotado, con una mejora drástica (del 43,125% al 97,5%) frente al modelo base en una suite sintética de 160 casos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 durante entrenamiento; 8.192 en evaluación |
| Tipos de cuantizacion | Q6_K (GGUF) |
| Idiomas soportados | inglés (en), italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único, 3.306.260.864 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer de 4.000 millones de parámetros, sobre el que se aplicó un ajuste fino con LoRA de rango 32 en Unsloth Studio. El entrenamiento utilizó 12.800 conversaciones sintéticas, con un tamaño de lote efectivo de 16 y una longitud de contexto de 4.096 tokens. Se seleccionó el checkpoint del paso 400 de una ejecución de 800 pasos (es decir, aproximadamente la mitad del entrenamiento), que posteriormente se fusionó con el modelo base y se cuantizó a Q6_K.

La innovación principal no es arquitectónica sino de dominio: el ajuste enseña al modelo a seleccionar herramientas de investigación, leer extractos y devolver JSON estructurado preservando cualificadores ("up to", "hasta"), además de distinguir entre resultados de búsqueda y evidencia recuperada. La evaluación se realizó con contexto de 8.192, temperatura 0, top_k 20, top_p 0.95, semilla 3407, max_tokens 2048, selección automática de herramientas y streaming desactivado. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés e italiano.
- Tool calling / function calling nativo (compatible con llama.cpp con soporte Qwen3 y `--jinja`).
- Extracción de información estructurada en JSON a partir de extractos de texto.
- Preservación de cualificadores y matices en la extracción (por ejemplo, "up to 42 Gbps").
- Distinción entre resultados de búsqueda y evidencia recuperada.
- Selección automática de herramientas de investigación (cuatro funciones definidas en `tools.json`).
- Razonamiento multi-paso orientado a flujos de investigación con herramientas.
- Capacidades generales heredadas del modelo base Qwen3-4B-Instruct-2507 (no medidas en esta ficha).

## Casos de uso

- Extracción de hechos estructurados en redacciones: el modelo recibe un extracto y devuelve un objeto JSON con campos como versión y rendimiento, preservando cualificadores; es adecuado porque fue entrenado específicamente para esta tarea con 12.800 conversaciones sintéticas.
- Orquestación de herramientas de investigación: la aplicación define las cuatro funciones en `tools.json` y el modelo decide qué herramienta invocar y con qué argumentos; encaja porque la evaluación mide llamadas nativas esperadas con argumentos correctos.
- Asistente de búsqueda documental bilingüe (inglés/italiano): gestiona consultas y extracción en ambos idiomas, con una tasa de acierto del 97,5% en la suite sintética de 160 casos.
- Verificación de afirmaciones frente a evidencia: el modelo distingue resultados de búsqueda de evidencia recuperada y omite afirmaciones no respaldadas (comportamiento observado en tres comparaciones en inglés de la evaluación).
- Pipelines de extracción de datos en lote: al ejecutarse con llama.cpp y temperatura 0, ofrece salidas deterministas y reproducibles, adecuadas para procesar grandes volúmenes de extractos.
- Prototipado local de agentes con tool calling: al ser un GGUF Q6_K de 3,3 GB, puede desplegarse en estaciones de trabajo sin GPU de datacenter, útil para desarrolladores que quieran probar flujos de agentes con herramientas simuladas.
- Evaluación de calidad de extracción en dominios técnicos: el ejemplo de la model card (versión 7.4.12, "up to 42 Gbps") muestra su uso para validar extracción de especificaciones técnicas.

## Benchmarks y rendimiento

La model card reporta una evaluación propia con 160 casos sintéticos retenidos (held-out), que cubren 20 familias de tareas y comparten estructuras con los datos de entrenamiento. Se ejecutaron ambos modelos localmente con el mismo prompt, definiciones de herramientas y servidor llama.cpp; los resultados de herramientas se simularon y no se ejecutaron herramientas reales.

| Modelo | Italiano | Inglés | Total |
|---|---:|---:|---:|
| Qwen3-4B-Instruct-2507 original | 36/80 | 33/80 | 69/160 (43,125%) |
| FreeBits FRAM CK400 | 79/80 | 77/80 | 156/160 (97,5%) |

Ambos modelos superaron 68 casos. FRAM solo superó 88, el original solo superó uno y ambos fallaron tres. FRAM omitió una afirmación no respaldada en tres comparaciones en inglés y usó una URL en lugar de la cadena de búsqueda solicitada en un caso en italiano. Además, se usó una suite de regresión separada de 96 casos para seleccionar el checkpoint y refinar el prompt; su resultado final de 96/96 es un resultado de desarrollo.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La fiabilidad en investigación en vivo y las capacidades generales no relacionadas con la tarea quedan sin medir.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q6_K ocupa 3.306.260.864 bytes (aproximadamente 3,3 GB); con overhead de contexto de 8.192 tokens, se estima un consumo de VRAM en torno a 4-5 GB (estimación no confirmada en la información disponible).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, aunque no se confirma en la documentación.
- Cabe en GPU de consumo: sí, por el tamaño del archivo (3,3 GB), aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (llama-server) con soporte Qwen3 y tool calling nativo, usando `--jinja --ctx-size 8192 --parallel 1`; también es compatible con endpoints (tag `endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en suite propia | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| FreeBits FRAM 4B v0.3 | 4.022.468.096 | 4.096 (entrenamiento) / 8.192 (evaluación) | 156/160 (97,5%) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.022.468.096 | no disponible | 69/160 (43,125%) | Apache 2.0 | Hugging Face |
| Alternativas de ~4B con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base Qwen3-4B-Instruct-2507, con una mejora de 54,375 puntos porcentuales en la suite sintética de 160 casos. No se han publicado comparaciones con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Los resultados de evaluación provienen de una suite sintética de 160 casos que comparte estructuras con los datos de entrenamiento; no miden fiabilidad en investigación en vivo ni capacidades generales.
- El resultado de 96/96 en la suite de regresión es un resultado de desarrollo (usado para seleccionar checkpoint y refinar el prompt), no una evaluación independiente.
- En la evaluación, FRAM omitió una afirmación no respaldada en tres comparaciones en inglés y usó una URL en lugar de la cadena de búsqueda solicitada en un caso en italiano.
- Riesgo de alucinación: la model card advierte de tratar el material recuperado como no confiable y de no conceder permisos de publicación basados en la salida del modelo.
- El modelo está orientado a un dominio muy acotado (asistente de investigación de FreeBits); su comportamiento fuera de ese dominio no está medido.
- Idiomas soportados: solo inglés e italiano; el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la aplicación debe implementar controles de acceso, presupuestos de peticiones y permisos de publicación por su cuenta.
- La aplicación debe implementar las cuatro funciones de herramientas, validar argumentos y devolver resultados; el modelo no ejecuta herramientas reales.
- La cuantización Q6_K puede introducir pérdidas de precisión frente a los pesos originales en precisión completa, aunque no se documenta el impacto.
- El repositorio tiene solo 30 descargas y 0 likes, y el nombre incluye el sufijo "OLD", lo que sugiere que puede haber versiones más recientes; no se confirma en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/lopicci255/FreeBits-FRAM-4B-v0.3-GGUF-OLD
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
