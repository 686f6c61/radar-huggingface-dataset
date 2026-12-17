# jekunz/true-friends-pixel-translit-s2

## Resumen

True Friends pixel (translit, seed 2) es un codificador de texto basado en la arquitectura PIXEL (representacion visual de texto renderizado como imagen) desarrollado por Jenny Kunz (jekunz) como parte del trabajo de investigacion "True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models". El modelo forma parte de un conjunto de tres codificadores emparejados (PIXEL, subword y basado en caracteres) disenados para estudiar la alineacion entre lenguas en palabras similares.

Con 111,7 millones de parametros, 12 capas, 768 unidades ocultas y 12 cabezas de atencion con RoPE, el modelo se entrena con enmascaramiento del 25% durante 100.000 pasos sobre 256 fragmentos por paso, usando FineWeb-2 para 21 lenguas eslavas y germanicas. La variante "translit" anade un 10% de documentos cirilicos seguidos de su transliteracion, lo que permite estudiar el efecto de la transliteracion en el alineamiento interlingue.

Su relevancia es principalmente academica: proporciona un punto de comparacion reproducible para investigar como los modelos basados en pixeles representan el texto multilingue frente a modelos de subpalabras o caracteres, y se publica bajo licencia Apache 2.0 con pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer PIXEL (12 capas, 768 unidades ocultas, 12 cabezas, RoPE) |
| Parametros totales | 111.655.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer PIXEL de 12 capas con 768 unidades ocultas, 12 cabezas de atencion y codificacion posicional rotatoria (RoPE). A diferencia de los transformers de texto tradicionales, la entrada consiste en el texto renderizado como imagen en parches de 16 px con tamano de fuente 12, usando el renderizador adaptativo de la libreria mpixel con la fuente fijada a Noto Sans (segun `pretraining/font_alias.py` del repositorio de codigo).

El entrenamiento se realiza con enmascaramiento del 25% durante 100.000 pasos, con 256 fragmentos por paso, sobre datos de FineWeb-2 (FineWeb para ingles) en 21 lenguas eslavas y germanicas. La variante "translit" incorpora un 10% de documentos en cirilico como pasajes seguidos de su transliteracion. El modelo corresponde a la semilla 2 ("seed 2") de la variante PIXEL del estudio, y forma parte de un conjunto de tres codificadores emparejados (PIXEL, subword y caracter) del mismo trabajo.

## Capacidades

- Codificacion de texto renderizado como imagen (representaciones PIXEL) para 21 lenguas eslavas y germanicas.
- Generacion de embeddings contextuales a nivel de documento, adecuados para tareas de alineacion interlingue y similitud entre palabras.
- Capacidad de procesar texto en cirilico y su transliteracion, gracias al entrenamiento con pasajes transliterados.
- No es un modelo generativo: no produce texto, codigo ni respuestas conversacionales.
- No dispone de soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni capacidades multimodales de salida (solo entrada visual de texto).

## Casos de uso

- Investigacion en alineacion interlingue: el modelo sirve como codificador PIXEL de referencia para comparar como se alinean palabras similares entre lenguas eslavas y germanicas frente a codificadores de subpalabras y de caracteres, siguiendo la metodologia del paper asociado.
- Estudio del efecto de la transliteracion: al estar entrenado con un 10% de documentos cirilicos transliterados, permite evaluar si la transliteracion mejora la representacion compartida entre lenguas con alfabetos distintos (p. ej. ru, uk, bg frente a pl, cs).
- Extraccion de representaciones para similitud lexica: se puede usar para obtener embeddings de palabras o pasajes y medir similitud coseno entre cognados en lenguas eslavas, como entrada a un clasificador ligero.
- Analisis de robustez a tipografia: al depender de un renderizador con fuente fijada, permite estudiar como cambios de fuente o tamano afectan a la calidad de las representaciones visuales del texto.
- Reproducibilidad de experimentos: con pesos publicados en safetensors y codigo en GitHub, se puede reproducir la rama PIXEL del estudio True Friends con la semilla 2.
- Base para modelos derivados: al ser un codificador de 111 M de parametros con licencia Apache 2.0, puede servir de inicializacion para tareas descendentes de clasificacion o recuperacion en las 21 lenguas cubiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 111,7 M de parametros, en precision completa (fp32) ocuparia aproximadamente 0,45 GB de pesos, y en fp16/bf16 unos 0,22 GB, mas el coste de procesar las imagenes de entrada.
- GPU recomendadas: no disponible; por tamano, el modelo cabe en cualquier GPU consumer moderna (p. ej. RTX 3060 o superior), aunque el coste dominante sera el preprocesado de renderizado de texto a imagen.
- Cabe en GPU consumer: si, por el reducido numero de parametros.
- Opciones de despliegue: carga mediante `transformers.AutoModel.from_pretrained` tras registrar la arquitectura con `mpixel.models.auto_register` (libreria mpixel, instalable desde https://github.com/ilkerkesen/mpixel). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends pixel (translit, seed 2) | 111,7 M | no disponible | PIXEL (texto como imagen) | Apache 2.0 | Hugging Face (jekunz) |
| True Friends subword (mismo estudio) | no disponible | no disponible | Subpalabras | no disponible | Referenciado en el paper |
| True Friends character (mismo estudio) | no disponible | no disponible | Caracteres | no disponible | Referenciado en el paper |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada; el estudio True Friends las presenta como codificadores emparejados para comparar alineacion interlingue.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generacion de texto, codigo, traduccion directa ni dialogos.
- Depende de un renderizador especifico (mpixel, parches de 16 px, fuente 12, Noto Sans fijada); desviarse de esa configuracion puede degradar las representaciones.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de documentos largos.
- Entrenado solo en 21 lenguas eslavas y germanicas; el rendimiento fuera de ese conjunto no esta garantizado.
- Riesgo de sesgos heredados de FineWeb-2 y FineWeb, no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta orientado a investigacion y no se documentan garantias de calidad para produccion.
- El numero de descargas (14) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.
- El identificador de arXiv (2612.19027) y las fechas de creacion (diciembre de 2026) corresponden a metadatos del Hub; conviene verificar la disponibilidad real del paper y del codigo antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-pixel-translit-s2
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Codigo: https://github.com/jekunz/true-friends
- Libreria mpixel: https://github.com/ilkerkesen/mpixel
