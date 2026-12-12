# cmeister/tokenizer-lm-ablations

## Resumen

`cmeister/tokenizer-lm-ablations` es un artefacto de investigación publicado por el usuario cmeister que reúne 291 modelos de lenguaje entrenados desde cero con el objetivo de estudiar el efecto del tokenizador sobre el aprendizaje. Todos comparten arquitectura, corpus, orden de documentos y hiperparámetros, y difieren únicamente en el tokenizador empleado (98 tokenizadores, de los cuales 94 se distribuyen en el repositorio y 4 se citan sin redistribuir). No es un modelo listo para producción, sino una matriz de ablaciones controladas.

El trabajo se enmarca en el desarrollo del tokenizador de Apertus 2.0, financiado por la Swiss AI Initiative, y respalda tres publicaciones: un estudio cross-lingüe, TokEval (con su escala de tamano) y ablaciones de matemáticas y código. Los modelos se organizan en diez regímenes de entrenamiento que van desde 0,22B hasta 1,27B parámetros y entre 3,5B y 20B tokens de entrenamiento.

La relevancia actual es metodológica: ofrece por primera vez un conjunto abierto y sistemático para aislar la contribución del tokenizador en el rendimiento multilingüe y de código, con evaluaciones FLORES+ publicadas sobre bases comparables explícitas (`first200` frente a `full1012`). El repositorio ocupa 1.062,7 GB y requiere `trust_remote_code=True` para cargar cada submodelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (clase propia `nanochat_model.py`, no integrada en `transformers`) |
| Parametros totales | 0,22B / 0,38B / 0,60B / 1,27B según régimen |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, ejemplo de carga en `float32`) |
| Idiomas soportados | no disponible como lista; evaluación multilingüe vía FLORES+ (214 idiomas en la columna comparable `all`, 31 en `trained31`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con código de modelado propio en cada subcarpeta) |

## Arquitectura y entrenamiento

Cada modelo es un transformer decoder-only de la familia `nanochat`, definido en un fichero `nanochat_model.py` que se distribuye dentro de cada subcarpeta y exige `trust_remote_code=True`. Las configuraciones varían por régimen: 24 capas y anchura 1536 (1,27B parámetros), 16 capas y anchura 1024 (0,60B), 12 capas y anchura 768 (0,38B) y 8 capas y anchura 512 (0,22B). El régimen principal `std-1B` entrena 1,27B parámetros sobre 9,2B tokens con mezcla estándar; `mathcode-20B-from-scratch` eleva el cómputo a 20,0B tokens con mezcla de matemáticas y código; la escala `cross-scale-d*` usa 3,5B tokens.

El control experimental es estricto: dentro de un régimen, todos los modelos ven los mismos documentos en el mismo orden con los mismos ajustes de optimizador, y solo cambia el tokenizador, lo que altera la secuencia de tokens, el empaquetado de secuencias y la cantidad efectiva de texto por ventana de contexto. Se incluyen regímenes de continuación (`continue-10B`, `single-pass-continue-10B`), de paso único sin repetición de documentos (`single-pass-1B`) y de cómputo igualado por bytes (`byte-matched-1B`) o por tokens (`token-matched-1B`). El preprocesado antepone el token BOS a cada documento y los ficheros de tokenizador publicados no incluyen post-procesador que lo haga automáticamente: es responsabilidad del usuario anteponer el id, cuyo valor se indica en cada model card.

## Capacidades

- Generación de texto autoregresiva con modelos de 0,22B a 1,27B parámetros.
- Evaluación comparativa de tokenizadores sobre el mismo corpus y orden de documentos.
- Análisis multilingüe mediante FLORES+ BPB en dos bases (`first200` y `full1012`) y dos ámbitos (`all214` y `trained31`).
- Ablaciones específicas de matemáticas y código (69 modelos en el régimen `mathcode-20B-from-scratch`).
- Estudio de escalado mediante la escala `cross-scale-d8/d12/d16`.
- No se documentan tool calling, function calling, modo thinking, visión ni audio.
- No se documentan capacidades de agente ni razonamiento multi-paso.

## Casos de uso

- Investigación sobre tokenización: comparar 98 tokenizadores bajo idéntico corpus y orden de documentos para aislar su efecto en la perplejidad y en BPB, usando los pares de modelos del mismo régimen.
- Diseño de tokenizadores multilingües: emplear los resultados FLORES+ sobre 214 idiomas para decidir el vocabulario y las reglas de pre-tokenización de un tokenizador nuevo, como se hizo para Apertus 2.0.
- Estudio del efecto del tamano de vocabulario: los tokenizadores `bpe-nfc-clean-balanced-v64k`, `-v96k`, `-v128k`, `-v160k` y `-v200k` permiten medir el compromiso entre vocabulario y calidad con todo lo demás fijo.
- Análisis de eficiencia por bytes: los regímenes `byte-matched-1B` y `token-matched-1B` permiten separar el efecto del número de pasos del efecto del número de bytes vistos.
- Reproducibilidad de resultados académicos: cargar un submodelo concreto por subcarpeta para replicar una celda de la tabla de ablaciones o una figura de los artículos asociados.
- Docencia y formación: usar los modelos de 0,22B y 0,38B como ejemplo didáctico de entrenamiento desde cero y de evaluación controlada sin necesidad de clústeres grandes.
- Validación de pipelines de evaluación: probar arneses de evaluación multilingüe o de código contra modelos de comportamiento conocido y reproducible.

