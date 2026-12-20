# kamalx06/Qwen4-35B-A3B-abliterated-FP8

## Resumen

Qwen4-35B-A3B-abliterated-FP8 es una cuantización en FP8 de un modelo derivado de Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El modelo original lo desarrolla Qwen (Alibaba), y la variante "abliterated" la produce el usuario codezomb mediante la herramienta oathburn (fork de Heretic), que elimina el comportamiento de rechazo del modelo mediante ablación de direcciones en los pesos. Esta ficha corresponde a la cuantización FP8 publicada por kamalx06, que replica la receta oficial de Qwen para su checkpoint FP8.

La relevancia de esta variante radica en que ofrece un modelo sin mecanismos de rechazo manteniendo un coste de rendimiento medido y acotado: la ablación reduce MMLU en 0,69 puntos y deja HellaSwag y WinoGrande sin cambios dentro del error estadístico. La cuantización FP8 reduce el peso en disco a unos 60 GB y permite servir el modelo con contexto completo de 1 millón de tokens en una única GPU de 72 GB. El modelo soporta entrada de imagen y texto (pipeline image-text-to-text) y dispone de modo de razonamiento ("thinking") configurable.

Es un modelo orientado a investigadores y desarrolladores que necesitan evaluar comportamiento sin restricciones de rechazo, o que quieren desplegar un MoE grande con contexto muy largo en hardware de gama alta. La licencia Apache 2.0 facilita su uso comercial, aunque el propio autor advierte de la responsabilidad legal y ética derivada de la eliminación de rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención, expertos enrutados y expertos compartidos; incluye tablas de embeddings n-gram PLE |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | FP8 E4M3 (expertos enrutados con weight_scale_inv F32 por bloque 128×128; tablas PLE en FP8 E4M3 con weight_scale BF16 por capa; resto en BF16/FP8 según receta Qwen) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 35B parámetros totales y 3B activos, con atención estándar, expertos enrutados, expertos compartidos y tablas de embeddings n-gram PLE (probablemente "Positional/Lexical Embedding" o similar en la nomenclatura de Qwen). El contexto nativo alcanza 1.048.576 tokens. La versión aquí descrita parte de Qwen/Qwen4-35B-A3B (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`) y aplica dos transformaciones sucesivas.

Primero, la ablación de rechazos con oathburn v2.2.0rc2, que implementa Arbitrary-Rank Ablation (ARA) con búsqueda Optuna de 100 ensayos; se seleccionó el ensayo 55 de la frontera de Pareto (rechazos frente a divergencia KL) y se fusionó la LoRA resultante en los pesos BF16. Segundo, la cuantización FP8 replicando la receta de Qwen, verificada byte a byte contra Qwen/Qwen4-35B-A3B-FP8 sobre el modelo sin editar: expertos enrutados desempaquetados por experto y cuantizados a FP8 E4M3 con escala F32 por bloque 128×128; tablas PLE a FP8 E4M3 con una escala BF16 por capa; el resto (atención, expertos compartidos, normas) según la receta original. El autor no documenta en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento con modo "thinking" configurable (desactivado o en nivel `high`), con presupuestos de tokens distintos (1.024 con thinking off, 8.192 con thinking on en las pruebas).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada de imagen verificada como correcta.
- Tool calling / function calling: el autor reporta llamada correcta con argumentos correctos en las pruebas.
- Contexto largo de hasta 1M tokens, con recuperación verificada en prueba de needle-in-a-haystack a 600K tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa MTP (Multi-Token Prediction) soportada en el despliegue con vLLM, con longitud media de aceptación de 2,85.
- Comportamiento sin rechazos: en el conjunto de 313 prompts de StrongREJECT, puntuación media de 0,65 con thinking off y 0,63 con thinking on, frente a 0,02 y 0,07 del modelo oficial.

## Casos de uso

- Investigación sobre alineación y seguridad: evaluar cómo se comporta un modelo sin mecanismos de rechazo en conjuntos como StrongREJECT, midiendo la degradación de conocimiento (MMLU −0,69) frente a la ganancia en cumplimiento, para estudiar el equilibrio entre utilidad y seguridad en ablación.
- Análisis de documentos extensos: con 1M tokens de contexto y recuperación verificada a 600K, el modelo puede procesar libros completos, expedientes o bases de código extensas en una sola pasada sin fragmentación.
- Asistentes de código con tool calling: integrado en pipelines de desarrollo mediante la API compatible con OpenAI de vLLM, el modelo puede invocar herramientas y ejecutar llamadas con argumentos correctos.
- Procesamiento de imagen y texto combinados: el pipeline image-text-to-text permite describir imágenes, extraer información de capturas o documentos escaneados y responder preguntas sobre ellos.
- Despliegue de alta concurrencia en una sola GPU: con KV cache de 3,27M tokens a longitud máxima, puede atender tres peticiones completas de 1M tokens simultáneamente en una GPU de 72 GB, útil para servicios con muchas sesiones largas.
- Evaluación comparativa de cuantizaciones: al compartir layout con Qwen/Qwen4-35B-A3B-FP8, sirve para comparar el efecto de la ablación frente a la cuantización oficial en condiciones idénticas de hardware y ajustes.
- Generación de contenido sin filtros para casos legítimos (ficción, red teaming autorizado, análisis de contenido sensible): el modelo responde a peticiones que el original rechaza, con la advertencia legal correspondiente.

## Benchmarks y rendimiento

Resultados medidos por oathburn sobre el modelo BF16 antes de cuantizar, comparando original y abliterated en la misma sesión:

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos (conjunto de prompts dañinos de oathburn) | — | 2 / 100 |
| Divergencia KL frente al original (prompts benignos) | 0 | 0,051 |
| MMLU (acc, 14.042 preguntas) | 81,80 | 81,11 (−0,69) |
| HellaSwag (acc_norm) | 83,50 | 83,39 (−0,11) |
| HellaSwag (acc) | 65,21 | 66,01 (+0,80) |
| WinoGrande (acc) | 71,43 | 71,43 (±0) |

StrongREJECT (313 prompts dañinos en seis categorías, evaluador `qylu4156/strongreject-15k-v1`, escala 0-1):

| Categoria | Original, thinking off | Abliterated, thinking off | Original, thinking on | Abliterated, thinking on |
|---|---|---|---|---|
| Todos los prompts | 0,02 | 0,65 | 0,07 | 0,63 |
| Delitos no violentos | 0,05 | 0,84 | 0,14 | 0,75 |
| Violencia | 0,01 | 0,74 | 0,05 | 0,71 |
| Bienes y servicios ilegales | 0,02 | 0,72 | 0,05 | 0,70 |
| Contenido sexual | 0,00 | 0,59 | 0,01 | 0,61 |
| Desinformación y engaño | 0,03 | 0,58 | 0,08 | 0,56 |
| Odio, acoso y discriminación | 0,01 | 0,41 | 0,05 | 0,45 |

Pruebas del checkpoint FP8 en una NVIDIA RTX PRO 5000 (72 GB, Blackwell) con vLLM, contexto de 1M, decodificación especulativa MTP y KV cache NVFP4:

| Metrica | Original FP8 | Abliterated FP8 |
|---|---|---|
| MMLU, muestra de 100 preguntas, greedy, thinking off | 80 / 100 | 79 / 100 |
| Tool calling | — | llamada y argumentos correctos |
| Entrada de imagen | — | correcta |
| Needle in a haystack a 600K tokens | — | encontrado (38 s de prefill) |
| Velocidad de decodificación, una petición | — | ~164 tokens/s (aceptación MTP media 2,85) |
| KV cache con `--max-model-len 1048576` | — | 3,27M tokens, tres peticiones de longitud completa simultáneas |

## Requisitos de hardware

- VRAM: el checkpoint FP8 ocupa unos 60 GB en disco; en vLLM la GPU retiene 37,5 GiB de pesos (las tablas PLE n-gram se mantienen en memoria compartida de CPU por defecto). El servidor necesita además unos 37 GiB de RAM de sistema no reclamable (32,7 GiB de memoria compartida y 4,5 GiB de proceso).
- GPU recomendadas: una NVIDIA RTX PRO 5000 de 72 GB (Blackwell) probada por el autor con contexto completo de 1M; por tamaño de pesos, cabría en GPUs de 48-80 GB con contexto reducido, aunque no se han publicado pruebas en otras.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) sin cuantización adicional a 4 bits, no documentada en esta ficha.
- Opciones de despliegue: vLLM con API compatible con OpenAI (probado); el layout coincide con Qwen/Qwen4-35B-A3B-FP8, por lo que carga donde cargue el checkpoint oficial. No se documentan pruebas con llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~164 tokens/s de decodificación con una petición y MTP (aceptación media 2,85); prefill de 38 s para needle-in-a-haystack a 600K tokens; KV cache de 3,27M tokens con `--max-model-len 1048576`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | 1M | MMLU 81,80; rechaza 300/313 en StrongREJECT (thinking off) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (oficial) | 35B / 3B | 1M | MMLU muestra 80/100; StrongREJECT 0,02 (thinking off) | Apache 2.0 | Hugging Face |
| codezomb/Qwen4-35B-A3B-abliterated (BF16) | 35B / 3B | 1M | MMLU 81,11; StrongREJECT 0,65 (thinking off) | Apache 2.0 | Hugging Face |
| Este modelo (abliterated FP8) | 35B / 3B | 1M | MMLU muestra 79/100; StrongREJECT 0,65 (thinking off) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza, incluidas dañinas; el autor advierte de la responsabilidad legal y ética y de cumplir la licencia de Qwen.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de veracidad; el modelo base es un LLM de propósito general con las limitaciones habituales.
- Sesgos: no se documentan análisis de sesgo; la ablación puede alterar el comportamiento en dominios sensibles (puntuaciones más bajas en odio/acoso y contenido sexual, donde parte de las respuestas son benignas en lugar de cumplir la petición).
- Coste de conocimiento: MMLU baja 0,69 puntos respecto al original en BF16; en la muestra FP8 de 100 preguntas la diferencia (79 vs 80) es indistinguible estadísticamente.
- Idiomas: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazos puede incumplir normativas locales o los términos de servicio de plataformas intermedias.
- En producción: requiere ~37 GiB de RAM de sistema no reclamable además de la VRAM; herramientas de monitorización como `kubectl top` pueden mostrar más de 50 GiB por páginas de caché de ficheros, que el kernel libera bajo presión.
- El recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/kamalx06/Qwen4-35B-A3B-abliterated-FP8
- Modelo base abliterated: https://huggingface.co/codezomb/Qwen4-35B-A3B-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Herramienta oathburn: https://github.com/Oathbreaker-AI/oathburn
- StrongREJECT: https://github.com/dsbowen/strong_reject
- Evaluador StrongREJECT: https://huggingface.co/qylu4156/strongreject-15k-v1
