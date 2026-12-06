# Liljom/Qwen3.8-27B-Quickthinker5-W4A16-AutoRound-fast

## Resumen

Qwen3.8-27B-Quickthinker5-W4A16-AutoRound-fast es una variante experimental del modelo Qwen3.8-27B de Alibaba (familia Qwen3) que combina una cuantizacion int4 W4A16 generada con Intel AutoRound con una edicion de pesos de bajo rango orientada a reducir el numero de tokens de razonamiento. El autor del repositorio es Liljom, que parte del trabajo de cuantizacion de dbirks y del ajuste "Quickthinker" (alpha 5) de Reflex Labs, y lo integra en la variante "fast" que el stack de servicio HyperQwen ejecuta en una unica RTX 3090.

El modelo es multimodal (pipeline image-text-to-text) y esta pensado como artefacto de investigacion, no como recomendacion de produccion. La edicion modifica dos matrices `mlp.down_proj` (capas 52 y 56) que pasan a almacenarse en BF16 por quedar fuera del rango representable en int4, y retoca 12 filas del `lm_head` (y del cabezal borrador MTP) que actuan como "hedge tokens". Segun la evaluacion del autor, esto reduce los tokens de razonamiento un 23 % y el tiempo de reloj un 19 %, a costa de perder precision en la tarea mas dificil y degradar la tasa de aceptacion de MTP.

Es relevante porque documenta con detalle un caso de edicion de pesos sobre un modelo ya cuantizado y porque expone los compromisos reales (calidad, MTP, cache KV) de aplicar tecnicas de "menos pensamiento" en un modelo de 27B servido en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (familia Qwen3.8), con modulo MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 6.260.690.960 (segun safetensors; el nombre comercial indica 27B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; la cache KV medida alcanza 219.065 tokens en la configuracion de evaluacion |
| Tipos de cuantizacion | int4 W4A16, group size 128, simetrica, formato compressed-tensors; `lm_head` en int4 GPTQ; L52 y L56 `mlp.down_proj` en BF16 |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), compatible con vLLM mediante parches de HyperQwen |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer denso de la familia Qwen3 con capacidad de entrada imagen-texto y un modulo MTP que actua como borrador para decodificacion especulativa (k = 4 en la evaluacion). Sobre el se aplica una cuantizacion post-entrenamiento AutoRound int4 W4A16 (group 128, simetrica) publicada por dbirks, y despues la variante "fast" de HyperQwen, que sustituye el `lm_head` por uno int4 GPTQ, el modulo MTP por uno int4 y el cabezal borrador por una version de 40.960 filas procedente de syvai/qwen3.8-27b-3090-fast-variant.

La edicion Quickthinker alpha 5 es un cambio de pesos de muy bajo rango (0,00027 % segun Reflex Labs). Concretamente, fija columnas aisladas de L52 (`mlp.down_proj`, columna 5247) y L56 (columna 7546) en valores que exceden el rango int4, por lo que esos dos modulos se almacenan en BF16 y se anaden a `quantization_config.ignore`. Ademas, invierte el delta de 12 filas del `lm_head` (Double, Could, Another, Wait, Maybe, Perhaps, Hold, Actually, Alternative, Hmm, Alternatively, Potential) sobre el cabezal GPTQ existente, con una fraccion preservada p = 0,975 (6.692 flips, 21 clamps), y sincroniza esas mismas filas en `mtp.draft_lm_head`. No hay informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (effort medium en la evaluacion; no probado en xhigh).
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Generacion de codigo y matematicas (el modelo base fue evaluado por el upstream en GSM8K, MATH-500 y MMLU-Pro).
- Decodificacion especulativa mediante modulo MTP, con tasa de aceptacion de 0,622 en esta variante (0,651 en el base sin editar).
- Reduccion de tokens de razonamiento respecto al base: 126.638 frente a 164.805 en la suite de evaluacion del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step: no documentadas de forma explicita; el modo de razonamiento con etiquetas think esta presente en la familia base.
- Multilingue: solo se declara ingles.

## Casos de uso

- Servicio de razonamiento en una unica RTX 3090: el modelo esta empaquetado para ejecutarse con HyperQwen y vLLM en 24 GB de VRAM, lo que permite desplegar un 27B cuantizado en hardware de consumo para prototipos y demos.
- Investigacion sobre edicion de pesos: sirve como caso de estudio reproducible de como un cambio de rango minimo en `down_proj` y `lm_head` altera el comportamiento de razonamiento y la aceptacion de MTP.
- Evaluacion comparativa de variantes de cuantizacion: al compartir lineage con AutoRound-fast y con la variante Concept, permite aislar el efecto de la edicion Quickthinker frente al base cuantizado.
- Generacion de codigo asistida en local: el modelo base cubre tareas de programacion y el despliegue en vLLM con MTP reduce la latencia en entornos sin GPU de datacenter.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede emplearse en extraccion y resumen de contenido visual en flujos por lotes sobre una sola GPU.
- Analisis de coste de inferencia: util para medir el ahorro real (19 % de tiempo de reloj, 23 % de tokens de razonamiento) y su impacto en calidad antes de adoptar tecnicas de "menos pensamiento" en produccion.

