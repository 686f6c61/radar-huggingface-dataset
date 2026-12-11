# jekunz/true-friends-character-translit-s1

## Resumen

True Friends character model (translit, seed 1) es un codificador de texto de tipo encoder-only desarrollado por jekunz en el marco del proyecto de investigacion *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. Se trata de uno de los tres encoders emparejados del estudio (PIXEL, subword y character), y en este caso concreto corresponde a la variante basada en caracteres con datos de transliteracion incorporados durante el preentrenamiento.

El modelo resuelve un problema especifico de la lingüistica computacional multilingue: la alineacion entre lenguas que comparten palabras similares pero usan alfabetos distintos (latino frente a cirilico). Para ello se preentrena sobre 21 lenguas eslavas y germanicas con un 10% de los documentos en cirilico acompanados de su transliteracion, lo que fuerza al encoder a construir representaciones cercanas para palabras equivalentes escritas en alfabetos diferentes.

Con 87,8 millones de parametros, 12 capas, 768 unidades ocultas y 12 cabezas de atencion con RoPE, el modelo sigue la estela de ModernBERT en cuanto a etiquetado (tag `modernbert`) pero con un tokenizador a nivel de punto de codigo (caracter). Su interes actual reside en que ofrece una base ligera, con licencia Apache 2.0, para tareas de similitud lexica, transliteracion y alineacion cross-lingual en un espacio de representaciones compartido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (etiquetado como modernbert), 12 capas, 768 unidades ocultas, 12 cabezas, RoPE |
| Parametros totales | 87.878.363 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con chunks de 256, sin max_position_embeddings declarado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a 8/4 bits factible por tamano, pero no publicada) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 lenguas eslavas y germanicas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB); tokenizador en JSON (`tokenizer/codepoint_tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con 768 dimensiones ocultas y 12 cabezas de atencion, con codificacion posicional rotatoria (RoPE). La innovacion principal esta en la tokenizacion: en lugar de subwords, utiliza un tokenizador a nivel de punto de codigo Unicode, de modo que cada caracter se mapea a un ID (con IDs especiales reservados para `[CLS]`, `[UNK]` y `[SEP]`). Esto permite manejar alfabetos cirilico y latino con un vocabulario abierto y pequeno, y es lo que hace viable la alineacion entre formas transliteradas.

El preentrenamiento sigue un esquema de modelado de lenguaje enmascarado (MLM) con un 25% de masking, durante 100.000 pasos, con 256 chunks por paso, sobre datos de FineWeb-2 (FineWeb para ingles) en 21 lenguas eslavas y germanicas. La variante "translit" incorpora un 10% de documentos en cirilico presentados como pasaje seguido de su transliteracion, lo que introduce una senal explicita de equivalencia entre alfabetos. No se documenta en la informacion disponible el uso de RLHF, DPO ni objetivos de contraste adicionales; el modelo es un encoder puro sin cabeza de generacion.

## Capacidades

- Codificacion de texto a nivel de caracter con vocabulario de puntos de codigo Unicode, apta para alfabetos latino y cirilico.
- Generacion de representaciones contextuales (embeddings por token y por secuencia) utiles para similitud lexica y alineacion cross-lingual.
- Manejo de palabras similares entre lenguas con alfabetos distintos gracias al entrenamiento con transliteraciones.
- Cobertura multilingue en 21 lenguas eslavas y germanicas, incluyendo familias latina (pl, cs, sk, hr, sl, bs, en, de, nl, af, lb, sv, da, nb, is) y cirilica (ru, uk, be, bg, mk, sr).
- No soporta generacion de texto, tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo causal.
- No dispone de modo thinking, vision ni audio.
- Capacidad de servir como base para fine-tuning en tareas de clasificacion, extraccion de embeddings o deteccion de cognados.

## Casos de uso

- Deteccion de cognados y falsos amigos entre lenguas eslavas: el encoder produce representaciones cercanas para palabras equivalentes en alfabetos distintos, lo que permite construir un clasificador de pares cognados con un fine-tuning ligero sobre las representaciones de `[CLS]`.
- Alineacion lexica para traduccion automatica basada en diccionarios: se pueden extraer embeddings por caracter y emparejar palabras entre, por ejemplo, polaco y ruso, aprovechando la senal de transliteracion del preentrenamiento.
- Normalizacion y transliteracion de nombres propios: el modelo puede servir como codificador en un pipeline que detecte la forma latina y cirilica de un mismo nombre en registros multilingues.
- Busqueda translingue en corpus mixtos: indexar documentos en 21 lenguas con embeddings del encoder y recuperar documentos relevantes aunque la consulta y el documento usen alfabetos distintos.
- Clasificacion de documentos por lengua o por familia: con 12 capas y 87,8 M de parametros, el modelo cabe en CPU y permite etiquetar grandes volumenes de texto a bajo coste.
- Investigacion en lingüistica computacional comparada: al ser uno de los tres encoders emparejados del estudio (PIXEL, subword, character), sirve como linea base controlada para experimentos de alineacion cross-lingual.
- Filtrado de calidad de datos multilingues: detectar pasajes duplicados o traducciones parciales entre alfabetos en la construccion de corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB de pesos (87,8 M de parametros); en fp16 unos 0,18 GB; en int8 unos 0,09 GB. El repo ocupa 0,4 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para lotes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir muchos lotes concurrentes; para desarrollo, cualquier GPU con 2 GB o mas es suficiente.
- Opciones de despliegue: `transformers` con `AutoModel`, exportacion a ONNX o TorchScript, y servidores de embeddings tipo TEI (Text Embeddings Inference) si se anade una cabeza de pooling. No se documenta integracion con vLLM ni llama.cpp, ya que no es un modelo causal.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en milisegundos por secuencia corta en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jekunz/true-friends-character-translit-s1 | 87,8 M | no disponible | Encoder character-level | Apache 2.0 | Hugging Face |
| jekunz/true-friends-subword (variante emparejada) | no disponible | no disponible | Encoder subword | Apache 2.0 | Hugging Face (mismo proyecto) |
| jekunz/true-friends-pixel (variante emparejada) | no disponible | no disponible | Encoder PIXEL | Apache 2.0 | Hugging Face (mismo proyecto) |
| ModernBERT-base | 149 M | 8.192 | Encoder subword | Apache 2.0 | Hugging Face |

La comparativa con ModernBERT-base es la mas informativa por tamano y familia, aunque este ultimo no esta especializado en alineacion cross-lingual con transliteracion. Las otras dos variantes del proyecto True Friends son las alternativas mas directamente comparables, pero no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un encoder, no un modelo generativo: no produce texto, no soporta chat, tool calling ni agentes.
- El tokenizador a nivel de caracter implica secuencias mas largas que un tokenizador subword para el mismo texto, lo que incrementa el coste computacional en entradas largas.
- La longitud de contexto no esta declarada; el preentrenamiento uso chunks de 256, por lo que el rendimiento en secuencias mucho mas largas no esta garantizado.
- La cobertura linguistica se limita a 21 lenguas eslavas y germanicas; el rendimiento fuera de ese conjunto no esta validado.
- Riesgo de sesgo heredado de FineWeb-2 y FineWeb, con la composicion y los sesgos propios de esos corpus web.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las representaciones pueden no ser fiables en dominios especializados (biomedicina, legal) ausentes del preentrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y sin evaluacion publicada de robustez.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/true-friends-character-translit-s1
- Repositorio de codigo del proyecto: https://github.com/jekunz/true-friends
- Paper de referencia: *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (enlace no disponible en la informacion proporcionada)
