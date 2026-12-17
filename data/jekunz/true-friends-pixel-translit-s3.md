# jekunz/true-friends-pixel-translit-s3

## Resumen

True Friends pixel (translit, seed 3) es un modelo codificador basado en PIXEL, una arquitectura que procesa texto renderizado como imagen en lugar de tokens discretos, desarrollado por Jenny Kunz (jekunz) como parte del trabajo *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (arXiv:2612.19027). El modelo forma parte de un conjunto de tres codificadores emparejados (PIXEL, subword y carácter) diseñados para estudiar la alineación entre lenguas en palabras similares.

Con 111.655.680 parámetros, 12 capas, 768 unidades ocultas, 12 cabezas de atención y RoPE, el modelo se preentrenó con enmascaramiento del 25 % durante 100.000 pasos sobre FineWeb-2 y FineWeb (inglés) en 21 lenguas eslavas y germánicas. La variante "translit" incorpora un 10 % de documentos en cirílico seguidos de su transliteración, lo que la hace especialmente relevante para investigar el sesgo de script y la transferencia entre escrituras.

Su relevancia radica en que ofrece una alternativa de investigación reproducible (licencia Apache 2.0, código abierto) para estudiar representaciones multilingües sin tokenizador, y sirve como pieza de comparación frente a modelos subword y basados en caracteres en tareas de alineación léxica entre lenguas cercanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder PIXEL (texto renderizado como imagen), 12 capas, 768 unidades ocultas, 12 cabezas, RoPE |
| Parametros totales | 111.655.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 lenguas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con 768 unidades ocultas, 12 cabezas de atención y RoPE, que sigue el paradigma PIXEL: el texto se renderiza como imagen (parches de 16 px, tamaño de fuente 12, fuente fijada a Noto Sans mediante el renderizador adaptativo de `mpixel`) y se procesa con un encoder visual en lugar de un tokenizador subword. Esta aproximación elimina la dependencia de un vocabulario discreto y permite comparar representaciones entre escrituras (latina y cirílica) de forma más directa.

El preentrenamiento empleó enmascaramiento del 25 % durante 100.000 pasos, con 256 fragmentos por paso, sobre FineWeb-2 (y FineWeb para inglés) en 21 lenguas eslavas y germánicas. La variante "translit" añade un 10 % de documentos en cirílico como pasajes seguidos de su transliteración, un diseño orientado a mejorar la alineación cross-lingual entre palabras similares en distintas escrituras. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias.

## Capacidades

- Codificación de texto renderizado como imagen (representaciones contextuales por parche), orientada a tareas de representación y alineación léxica.
- Extracción de representaciones multilingües en 21 lenguas eslavas y germánicas (polaco, checo, eslovaco, croata, esloveno, bosnio, ruso, ucraniano, bielorruso, búlgaro, macedonio, serbio, inglés, alemán, neerlandés, afrikáans, luxemburgués, sueco, danés, noruego bokmål, islandés).
- Manejo de texto en escritura latina y cirílica, con entrenamiento explícito en transliteraciones (10 % de documentos cirílicos seguidos de su transliteración).
- No es un modelo generativo: no se documenta generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni capacidades de agente.
- No se documenta modo de pensamiento (thinking), audio ni otras modalidades más allá del texto renderizado.

## Casos de uso

- Estudio de alineación cross-lingual: usar las representaciones del encoder para medir la similitud entre palabras cognadas o "true friends" en lenguas eslavas y germánicas, comparando el resultado con los codificadores subword y de carácter emparejados del mismo trabajo.
- Investigación sobre sesgo de escritura: evaluar si el modelo produce representaciones más cercanas entre una palabra en cirílico y su equivalente en latino gracias al entrenamiento con transliteraciones, un escenario típico en estudios de transferencia entre ruso, ucraniano, búlgaro y serbio.
- Recuperación léxica multilingüe: generar embeddings de términos renderizados para construir índices de búsqueda o deduplicación de entradas en diccionarios y glosarios que mezclan alfabetos.
- Análisis de similitud morfológica: comparar palabras con raíces comunes en familias eslavas (por ejemplo, checo/eslovaco/polaco) sin depender de un tokenizador subword, útil en estudios lingüísticos computacionales.
- Reproducción de experimentos: servir como punto de partida reproducible (semilla 3) para replicar los resultados del paper y comparar variantes de renderizado o de datos de entrenamiento.
- Evaluación de modelos PIXEL: usar el encoder como baseline en benchmarks de representación multilingüe basados en imagen, frente a alternativas subword como mBERT o XLM-R en tareas de similitud léxica.
- Docencia y prototipado: ilustrar en cursos o talleres cómo funciona un encoder PIXEL con `mpixel` y `transformers`, dado su tamaño moderado (0,4 GB de repo) y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 111,7 M de parámetros en fp32 el modelo ocupa aproximadamente 0,45 GB de pesos, y en fp16/bf16 alrededor de 0,22 GB, a lo que hay que sumar la memoria de activaciones del encoder visual, no cuantificada en la información disponible.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) debería poder cargarlo, aunque no hay datos publicados de latencia.
- Cabe en GPU consumer: sí, por el tamaño de pesos (0,4 GB de repositorio), aunque el rendimiento real no está documentado.
- Opciones de despliegue: carga mediante `transformers` (`AutoModel.from_pretrained`) junto con el paquete `mpixel` (`from mpixel.models import auto_register`), instalado desde https://github.com/ilkerkesen/mpixel. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends pixel (translit, s3) | 111,7 M | no disponible | PIXEL (texto como imagen) | apache-2.0 | Hugging Face (jekunz) |
| True Friends subword (mismo trabajo) | no disponible | no disponible | Subword | no disponible | no disponible |
| True Friends character (mismo trabajo) | no disponible | no disponible | Basado en carácter | no disponible | no disponible |
| mBERT / XLM-R (referencia multilingüe) | no disponible en la información | no disponible | Subword transformer | no disponible | no disponible |

La comparativa se limita a los codificadores emparejados del propio paper, ya que la información proporcionada no incluye datos de modelos externos comparables.

## Limitaciones y advertencias

- El modelo es un encoder de representaciones, no un generador: no debe esperarse generación de texto, respuestas conversacionales ni razonamiento de múltiples pasos.
- El rendimiento depende críticamente del renderizado: la model card exige usar el renderizador adaptativo de `mpixel` con parches de 16 px, fuente 12 y Noto Sans fijada (ver `pretraining/font_alias.py`); desviarse de esta configuración puede degradar las representaciones.
- Cobertura lingüística restringida a 21 lenguas eslavas y germánicas; no hay evidencia de generalización a otras familias o escrituras no vistas.
- No se han publicado benchmarks ni métricas de evaluación en la información disponible, por lo que no es posible valorar su calidad frente a alternativas.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero sí existe riesgo de representaciones sesgadas derivadas de FineWeb-2 y FineWeb, cuya composición y sesgos no se detallan.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está orientado a investigación; no se documentan garantías de robustez para producción.
- El número de descargas (15) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.
- La fecha de creación (2026-12-11) y el arXiv asociado (2612.19027) corresponden a un trabajo muy reciente; la reproducibilidad depende del código del repositorio y de la versión de `mpixel`.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-pixel-translit-s3
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Código del proyecto: https://github.com/jekunz/true-friends
- Paquete `mpixel`: https://github.com/ilkerkesen/mpixel
