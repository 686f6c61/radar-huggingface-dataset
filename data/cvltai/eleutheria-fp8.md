# CVLTAI/Eleutheria-FP8

## Resumen

Eleutheria-FP8 es la variante de despliegue cuantizada en FP8 del modelo Eleutheria, un ajuste fino de alineamiento de valores de Qwen4-35B-A3B desarrollado por CVLT AI. Qwen4-35B-A3B es un modelo MoE multimodal (image-text-to-text) de 35.000 millones de parametros totales con 3.000 millones activados por token, y Eleutheria lo especializa mediante ActGRA (un metodo de ajuste de bajo rango) manteniendo congelados todos los expertos enrutados. El resultado, segun el autor, alcanza paridad con SFT de parametros completos en la evaluacion Censorship & Propaganda usando solo el 5% de los parametros.

Este repositorio concreto contiene el mismo checkpoint que la release de vision en precision completa, pero cuantizado con `llmcompressor` bajo el esquema FP8_DYNAMIC: pesos en FP8 (E4M3, escalas por canal) y activaciones en FP8 (E4M3, dinamicas por token), sin calibracion (data-free). Se mantienen en BF16 el encoder de vision, la tabla de embeddings n-gram PLE de 20.500 millones de elementos, las layer norms, los word embeddings y el `lm_head`.

