# brunibrun/atlas-gemma-scope-2-4b-it-res-65k-l22

## Resumen

Atlas-Alignment es un artefacto de interpretabilidad, no un modelo generativo: se trata de un conjunto de matrices de alineación que proyectan las activaciones internas de dos modelos sujeto (Llama-3.1-8B-Instruct y Qwen3.5-4B) sobre el espacio de características de un *sparse autoencoder* (SAE) de Gemma Scope 2, concretamente el SAE `resid_post/layer_22_width_65k_l0_medium` entrenado sobre `google/gemma-3-4b-it`, con 65.536 características. Lo desarrolla Bruno Puri junto con Jim Berend, Sebastian Lapuschkin y Wojciech Samek, y se acompaña del artículo arXiv 2510.27413 "Atlas-Alignment: Making Interpretability Transferable Across Language Models".

El problema que resuelve es la fragmentación de la interpretabilidad: cada modelo tiene su propio diccionario de características y los SAE entrenados para un modelo no son directamente utilizables en otro. Atlas-Alignment propone un "Concept Atlas" compartido (el espacio del SAE de Gemma Scope 2) y ajusta, mediante Procrustes ortogonal, una matriz que lleva las direcciones de las características del modelo sujeto a ese espacio común. Así se pueden buscar, describir y dirigir características del modelo sujeto usando el vocabulario del atlas.

