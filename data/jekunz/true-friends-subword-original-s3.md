# jekunz/true-friends-subword-original-s3

## Resumen

True Friends (subword, original, seed 3) es un encoder basado en ModernBERT desarrollado por Jenny Kunz (jekunz) como parte del trabajo de investigacion "True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models". El modelo forma parte de un conjunto de encoders emparejados (PIXEL, subword y character) disenados para estudiar la alineacion cross-lingual de palabras similares entre lenguas.

La arquitectura consta de 12 capas, 768 unidades ocultas, 12 cabezas de atencion y RoPE, con 134.760.448 parametros totales. Se preentreno con enmascaramiento al 25% durante 100.000 pasos, usando 256 chunks por paso de FineWeb-2 (FineWeb para ingles) en 21 lenguas eslavas y germanicas, ademas de islandes. El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors con un repositorio de 0,5 GB.

Su relevancia radica en que proporciona una linea base reproducible para investigacion sobre representaciones multilingues y alineacion lexica cross-lingual, con un modelo de tamano moderado que puede ejecutarse en hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, 12 capas, 768 hidden, 12 heads, RoPE) |
| Parametros totales | 134.760.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 lenguas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT con 12 capas, 768 unidades ocultas, 12 cabezas de atencion y codificacion posicional rotativa (RoPE). Se preentreno con enmascaramiento al 25% durante 100.000 pasos, procesando 256 chunks por paso extraidos de FineWeb-2 (y FineWeb para la parte en ingles) en 21 lenguas eslavas y germanicas. La variante corresponde al corpus original ("original corpus") y a la semilla 3 ("seed 3") del conjunto de experimentos.

El modelo pertenece a un estudio comparativo que empareja encoders de tres tipos (PIXEL, subword y character) para analizar la alineacion cross-lingual de palabras similares. El formato de entrada esperado es [CLS]=2 seguido de los tokens del texto (con `add_special_tokens=False`) y [SEP]=3, lo que indica un uso orientado a representaciones de frases o pares de palabras mas que a generacion. No se especifica en la informacion disponible si hubo fases de RLHF, DPO u otro ajuste posterior.

## Capacidades

- Generacion de representaciones (embeddings) de texto para tareas de similitud y alineacion cross-lingual.
- Procesamiento multilingue en 21 lenguas eslavas y germanicas (mas islandes).
- Encoder bidireccional apto para extraccion de caracteristicas, clasificacion y recuperacion.
- Alineacion de palabras similares entre lenguas, proposito principal del trabajo de investigacion.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento.
- No se documenta soporte de vision ni audio.
- No se documenta generacion de texto autoregresiva (es un encoder, no un modelo causal).

## Casos de uso

- Investigacion en alineacion cross-lingual: el modelo sirve como linea base subword para comparar representaciones de palabras similares entre lenguas eslavas y germanicas frente a variantes character y PIXEL.
- Extraccion de embeddings multilingues: util para construir indices de similitud semantica sobre corpus en las 21 lenguas soportadas, aprovechando que comparte espacio de representacion entre idiomas.
- Clasificacion de texto multilingue: al ser un encoder de 134M de parametros, puede ajustarse (fine-tuning) para tareas de clasificacion en cualquiera de las lenguas cubiertas con coste computacional moderado.
- Recuperacion de informacion cross-lingual: generando embeddings de consultas y documentos en distintos idiomas para busqueda semantica en corpus multilingues.
- Analisis linguistico comparado: estudio de relaciones lexicas entre lenguas eslavas y germanicas mediante las representaciones del modelo.
- Reproducibilidad de experimentos: al estar publicados el codigo, la semilla y la configuracion de entrenamiento, permite replicar y extender los resultados del paper en entornos de investigacion con recursos limitados.
- Deteccion de palabras cognadas o "true friends" entre pares de lenguas: aplicacion directa del objetivo del trabajo, util en traduccion asistida y recursos lexicograficos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (134,76M parametros x 4 bytes); en fp16/bf16 alrededor de 0,27 GB.
- Cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas para entrenamiento o fine-tuning: A100, H100 o RTX 4090; para inferencia basta una GPU consumer de gama media.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer, segun la model card), y en principio cualquier runtime compatible con safetensors y arquitectura ModernBERT; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| True Friends subword (este) | 134,76M | no disponible | Apache 2.0 | Encoder ModernBERT, 21 lenguas, orientado a alineacion cross-lingual |
| Variantes True Friends character y PIXEL | no disponible | no disponible | Apache 2.0 (segun repo del proyecto) | Mismo estudio, distintas tokenizaciones/arquitecturas |
| ModernBERT-base | ~149M | hasta 8192 tokens (segun version publicada) | Apache 2.0 | Modelo base generalista en el que se inspira la arquitectura |
| XLM-RoBERTa-base | ~278M | 512 tokens | MIT | Encoder multilingue generalista, mas parametros |

Los datos de las variantes character y PIXEL del mismo estudio no estan detallados en la informacion proporcionada; las cifras de ModernBERT-base y XLM-RoBERTa-base son referencia general y no provienen de la informacion de la ficha.

## Limitaciones y advertencias

- Es un encoder de investigacion con 12 descargas y 0 likes; no hay evidencia de validacion en produccion.
- No se documentan resultados de benchmarks, por lo que su rendimiento frente a alternativas no puede evaluarse con datos.
- La longitud de contexto no esta especificada en la informacion disponible.
- El modelo esta entrenado principalmente en lenguas eslavas y germanicas; su cobertura fuera de esas 21 lenguas es desconocida.
- Al ser un encoder bidireccional, no es adecuado para generacion de texto autoregresiva.
- Riesgo de sesgos heredados de FineWeb-2 y FineWeb, no evaluado en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se publica como artefacto de investigacion sin garantias de idoneidad para produccion.
- El formato de entrada requiere construir manualmente la secuencia [CLS]=2 + tokens + [SEP]=3; un uso incorrecto del tokenizador puede degradar las representaciones.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-subword-original-s3
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Codigo: https://github.com/jekunz/true-friends
