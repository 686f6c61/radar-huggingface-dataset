# jekunz/true-friends-subword-original-s2

## Resumen

True Friends subword (original, seed 2) es un codificador de tipo transformer basado en la arquitectura ModernBERT, desarrollado por el autor jekunz en el marco del proyecto de investigacion *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. El modelo forma parte de un conjunto de tres codificadores emparejados (PIXEL, subword y character) disenados para estudiar la alineacion interlinguistica de palabras similares entre lenguas eslavas y germanicas.

El modelo resuelve un problema concreto de investigacion en procesamiento de lenguaje natural multilingue: medir y comparar como distintas representaciones de entrada (subpalabras, caracteres y pixeles) capturan la similitud lexica entre lenguas emparentadas. Con 134,7 millones de parametros, 12 capas, 768 unidades ocultas, 12 cabezas de atencion y embeddings posicionales rotatorios (RoPE), se trata de un encoder compacto orientado a extraccion de representaciones, no a generacion de texto.

Es relevante ahora porque cubre 21 lenguas eslavas y germanicas (incluidas variantes de bajos recursos como el bajo sorabo, el luxemburgues o el islandes) con una licencia Apache 2.0 permisiva, lo que facilita su reutilizacion como base para tareas de similitud lexica, recuperacion cross-lingue y analisis tipologico. Su publicacion es muy reciente (diciembre de 2026) y no cuenta todavia con descargas ni validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) con RoPE |
| Parametros totales | 134.760.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 lenguas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con 768 unidades ocultas y 12 cabezas de atencion, que emplea embeddings posicionales rotatorios (RoPE) en lugar de posiciones absolutas aprendidas, siguiendo el diseno de ModernBERT. Segun la model card, se preentreno con un objetivo de enmascaramiento del 25% durante 100.000 pasos, procesando 256 fragmentos (chunks) por paso. El corpus de entrenamiento es FineWeb-2 para las lenguas no inglesas y FineWeb para el ingles, cubriendo las 21 lenguas eslavas y germanicas declaradas.

La innovacion principal no reside en la arquitectura en si, sino en el diseno experimental del proyecto: este modelo es el miembro "subword" de un trio de codificadores emparejados (PIXEL, subword y character) entrenados con la misma receta y distintas semillas (esta es la semilla 2 de la variante "original"). Ello permite comparar de forma controlada como la tokenizacion por subpalabras afecta a la alineacion interlinguistica de palabras similares. La model card no detalla el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, lo cual es coherente con un encoder sin cabeza generativa.

## Capacidades

- Extraccion de representaciones contextuales de texto en 21 lenguas eslavas y germanicas.
- Modelado de similitud lexica interlinguistica (palabras "amigas" o cognados entre lenguas emparentadas).
- Codificacion de frases y tokens para tareas de recuperacion y clasificacion (mediante pooling sobre las salidas del encoder).
- Procesamiento multilingue con un unico tokenizador de subpalabras compartido.
- No dispone de cabeza de generacion de texto, tool calling, function calling ni razonamiento multi-paso.
- No soporta vision, audio ni modo de razonamiento extendido.
- Formato de entrada especifico: token [CLS]=2, seguido de los tokens del texto sin tokens especiales adicionales y token [SEP]=3.

## Casos de uso

- Investigacion en linguistica computacional comparada: usar el modelo como uno de los tres brazos del experimento para medir la alineacion de cognados entre, por ejemplo, polaco y checo, comparando sus representaciones con las del codificador character y el PIXEL.
- Recuperacion cross-lingue de vocabulario tecnico: indexar terminos en esloveno y croata y recuperar equivalentes mediante similitud coseno de embeddings, aprovechando la cobertura de lenguas estrechamente emparentadas.
- Construccion de lexicos bilingues automaticos: generar candidatos de traduccion palabra a palabra a partir de la proximidad en el espacio de representaciones para pares como ruso-ucraniano o danes-noruego.
- Clasificacion de texto multilingue de bajo coste: fine-tuning del encoder para tareas de etiquetado (por ejemplo, deteccion de idioma o clasificacion tematica) en lenguas de bajos recursos como el bajo sorabo o el macedonio.
- Analisis de sesgo y tipologia: estudiar como el tokenizador de subpalabras segmenta palabras en lenguas con morfologia rica (polaco, checo) frente a lenguas germanicas, y su efecto en las representaciones.
- Base para modelos de similitud semantica de frases: anadir una cabeza de pooling y entrenar con pares de frases para tareas de sentence similarity en el espacio eslavo-germanico.
- Evaluacion de tecnicas de alineacion: servir como linea base reproducible (semilla 2) en experimentos que comparen metodos de alineacion lexica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (MMLU, similitud lexica, retrieval ni ninguna otra), y el repositorio no presenta descargas ni validacion externa.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,27 GB solo para pesos (134,7 M de parametros), mas activaciones y memoria del tokenizador; en la practica cabe holgadamente en cualquier GPU consumer.
- En FP32: alrededor de 0,54 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); tambien es viable en CPU para lotes pequenos.
- Cabe en GPU consumer sin problema, incluidas tarjetas de gama baja y portatiles.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y potencialmente ONNX o TGI si se exporta; no hay variantes GGUF ni Ollama publicadas, aunque la conversion a llama.cpp seria posible al ser un encoder estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en milisegundos por secuencia en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| true-friends-subword-original-s2 | 134,7 M | no disponible | 21 (eslavas y germanicas) | Apache 2.0 | Hugging Face |
| true-friends character (mismo proyecto) | no disponible | no disponible | 21 | Apache 2.0 (presumible) | Hugging Face (variante del proyecto) |
| true-friends PIXEL (mismo proyecto) | no disponible | no disponible | 21 | Apache 2.0 (presumible) | Hugging Face (variante del proyecto) |
| ModernBERT-base | ~149 M | 8192 | principalmente ingles | Apache 2.0 | Hugging Face |

La comparacion con alternativas externas no esta disponible con datos verificables en la informacion proporcionada; las variantes character y PIXEL del mismo proyecto son los comparadores naturales por diseno experimental, pero sus especificaciones concretas no se detallan en la model card.

## Limitaciones y advertencias

- Modelo de investigacion sin benchmarks publicados ni descargas; su calidad y comportamiento no estan validados de forma independiente.
- No es un modelo generativo: no puede usarse para chat, generacion de codigo ni tareas de instruccion.
- La longitud de contexto no se especifica en la model card; no debe asumirse una ventana larga (ModernBERT base suele soportar 8192, pero no se confirma aqui).
- Cobertura limitada a 21 lenguas eslavas y germanicas; el rendimiento fuera de ese conjunto no esta documentado.
- Riesgo de alucinacion no aplicable en sentido generativo, pero las representaciones pueden no capturar similitudes lexicas en dominios especializados.
- Sesgos potenciales derivados del corpus FineWeb-2/FineWeb (sesgo de dominio web, posible infrarrepresentacion de variedades de bajos recursos como el bajo sorabo).
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigacion conviene validar su comportamiento antes de integrarlo en produccion.
- El uso requiere respetar el formato de entrada exacto ([CLS]=2 + tokens + [SEP]=3) y cargar el tokenizador desde la subcarpeta "tokenizer".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/true-friends-subword-original-s2
- Codigo del proyecto: https://github.com/jekunz/true-friends
- Paper: no disponible en la informacion proporcionada
- Demo: no disponible
