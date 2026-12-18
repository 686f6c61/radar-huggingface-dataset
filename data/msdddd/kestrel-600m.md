# MSDDDD/Kestrel-600M

## Resumen

Kestrel-600M es un modelo de lenguaje de tipo decoder-only entrenado desde cero por un desarrollador independiente (MSDDDD) sobre una unica GPU NVIDIA RTX PRO 6000 Blackwell. Cuenta con 729 millones de parametros totales (496 millones fuera de la tabla de embeddings) y fue entrenado con 15.000 millones de tokens, lo que lo situa en la categoria de modelos pequenos de investigacion.

Es un modelo base, no ajustado para instrucciones: su funcion es continuar texto, no mantener conversaciones ni seguir ordenes. Su interes radica en que demuestra que es posible entrenar un modelo competitivo con Pythia-410M en tareas como HellaSwag o ARC con veinte veces menos tokens de entrenamiento, gracias a una mezcla de datos con un 40-45 % de codigo y el uso del optimizador Muon. Es el sucesor de Kestrel-330M, con 2,5 veces mas datos de entrenamiento y una mayor proporcion de codigo.

La arquitectura sigue el estilo Llama/Qwen3 (20 capas, hidden size 1536, GQA con 24 cabezas de atencion y 6 KV, SwiGLU, RMSNorm, QK-norm, RoPE con theta 500k) con una longitud de contexto de 2048 tokens y tokenizador Qwen2.5 de 151.936 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama/Qwen3 (20 capas, hidden 1536, GQA 24/6, SwiGLU 4096, RMSNorm, QK-norm, RoPE theta 500k, logit soft-cap 30) |
| Parametros totales | 728.891.392 (729M); 496M fuera de embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se especifican cuantizaciones oficiales) |
| Idiomas soportados | Ingles (etiqueta `en`); la mezcla de entrenamiento incluye ~13 % multilingue de FineWeb-2 y Wikipedia en 10 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo 1,5 GB) |

## Arquitectura y entrenamiento

El modelo emplea un decoder transformer clasico de 20 capas con hidden size 1536, 24 cabezas de atencion y 6 cabezas KV (GQA, head size 64), capas feed-forward SwiGLU de tamano 4096, RMSNorm, QK-norm, RoPE con theta 500k y embeddings atados (tied embeddings). Usa el tokenizador de Qwen2.5 (vocabulario de 151.936) y aplica un logit soft-cap final de 30. Los pesos cargan como Qwen3, pero un pequeno `modeling_kestrel.py` anade el logit soft-cap con el que se entreno, por lo que es obligatorio usar `trust_remote_code=True`.

El entrenamiento se realizo en bf16 con `torch.compile`, usando Muon para las matrices ocultas y AdamW para embeddings y normas, con un schedule warmup-stable-decay (500 pasos de warmup y decaimiento lineal en el ultimo 15 %). El batch fue de aproximadamente 1M de tokens por paso durante 14.305 pasos. La mezcla de datos aproximada: 40-45 % codigo (HTML, JavaScript, CSS, TypeScript y Python de The Stack, mas unos 20 lenguajes adicionales), 18 % texto web educativo (FineWeb-Edu), 8 % matematicas (FineMath), 7 % libros de texto sinteticos (Cosmopedia v2), 7 % Wikipedia y Project Gutenberg, y 13 % multilingue de FineWeb-2 y Wikipedia. En el ultimo 15 % (annealing) se incremento la proporcion de datos de mayor calidad (DCLM-Edu, FineWeb-Edu, matematicas, StackExchange, papers de peS2o, Wikipedia y una pequena parte de chat de smoltalk), reduciendo el codigo al 25 %.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin ajuste de instrucciones).
- Capacidad de razonamiento basica y respuesta a preguntas de opcion multiple evaluada en zero-shot (ARC-Easy, ARC-Challenge, HellaSwag).
- Generacion de codigo: entrenado con un 40-45 % de codigo en la mezcla, aunque la calidad del codigo generado es limitada (HumanEval pass@1 de 4,9).
- Matematicas basicas, con un 8 % de FineMath en el entrenamiento.
- Capacidad multilingue limitada: entrenado principalmente en ingles con un 13 % de datos multilingues.
- Sin soporte de tool calling, function calling, agentes ni modo de razonamiento extendido (es un modelo base).
- Sin capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre eficiencia de entrenamiento: sirve como referencia reproducible para estudiar el efecto de Muon, mezclas con alto contenido en codigo y schedules warmup-stable-decay en modelos de menos de 1.000 millones de parametros.
- Fine-tuning supervisado (SFT): al ser un modelo base con licencia Apache-2.0 y 729M de parametros, es adecuado como punto de partida para ajustar tareas concretas (clasificacion, extraccion, generacion de codigo especializado) en hardware modesto.
- Experimentos academicos de scaling laws: con 15B tokens y 729M de parametros, encaja en estudios comparativos frente a Pythia-410M o SmolLM-360M.
- Prototipado de pipelines de generacion de texto en local: su tamano permite cargarlo en GPUs de consumo y probar ideas de prompting o decoding antes de escalar a modelos mayores.
- Evaluacion de tecnicas de cuantizacion: el repo de 1,5 GB permite probar cuantizaciones GGUF/INT8/INT4 y medir degradacion en benchmarks.
- Generacion de texto tecnico en ingles: continuacion de documentacion, fragmentos de codigo o textos educativos, siempre con revision humana por la tasa de errores facticos y de coherencia.
- Base para destilacion o investigacion sobre datos sinteticos: su mezcla con Cosmopedia v2 y FineWeb-Edu lo hace util para estudiar el impacto de datos sinteticos en modelos pequenos.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor (evaluacion con el mismo script, conjuntos de test completos, log-likelihood scoring; HumanEval pass@1 greedy):

