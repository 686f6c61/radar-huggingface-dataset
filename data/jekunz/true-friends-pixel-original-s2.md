# jekunz/true-friends-pixel-original-s2

## Resumen

True Friends pixel model (original, seed 2) es un codificador de texto basado en PIXEL desarrollado por jekunz como parte del trabajo *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. Se trata de uno de los tres codificadores emparejados (PIXEL, subpalabras y caracteres) que el autor emplea para estudiar la alineacion interlinguistica de palabras similares en modelos con distintas granularidades de entrada. El modelo convierte el texto en imagenes renderizadas y las procesa con un transformer tipo ViT, en lugar de operar sobre tokens.

Arquitectura transformer de 12 capas, 768 unidades ocultas, 12 cabezas de atencion y embeddings posicionales rotatorios (RoPE), con 111.655.680 parametros totales. Se preentreno con enmascaramiento al 25% durante 100.000 pasos, con 256 fragmentos por paso, sobre FineWeb-2 (y FineWeb para el ingles) en 21 idiomas eslavos y germanicos. El repositorio ocupa 0,4 GB y los pesos estan en formato safetensors.

Su relevancia es de investigacion: permite comparar como se alinean las representaciones interlinguisticas cuando la entrada es pixel a pixel frente a enfoques subword o character, y sirve como componente reutilizable para experimentos de similitud lexica multilingue. No es un modelo generativo ni esta pensado para despliegue en produccion como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ViT sobre texto renderizado como imagen (PIXEL), 12 capas, 768 unidades ocultas, 12 cabezas, RoPE |
| Parametros totales | 111.655.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma PIXEL: el texto se renderiza como una imagen (parches de 16 px, tamano de fuente 12, fuente fijada a Noto Sans mediante el renderizador adaptativo de mpixel) y un transformer tipo ViT procesa esa representacion visual. La red tiene 12 capas, 768 unidades ocultas, 12 cabezas de atencion y RoPE como codificacion posicional, con 111,6 millones de parametros. La implementacion se apoya en la libreria `mpixel` y en `transformers` para la carga del modelo.

El preentrenamiento empleo enmascaramiento al 25% durante 100.000 pasos, con 256 fragmentos por paso, sobre FineWeb-2 (FineWeb para el ingles) en 21 idiomas eslavos y germanicos. El corpus de entrenamiento es el "original", en contraposicion a variantes aumentadas o filtradas que el autor pueda haber usado en otros seeds o configuraciones. No se documentan en la informacion disponible fases de RLHF, DPO ni ajuste supervisado; el objetivo es puramente de representacion (encoder), no generativo.

## Capacidades

- Codificacion de texto renderizado como imagen mediante el renderizador adaptativo de mpixel (parches de 16 px, fuente Noto Sans, tamano 12).
- Generacion de embeddings contextuales por fragmento de texto, aptos para tareas de similitud y alineacion.
- Extraccion de representaciones para analisis interlinguistico de palabras similares entre los 21 idiomas cubiertos.
- Soporte de los alfabetos latino y cirilico implicados en los idiomas eslavos y germanicos listados.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni modo de pensamiento.
- No se documenta capacidad multilingue fuera del conjunto de idiomas de entrenamiento.

## Casos de uso

- Investigacion en alineacion interlinguistica: comparar los embeddings de palabras cognadas o similares entre, por ejemplo, polaco y checo, y contrastarlos con los de los codificadores subword y character del mismo trabajo para medir el efecto de la granularidad.
- Analisis de similitud lexica en lenguas eslavas: usar las representaciones del codificador para agrupar palabras morfologicamente proximas en ruso, ucraniano, bielorruso, bulgaro, macedonio y serbio.
- Estudios de robustez a la representacion visual: evaluar como cambia la similitud entre pares de palabras al variar la fuente o el tamano de renderizado, manteniendo el resto del pipeline.
- Reproducibilidad de experimentos: rerun del seed 2 del articulo True Friends para verificar resultados publicados con el codigo del repositorio de GitHub.
- Base para fine-tuning en tareas de clasificacion de palabras o pares de palabras en los idiomas cubiertos, aprovechando que el encoder esta preentrenado con enmascaramiento.
- Comparacion de arquitecturas de entrada (pixel frente a subword y character) en estudios academicos sobre multilingueismo y transferencia entre lenguas cercanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 111,6 millones de parametros, por lo que en precision fp32 ocupa aproximadamente 0,45 GB y en fp16 unos 0,22 GB, sin contar activaciones ni el renderizador de imagenes.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen, incluidas GPUs de gama baja con 6-8 GB de VRAM.
- Opciones de despliegue: carga mediante `transformers` (`AutoModel.from_pretrained`) con la libreria `mpixel`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo no son el objetivo natural.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del coste del renderizado de texto a imagen, que suele dominar frente al propio transformer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| true-friends-pixel-original-s2 | 111,6 M | no disponible | PIXEL (texto renderizado) | apache-2.0 | Hugging Face |
| Codificador subword de True Friends | no disponible | no disponible | Subpalabras | no disponible | Repositorio del autor |
| Codificador character de True Friends | no disponible | no disponible | Caracteres | no disponible | Repositorio del autor |

No se dispone de datos de rendimiento comparativo entre estos codificadores en la informacion proporcionada; la comparacion se limita a la granularidad de entrada y al mismo corpus de preentrenamiento.

## Limitaciones y advertencias

- Modelo exclusivamente de codificacion: no genera texto ni responde a instrucciones, por lo que no debe usarse como asistente.
- Cobertura linguistica limitada a 21 idiomas eslavos y germanicos; el rendimiento fuera de ese conjunto no esta documentado.
- Dependencia del renderizador: los resultados dependen de usar el mismo pipeline de renderizado que en entrenamiento (parches de 16 px, fuente Noto Sans, tamano 12); desviarse de esa configuracion puede degradar las representaciones.
- Riesgo de sesgos presente en FineWeb-2 y FineWeb, sin que se documenten mitigaciones especificas.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de representaciones poco fiables en dominios o idiomas alejados del corpus de entrenamiento.
- Sin datos publicados de benchmarks, por lo que no es posible avalar su calidad frente a alternativas sin evaluacion propia.
- Licencia apache-2.0 permite uso comercial, pero el modelo esta orientado a investigacion y no se documentan garantias de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-pixel-original-s2
- Codigo del proyecto: https://github.com/jekunz/true-friends
- Libreria mpixel: https://github.com/ilkerkesen/mpixel
