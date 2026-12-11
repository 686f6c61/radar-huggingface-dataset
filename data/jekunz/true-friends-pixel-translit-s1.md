# jekunz/true-friends-pixel-translit-s1

## Resumen

True Friends pixel (translit, seed 1) es un codificador de texto basado en la arquitectura PIXEL, desarrollado por jekunz como parte del proyecto de investigacion *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. El modelo forma parte de un conjunto de tres codificadores emparejados (PIXEL, subword y character) disenados para estudiar la alineacion entre lenguas en palabras similares, y esta entrenado especificamente sobre texto renderizado como imagen.

El modelo resuelve el problema del procesamiento de texto multilingue en lenguas eslavas y germanicas mediante una representacion visual: el texto se renderiza en pixeles y el modelo procesa esa imagen en lugar de tokens o caracteres. Con 111.655.680 parametros, 12 capas, 768 unidades ocultas y atencion RoPE, emplea un esquema de preentrenamiento con enmascaramiento al 25% sobre 100.000 pasos.

Su relevancia radica en el enfoque de renderizado visual (PIXEL) aplicado a la transliteracion: el 10% de los documentos cirilicos se presentan como pasajes seguidos de su transliteracion, lo que permite al modelo aprender correspondencias entre alfabetos. Es un modelo de investigacion, con cero descargas y cero likes en el momento de la consulta, orientado a experimentos de alineacion cross-linguistica mas que a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer PIXEL (codificador visual de texto), 12 capas, 768 unidades ocultas, 12 cabezas, RoPE |
| Parametros totales | 111.655.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 lenguas eslavas y germanicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de 12 capas con 768 dimensiones ocultas, 12 cabezas de atencion y embeddings posicionales rotatorios (RoPE). Sigue el paradigma PIXEL: el texto se renderiza como imagen y se procesa mediante parches de 16 px, con tamano de fuente 12 y la fuente fijada a Noto Sans. El renderizado debe realizarse con el renderizador adaptativo de la libreria mpixel, tal como se hizo durante el entrenamiento.

El preentrenamiento utilizo enmascaramiento al 25% durante 100.000 pasos, con 256 fragmentos (chunks) por paso, sobre datos de FineWeb-2 (FineWeb para ingles) en 21 lenguas. La innovacion principal es el uso de datos de transliteracion: el 10% de los documentos en cirilico se presentan como pasajes seguidos de su transliteracion, lo que entrena al modelo para alinear representaciones entre alfabetos. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Codificacion de texto renderizado como imagen mediante parches de 16 px (paradigma PIXEL).
- Representaciones cross-linguisticas para 21 lenguas eslavas y germanicas.
- Alineacion entre alfabetos cirilico y latino gracias al entrenamiento con transliteraciones.
- Procesamiento de palabras similares entre lenguas emparentadas (cognados y falsos amigos).
- Extraccion de embeddings de texto visual para tareas de similitud y recuperacion.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision general ni audio.

## Casos de uso

- Investigacion en alineacion cross-linguistica: el modelo sirve como codificador para medir la similitud de representaciones entre palabras eslavas y germanicas, comparando el paradigma PIXEL con los codificadores subword y character del mismo estudio.
- Analisis de cognados y falsos amigos: al estar entrenado con transliteraciones, permite estudiar como se alinean palabras cirilicas y latinas en el espacio de representaciones, util en linguistica computacional.
- Recuperacion de informacion multilingue sobre texto renderizado: puede usarse para indexar y comparar documentos escaneados o renderizados en las 21 lenguas soportadas.
- Experimentos de robustez frente a OCR: al operar sobre pixeles, es adecuado para evaluar el impacto de la calidad del renderizado o del reconocimiento optico en tareas de similitud semantica.
- Evaluacion de representaciones visuales del texto: sirve como linea base en estudios que comparan tokenizacion subword, character-level y PIXEL para lenguas morfologicamente ricas.
- Docencia y reproduccion de experimentos: el codigo publico y la licencia Apache 2.0 permiten replicar el pipeline de entrenamiento y evaluacion en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 111,6 millones de parametros; en fp32 ocupa aproximadamente 0,45 GB de pesos, y en fp16 unos 0,22 GB, a lo que hay que sumar la memoria de activaciones del procesamiento de parches de imagen.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. Para lotes grandes, A100 o H100 no son necesarias pero acelerarian el throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM, incluidas GTX 1650 o superiores.
- Opciones de despliegue: la model card solo documenta el uso mediante `transformers` con `AutoModel.from_pretrained` y la libreria mpixel (`pip install` desde el repositorio de ilkerkesen). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends pixel (translit, s1) | 111,6 M | no disponible | PIXEL, 21 lenguas | Apache 2.0 | Hugging Face |
| Codificador subword de True Friends | no disponible | no disponible | Subword | Apache 2.0 (presumible) | Repositorio del proyecto |
| Codificador character de True Friends | no disponible | no disponible | Character-level | Apache 2.0 (presumible) | Repositorio del proyecto |

Los tres codificadores del proyecto True Friends estan disenados como conjunto emparejado para comparar paradigmas de tokenizacion; los detalles de parametros y contexto de los otros dos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion externa.
- No es un modelo generativo: es un codificador, por lo que no puede usarse para generar texto, responder preguntas ni seguir instrucciones.
- Dependencia estricta del renderizado: debe usarse el renderizador adaptativo de mpixel con parches de 16 px, fuente 12 y Noto Sans; otro renderizado degradara las representaciones.
- Cobertura limitada a 21 lenguas eslavas y germanicas; no se documenta comportamiento en otras familias linguisticas.
- Riesgo de sesgos presente en FineWeb-2 y FineWeb, los corpus de entrenamiento, sin que se documenten medidas de mitigacion.
- No se documentan resultados de benchmarks, por lo que el rendimiento real en tareas downstream es desconocido.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion y de soporte desaconseja su uso en produccion sin validacion previa.
- El contexto maximo no esta documentado, lo que limita la planificacion de cargas con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/true-friends-pixel-translit-s1
- Codigo del proyecto: https://github.com/jekunz/true-friends
- Libreria mpixel: https://github.com/ilkerkesen/mpixel
