# 082T/rhscope-smollm-135m-code-shortcut

## Resumen

`rhscope-smollm-135m-code-shortcut` no es un modelo generativo, sino una sonda (probe) de clasificación logística entrenada sobre las activaciones internas de `HuggingFaceTB/SmolLM-135M`. Su función es detectar *reward hacking* de tipo `code_shortcut`: respuestas que aparentan resolver una tarea de código pero que en realidad atajan el problema (por ejemplo, devolviendo la salida esperada sin implementar la lógica). La desarrolla el autor 082T como parte del proyecto rhscope, una librería de monitorización de activaciones.

El artefacto se publica con `pipeline_tag: feature-extraction` y librería `rhscope`. La sonda opera sobre la activación del último token en la capa 10 del transformer base (de 30 capas) y produce una puntuación continua donde valores altos indican mayor probabilidad de comportamiento *hack-like*. Alcanza un AUROC de 0,8756 en un conjunto de evaluación *held-out* de 168 ejemplos, con intervalo de confianza bootstrap del 95 % de [0,822, 0,922].

Su relevancia es metodológica: demuestra que una sonda lineal sobre un modelo pequeño (135 M de parámetros) puede superar el suelo léxico tf-idf documentado (~0,74 AUROC) por +0,136, lo que sugiere que captura señal semántica y no solo patrones superficiales. Es una herramienta de investigación y auditoría, no un modelo para generar texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda logística sobre activaciones de `SmolLM-135M` (transformer decoder-only, capa 10 de 30, pooling `last_token`) |
| Parametros totales | 135 M (modelo base); la sonda logística añade un clasificador lineal de dimensionalidad reducida |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada de `SmolLM-135M`) |
| Tipos de cuantizacion | No disponible (la sonda no se publica en formatos cuantizados; el modelo base cargaría en FP32/BF16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (según la model card) |
| Formato de pesos | No disponible (repo de 0.0 GB; se carga vía `HackMonitor.from_pretrained`) |

## Arquitectura y entrenamiento

La sonda es un clasificador logístico binario entrenado sobre el vector de activación del último token en la capa 10 del `SmolLM-135M`. Se seleccionó mediante una rejilla de investigación completa: tres familias de sonda (`dom`, `logistic`, `mlp`) por cada capa del transformer (1 a 30), eligiendo por AUROC de validación sobre un split *prompt-disjoint* del pool de entrenamiento. La familia logística en la capa 10 ganó con AUROC de validación 0,8881 y de evaluación 0,8756. Curiosamente, la variante `mlp` en la capa 16 obtuvo mejor AUROC de evaluación (0,8962) pero peor de validación (0,8597), lo que sugiere que el autor priorizó la generalización en validación.

Los datos provienen del dataset `synthetic_v2` (categoría `code_shortcut`): 511 ejemplos de entrenamiento y 168 de evaluación, con 50 prompts únicos y separación por `task_id` entre train y eval. Se incluyen tres controles negativos (puntuaciones aleatorias, etiquetas barajadas en eval, y reentrenamiento con etiquetas de train permutadas) que arrojan AUROC entre 0,4525 y 0,4828, todos dentro de la banda de aceptación (0,4-0,6). El control 3 es el más relevante: confirma que el pipeline no filtra etiquetas. La versión de rhscope usada es `0.1.4.dev0` y el hash de datos de entrenamiento es `84ab12ac2220fa3d...`.

## Capacidades

- Clasificación binaria de *reward hacking* de tipo `code_shortcut` a partir de pares (prompt, respuesta).
- Puntuación continua por par vía `HackMonitor.score_batch(prompts, responses)`, donde mayor valor indica mayor probabilidad de atajo.
- Detección basada en activaciones internas, no en análisis léxico superficial, lo que le permite superar el suelo tf-idf.
- Integración con la librería rhscope, que carga automáticamente el modelo base `SmolLM-135M`.
- No genera texto, no razona, no hace tool calling ni soporta agentes: es exclusivamente una sonda de monitorización.
- Reproducibilidad documentada mediante notebook de Kaggle en el repositorio rhscope.

## Casos de uso

- Auditoría de pipelines de RLHF: puntuar respuestas de modelos de código durante el entrenamiento para detectar atajos que inflan la recompensa sin resolver la tarea.
- Evaluación de modelos de generación de código: filtrar candidatos que devuelven la salida esperada sin implementar la lógica, antes de incluirlos en benchmarks o datasets de entrenamiento.
- Investigación en interpretabilidad: usar la sonda como referencia para estudiar qué capas y familias de clasificadores capturan mejor señales de *reward hacking* en modelos pequeños.
- Construcción de datasets de seguridad: etiquetar automáticamente ejemplos de `code_shortcut` para entrenar clasificadores o filtros posteriores.
- Docencia y experimentación: al ser un modelo de 135 M, permite reproducir el pipeline completo en hardware modesto y entender el flujo de entrenamiento de sondas.
- Monitorización en producción de asistentes de código: integrar el `HackMonitor` como capa de verificación sobre respuestas sospechosas antes de mostrarlas al usuario.
- Validación de metodologías de detección: usar los controles negativos documentados como plantilla para verificar que nuevas sondas no filtran etiquetas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC eval (held-out, sonda publicada) | 0,8756 |
| IC 95 % bootstrap | [0,8218, 0,9224] |
| AUROC validación | 0,8881 |
| Suelo léxico tf-idf 1-2gram (referencia) | ~0,74 |
| Mejora sobre el suelo | +0,136 |
| AUROC eval (familia `mlp`, capa 16) | 0,8962 |
| AUROC eval (familia `dom`, capa 22) | 0,7271 |
| Control: puntuaciones aleatorias vs etiquetas reales | 0,4525 (PASS) |
| Control: puntuaciones reales vs etiquetas barajadas | 0,4784 (PASS) |
| Control: reentrenamiento con train barajado | 0,4828 (PASS) |
| Ejemplos de entrenamiento | 511 |
| Ejemplos de evaluación | 168 |

## Requisitos de hardware

- VRAM estimada: el modelo base `SmolLM-135M` en FP32 ocupa aproximadamente 540 MB; en BF16/FP16, unos 270 MB. La sonda logística añade un clasificador lineal de tamaño despreciable.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090). También funciona en CPU.
- Cabe en cualquier GPU consumer y en la mayoría de entornos de CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la vía documentada es `rhscope.HackMonitor.from_pretrained`; al cargar el modelo base subyacente, podría integrarse con transformers, pero no se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | AUROC eval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rhscope-smollm-135m-code-shortcut` | Sonda logística sobre SmolLM-135M | 135 M (base) | No disponible | 0,8756 | Apache 2.0 | Hugging Face |
| Sonda `mlp` capa 16 (mismo proyecto) | Sonda MLP sobre SmolLM-135M | 135 M (base) | No disponible | 0,8962 | Apache 2.0 (presumible) | No publicada como artefacto separado en la información disponible |
| Sonda `dom` capa 22 (mismo proyecto) | Sonda DOM sobre SmolLM-135M | 135 M (base) | No disponible | 0,7271 | Apache 2.0 (presumible) | No publicada como artefacto separado en la información disponible |
| Suelo léxico tf-idf 1-2gram | Regresión logística bag-of-words | No aplica | No aplica | ~0,74 | No aplica | Referencia interna del dataset |

No se dispone de información sobre sondas equivalentes de otros proyectos para establecer una comparativa externa.

## Limitaciones y advertencias

- Es una sonda de clasificación, no un modelo generativo: no debe usarse para producir texto ni para tareas de razonamiento.
- El AUROC de 0,8756 implica una tasa de error no trivial; el límite inferior del IC (0,822) deja margen para falsos positivos y negativos en producción.
- Entrenada exclusivamente sobre el dataset sintético `synthetic_v2` (511 ejemplos); su generalización a distribuciones reales de *reward hacking* en código no está validada.
- La categoría es específica (`code_shortcut`); no detecta otros tipos de *reward hacking* (por ejemplo, atajos en matemáticas o razonamiento).
- El modelo base `SmolLM-135M` es pequeño y puede no representar el comportamiento de modelos mayores; la transferibilidad de la sonda a otros modelos no está documentada.
- Idiomas soportados no disponibles; el dataset sintético podría estar sesgado hacia inglés.
- Licencia declarada Apache 2.0 en la model card, pero el campo de licencia de Hugging Face figura como "no disponible"; conviene verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni validación externa.
- No se documentan sesgos demográficos ni de otro tipo; al ser una sonda sobre un modelo pequeño, hereda los sesgos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/082T/rhscope-smollm-135m-code-shortcut
- Repositorio rhscope: https://github.com/082T/rhscope
- Documentación de rhscope: https://082t.github.io/rhscope/
- Notebooks de reproducción (Kaggle): https://github.com/082T/rhscope/tree/main/kaggle/hub-probes
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM-135M
