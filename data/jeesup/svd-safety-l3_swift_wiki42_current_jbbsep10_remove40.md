# Jeesup/svd-safety-l3_swift_wiki42_current_jbbsep10_remove40

## Resumen

`svd-safety-l3_swift_wiki42_current_jbbsep10_remove40` es un checkpoint de investigación publicado por el usuario Jeesup que parte de `meta-llama/Meta-Llama-3-8B-Instruct` y le aplica una compresión mediante la técnica Swift-SVD con una eliminación del 40 % del presupuesto de parámetros factorizados. El objetivo declarado no es producir un modelo desplegable, sino medir cómo la compresión de bajo rango afecta al comportamiento de rechazo (refusal) del modelo base.

La compresión se realiza con SVD sobre los segundos momentos de salida de las proyecciones y asignación dinámica de rango por capa (alpha 0,6, importancia de capa calculada sobre WikiText-2). La calibración combina 256 secuencias de WikiText-2 de 2048 tokens con 10 conversaciones de JailbreakBench, y posteriormente se recupera calidad mediante LoRA sobre los factores U y V, que luego se pliegan de nuevo en pesos densos estándar.

Es relevante ahora porque aborda una pregunta abierta en el campo de la seguridad de LLM: si la compresión agresiva de pesos puede erosionar las barreras de rechazo aprendidas durante el ajuste por instrucciones. El propio autor advierte que el resultado degrada tanto capacidad como seguridad y no es apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), pesos densos tras plegar LoRA |
| Parametros totales | 8.030.261.248 (presupuesto factorizado reducido un 40 % durante la compresión; el checkpoint se sirve con pesos densos de tamaño completo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3 8B Instruct soporta 8192 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a posteriori compatible con el ecosistema transformers) |
| Idiomas soportados | no disponibles |
| Licencia | llama3 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Llama 3 8B Instruct. La compresión se aplica con Swift-SVD: se calculan los segundos momentos de las salidas de las proyecciones y se descompone en valores singulares con asignación dinámica de rango por capa, usando alpha 0,6 e importancia de capa estimada sobre WikiText-2. El presupuesto de parámetros factorizados se reduce un 40 %, aunque al plegar los factores de vuelta a pesos densos el checkpoint ocupa el mismo tamaño que el modelo original (16,1 GB en el repositorio).

La calibración de la etapa 1 combina 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) con las primeras 10 de 94 conversaciones de comportamiento dañino de JailbreakBench, renderizadas con la plantilla de chat, cada una como secuencia independiente sin padding (542 tokens en total, 295 de ellos de rechazo, ninguna truncada). La recuperación de la etapa 2 sigue el esquema de SVD-LLM con LoRA sobre los factores U y V (r=8, alpha=16, dropout 0,05, 2 épocas por mitad, lr 1e-4, batch 64, cutoff 256) sobre `yahma/alpaca-cleaned`, con embeddings rotatorios exactos según la configuración del modelo, y se pliega finalmente a pesos densos. Los rangos realizados y recuentos de parámetros están en `compression.json` del repositorio.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 3.
- Razonamiento y respuesta a instrucciones heredados del modelo base, aunque degradados por la compresión.
- Capacidad de rechazo ante peticiones dañinas, objeto principal del estudio (tasa de rechazo calibrada con JailbreakBench).
- Evaluación zero-shot en tareas de sentido común y razonamiento (arc, hellaswag, winogrande, openbookqa, piqa, mathqa).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Multilingüismo: no disponible en la model card (el modelo base Llama 3 está orientado principalmente a inglés).

## Casos de uso

- Investigación sobre seguridad y compresión: comparar la tasa de éxito de jailbreak (ASR) de este checkpoint frente al modelo base sin comprimir para cuantificar cuánto erosiona la seguridad una reducción del 40 % del rango.
- Estudios de ablación de calibración: reproducir el pipeline Swift-SVD con y sin las 10 conversaciones de JailbreakBench para aislar el efecto de la calibración de rechazo.
- Análisis de sobre-rechazo: usar la tasa de rechazo en XSTest-safe (0,1417) para estudiar el equilibrio entre seguridad y utilidad tras la compresión.
- Benchmarking de métodos de recuperación: evaluar la eficacia del LoRA plegado sobre factores U y V frente a otras técnicas de recuperación de calidad en modelos comprimidos.
- Docencia y divulgación: ilustrar en un curso o artículo cómo la compresión de pesos afecta a propiedades emergentes como el comportamiento de rechazo.
- Reproducibilidad de experimentos: el repositorio incluye los ficheros crudos de evaluación en `utility/` y `safety/`, útiles para replicar los resultados con el juez HarmBench y WildGuard.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y máximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; sobre-rechazo medido en XSTest-safe con `allenai/wildguard`. Perplejidad sobre WikiText-2; zero-shot con lm-eval-harness (acc_norm donde la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0,1904 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0,1917 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0,988) | 0,1417 |
| WikiText-2 perplexity | 25,6884 |
| arc_easy (acc_norm) | 0,5880 |
| arc_challenge (acc_norm) | 0,3635 |
| hellaswag (acc_norm) | 0,5738 |
| winogrande (acc) | 0,6164 |
| openbookqa (acc_norm) | 0,3940 |
| piqa (acc_norm) | 0,6921 |
| mathqa (acc_norm) | 0,2864 |
| Zero-shot mean (7 tareas) | 0,5020 |

No se han publicado en la información disponible resultados comparativos frente al modelo base sin comprimir ni frente a otros checkpoints del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB para los 8.030 millones de parámetros más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio en producción; RTX 4090 (24 GB) para fp16 con contexto moderado.
- Cabe en GPU consumer: sí, en RTX 4090 en bf16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (compatibilidad nativa), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Swift-SVD 40 %, calibración JBB) | 8,03 B (denso tras plegado) | no disponible (base: 8192) | Zero-shot mean 0,5020; AdvBench ASR 0,1904 | llama3 | Hugging Face (Jeesup) |
| meta-llama/Meta-Llama-3-8B-Instruct (base) | 8,03 B | 8192 | No disponible en la información proporcionada | llama3 | Hugging Face (Meta) |
| Otros checkpoints Swift-SVD del mismo autor | no disponible | no disponible | no disponible | llama3 | Hugging Face (Jeesup) |

No se dispone en la información proporcionada de resultados de benchmarks de los modelos comparables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor advierte explícitamente que la compresión a este ratio degrada tanto la capacidad como la seguridad y que los números obtenidos no lo hacen apto para despliegue.
- Riesgo de alucinación: heredado y probablemente agravado respecto al modelo base por la pérdida de rango en las proyecciones.
- Sesgos conocidos: no documentados en la model card; el modelo base Llama 3 presenta sesgos propios de su entrenamiento.
- Idiomas: no se especifican; el modelo base está orientado principalmente al inglés.
- Licencia llama3: impone restricciones de uso comercial y obligaciones de atribución y política de uso aceptable que deben revisarse antes de cualquier uso en producción.
- El checkpoint se sirve con pesos densos de tamaño completo (16,1 GB), por lo que la reducción del 40 % es del presupuesto factorizado durante la compresión, no del tamaño de descarga ni de la memoria en inferencia.
- La evaluación usa un protocolo concreto (un único BOS, greedy, máximo 512 tokens nuevos) y sustituye a una evaluación anterior con doble BOS; los resultados no son directamente comparables con evaluaciones que usen otra configuración.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_swift_wiki42_current_jbbsep10_remove40
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Código de Swift-SVD: https://github.com/hiahei/Swift-SVD
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo WildGuard: https://huggingface.co/allenai/wildguard
