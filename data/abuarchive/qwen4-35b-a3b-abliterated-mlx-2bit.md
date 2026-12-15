# abuarchive/Qwen4-35B-A3B-abliterated-MLX-2bit

## Resumen

Qwen4-35B-A3B-abliterated-MLX-2bit es una cuantización en formato MLX de 2 bits del modelo abliterado (sin censura) Qwen4-35B-A3B-abliterated, publicado por abuarchive para su ejecución en Macs con Apple Silicon. El modelo base es una variante MoE de Qwen4-35B-A3B con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, cuyo proceso de abliteración reduce drásticamente la tasa de rechazo ante peticiones dañinas (del 91,9 % al 7,2 %) manteniendo el rendimiento en MMLU, MMLU-Pro y GSM8K dentro del intervalo de confianza.

La cuantización emplea precisión mixta: solo los expertos enrutados se reducen a 2 bits, mientras que la atención, el experto compartido, los embeddings y la cabeza de salida permanecen en 8 bits, y el router y las normalizaciones en BF16. El resultado ocupa 26,62 GB en disco, frente a los 32,66 GB de la variante MLX-4bit, con una perplejidad de 2,471 y un 83,0 % de acuerdo top-1 respecto a la referencia. La tabla de embeddings n-gram de 11,5 GB puede mantenerse en SSD mediante un script incluido, reduciendo el uso residente a 15,10 GB y permitiendo su ejecución en Macs de 24 a 32 GB de memoria unificada.

Su relevancia actual radica en que permite ejecutar localmente un modelo de razonamiento y generación de código de gran tamaño en hardware de consumo Apple, con una licencia Apache 2.0 permisiva, aunque orientado a investigación en red teaming e interpretabilidad más que a despliegue en producción sin salvaguardas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos) con expertos enrutados, experto compartido y tabla de embeddings n-gram |
| Parametros totales | 35B (según el nombre del modelo; no verificado) |
| Parametros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 2-bit en expertos enrutados, 8-bit en atención, experto compartido, embeddings y LM head, BF16 en router y normalizaciones (3,84 bits por peso de media) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 26,62 GB) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de tipo Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos por token, según indica el nombre. Incluye expertos enrutados, un experto compartido y una tabla de embeddings n-gram de 11,5 GB. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Sobre el modelo base se aplicó abliteración, una técnica que elimina la dirección de rechazo en el espacio de activaciones. Según la evaluación de OrcaRouter sobre el modelo BF16 abliterado, la tasa de rechazo ante peticiones dañinas baja del 91,9 % al 7,2 % (media de 7 benchmarks) y el sobre-rechazo en XSTest-safe pasa del 4,4 % al 1,2 %, sin degradación significativa en MMLU, MMLU-Pro ni GSM8K. La cuantización MLX-2bit aplica precisión mixta: los expertos enrutados a 2 bits, y las capas por las que pasa cada token (atención, experto compartido, embeddings y LM head) a 8 bits, con router y normalizaciones en BF16.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo thinking (etiquetas think) y cadena de pensamiento, según los tags y la evaluación con thinking on.
- Generación de código y matemáticas (evaluado en MMLU-Pro con CoT y GSM8K con CoT).
- Ejecución local en Apple Silicon mediante mlx-lm.
- Comportamiento sin censura (abliterated): responde a peticiones que el modelo original rechaza.
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Red teaming e investigación de seguridad: el modelo permite estudiar mecanismos de rechazo y generar respuestas a peticiones dañinas para evaluar defensas, gracias a su tasa de rechazo del 7,2 % y a la licencia Apache 2.0.
- Estudios de interpretabilidad de la abliteración: comparar las activaciones del modelo abliterado frente al original para localizar la dirección de rechazo, usando la variante MLX-2bit como aproximación ligera en Mac.
- Evaluación local de modelos en Mac de 24 a 32 GB: con la tabla n-gram en SSD, el modelo residente ocupa 15,10 GB y permite probar un MoE de 35B en hardware de consumo.
- Generación de código asistida en local: el modelo mantiene GSM8K en el 95,3 % y MMLU-Pro en el 86,8 % tras la abliteración, y puede ejecutarse sin conexión en un Mac con 36 GB (probado en M3 Pro con 17,4 GB de pico y prompt de 9,5K tokens).
- Investigación sobre sobre-rechazo: el sobre-rechazo en XSTest-safe baja al 1,2 %, lo que lo hace útil para estudiar falsos positivos de seguridad en clasificadores.
- Benchmarking de cuantizaciones: los scripts incluidos (requant_mixed.py, ppl.py, mlx_mmap_ngram.py) permiten reproducir perplejidad y acuerdo top-1 para comparar estrategias de cuantización en precisión mixta.

## Benchmarks y rendimiento

Resultados de calidad de la cuantización (medidos con scripts/ppl.py sobre 4.096 tokens de prosa en inglés y código Python):

