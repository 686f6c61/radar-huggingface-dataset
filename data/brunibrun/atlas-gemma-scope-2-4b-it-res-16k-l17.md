# brunibrun/atlas-gemma-scope-2-4b-it-res-16k-l17

## Resumen

Atlas-alignment gemma-scope-2-4b-it-res-16k-l17 es un artefacto de interpretabilidad publicado por el investigador Bruno Puri (con Berend, Lapuschkin y Samek) dentro del marco del paper "Atlas-Alignment: Making Interpretability Transferable Across Language Models" (arXiv:2510.27413). No es un modelo de lenguaje generativo, sino una matriz de alineamiento que proyecta las activaciones de una capa de un modelo sujeto (en este repositorio, la capa 19 del MLP de Llama-3.1-8B-Instruct) sobre el espacio de características de un diccionario disperso (sparse autoencoder, SAE) entrenado sobre Gemma-3-4B-it.

El atlas de referencia es el SAE `google/gemma-scope-2-4b-it` en la configuración `resid_post/layer_17_width_16k_l0_medium`, con 16.384 características. La matriz permite buscar, describir y dirigir el comportamiento del modelo sujeto utilizando las direcciones del atlas, sin necesidad de entrenar un SAE específico para cada modelo. Resuelve, por tanto, el problema de la falta de transferibilidad de las herramientas de interpretabilidad entre arquitecturas y familias de modelos.

El repositorio ocupa 0,9 GB y contiene una única alineación de forma 14.336 x 16.384, ajustada mediante Procrustes ortogonal sobre activaciones de 500.000 textos de The Pile (Uncopyrighted). Es relevante ahora porque propone un mecanismo estandarizado para reutilizar feature spaces de SAEs entre modelos, lo que abarata el análisis mecanístico y el control de modelos en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz de alineamiento lineal (Procrustes ortogonal) sobre el espacio de un SAE; no es un modelo de lenguaje |
| Parametros totales | 14.336 x 16.384 valores (matriz de alineamiento); no aplica como modelo neuronal |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (artefacto de interpretabilidad) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (depende del modelo sujeto y del atlas) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (matriz cargada mediante la libreria `atlas-alignment`; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto es una matriz de alineamiento, no una red neuronal. Cada fila `i` representa la dirección en el espacio del atlas correspondiente a la característica `i` del modelo sujeto. La alineación se ajusta con Procrustes ortogonal sobre activaciones normalizadas por muestra (cada vector de activación escalado a norma unitaria), usando max pooling sobre los tokens de cada texto y excluyendo el token BOS en las activaciones del atlas. El conjunto de ajuste son 500.000 textos de The Pile (Uncopyrighted).

El atlas de destino es el SAE `resid_post/layer_17_width_16k_l0_medium` de Gemma Scope 2 sobre Gemma-3-4B-it, con 16.384 características. El modelo sujeto es Llama-3.1-8B-Instruct en la capa `model.layers[19].mlp.act_fn`. El repositorio incluye el `config.json` por subcarpeta con el modelo sujeto, la capa, el atlas y los hiperparámetros. No se documentan innovaciones como decodificación especulativa ni atención lineal, al no tratarse de un modelo generativo.

## Capacidades

- Proyección de características de un modelo sujeto (Llama-3.1-8B-Instruct, capa 19 del MLP) al espacio de 16.384 características del atlas de Gemma-3-4B-it.
- Búsqueda de características del sujeto mediante índices del atlas.
- Descripción de características del sujeto a través del atlas (siempre que existan descripciones en el atlas; este repositorio no incluye descripciones propias).
- Steering o direccionamiento del comportamiento del modelo sujeto usando direcciones del atlas.
- Análisis mecanístico cruzado entre familias de modelos (Gemma y Llama) sin entrenar un SAE específico para el sujeto.
- No soporta generación de texto, tool calling, agentes, visión ni audio por sí mismo.
- No dispone de capacidades multilingües propias; hereda las del modelo sujeto y del atlas.

## Casos de uso

- Análisis mecanístico de Llama-3.1-8B-Instruct: permite inspeccionar las características del MLP de la capa 19 usando el vocabulario de 16.384 features del atlas de Gemma, sin entrenar un SAE nuevo para Llama.
- Steering controlado en investigación: aplicar la dirección del atlas correspondiente a un concepto para modular la activación del sujeto y estudiar el efecto en la generación.
- Comparación inter-modelo: contrastar qué características del atlas se activan en Gemma-3-4B-it y en Llama-3.1-8B-Instruct para un mismo input, facilitando estudios de transferibilidad.
- Auditoría de sesgos y conceptos: localizar en el sujeto direcciones asociadas a conceptos del atlas y medir su activación ante distintos prompts.
- Docencia e investigación en interpretabilidad: usar la alineación como ejemplo reproducible de Procrustes ortogonal sobre activaciones de The Pile.
- Desarrollo de pipelines de interpretabilidad: integrar la matriz en herramientas que traduzcan hallazgos entre modelos de distinta familia, reduciendo el coste de entrenar SAEs por modelo.
- Evaluación de robustez: perturbar direcciones del atlas y observar cambios en el comportamiento del sujeto en tareas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la matriz de alineamiento ocupa 14.336 x 16.384 valores (aproximadamente 0,9 GB en el repositorio); el modelo sujeto Llama-3.1-8B-Instruct requiere su propia VRAM para inferencia (no especificada en la información disponible).
- GPU recomendadas: no disponible para la matriz; para el sujeto, se requiere hardware capaz de ejecutar Llama-3.1-8B-Instruct (no detallado en la información proporcionada).
- Cabe en GPU consumer para la matriz; el modelo sujeto depende de su cuantización (no disponible).
- Opciones de despliegue: carga mediante la librería `atlas-alignment` (`Alignment.from_pretrained`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo sujeto | Capa | Atlas | Metodo | Licencia |
|---|---|---|---|---|---|
| atlas-gemma-scope-2-4b-it-res-16k-l17 (este) | Llama-3.1-8B-Instruct | `model.layers[19].mlp.act_fn` | Gemma Scope 2, 16.384 features | Procrustes ortogonal | apache-2.0 |
| SAE `google/gemma-scope-2-4b-it` | Gemma-3-4B-it | `resid_post/layer_17` | — | Entrenamiento de SAE | según su propia licencia |
| Alternativas de alineamiento entre modelos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde a prompts por sí mismo.
- Solo incluye una alineación (Llama-3.1-8B-Instruct, capa 19 del MLP); no cubre otras capas ni modelos.
- El repositorio no incluye descripciones de características; las features se direccionan únicamente por índice.
- La calidad de la alineación depende del ajuste sobre The Pile (Uncopyrighted) y de la normalización por muestra; puede no generalizar a otros dominios.
- Los modelos sujetos, SAEs y descripciones de características conservan sus propias licencias; la apache-2.0 del repositorio no las sustituye.
- Riesgo de interpretación errónea: una dirección del atlas puede no corresponder semánticamente a la feature del sujeto si la alineación es imperfecta.
- Sin benchmarks publicados que cuantifiquen la fidelidad de la transferibilidad.
- Uso comercial: la licencia apache-2.0 cubre el artefacto, pero el uso del modelo sujeto y del atlas queda sujeto a sus respectivas licencias.

## Enlaces

- Hugging Face: https://huggingface.co/brunibrun/atlas-gemma-scope-2-4b-it-res-16k-l17
- Paper: https://arxiv.org/abs/2510.27413
- Codigo: https://github.com/brunibrun/atlas-alignment
- SAE atlas: https://huggingface.co/google/gemma-scope-2-4b-it
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo sujeto: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
