# jekunz/true-friends-subword-original-s3

## Resumen

True Friends (subword, original, seed 3) es un codificador tipo encoder desarrollado por jekunz en el marco del proyecto de investigacion *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. El modelo forma parte de un conjunto de encoders emparejados (PIXEL, subword y character) disenados para estudiar la alineacion translinguistica de palabras similares entre lenguas eslavas y germanicas.

Se trata de un transformer de 12 capas, 768 unidades ocultas y 12 cabezas de atencion con embeddings posicionales rotatorios (RoPE), con 134.760.448 parametros totales. Fue preentrenado con enmascaramiento al 25 % durante 100.000 pasos, procesando 256 fragmentos (chunks) por paso, sobre un corpus de 21 lenguas eslavas y germanicas extraido de FineWeb-2 y FineWeb.

Su relevancia es acotada y de caracter investigador: no es un modelo generativo ni un asistente, sino un encoder de representaciones que sirve como pieza de comparacion controlada para medir como la tokenizacion (subword frente a caracteres frente a PIXEL) afecta a la alineacion cross-lingual. La licencia Apache 2.0 y su reducido tamano (repo de 0,5 GB) facilitan su reproduccion y su uso en experimentos academicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), 12 capas, 768 ocultas, 12 cabezas, RoPE |
| Parametros totales | 134.760.448 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con 768 dimensiones ocultas y 12 cabezas de atencion, empleando embeddings posicionales rotatorios (RoPE), coherente con la familia ModernBERT. Se preentreno con objetivo de modelado de lenguaje enmascarado al 25 % durante 100.000 pasos, con 256 chunks por paso, sobre el corpus original (sin modificacion) de FineWeb-2 para las lenguas eslavas y germanicas y FineWeb para el ingles. El conjunto cubre 21 idiomas: polaco, checo, eslovaco, croata, esloveno, bosnio, ruso, ucraniano, bielorruso, bulgaro, macedonio, serbio, ingles, aleman, neerlandes, afrikaans, luxemburgues, sueco, danes, noruego bokmal e islandes.

La innovacion metodologica no reside en el modelo en si, sino en su papel dentro de un diseno experimental controlado: es uno de los tres encoders emparejados (subword, character y PIXEL) con arquitectura y presupuesto de entrenamiento comparables, lo que permite aislar el efecto del esquema de tokenizacion sobre la alineacion de palabras similares entre lenguas. La variante "seed 3" indica que se entreno con la semilla 3 para controlar la varianza entre ejecuciones. El formato de entrada es especifico: token [CLS] (id 2) + tokens del texto sin tokens especiales adicionales + token [SEP] (id 3).

## Capacidades

- Generacion de representaciones contextuales de tokens y secuencias (encoder, no generativo).
- Produccion de embeddings para tareas de similitud semantica y alineacion cross-lingual.
- Extraccion de caracteristicas para clasificacion, NER, analisis de similitud y recuperacion.
- Cobertura multilingue en 21 lenguas eslavas y germanicas.
- Capacidad de alineacion de palabras similares entre lenguas (objetivo central del proyecto).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento (thinking) ni de vision ni audio.
- No es un modelo de chat ni de instrucciones.

## Casos de uso

- Investigacion en alineacion cross-lingual: usar las representaciones del encoder para medir la similitud de palabras cognadas o "falsos amigos" entre lenguas eslavas y germanicas, comparando con las variantes character y PIXEL del mismo proyecto.
- Evaluacion del efecto de la tokenizacion: emplear este encoder subword como linea base frente a los modelos character y PIXEL para aislar como el esquema de tokenizacion influye en la calidad de las representaciones multilingues.
- Extraccion de embeddings para recuperacion semantica multilingue: generar vectores de frases o documentos para busqueda entre lenguas del mismo grupo, aprovechando la cobertura de 21 idiomas.
- Clasificacion de texto multilingue: ajustar finamente el encoder para tareas de clasificacion (tematica, sentimiento, deteccion de idioma) en corpus eslavos y germanicos con un unico modelo.
- Etiquetado de secuencias (NER, POS): fine-tuning sobre las representaciones de token para tareas de analisis linguistico en las lenguas cubiertas.
- Reproduccion de experimentos academicos: reentrenar o evaluar la variante seed 3 para estudios de robustez y varianza entre semillas, dado su reducido coste (0,5 GB) y licencia permisiva.
- Analisis de similitud lexica para lexicografia computacional: detectar pares de palabras morfologicamente proximas entre lenguas para la construccion de diccionarios o recursos de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (134,7 M parametros), mas activaciones y overhead del runtime; en la practica cabe en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: aproximadamente 0,27 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), ONNX Runtime, TorchScript; tambien es viable exportar a llama.cpp/GGUF mediante herramientas de conversion, aunque no se documenta oficialmente.
- Latencia y throughput: no disponibles en la informacion proporcionada; por su tamano, se espera inferencia en milisegundos por secuencia en GPU moderna, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Proposito |
|---|---|---|---|---|---|
| jekunz/true-friends-subword-original-s3 | 134,7 M | no disponible | 21 (eslavas y germanicas) | Apache 2.0 | Encoder de investigacion para alineacion cross-lingual |
| Variante character del mismo proyecto | no disponible | no disponible | 21 | Apache 2.0 (presumible) | Encoder emparejado con tokenizacion por caracteres |
| Variante PIXEL del mismo proyecto | no disponible | no disponible | 21 | Apache 2.0 (presumible) | Encoder emparejado con tokenizacion PIXEL |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de las variantes hermanas en la informacion proporcionada. La comparacion con encoders multilingues genericos (por ejemplo, XLM-R o mBERT) no se puede realizar con cifras porque no se han publicado benchmarks en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no responde a instrucciones y no debe usarse como asistente conversacional.
- No se han publicado evaluaciones de sesgo; al entrenarse sobre FineWeb-2 y FineWeb, puede heredar sesgos presentes en esos corpus web.
- Riesgo de alucinacion no aplica en sentido generativo, pero las representaciones pueden no capturar matices en dominios alejados del corpus de entrenamiento.
- La longitud de contexto no esta documentada; se desconoce el maximo de tokens de entrada soportado.
- El formato de entrada es estricto ([CLS]=2 + tokens + [SEP]=3); un uso incorrecto degrada las representaciones.
- Cobertura limitada a 21 lenguas eslavas y germanicas; no se garantiza comportamiento en otras familias linguisticas.
- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- La fecha de creacion indicada (2026-12-11) es futura respecto a la redaccion habitual de fichas; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-subword-original-s3
- Codigo del proyecto: https://github.com/jekunz/true-friends
- Paper (referenciado en la model card): *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (enlace no disponible en la informacion proporcionada)
- FineWeb-2 (corpus de entrenamiento): no disponible en la informacion proporcionada
- FineWeb (corpus de entrenamiento en ingles): no disponible en la informacion proporcionada
