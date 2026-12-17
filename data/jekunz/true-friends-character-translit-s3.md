# jekunz/true-friends-character-translit-s3

## Resumen

`true-friends-character-translit-s3` es un encoder de tipo ModernBERT de 87,9 millones de parametros desarrollado por Jenny Kunz (jekunz) como parte del estudio *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (arXiv:2612.19027). Se trata de uno de los tres encoders emparejados (PIXEL, subword y character) del proyecto, en concreto la variante a nivel de caracter con datos de transliteracion, entrenada con la semilla 3.

El modelo resuelve un problema concreto de PLN multilingue: la alineacion entre palabras similares (cognados y "falsos amigos") en lenguas eslavas y germanicas que emplean alfabetos distintos (cirilico y latino). Al operar sobre caracteres y no sobre subpalabras, evita la fragmentacion que sufren los tokenizadores subword en lenguas morfologicamente ricas y permite representaciones comparables entre sistemas de escritura.

Su relevancia radica en que es un encoder pequeno (0,4 GB en el repositorio, 88M de parametros) que cubre 21 idiomas y se distribuye con licencia Apache 2.0, lo que facilita su uso en tareas de recuperacion lexica, deteccion de cognados y estudios comparativos de alineacion cross-lingual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), 12 capas, 768 unidades ocultas, 12 cabezas, RoPE |
| Parametros totales | 87.878.363 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | 21: pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT: un encoder transformer de 12 capas con 768 unidades ocultas, 12 cabezas de atencion y codificacion posicional rotatoria (RoPE). Se entreno con enmascaramiento del 25% durante 100.000 pasos, procesando 256 fragmentos (chunks) por paso, sobre datos de FineWeb-2 para las lenguas eslavas y germanicas y FineWeb para el ingles.

La particularidad de esta variante (-translit, semilla 3) es que el corpus de entrenamiento incluye transliteraciones: un 10% de los documentos en cirilico se presentan como pasajes seguidos de su transliteracion, lo que fuerza al modelo a aprender representaciones alineadas entre alfabetos. El tokenizador es a nivel de caracter y se distribuye como `tokenizer/codepoint_tokenizer.json`, con un mapeo explicito de puntos de codigo a identificadores (con identificadores especiales `[CLS]`, `[UNK]` y `[SEP]`).

## Capacidades

- Generacion de representaciones (embeddings) contextuales a nivel de caracter para textos en 21 idiomas.
- Alineacion cross-lingual entre palabras similares en alfabeto latino y cirilico, gracias al entrenamiento con transliteraciones.
- Manejo de lenguas morfologicamente ricas sin fragmentacion subword, al tokenizar por caracteres.
- Procesamiento de lenguas eslavas (polaco, checo, eslovaco, croata, esloveno, bosnio, ruso, ucraniano, bielorruso, bulgaro, macedonio, serbio) y germanicas (ingles, aleman, neerlandes, afrikaans, luxemburgues, sueco, danes, noruego bokmal, islandes).
- No es un modelo generativo: no soporta generacion de texto, tool calling, agentes ni modo de razonamiento. Su uso es como encoder para extraer caracteristicas o embeddings.

## Casos de uso

- Deteccion de cognados y falsos amigos entre lenguas eslavas: el modelo produce representaciones a nivel de caracter alineadas entre alfabetos, lo que permite comparar similitud lexica entre, por ejemplo, ruso y polaco sin depender de transliteraciones manuales.
- Recuperacion de informacion multilingue: usar los embeddings del encoder para indexar y recuperar documentos en 21 idiomas, aprovechando que las representaciones de palabras relacionadas quedan proximas en el espacio.
- Normalizacion y transliteracion asistida: el entrenamiento con pasajes cirilicos seguidos de su transliteracion permite construir clasificadores o extractores que relacionen formas en cirilico con sus equivalentes en latino.
- Analisis linguistico comparado: investigacion sobre alineacion cross-lingual en modelos subword frente a character frente a PIXEL, usando este encoder como una de las tres condiciones emparejadas del estudio.
- Clasificacion de textos multilingues: fine-tuning del encoder para tareas de clasificacion (sentimiento, topicos, deteccion de idioma) en las lenguas cubiertas, con la ventaja de no requerir tokenizadores especificos por alfabeto.
- Sistemas de busqueda lexica en entornos con mezcla de alfabetos: por ejemplo, normalizar consultas de usuarios que escriben en cirilico o en transliteracion latina y recuperar resultados equivalentes.
- Base para modelos de similitud de palabras: extraer embeddings de palabras o pasajes y entrenar clasificadores de similitud o pares de traduccion sobre las representaciones del encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 87,9M de parametros en safetensors (aproximadamente 0,35 GB en fp32), la inferencia en fp32 requiere del orden de 0,4-0,5 GB de VRAM; en fp16/bf16, alrededor de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama media (RTX 3060, T4) pueden ejecutar el modelo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: al ser un modelo de `transformers` (ModernBERT), se carga con `AutoModel.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; para servir embeddings se puede usar infraestructura estandar de `transformers` o frameworks de sentence embeddings.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `jekunz/true-friends-character-translit-s3` | 87,9M | No disponible | 21 | Apache 2.0 | Encoder character-level con transliteracion |
| Encoders subword del mismo estudio (True Friends) | No disponible | No disponible | 21 | Apache 2.0 (segun el proyecto) | Variante subword emparejada del mismo paper |
| Encoders PIXEL del mismo estudio (True Friends) | No disponible | No disponible | 21 | Apache 2.0 (segun el proyecto) | Variante PIXEL emparejada del mismo paper |
| ModernBERT-base | ~149M | Hasta 8.192 tokens (segun documentacion publica de ModernBERT) | Principalmente ingles | Apache 2.0 | Arquitectura base; no entrenado para alineacion cross-lingual eslava/germanica |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, cobertura idiomatica y licencia.

## Limitaciones y advertencias

- Es un encoder, no un modelo generativo: no puede usarse para generacion de texto, chat, tool calling ni razonamiento multi-paso.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse una ventana concreta sin consultar la configuracion del modelo.
- El modelo se entreno sobre FineWeb-2 y FineWeb, por lo que hereda los sesgos y la distribucion de esos corpus web.
- La alineacion cross-lingual se centra en lenguas eslavas y germanicas; el rendimiento fuera de esos 21 idiomas no esta garantizado.
- El tokenizador es a nivel de caracter con un mapeo de puntos de codigo; caracteres fuera del vocabulario se mapean a `[UNK]` (id 1), lo que puede degradar la representacion de textos con simbolos, emojis o alfabetos no cubiertos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del corpus de entrenamiento (FineWeb/FineWeb-2) si se requiere trazabilidad completa de datos.
- El numero de descargas (13) y likes (0) indica un modelo muy reciente y poco validado por la comunidad; no hay evidencia publica de robustez en produccion.
- No se han publicado benchmarks en la informacion disponible, por lo que no hay metricas objetivas para avalar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-character-translit-s3
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Codigo: https://github.com/jekunz/true-friends