## Benchmarks y rendimiento

Evaluacion privada del autor: 4 tareas dificiles x 4 semillas = 16 llamadas por variante, una RTX 3090, vLLM con MTP (k = 4), effort medium, temperatura 1,0.

| Metrica | AR (base) | AR+QT5 (este modelo) |
|---|---|---|
| Tokens de razonamiento (suma) | 164.805 | 126.638 (−23 %) |
| Tiempo de reloj (suma) | 2.810 s | 2.280 s (−19 %) |
| Tareas dificiles superadas de 16 / puntuacion media | 13 / 0,868 | 12 / 0,794 |
| Tarea mas dificil (H3b) superadas de 4 / puntuacion | 3 / 0,750 | 2 / 0,500 |
| Respuestas vacias (sin tope) | 0 | 2 |
| Tasa de aceptacion MTP | 0,651 | 0,622 |
| Cache KV (tokens) | 225.046 | 219.065 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante concreta en la informacion disponible; el upstream solo evaluo el modelo base en GSM8K, MATH-500 y MMLU-Pro.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 16,1 GB en safetensors; la edicion anade unos 0,24 GiB de VRAM por los dos modulos en BF16, y reduce la cache KV un 2,7 %.
- GPU de referencia: una RTX 3090 (24 GB) segun el autor; cabe en GPU de consumo de gama alta con 24 GB o mas.
- GPU de datacenter: A100 y H100 son compatibles por memoria, aunque no se han probado en la informacion disponible.
- Despliegue: vLLM con los parches de HyperQwen (incluido el vocabulario del borrador MTP); vLLM sin parches no esta probado. El formato compressed-tensors permite su carga en stacks compatibles.
- Latencia y throughput: 2.280 s para 16 llamadas en la suite del autor (unas 142 s por llamada de media en tareas dificiles), con MTP k = 4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (AR+QT5) | 6,26B en safetensors (nominal 27B) | no disponible | int4 W4A16 + 2 modulos BF16 | Apache-2.0 | Edicion Quickthinker alpha 5, MTP degradado |
| Liljom/Qwen3.8-27B-Concept-W4A16-AutoRound-fast | mismo base | no disponible | int4 W4A16 | Apache-2.0 | Edicion Concept: −27 % razonamiento sin coste de calidad ni MTP; recomendada por el autor |
| dbirks/Qwen3.8-27B-W4A16-AutoRound | mismo base | no disponible | int4 W4A16 | Apache-2.0 | Base cuantizado sin edicion de pesos |
| scar-ai/Qwen3.8-27B-Quickthinker | mismo base | no disponible | BF16 (upstream) | Apache-2.0 | Edicion original en alpha 7; el autor considera alpha 5 mas segura |

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor declara que no lo adopto en produccion por la perdida de calidad en la tarea mas dificil y el coste en MTP y cache KV.
- Dos respuestas vacias en H3b (el modelo se detuvo dentro del razonamiento tras 23k–25k tokens), un fallo que no aparecio en ninguna variante sin QT5 y cuya causa no se determino.
- Muestra muy pequena: 16 llamadas puntuadas por variante a temperatura 1,0; una diferencia de una llamada no es concluyente.
- No probado con effort xhigh; el upstream solo evaluo en GSM8K, MATH-500 y MMLU-Pro.
- Solo declara ingles; no hay evidencia de calidad multilingue.
- Requiere los parches de vLLM de HyperQwen; el despliegue en vLLM estandar no esta probado.
- Discrepancia entre el nombre (27B) y los parametros reales en safetensors (6,26B), no aclarada en la documentacion.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones de los componentes upstream (AutoRound, Quickthinker, HyperQwen) deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Liljom/Qwen3.8-27B-Quickthinker5-W4A16-AutoRound-fast
- Modelo base de la cuantizacion: https://huggingface.co/dbirks/Qwen3.8-27B-W4A16-AutoRound
- Variante fast de HyperQwen: https://huggingface.co/syvai/qwen3.8-27b-3090-fast-variant
- Edicion Quickthinker original: https://huggingface.co/scar-ai/Qwen3.8-27B-Quickthinker
- Variante Concept recomendada por el autor: https://huggingface.co/Liljom/Qwen3.8-27B-Concept-W4A16-AutoRound-fast
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Stack de servicio HyperQwen: https://github.com/syv-ai/HyperQwen
- Informe de evaluacion completo: https://claude.ai/artifact/SscXkuciQGhHpgwhWqoGBz
- Paper de AutoRound: https://arxiv.org/abs/2309.05516
