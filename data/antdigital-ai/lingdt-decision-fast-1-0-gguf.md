# antdigital-ai/LingDT-Decision-Fast-1.0-GGUF

## Resumen

LingDT-Decision-Fast-1.0 es un modelo de decisión no autorregresivo desarrollado por Ant Digital AI (antdigital-ai), construido sobre el backbone Ling-3.0-Tiny. A diferencia de un LLM generativo, su propósito es resolver tareas de predicción estructurada: elección única (single-choice), puntuación (scoring), extracción de spans y decisión de enrutamiento. El repositorio publicado es la versión cuantizada en GGUF (BF16, Q8_0, Q5_K_M y Q4_K_M), pensada para inferencia local en CPU, en GPUs NVIDIA Hopper y para servir con vLLM o SGLang.

El modelo cuenta con 7.893.392.800 parámetros totales y una arquitectura de mezcla de expertos (MoE) combinada con cabezales de decisión adicionales (`decision_head`, `span_head`) que deben mantenerse junto al backbone GGUF. Es relevante ahora porque propone una alternativa no generativa frente a LLMs grandes para tareas cerradas de clasificación y extracción: en 15 benchmarks de elección única obtiene un 85,56% de macro accuracy, por delante de baselines de clase 4B y cerca de modelos de 27B en la comparativa publicada.

La licencia Apache 2.0 y la disponibilidad en cuantizaciones GGUF lo hacen directamente desplegable en entornos de producción con requisitos razonables de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) no autorregresiva con cabezales de decisión y de extracción de spans |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles, chino y arabe (segun tags del Hub); la model card declara en y zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone) + safetensors (cabezales `decision_head.safetensors`, `span_head.safetensors`) y JSON auxiliares (`decision_head.json`, `encoding_contract.json`) |

## Arquitectura y entrenamiento

LingDT-Decision-Fast-1.0 parte del backbone Ling-3.0-Tiny y sustituye la generación autorregresiva por un esquema de predicción estructurada. El modelo combina una arquitectura MoE con cabezales especializados: un `decision_head` para tareas de elección, puntuación y enrutamiento, y un `span_head` para extracción de fragmentos. La inferencia no decodifica texto token a token, sino que resuelve la decisión en una pasada, lo que reduce latencia en tareas cerradas.

La model card y el informe técnico asociado (arXiv:2612.26357) documentan las evaluaciones, pero la información proporcionada no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. El repositorio GGUF incluye los ficheros de configuración y los cabezales necesarios para reproducir el contrato de codificación (`encoding_contract.json`).

## Capacidades

- Elección única sobre opciones discretas (single-choice) con evaluación en 15 benchmarks.
- Puntuación (scoring) de opciones o candidatos.
- Extracción estructurada de spans sobre texto de entrada.
- Enrutamiento de agentes (agent routing) para seleccionar herramientas o flujos.
- Predicción estructurada no autorregresiva, sin generación libre de texto.
- Capacidades multilingües limitadas a los idiomas declarados (inglés, chino y, según etiquetas del Hub, árabe).
- Formato conversacional compatible con endpoints de inferencia estándar.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de intenciones en atención al cliente: el modelo puede asignar tickets a categorías discretas (por ejemplo, BANKING77 obtiene 93,90) sin generar texto, lo que reduce latencia y coste frente a un LLM generativo.
- Enrutamiento de agentes: en pipelines multi-herramienta, LingDT puede decidir qué herramienta invocar (JevBench-231: 94,81; Decision-v7-test: 85,50) antes de que un LLM ejecute la acción.
- Verificación de tipos y validación de código: con resultados de 84,31 en TypeSafe-102, sirve como clasificador de corrección de fragmentos de código frente a un conjunto de alternativas.
- Extracción de información estructurada: el `span_head` permite localizar entidades y campos en documentos; en la suite de extracción de 10 benchmarks logra un 66,65%.
- Filtrado de contenido y moderación: la decisión por opciones discretas es adecuada para etiquetar mensajes como apto/no apto o categorías de riesgo en tiempo real.
- Control de calidad en pipelines de datos: puede puntuar pares pregunta-respuesta o seleccionar la mejor respuesta entre candidatos generados por otros modelos.
- Inferencia local en CPU o GPU: las cuantizaciones GGUF Q4_K_M y Q5_K_M permiten desplegar el modelo en estaciones de trabajo sin GPU de gran capacidad.

## Benchmarks y rendimiento

Resultados agregados publicados en la model card:

| Capacidad | Suite de evaluacion | Metrica | Puntuacion |
|---|---|---|---|
| Eleccion unica | 15 benchmarks | Macro accuracy | 85,56% |
| Extraccion | 10 benchmarks | Macro extraction score | 66,65% |

Comparativa de elección única (extracto de los benchmarks publicados):

