# jekunz/true-friends-subword-original-s1

## Resumen

True Friends (subword, original, seed 1) es un encoder ModernBERT de 12 capas y 768 unidades ocultas desarrollado por Jenny Kunz (jekunz) como parte del trabajo de investigacion "True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models" (arXiv:2612.19027). El modelo forma parte de un conjunto emparejado de encoders (subword, character y PIXEL) disenados para estudiar la alineacion cross-lingual de palabras similares entre lenguas eslavas y germanicas.

Con 134.760.448 parametros y un repositorio de 0,5 GB en formato safetensors, el modelo se ha preentrenado con enmascaramiento del 25 % durante 100.000 pasos sobre 256 fragmentos por paso, utilizando FineWeb-2 (FineWeb para ingles) en 21 idiomas. Su interes radica en que permite comparar representaciones subword frente a modelos basados en caracteres o en pixeles bajo un mismo protocolo experimental, algo relevante para investigacion en multilingueidad, transferencia cross-lingual y analisis de tokenizacion.

Se distribuye bajo licencia Apache 2.0, lo que facilita su uso tanto en investigacion como en aplicaciones derivadas, aunque su naturaleza de encoder de investigacion (sin cabeza de clasificacion ni pipeline declarado) implica que debe adaptarse a tareas concretas mediante fine-tuning o extraccion de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), 12 capas, 768 unidades ocultas, 12 cabezas, RoPE |
| Parametros totales | 134.760.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | 21: pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 12 capas con 768 dimensiones ocultas, 12 cabezas de atencion y codificacion posicional rotatoria (RoPE). Emplea el tokenizador subword propio del proyecto, con la convencion de entrada `[CLS]=2 + tokenizer(text, add_special_tokens=False) + [SEP]=3`. El preentrenamiento se realizo con una tarea de modelado de lenguaje enmascarado con un 25 % de tokens enmascarados, durante 100.000 pasos, con 256 fragmentos por paso, sobre el corpus original (variante "original" del estudio) compuesto por FineWeb-2 para los idiomas no ingleses y FineWeb para el ingles, cubriendo 21 lenguas eslavas y germanicas.

La innovacion principal no esta en la arquitectura en si, sino en el diseno experimental: este encoder subword forma parte de un trio emparejado junto a variantes basadas en caracteres y en pixeles (PIXEL), entrenadas con el mismo protocolo para comparar como la tokenizacion afecta a la alineacion cross-lingual de palabras similares. No se documentan en la informacion disponible etapas de RLHF, DPO ni ajuste por instrucciones, lo cual es coherente con un modelo de tipo encoder orientado a representaciones.

## Capacidades

- Extraccion de representaciones contextuales a nivel de token y de secuencia (encoder bidireccional).
- Modelado de lenguaje enmascarado (preentrenamiento MLM con 25 % de masking).
- Alineacion cross-lingual de palabras similares entre 21 idiomas eslavos y germanicos.
- Soporte multilingue para pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is.
- Base para fine-tuning en tareas de clasificacion, NER, similitud semantica o recuperacion.
- No dispone de cabeza generativa, tool calling, modo thinking, vision ni audio segun la informacion disponible.

## Casos de uso

- Investigacion en alineacion cross-lingual: comparar las representaciones subword de este modelo frente a las variantes character y PIXEL del mismo estudio para medir como la tokenizacion influye en la similitud entre palabras cognadas de lenguas eslavas y germanicas.
- Analisis de tokenizacion multilingue: usar los embeddings de tokens subword para estudiar como se fragmentan palabras similares (por ejemplo, cognados eslavos) y que efecto tiene en la representacion final.
- Fine-tuning para NER multilingue: adaptar el encoder con una cabeza de clasificacion de etiquetas BIO sobre corpus en los 21 idiomas cubiertos, aprovechando que el preentrenamiento incluye todas esas lenguas.
- Similitud semantica de frases: extraer el embedding de la posicion `[CLS]` y entrenar una cabeza de regresion para pares de frases en lenguas eslavas, util en recuperacion de informacion multilingue.
- Clasificacion de textos en lenguas de bajos recursos: el modelo cubre idiomas como lb (luxemburgues), mk (macedonio) o be (bielorruso), lo que permite construir clasificadores con menos datos especificos por lengua.
- Reproducibilidad de experimentos: al ser la semilla 1 de un conjunto emparejado, sirve para replicar los resultados del paper y validar pipelines de evaluacion cross-lingual.
- Extraccion de caracteristicas para sistemas de recuperacion: usar las representaciones contextuales como base para indexar y recuperar documentos multilingues en un buscador interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo de pesos (134,76 M de parametros x 4 bytes), mas activaciones y overhead; en fp16/bf16 alrededor de 0,27 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas para entrenamiento o fine-tuning: RTX 3090/4090 para lotes moderados; A100 o H100 si se necesita throughput alto o secuencias largas.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), exportacion a ONNX; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos generativos y no aplican directamente a este encoder).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| True Friends subword (este) | 134,76 M | no disponible | 21 (eslavas y germanicas) | apache-2.0 | Encoder ModernBERT de investigacion, parte de un trio emparejado |
| True Friends character | no disponible | no disponible | 21 (mismo conjunto) | apache-2.0 (segun el estudio) | Variante basada en caracteres del mismo paper |
| True Friends PIXEL | no disponible | no disponible | 21 (mismo conjunto) | no disponible | Variante basada en pixeles del mismo paper |
| ModernBERT-base | ~149 M | 8192 tokens | principalmente ingles | apache-2.0 | Encoder ModernBERT generico, no especializado en alineacion cross-lingual eslava/germanica |

La comparativa con modelos externos al estudio no esta disponible en la informacion proporcionada; las variantes character y PIXEL se citan porque aparecen mencionadas en la model card como parte del mismo trabajo.

## Limitaciones y advertencias

- Modelo de investigacion sin cabeza de tarea: no es util directamente para generacion ni para clasificacion sin fine-tuning.
- No se documenta la longitud maxima de contexto soportada; debe verificarse en la configuracion del repositorio antes de usarlo con secuencias largas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de representaciones sesgadas heredadas de FineWeb-2 y FineWeb.
- Cobertura linguistica limitada a 21 idiomas eslavos y germanicos; el rendimiento fuera de ese conjunto no esta garantizado.
- El preentrenamiento con solo 100.000 pasos y 25 % de masking puede ofrecer representaciones menos maduras que encoders multilingues entrenados a mayor escala.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigacion conviene citar el paper y revisar los terminos de los corpus subyacentes (FineWeb-2/FineWeb) si se redistribuyen datos derivados.
- El numero de descargas (13) y likes (0) indica que es un modelo muy reciente y poco validado por la comunidad; no hay evidencia empirica publica de su rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-subword-original-s1
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Codigo: https://github.com/jekunz/true-friends