## Benchmarks y rendimiento

La información proporcionada solo documenta evaluaciones FLORES+ en bits por byte (BPB), sin cifras numéricas concretas por modelo. No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otras tareas estándar.

| Grupo de evaluación | Modelos | Idiomas en columna comparable | Base |
|---|---|---|---|
| `first200/all` | 115 | 214 | primeras 200 frases de FLORES+ devtest |
| `full1012/all214` | 69 | 214 | 1.012 frases de FLORES+ devtest |
| `full1012/trained31` | 105 | 31 | 1.012 frases, 31 idiomas entrenados |

Dos modelos carecen de evaluación FLORES+ y así se indica en sus model cards. Las cifras de `first200` y `full1012` no son intercambiables, y solo es válida la comparación dentro del mismo grupo.

## Requisitos de hardware

- VRAM estimada para inferencia en `float32`: aproximadamente 5,1 GB para 1,27B parámetros, 2,4 GB para 0,60B, 1,5 GB para 0,38B y 0,9 GB para 0,22B, antes de overhead de activaciones y KV cache.
- En `bfloat16` o `float16`: aproximadamente 2,5 GB, 1,2 GB, 0,8 GB y 0,4 GB respectivamente.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM sirve para los modelos de 1,27B en precisión reducida; A100, H100 o L40S para barridos masivos sobre los 291 modelos.
- Cabe en GPU de consumo: sí, los cuatro tamanos caben en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, incluso en `float32` para los modelos pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la arquitectura no está integrada en `transformers`, lo que complica esos despliegues.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio completo ocupa 1.062,7 GB; conviene descargar solo las subcarpetas necesarias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cmeister/tokenizer-lm-ablations` | 0,22B–1,27B | no disponible | Ablación de tokenizadores (291 modelos) | Apache 2.0 | Hugging Face |
| Pythia (EleutherAI) | 70M–12B | 2.048 tokens | Suite de escalado con checkpoints intermedios | Apache 2.0 | Hugging Face |
| OLMo (AI2) | 1B–7B | 2.048–4.096 tokens | Modelos abiertos con datos y recetas publicadas | Apache 2.0 | Hugging Face |
| SmolLM2 (Hugging Face) | 135M–1,7B | 8.192 tokens | Modelos pequenos para despliegue en dispositivo | Apache 2.0 | Hugging Face |

La comparación es aproximada: los tres alternativos son modelos de propósito general con contexto documentado y soporte amplio en herramientas de inferencia, mientras que esta suite está disenada exclusivamente para investigación controlada de tokenización y no declara longitud de contexto ni integración con ecosistemas de despliegue.

## Limitaciones y advertencias

- No es un modelo para producción: los tamanos (0,22B–1,27B) y el volumen de entrenamiento (3,5B–20B tokens) están pensados para ablaciones, no para calidad de uso final.
- Arquitectura no estándar: requiere `trust_remote_code=True` y ejecutar código Python distribuido en el repositorio, lo que implica revisión de seguridad antes de usarlo.
- El token BOS debe anteponerse manualmente; los tokenizadores publicados no lo hacen y el modelo recibiría entradas fuera de distribución si se omite.
- Las cifras FLORES+ de `first200` y `full1012` no son comparables entre sí; mezclarlas invalida cualquier conclusión.
- Solo se comparan modelos dentro del mismo grupo de evaluación y ámbito de idiomas; comparaciones cruzadas entre grupos no son válidas.
- No se documentan sesgos específicos, pero al ser modelos entrenados desde cero sobre corpus no descritos en detalle, el riesgo de sesgo y de alucinación es alto y no cuantificado.
- Idiomas soportados no declarados formalmente; la cobertura real depende del tokenizador y del corpus de cada régimen.
- El repositorio completo ocupa más de 1 TB, lo que exige planificación de almacenamiento y ancho de banda.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y la naturaleza de investigación del artefacto desaconsejan cualquier despliegue sin validación propia.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita el despliegue a `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/cmeister/tokenizer-lm-ablations
- Modelo citado, tokenizador Llama 3 8B: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Referencia al tokenizador Apertus (citado en la model card, sin URL explícita en la información disponible)
- Swiss AI Initiative (financiación, sin URL explícita en la información disponible)
- Artículos asociados (cross-lingual study, TokEval, math and code ablations): sin URL explícita en la información disponible
