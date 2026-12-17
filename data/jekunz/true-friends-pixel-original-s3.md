# jekunz/true-friends-pixel-original-s3

## Resumen

True Friends: pixel model (original, seed 3) es un encoder de tipo PIXEL desarrollado por Jenny Kunz (jekunz) como parte del trabajo *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (arXiv:2612.19027). El modelo forma parte de un conjunto de tres encoders emparejados (PIXEL, subword y character) diseñados para estudiar la alineacion cross-lingual de palabras similares entre lenguas eslavas y germanicas.

La arquitectura es un transformer de 12 capas, 768 unidades ocultas, 12 cabezas de atencion y RoPE, con 111.655.680 parametros. Se entreno con enmascaramiento del 25% durante 100.000 pasos sobre 256 fragmentos por paso, usando FineWeb-2 (y FineWeb para ingles) en 21 lenguas eslavas y germanicas. El modelo procesa texto renderizado como imagen mediante el renderizador adaptativo de mpixel, con parches de 16 px y fuente Noto Sans a tamano 12.

Su relevancia radica en que proporciona un encoder PIXEL reproducible y de licencia Apache 2.0 para investigacion en representaciones cross-linguales basadas en vision, un enfoque alternativo a los tokenizadores subword y character para lenguas morfologicamente ricas y con alfabetos diversos (cirilico y latino).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder PIXEL (12 capas, 768 unidades ocultas, 12 cabezas, RoPE) |
| Parametros totales | 111.655.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 lenguas eslavas y germanicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via mpixel + transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con 768 unidades ocultas, 12 cabezas de atencion y embeddings posicionales rotatorios (RoPE). A diferencia de los encoders basados en texto, opera sobre representaciones visuales del texto: el texto se renderiza como imagen mediante el renderizador adaptativo de mpixel y se divide en parches de 16 px, con fuente fijada a Noto Sans y tamano 12.

El preentrenamiento se realizo con enmascaramiento del 25% durante 100.000 pasos, procesando 256 fragmentos por paso. Los datos provienen de FineWeb-2 (FineWeb para ingles) en 21 lenguas eslavas y germanicas, usando el corpus original. El modelo esta disenado como uno de los tres encoders emparejados del estudio True Friends, lo que permite comparar directamente representaciones PIXEL frente a subword y character bajo las mismas condiciones de entrenamiento.

## Capacidades

- Generacion de representaciones (embeddings) de texto renderizado como imagen, orientadas a tareas de alineacion cross-lingual.
- Procesamiento de 21 lenguas eslavas y germanicas con alfabetos latino y cirilico.
- Analisis de similitud entre palabras en distintas lenguas (objetivo principal del trabajo True Friends).
- Integracion con la libreria `transformers` mediante `AutoModel.from_pretrained` y el registro de modelos de `mpixel`.
- No es un modelo generativo: no produce texto, codigo ni respuestas conversacionales.
- No dispone de soporte documentado de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Investigacion en alineacion cross-lingual: usar el encoder para extraer representaciones de palabras en las 21 lenguas cubiertas y medir similitud entre cognados o palabras similares, comparando con los encoders subword y character del mismo estudio.
- Estudios comparativos de tokenizacion: evaluar si las representaciones visuales PIXEL capturan mejor la similitud morfologica en lenguas eslavas que los enfoques subword o character.
- Analisis de transferencia cross-lingual: emplear los embeddings para tareas de retrieval o clasificacion entre lenguas con alfabetos distintos (por ejemplo, cirilico frente a latino).
- Reproduccion de experimentos: el modelo incluye semilla fija (seed 3) y configuracion de renderizado documentada, lo que facilita replicar resultados del paper.
- Extraccion de caracteristicas para modelos descendentes: congelar el encoder y entrenar cabezas ligeras para tareas especificas en las lenguas soportadas.
- Evaluacion de robustez a fuentes y renderizado: al fijar Noto Sans y tamano 12, sirve como referencia controlada para estudiar el efecto de la renderizacion en modelos PIXEL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precision completa (111,6 M de parametros), menos con cuantizacion, aunque no se documentan formatos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe en GPUs consumer como GTX 1650, RTX 3050 o superiores.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: `transformers` junto con `mpixel` (dependencia requerida para el renderizado y el registro del modelo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends PIXEL (este) | 111,6 M | no disponible | PIXEL (texto como imagen) | Apache 2.0 | Hugging Face |
| True Friends subword | no disponible | no disponible | Subword | no disponible | Referenciado en el paper |
| True Friends character | no disponible | no disponible | Character | no disponible | Referenciado en el paper |

Los otros dos encoders del estudio (subword y character) son las alternativas mas directas, ya que comparten corpus, condiciones de entrenamiento y objetivo de evaluacion. No se dispone de datos de parametros ni licencia de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para generacion de texto, codigo, traduccion ni conversacion.
- Solo cubre 21 lenguas eslavas y germanicas; el rendimiento fuera de ese conjunto no esta documentado.
- Requiere el renderizador especifico de mpixel (parches de 16 px, Noto Sans, tamano 12); desviarse de esa configuracion puede degradar las representaciones.
- Depende de la libreria `mpixel` (instalable desde el repositorio de ilkerkesen), lo que anade una dependencia externa a `transformers`.
- Riesgo de sesgo derivado de FineWeb-2 y FineWeb, con la composicion y calidad variables de esos corpus web.
- No hay benchmarks publicados que permitan estimar su calidad frente a alternativas.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantias ni soporte.
- El modelo tiene pocas descargas (13) y cero likes, por lo que su validacion por la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-pixel-original-s3
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Codigo: https://github.com/jekunz/true-friends
- Libreria mpixel: https://github.com/ilkerkesen/mpixel