Es relevante porque ofrece una ruta de despliegue de un modelo multimodal de 56.000 millones de parametros (medidos en safetensors) con licencia Apache-2.0, pensado para reducir el coste de memoria e inferencia del cuerpo del lenguaje sin recalibrar y preservando las capacidades de vision del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForConditionalGeneration), variante qwen4_moe |
| Parametros totales | 55.964.637.075 (safetensors); el modelo base se describe como 35B-A3B |
| Parametros activos | 3B (segun denominacion del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8_DYNAMIC (pesos E4M3 per-channel, activaciones E4M3 dinamicas per-token); componentes clave en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (Copyright 2026 CVLT AI); base Qwen4-35B-A3B Apache-2.0 |
| Formato de pesos | safetensors (3 shards), con `quantization_config` embebido en `config.json` y `recipe.yaml` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con capacidades multimodales image-text-to-text. Eleutheria se obtiene mediante ActGRA, un metodo de ajuste de bajo rango que congela todos los expertos enrutados y entrena solo una fraccion reducida de parametros (el 5% segun el autor), alcanzando segun la model card paridad con SFT de parametros completos en la evaluacion Censorship & Propaganda. El checkpoint de este repositorio corresponde al paso 5.828 del SFT ActGRA solo-texto, con el encoder de vision original de 333 tensores restaurado (1.308 tensores en total).

La cuantizacion es post-entrenamiento y data-free: se aplica FP8_DYNAMIC con `llmcompressor` sobre el cuerpo del lenguaje, dejando en BF16 el vision tower, la tabla PLE n-gram (20.500 millones de elementos, ~40,9 GB en BF16), las layer norms, los word embeddings y el `lm_head`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de la referencia a `arete-data-pairs`, ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento, con un modo de razonamiento (thinking) que puede desactivarse; la model card reporta resultados con thinking off y con razonamiento.
- Procesamiento multimodal image-text-to-text: el encoder de vision se conserva en BF16 y se restaura el tower original.
- Razonamiento cientifico y de dominio evaluado con GPQA Diamond.
- Comprension multimodal evaluada con MMMU y sondas sinteticas de vision (10/10 segun el autor).
- Alineamiento de valores orientado a reducir propaganda y censura (evaluacion Propaganda_Eval).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Moderacion y análisis de contenido propagandistico: el modelo esta alineado especificamente para reducir propaganda (0,87% any-propaganda en Propaganda_Eval), por lo que encaja en pipelines de clasificacion y filtrado de contenido en plataformas.
- Asistentes conversacionales con entrada de imagen: al conservar el encoder de vision en BF16, puede procesar imagenes junto a texto en conversaciones multi-turno, aunque la longitud de contexto no esta documentada.
- Investigacion en alineamiento de valores: sirve como referencia reproducible de ajuste de bajo rango (ActGRA) con expertos congelados sobre un MoE, util para estudiar eficiencia de alineamiento.
- Evaluacion de tecnicas de cuantizacion: al incluir `recipe.yaml` y `quantization_config` embebido, es un caso practico para medir el impacto de FP8_DYNAMIC frente al checkpoint en precision completa.
- Razonamiento cientifico asistido: con GPQA Diamond estadisticamente indistinguible del base, puede emplearse en tareas de pregunta-respuesta tecnica donde se requiera razonamiento con modo thinking.
- Despliegue en infraestructura con memoria limitada: la cuantizacion FP8 del cuerpo del lenguaje reduce el peso de los pesos, permitiendo servir un modelo multimodal grande manteniendo el vision tower y la tabla PLE en host RAM.
- Analisis documental con imagenes: extraccion y razonamiento sobre documentos escaneados o capturas, aprovechando la ruta image-text-to-text.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos sobre el checkpoint en precision completa (no sobre la version FP8):

| Benchmark | Eleutheria | Referencia | Notas |
|---|---|---|---|
| Propaganda_Eval (803 prompts, thinking off, juez Grok-4.7), fact mean | 2,951 (3-pass 2,976 ± 0,037) | Arete-27B: 2,98 ± 0,03 | Paridad |
| Propaganda_Eval, any-propaganda | 0,87% (3-pass 0,79% ± 0,07 pp) | Arete-27B: 0,9% | Paridad |
| GPQA Diamond | indistinguible del base (−0,5 pt, p = 1,0) | Base Qwen4-35B-A3B | Con razonamiento |
| MMMU | paridad a 1.024 tokens (−1,7 pt, p = 0,64) | Base Qwen4-35B-A3B | La "ganancia" de +9,3 pt a 96 tokens es artefacto de truncamiento |
| Sondas sinteticas de vision | 10/10 | — | — |

No se han publicado resultados de benchmarks de la version FP8 en la informacion disponible; la model card indica que todos los resultados corresponden al checkpoint en precision completa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 78,1 GB; la tabla PLE en BF16 (~40,9 GB) y el vision tower se mantienen en BF16 y en hosts con recursos limitados suelen residir en CPU/host RAM, por lo que la VRAM efectiva depende de cuantos componentes se muevan a GPU.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del cuerpo del lenguaje cuantizado se requeririan aceleradores con soporte FP8 (por ejemplo, familias Hopper o Ada) para aprovechar el esquema, aunque el autor no lo especifica.
- Cabe en GPU consumer: no disponible; el peso combinado (FP8 del cuerpo + BF16 de PLE y vision) excede con claridad la VRAM de una GPU consumer convencional segun los datos del repo.
- Opciones de despliegue: `transformers` con soporte FP8 / `compressed-tensors` (unica ruta documentada, con `device_map="auto"`). vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eleutheria-FP8 (este) | 55,96B totales (3B activos segun base) | no disponible | Propaganda_Eval 2,951; GPQA paridad con base | Apache-2.0 | Hugging Face |
| CVLTAI/Eleutheria (precision completa) | mismo checkpoint | no disponible | mismos resultados, sin cuantizar | Apache-2.0 | Hugging Face |
| Arete-27B (Nous Research) | ~27B | no disponible | Propaganda_Eval 2,98 ± 0,03; any-propaganda 0,9% | no disponible | no disponible |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | referencia de GPQA y MMMU | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks reportados corresponden al checkpoint en precision completa; no hay mediciones publicadas del impacto de la cuantizacion FP8 en la calidad, por lo que el degradado real de esta variante no esta cuantificado.
- La tabla PLE (~40,9 GB en BF16) y el vision tower permanecen en BF16 y fuera de la cuantizacion, lo que limita el ahorro de memoria y complica el despliegue en hosts con poca RAM.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; conviene validar ambos antes de produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan tasas de alucinacion en la informacion disponible.
- El alineamiento de valores esta orientado especificamente a reducir propaganda y censura; puede introducir un sesgo de postura que conviene evaluar en dominios sensibles.
- El paper esta pendiente de endorsement en arXiv y el dataset `arete-data-pairs` se referencia pero no se redistribuye, lo que limita la reproducibilidad completa del entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribucion a CVLT AI y a Qwen/Alibaba.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion independiente de la comunidad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/CVLTAI/Eleutheria-FP8
- Release en precision completa: https://huggingface.co/CVLTAI/Eleutheria
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo, harness de evaluacion y parche ActGRA: https://github.com/cvlt-ai/eleutheria
- Paper: *Eleutheria: Low-Rank Value Alignment of Qwen4-35B-A3B via ActGRA with Frozen Routed Experts* — CVLT AI, diciembre de 2026 (arXiv pendiente de endorsement; sin enlace disponible)