Es relevante ahora porque permite reutilizar descripciones y herramientas de interpretabilidad existentes (las de Gemma Scope) sobre modelos de otras familias y tamaños, sin reentrenar SAE específicos. El repositorio ocupa 6,2 GB e incluye dos alineaciones: una de 14.336 x 65.536 para Llama-3.1-8B-Instruct (capa 19, MLP) y otra de 9.216 x 65.536 para Qwen3.5-4B (capa 19, MLP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices de alineacion (Procrustes ortogonal) sobre espacios de activacion de transformers; no es un modelo generativo |
| Parametros totales | No aplica (artefacto de interpretabilidad); el SAE atlas tiene 65.536 caracteristicas |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (depende del modelo sujeto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el corpus de ajuste es The Pile (Uncopyrighted), mayoritariamente ingles) |
| Licencia | Apache 2.0 (los modelos sujeto, SAE y descripciones conservan sus propias licencias) |
| Formato de pesos | Matrices en el formato de la libreria `atlas-alignment` (subcarpetas con `config.json`); no disponible el formato de serializacion exacto |
| Modelos sujeto | Qwen/Qwen3.5-4B, google/gemma-3-4b-it, meta-llama/Llama-3.1-8B-Instruct |
| Modelo atlas | google/gemma-scope-2-4b-it, SAE resid_post/layer_22_width_65k_l0_medium |
| Dimension de la alineacion | Llama-3.1-8B: 14.336 x 65.536; Qwen3.5-4B: 9.216 x 65.536 |
| Capas alineadas | Llama-3.1-8B: model.layers[19].mlp.act_fn; Qwen3.5-4B: model.layers[19].mlp.act_fn |
| Metodo de ajuste | Orthogonal Procrustes con activaciones normalizadas por muestra |
| Tamano del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer, sino que ajusta matrices de alineación entre espacios de activación. El espacio destino (atlas) es el de un SAE de Gemma Scope 2 con 65.536 características, entrenado sobre `google/gemma-3-4b-it` en `model.language_model.layers[22]` (resid_post). Cada alineación es una matriz cuya fila `i` es la dirección en el espacio del atlas correspondiente a la característica `i` del modelo sujeto; con ella se puede buscar, describir y dirigir el modelo sujeto a través del atlas.

El ajuste se realiza sobre activaciones de 500.000 textos de The Pile (Uncopyrighted), aplicando max pooling sobre los tokens de cada texto; las activaciones del atlas excluyen el token BOS. El método es Procrustes ortogonal con activaciones normalizadas por muestra (cada vector de activación de un texto se escala a norma unitaria). Cada subcarpeta incluye un `config.json` que registra modelo sujeto, capa, atlas e hiperparámetros. No se documentan en la información disponible fases de RLHF, DPO ni decodificación especulativa, al no ser un modelo generativo.

## Capacidades

- Proyección de características del modelo sujeto al espacio del Concept Atlas de Gemma Scope 2 (65.536 características).
- Búsqueda de características del modelo sujeto usando el vocabulario e índices del atlas.
- Descripción de características del modelo sujeto a través de las descripciones del atlas (el repositorio no incluye descripciones propias; las características se direccionan por índice).
- Direccionamiento (steering) del modelo sujeto mediante direcciones del atlas.
- Transferencia de interpretabilidad entre familias de modelos (Llama, Qwen) y el atlas de Gemma.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un artefacto de análisis.
- Capacidades multilingües: no disponibles; el corpus de ajuste es The Pile (Uncopyrighted), predominantemente en inglés.

## Casos de uso

- Auditoría de características en Llama-3.1-8B-Instruct: cargar la alineación `llama-3.1-8b-instruct/l19-mlp/orthogonal_procrustes` y proyectar activaciones de la capa 19 (MLP) para identificar qué características del atlas se activan ante un input concreto, útil para estudiar comportamientos no deseados.
- Steering controlado en producción: aplicar direcciones del atlas para modular rasgos (por ejemplo, tono o rechazo) en el modelo sujeto sin reentrenar un SAE específico, apoyándose en las 65.536 características del atlas.
- Comparación entre modelos: alinear Llama-3.1-8B y Qwen3.5-4B al mismo atlas permite comparar qué características comparten y cuáles son específicas de cada familia, con matrices de 14.336 x 65.536 y 9.216 x 65.536 respectivamente.
- Investigación en interpretabilidad transferible: reproducir los experimentos del paper arXiv 2510.27413 usando el corpus de ajuste (500.000 textos de The Pile) y el método Procrustes ortogonal documentado.
- Construcción de pipelines de monitorización: integrar la proyección al atlas en herramientas de observabilidad para detectar activaciones anómalas en la capa 19 del MLP durante la inferencia.
- Desarrollo de descripciones de características: usar el atlas como referencia para anotar características del modelo sujeto y publicar descripciones reutilizables, ya que el repositorio actual no las incluye.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 6,2 GB, por lo que cargar ambas alineaciones requiere al menos esa cantidad de memoria, además de la memoria del modelo sujeto y del SAE atlas.
- GPU recomendadas: no disponibles; para el análisis se requiere ejecutar el modelo sujeto (Qwen3.5-4B o Llama-3.1-8B) y el SAE de Gemma-3-4B, lo que en la práctica exige GPU con memoria suficiente para ambos.
- Cabe en GPU de consumo: no disponible; depende del modelo sujeto y del SAE cargados simultáneamente.
- Opciones de despliegue: librería `atlas-alignment` (Python) según el ejemplo de uso; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo atlas | Caracteristicas | Modelos sujeto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-Alignment (este repo) | gemma-scope-2-4b-it (layer 22, 65k) | 65.536 | Llama-3.1-8B, Qwen3.5-4B | Apache 2.0 | Hugging Face y GitHub |
| SAE Gemma Scope 2 (google) | Propio de Gemma-3-4B | 65.536 (variante medium) | Solo Gemma-3-4B | No disponible en la informacion | Hugging Face |
| SAE especifico por modelo | Propio de cada modelo | Variable | Un solo modelo | Variable | Requiere entrenamiento |

La comparativa se limita a artefactos de interpretabilidad; no hay modelos generativos comparables en esta categoría.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo permite análisis y steering sobre los modelos sujeto.
- Solo cubre dos alineaciones (Llama-3.1-8B capa 19 MLP y Qwen3.5-4B capa 19 MLP); otras capas o modelos no están cubiertos.
- El repositorio no incluye descripciones de características; el atlas se direcciona por índice, lo que limita la interpretación directa sin trabajo adicional.
- El ajuste usa The Pile (Uncopyrighted), un corpus predominantemente en inglés; el comportamiento en otros idiomas no está validado.
- La calidad de la alineación depende del método Procrustes ortogonal y de la normalización por muestra; no se documentan métricas de error de alineación en la información disponible.
- Riesgo de alucinación: no aplica al artefacto en sí, pero las descripciones derivadas del atlas pueden no corresponder fielmente a las características del modelo sujeto.
- Licencia Apache 2.0 para el artefacto, pero los modelos sujeto, el SAE y las descripciones conservan sus propias licencias; verificar antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- No se documentan sesgos específicos del artefacto; los sesgos del atlas y de los modelos sujeto subyacentes pueden propagarse.

## Enlaces

- Hugging Face: https://huggingface.co/brunibrun/atlas-gemma-scope-2-4b-it-res-65k-l22
- Paper: https://arxiv.org/abs/2510.27413
- Repositorio de código: https://github.com/brunibrun/atlas-alignment
- SAE atlas: https://huggingface.co/google/gemma-scope-2-4b-it
- Modelo sujeto Llama: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo sujeto Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