| Tarea | Kestrel-600M | Kestrel-330M | Pythia-410M | SmolLM-360M | Qwen2.5-0.5B |
|---|---|---|---|---|---|
| Tokens de entrenamiento | 15B | 6B | 300B | 600B | ~18T |
| HellaSwag (acc_norm) | 40,3 | 33,2 | 40,5 | 53,6 | 52,2 |
| ARC-Easy (acc) | 61,8 | 57,1 | 52,0 | 70,1 | 64,6 |
| ARC-Challenge (acc_norm) | 30,1 | 28,1 | 24,3 | 36,2 | 32,3 |
| HumanEval (pass@1) | 4,9 | 1,2 | 0,6 | 0,0 | 26,2 |

Kestrel-600M iguala a Pythia-410M en HellaSwag y lo supera claramente en ARC y HumanEval con 20 veces menos tokens de entrenamiento. SmolLM-360M y Qwen2.5-0.5B, entrenados con 40 a 1.200 veces mas datos, siguen siendo superiores en todas las tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, aproximadamente 1,5 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion INT8 alrededor de 0,8 GB; en INT4/GGUF alrededor de 0,4-0,5 GB.
- GPU recomendadas: cualquier GPU con 3-4 GB de VRAM es suficiente en bf16; el autor lo entreno en una NVIDIA RTX PRO 6000 Blackwell, pero para inferencia no se necesita ese nivel.
- Cabe en GPUs de consumo: si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4070, RTX 4090, entre otras, siempre que haya al menos 2-4 GB libres.
- Opciones de despliegue: transformers (con `trust_remote_code=True` obligatorio), text-generation-inference (tag `text-generation-inference` en el repo), endpoints compatibles; llama.cpp/Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | ARC-Easy | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Kestrel-600M | 729M | 2048 | 40,3 | 61,8 | 4,9 | Apache-2.0 | Hugging Face |
| Kestrel-330M | ~330M (no disponible exacto) | no disponible | 33,2 | 57,1 | 1,2 | no disponible | Hugging Face |
| Pythia-410M | 410M | 2048 | 40,5 | 52,0 | 0,6 | Apache-2.0 | Hugging Face |
| SmolLM-360M | 360M | no disponible | 53,6 | 70,1 | 0,0 | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | ~500M | 32.768 (segun documentacion de Qwen2.5) | 52,2 | 64,6 | 26,2 | Apache-2.0 | Hugging Face |

Kestrel-600M compite en la misma liga de modelos pequenos de 300-700M, pero con una inversion en datos muy inferior: es competitivo con Pythia-410M y queda por detras de SmolLM-360M y Qwen2.5-0.5B en tareas generales y de codigo.

## Limitaciones y advertencias

- Hechos: el autor advierte que afirma hechos incorrectos con seguridad; no debe usarse como fuente de informacion factual.
- Salidas largas: pierde coherencia y puede desviarse del tema tras uno o dos parrafos.
- Preguntas e instrucciones: no responde preguntas ni sigue instrucciones de forma fiable al ser un modelo base.
- Contenido sin filtrar: entrenado con texto web, puede producir contenido sesgado, ofensivo o desagradable; no se aplico ningun ajuste de seguridad.
- Codigo: el codigo generado suele parecer plausible pero es incorrecto con frecuencia.
- Licencia: pesos bajo Apache-2.0, pero los datos de entrenamiento provienen de datasets publicos con sus propias licencias y terminos de uso, que deben respetarse.
- Uso previsto: investigacion, experimentacion y fine-tuning; el autor lo desaconseja explicitamente para produccion.
- Requiere `trust_remote_code=True` para cargar el `modeling_kestrel.py` con el logit soft-cap; esto implica ejecutar codigo remoto del repositorio.
- Contexto limitado a 2048 tokens, insuficiente para tareas que requieran ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MSDDDD/Kestrel-600M
- Version chat: https://huggingface.co/MSDDDD/Kestrel-600M-Chat
- Modelo predecesor: https://huggingface.co/MSDDDD/Kestrel-330M
- Datasets citados en la model card: HuggingFaceFW/fineweb-edu, HuggingFaceTB/dclm-edu, HuggingFaceTB/smollm-corpus, HuggingFaceTB/finemath, bigcode/the-stack-dedup, wikimedia/wikipedia, manu/project_gutenberg, common-pile/stackexchange, common-pile/peS2o, HuggingFaceM4/WebSight, HuggingFaceFW/fineweb-2 (todos en https://huggingface.co/datasets/)