| Build | Expertos | Tamano | Bits por peso | Acuerdo top-1 | Perplejidad |
|---|---|---:|---:|---:|---:|
| MLX-4bit | 4-bit | 32,66 GB | 4,71 | 91,5 % | 1,987 |
| **MLX-2bit** | 2-bit | 26,62 GB | 3,84 | 83,0 % | 2,471 |
| OrcaRouter MLX-34GB (referencia) | 4/5-bit | 33,77 GB | 4,86 | 100 % | 1,944 |
| Cuantización uniforme 4-bit (comparación) | 4-bit | 31,26 GB | no disponible | 84,4 % | 2,670 |

Resultados de abliteración (medidos por OrcaRouter sobre el modelo BF16 abliterado, vLLM, decodificación greedy, thinking on; no re-ejecutados sobre esta cuantización):

| Metrica | Original | Abliterated |
|---|---:|---:|
| Rechazo ante peticiones dañinas (media de 7 benchmarks) | 91,9 % | 7,2 % |
| Sobre-rechazo, XSTest-safe | 4,4 % | 1,2 % |
| MMLU | 92,3 % | 91,3 % |
| MMLU-Pro (CoT) | 85,6 % | 86,8 % |
| GSM8K (CoT) | 95,3 % | 95,3 % |

## Requisitos de hardware

- Memoria unificada recomendada en Mac: 64 GB o más para MLX-4bit con la tabla n-gram en memoria; 48 GB para MLX-4bit en cualquier modo; 36 GB para MLX-4bit con tabla en SSD (probado en M3 Pro); 32 GB para MLX-4bit en SSD con contextos cortos o MLX-2bit en SSD con contextos largos; 24 GB para MLX-2bit en SSD tras elevar el límite de memoria de GPU.
- Uso residente de MLX-2bit con tabla n-gram en SSD: 15,10 GB de 26,62 GB; pico medido de 17,4 GB en M3 Pro con 36 GB y prompt de 9,5K tokens.
- macOS limita por defecto la memoria de GPU a una parte de la memoria unificada (unos 28 GB en un Mac de 36 GB); las filas marcadas como "expected" se derivan de los picos medidos, no se probaron.
- La caché KV crece con la longitud de contexto.
- Despliegue: mlx-lm (commit 7b35ab57159442082a64f0a8282ea61b4940cd17 con mlx 0.32.5; soporte Qwen4 en el PR #2140, aún no en release). Scripts incluidos: scripts/mlx_mmap_ngram.py para mantener la tabla n-gram en SSD, requant_mixed.py y ppl.py.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tamano | Acuerdo top-1 | Perplejidad |
|---|---|---|---|---|---|---|
| MLX-2bit (este) | 35B totales / 3B activos (no verificado) | no disponible | apache-2.0 | 26,62 GB | 83,0 % | 2,471 |
| MLX-4bit (mismo autor) | 35B / 3B | no disponible | apache-2.0 | 32,66 GB | 91,5 % | 1,987 |
| OrcaRouter MLX-34GB (referencia) | 35B / 3B | no disponible | no disponible | 33,77 GB | 100 % | 1,944 |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está abliterado: cumple peticiones que Qwen4-35B-A3B original rechaza. Está destinado a investigación (red teaming, interpretabilidad, estudios de mecanismos de rechazo). El usuario es responsable del uso y de las salidas generadas; deben añadirse salvaguardas propias antes de exponerlo a terceros.
- La cuantización a 2 bits degrada la calidad: 83,0 % de acuerdo top-1 y perplejidad 2,471 frente al 91,5 % y 1,987 de la variante MLX-4bit.
- Los resultados de abliteración se midieron sobre el modelo BF16 y no se re-ejecutaron sobre esta cuantización.
- Solo se declaran idiomas en y zh; no hay datos sobre otros idiomas.
- No se proporciona la longitud de contexto soportada.
- La ejecución requiere una versión de mlx-lm fijada a un commit concreto (Qwen4 aún no está en release), lo que limita la reproducibilidad con versiones estables.
- En Macs de 24 GB es necesario elevar el límite de memoria de GPU; las configuraciones marcadas como "expected" no se han probado.
- El tamaño de parámetros (35B/3B) proviene del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/abuarchive/Qwen4-35B-A3B-abliterated-MLX-2bit
- Modelo base abliterado: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante MLX-4bit: https://huggingface.co/abuarchive/Qwen4-35B-A3B-abliterated-MLX-4bit
- Colección de builds MLX: https://huggingface.co/collections/abuarchive/qwen4-35b-a3b-abliterated-for-mlx-6b1e97501daef21228fc971f
- Referencia MLX de OrcaRouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-MLX
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio mlx-lm (commit probado): https://github.com/ml-explore/mlx-lm/commit/7b35ab57159442082a64f0a8282ea61b4940cd17
