# jekunz/true-friends-character-original-s3

## Resumen

True Friends (character, original, seed 3) es un modelo encoder de tipo ModernBERT desarrollado por Jenny Kunz (jekunz) como parte del trabajo de investigacion *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (arXiv:2612.19027). El modelo forma parte de un conjunto de tres encoders emparejados (PIXEL, subword y character) disenados para estudiar la alineacion entre lenguas de palabras similares (cognados y falsos amigos) en lenguas eslavas y germanicas.

Se trata de un encoder de 12 capas, 768 unidades ocultas y 12 cabezas de atencion con RoPE, con 87.869.135 parametros en total, entrenado con enmascaramiento al 25% durante 100.000 pasos sobre 256 fragmentos por paso a partir de FineWeb-2 (FineWeb para ingles) en 21 lenguas. Su relevancia radica en que proporciona una representacion a nivel de caracter (tokenizador por puntos de codigo Unicode) alineada con las variantes PIXEL y subword del mismo estudio, lo que permite analisis controlados de transferencia cross-lingual y comparaciones entre granularidades de tokenizacion.

El modelo no es un generador de texto: es un encoder para obtener representaciones contextuales. Su licencia Apache 2.0 y su reducido tamano (repo de 0,4 GB) lo hacen ligero y facil de desplegar en CPU o GPU consumer para tareas de analisis linguistico, extraccion de caracteristicas y experimentos de similitud cross-lingual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT) con RoPE |
| Parametros totales | 87.869.135 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16 segun repo) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con 768 unidades ocultas, 12 cabezas de atencion y embeddings posicionales rotatorios (RoPE), siguiendo la familia ModernBERT. La tokenizacion es a nivel de caracter mediante un tokenizador de puntos de codigo Unicode (`tokenizer/codepoint_tokenizer.json`), con tokens especiales [CLS] (id 2), [UNK] (id 1) y [SEP] (id 3). El preentrenamiento emplea enmascaramiento al 25% durante 100.000 pasos, con 256 fragmentos por paso, sobre el corpus original de FineWeb-2 (FineWeb para ingles) en 21 lenguas eslavas y germanicas.

El modelo pertenece a un estudio que compara tres granularidades de tokenizacion (PIXEL, subword y character) entrenadas de forma emparejada para medir la alineacion cross-lingual de palabras similares. La variante character aqui presentada (seed 3) corresponde al corpus original. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni tecnicas de decodificacion especulativa, ya que el modelo es un encoder y no un modelo generativo.

## Capacidades

- Generacion de representaciones contextuales a nivel de caracter para texto en 21 lenguas eslavas y germanicas.
- Extraccion de embeddings de frase y de token mediante pooling sobre la salida del encoder.
- Analisis de similitud cross-lingual de palabras (cognados, falsos amigos) entre las lenguas soportadas.
- Soporte de tokenizacion por puntos de codigo Unicode, lo que permite procesar alfabetos cirilico y latino con extensiones (polaco, checo, croata, ruso, ucraniano, etc.).
- No soporta generacion de texto, tool calling, function calling, agentes ni razonamiento multi-paso (es un encoder, no un modelo causal).
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues limitadas a las 21 lenguas listadas; no se documenta cobertura fuera de ese conjunto.

## Casos de uso

- Analisis de cognados y falsos amigos entre lenguas eslavas y germanicas: el modelo produce representaciones a nivel de caracter que permiten comparar la similitud de palabras entre, por ejemplo, polaco y checo, o ruso y ucraniano, en el marco del estudio True Friends.
- Extraccion de caracteristicas para clasificacion de texto multilingue: al ser un encoder ligero (87,9 M de parametros), puede usarse como backbone congelado o fine-tuneado para tareas de clasificacion en las 21 lenguas soportadas.
- Experimentos de alineacion cross-lingual en investigacion: comparar las representaciones de la variante character con las variantes PIXEL y subword del mismo estudio para medir el efecto de la granularidad de tokenizacion.
- Sistemas de recuperacion o similitud semantica multilingue: generar embeddings de frase para busqueda o clustering en corpus multilingues de Europa central y oriental.
- Procesamiento de texto con alfabetos no estandar o ruido ortografico: la tokenizacion por puntos de codigo evita problemas de vocabulario subword en lenguas con morfologia rica o variantes ortograficas.
- Base para modelos de etiquetado de secuencias (NER, POS) en lenguas eslavas: el encoder contextual de 12 capas puede fine-tunearse para tareas token-level con cabezas ligeras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 para los pesos (87,9 M de parametros); en fp16/bf16 alrededor de 0,2 GB, mas el overhead de activaciones segun la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (`AutoModel.from_pretrained`), con exportacion a ONNX o TorchScript si se necesita; no se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI (son orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jekunz/true-friends-character-original-s3 | 87,9 M | no disponible | apache-2.0 | Hugging Face |
| Variante PIXEL de True Friends | no disponible | no disponible | no disponible | referenciada en el paper |
| Variante subword de True Friends | no disponible | no disponible | no disponible | referenciada en el paper |
| ModernBERT-base | ~149 M | 8192 | apache-2.0 | Hugging Face |

La comparativa con las variantes PIXEL y subword del mismo estudio es la mas directa, ya que comparten corpus, regimen de entrenamiento y objetivo de alineacion cross-lingual; sin embargo, no se dispone de sus especificaciones numericas en la informacion proporcionada. ModernBERT-base es el referente arquitectonico mas cercano por familia y licencia, aunque con mayor numero de parametros y contexto documentado.

## Limitaciones y advertencias

- Es un encoder, no un modelo generativo: no puede usarse para generar texto, codigo ni conversaciones.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse una ventana larga sin verificarla en el codigo o configuracion del repo.
- Cobertura linguistica restringida a las 21 lenguas listadas; el rendimiento fuera de ese conjunto no esta garantizado.
- El modelo se entrena con enmascaramiento al 25% y 100.000 pasos, un regimen relativamente corto; puede no igualar el rendimiento de encoders mas grandes o entrenados con mas datos.
- Riesgo de sesgos heredados de FineWeb-2 y FineWeb, que reflejan la distribucion de la web en las lenguas incluidas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo esta pensado para investigacion en alineacion cross-lingual; no se documentan garantias de rendimiento en produccion.
- Solo 13 descargas y 0 likes en el momento de la ficha: ecosistema muy limitado, sin validacion comunitaria ni demos publicas.
- No se documentan instrucciones de uso para fine-tuning ni hiperparametros recomendados.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-character-original-s3
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Codigo: https://github.com/jekunz/true-friends