| Benchmark | LingDT-Decision-Fast-1.0 | SII-Decision-27B | start-lux-4b | H2O-4B | SII-Decision-4B |
|---|---|---|---|---|---|
| SemIf-144 | 93,75 | 97,92 | 93,75 | 93,75 | 90,28 |
| Scienthoon-pooled | 79,61 | 76,75 | 74,91 | 75,83 | 74,57 |
| WANLI-256 | 71,48 | 76,17 | 74,22 | 74,22 | 69,53 |
| TypeSafe-102 | 84,31 | 88,24 | 87,25 | 81,37 | 87,25 |
| JevBench-231 | 94,81 | 87,45 | 87,88 | 87,45 | 80,09 |
| BANKING77-3080 | 93,90 | 80,45 | 89,03 | 91,04 | 74,06 |
| Transfer-v9-dev | 83,56 | 80,59 | 79,92 | 77,72 | 72,47 |
| Decision-v7-dev | 85,52 | 84,97 | 86,47 | 84,41 | 80,85 |
| Decision-v7-test | 85,50 | 84,00 | 87,00 | 82,33 | 80,83 |
| Transfer-v4-dev | 83,84 | 83,38 | 84,60 | 82,32 | 78,05 |
| Transfer-v4-test | 87,35 | 87,96 | 87,96 | 84,30 | 81,10 |
| MASSIVE-en | 87,14 | 87,43 | 88,29 | 88,57 | 86,57 |

La model card destaca que la media macro de 85,56% supera en 1,80 puntos porcentuales a start-lux-4b, el mejor baseline de clase 4B incluido en la comparativa de 17 modelos.

## Requisitos de hardware

- Los pesos totales están en 7.893.392.800 parámetros. El repositorio GGUF ocupa 34,8 GB e incluye las cuatro cuantizaciones.
- Estimación orientativa de VRAM para inferencia (sin contar los cabezales adicionales): BF16 ~16 GB, Q8_0 ~8-9 GB, Q5_K_M ~5-6 GB, Q4_K_M ~4-5 GB. Estas cifras son estimaciones basadas en el número de parámetros, no datos publicados.
- GPU recomendadas: NVIDIA Hopper (H100/H200) para servicio con vLLM o SGLang, según USAGE.md. En GPUs de consumo, una RTX 4090 (24 GB) puede alojar con holgura la cuantización BF16 del backbone; tarjetas con 8-12 GB pueden usar Q4_K_M o Q5_K_M.
- Opciones de despliegue: inferencia local en Linux CPU, GPU NVIDIA Hopper, y servicio con vLLM o SGLang. También es ejecutable mediante runtimes GGUF compatibles (llama.cpp y derivados), aunque la model card solo documenta CPU local y vLLM/SGLang.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (macro, 15 benchmarks) | Licencia | Estado |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.0 | ~7,89B | no disponible | 85,56% | Apache 2.0 | Publicado (GGUF y safetensors) |
| SII-Decision-27B | ~27B | no disponible | 84,58% | no disponible | Referencia en comparativa |
| start-lux-4b | ~4B | no disponible | 83,76% (85,56 - 1,80) | no disponible | Referencia en comparativa |
| H2O-4B | ~4B | no disponible | no disponible | no disponible | Referencia en comparativa |

LingDT combina un tamaño intermedio (~7,9B) con una puntuación superior a un modelo de 27B y a baselines de 4B, y ofrece licencia Apache 2.0 y cuantizaciones GGUF publicadas, características que no se detallan en la información disponible para los modelos comparados.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni conversaciones abiertas, sino decisiones y spans estructurados. No debe emplearse como sustituto de un LLM conversacional.
- La longitud de contexto no está publicada; no se recomienda asumir ventanas amplias en producción sin verificarla.
- Los idiomas realmente evaluados son inglés y chino; la etiqueta del Hub incluye árabe, pero la model card no documenta evaluación en árabe.
- Las puntuaciones en extracción (66,65%) son notablemente inferiores a las de elección única, por lo que las tareas de extracción requieren validación con datos propios.
- En benchmarks concretos (WANLI-256, TypeSafe-102, Transfer-v9-dev, Decision-v7-test) otros modelos como SII-Decision-27B o start-lux-4b obtienen puntuaciones superiores, lo que invita a evaluar por caso de uso.
- Es necesario mantener junto al backbone GGUF los ficheros `hf_decision_head.py`, `decision_head.safetensors`, `decision_head.json`, `span_head.safetensors` y `encoding_contract.json`, así como respetar el contrato de codificación.
- La model card advierte que los benchmarks y notas de despliegue corresponden al modelo original en safetensors; el rendimiento con cuantizaciones GGUF puede variar.
- Riesgo de sesgo y de errores en decisiones fuera de la distribución de entrenamiento; se desconoce la composición del dataset.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0-GGUF
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0
- Backbone Ling-3.0-Tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- ModelScope: https://www.modelscope.cn/models/antdigital/LingDT-Decision-Fast-1.0
- OpenRouter: https://openrouter.ai/antdigital/lingdt-decision-fast-1.0:free
- Informe técnico: https://arxiv.org/abs/2612.26357
