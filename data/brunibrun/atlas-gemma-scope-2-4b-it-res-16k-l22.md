# brunibrun/atlas-gemma-scope-2-4b-it-res-16k-l22

## Resumen

Atlas-alignment gemma-scope-2-4b-it-res-16k-l22 es un artefacto de interpretabilidad, no un modelo generativo. Lo publica brunibrun (Bruno Puri y colaboradores) como material complementario del articulo "Atlas-Alignment: Making Interpretability Transferable Across Language Models" (arXiv:2510.27413). Contiene matrices de alineamiento que proyectan las activaciones de cuatro modelos sujeto sobre el espacio de caracteristicas de un sparse autoencoder (SAE) de referencia: `google/gemma-scope-2-4b-it`, capa 22, residual post, anchura 16.384 y L0 medio.

El problema que resuelve es la transferibilidad de la interpretabilidad. En lugar de entrenar un SAE por cada modelo, el alineamiento permite buscar, describir y dirigir caracteristicas de un modelo sujeto usando el atlas de conceptos ya existente del SAE de Gemma. Cada matriz tiene como fila i la direccion en espacio atlas de la caracteristica i del modelo sujeto, de modo que se puede reutilizar un unico vocabulario de conceptos entre arquitecturas distintas.

El repositorio ocupa 2,1 GB y se distribuye bajo licencia Apache 2.0 con la libreria `atlas-alignment`. Incluye alineamientos para Llama-3.1-8B-Instruct, Qwen3.5-2B y Qwen3.5-4B, ajustados con Procrustes ortogonal sobre activaciones de 500.000 textos de The Pile (Uncopyrighted). No es un modelo para inferencia de texto: es una herramienta para investigacion en mecanistica interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices de alineamiento lineal (Procrustes ortogonal) sobre espacio de SAE; no es un transformer |
| Parametros totales | No aplica (artefacto de interpretabilidad); repo de 2,1 GB |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (opera sobre activaciones por texto, max pooling) |
| Tipos de cuantizacion | No disponible (matrices en coma flotante; no se documenta cuantizacion) |
| Idiomas soportados | No disponible (depende del corpus The Pile, predominantemente ingles) |
| Licencia | Apache 2.0 (los modelos sujeto, SAE y descripciones conservan sus licencias) |
| Formato de pesos | Matrices cargadas via `atlas_alignment.Alignment.from_pretrained`; formato de fichero no especificado |
| Modelo atlas de referencia | `google/gemma-scope-2-4b-it`, resid_post/layer_22_width_16k_l0_medium, 16.384 caracteristicas |
| Modelos sujeto | Llama-3.1-8B-Instruct, Qwen3.5-2B, Qwen3.5-4B |
| Metodo de ajuste | Procrustes ortogonal con activaciones normalizadas por muestra |
| Datos de ajuste | 500.000 textos de The Pile (Uncopyrighted), max pooling por texto |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo de lenguaje: ajusta transformaciones lineales entre espacios de activacion. El atlas es el espacio de caracteristicas del SAE `gemma-scope-2-4b-it` (resid_post, capa 22, anchura 16k, L0 medium) sobre `gemma-3-4b-it`, con 16.384 caracteristicas. Para cada modelo sujeto se extraen activaciones en una capa concreta y se ajusta una matriz de Procrustes ortogonal que alinea el espacio sujeto con el atlas.

El ajuste usa activaciones de 500.000 textos de The Pile (Uncopyrighted), aplicando max pooling sobre los tokens de cada texto; las activaciones del atlas excluyen el token BOS. Procrustes ortogonal opera sobre activaciones normalizadas por muestra (cada vector de activacion escalado a norma unitaria). Se incluyen cuatro alineamientos: Llama-3.1-8B-Instruct en `model.layers[19].mlp.act_fn` (matriz 14.336 x 16.384), Qwen3.5-2B en `model.layers[14].mlp.act_fn` (6.144 x 16.384), Qwen3.5-4B en `model.layers[19].mlp.act_fn` (9.216 x 16.384) y Qwen3.5-4B en `model.layers[19]` residual (2.560 x 16.384). Cada subcarpeta incluye un `config.json` con modelo sujeto, capa, atlas e hiperparametros.

## Capacidades

- Proyeccion de caracteristicas de un modelo sujeto al espacio atlas de 16.384 conceptos del SAE de Gemma.
- Busqueda de conceptos: localizar en el atlas la direccion correspondiente a una caracteristica del modelo sujeto.
- Descripcion de caracteristicas: reutilizar descripciones del atlas para caracteristicas del modelo sujeto (aunque este repo no incluye descripciones propias).
- Steering: modificar activaciones del modelo sujeto a traves de direcciones del atlas.
- Transferencia entre modelos: comparar caracteristicas de Llama-3.1-8B, Qwen3.5-2B y Qwen3.5-4B en un espacio comun.
- No soporta generacion de texto, tool calling, agentes ni vision: es un artefacto de analisis.
- Capacidades multilingues: no documentadas; condicionadas al corpus de ajuste.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: analizar que caracteristicas aprende un modelo sujeto y mapearlas a conceptos conocidos del atlas de Gemma sin entrenar un SAE nuevo.
- Auditoria de sesgos y conceptos: buscar en el atlas direcciones asociadas a conceptos sensibles y comprobar si el modelo sujeto las activa, usando la matriz de alineamiento para proyectar sus activaciones.
- Steering controlado en experimentos: aplicar intervenciones sobre activaciones del modelo sujeto en el espacio atlas para modular comportamientos concretos en entornos de laboratorio.
- Comparativa entre modelos: alinear Llama-3.1-8B y Qwen3.5-4B al mismo atlas permite comparar que conceptos comparten y cuales son especificos, con matrices de distinta forma pero mismo espacio destino.
- Reutilizacion de recursos de interpretabilidad: aprovechar el SAE y las descripciones de Gemma Scope en lugar de entrenar SAEs propios para cada modelo, reduciendo coste computacional.
- Docencia y reproducibilidad: material listo para reproducir los experimentos del paper con la libreria `atlas-alignment` y el dataset de activaciones descrito.
- Analisis de capas internas: el alineamiento de la capa residual de Qwen3.5-4B (2.560 x 16.384) permite estudiar el flujo de informacion a nivel de bloque, no solo de MLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU para almacenar el artefacto: 2,1 GB en disco.
- Para generar activaciones del modelo sujeto hace falta cargar el modelo correspondiente: Llama-3.1-8B-Instruct requiere aproximadamente 16 GB en FP16 (o menos con cuantizacion), Qwen3.5-4B unos 8 GB y Qwen3.5-2B unos 4 GB.
- El SAE de referencia (`gemma-scope-2-4b-it`, 16k caracteristicas) y `gemma-3-4b-it` deben cargarse para proyectar al atlas; presupuesto adicional de VRAM segun implementacion.
- GPU recomendadas para extraer activaciones: A100 o H100 para lotes grandes; RTX 4090 (24 GB) suficiente para los modelos de 2B y 4B y para Llama-3.1-8B en FP16.
- Cabe en GPU de consumo para los modelos sujeto pequenos; el ajuste de Procrustes en si es una operacion de algebra lineal ligera.
- Despliegue: no aplica servidor de inferencia (vLLM, TGI, llama.cpp, Ollama); se usa la libreria `atlas-alignment` junto con PyTorch/Hugging Face Transformers para cargar los modelos sujeto.
- Latencia y throughput: no disponibles; dependen del modelo sujeto y del proceso de extraccion de activaciones, no del artefacto.

## Comparativa con modelos similares

| Artefacto | Tipo | Modelo base | Espacio destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atlas-gemma-scope-2-4b-it-res-16k-l22 | Matrices de alineamiento | Llama-3.1-8B, Qwen3.5-2B/4B | SAE Gemma Scope 16k, capa 22 | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-scope-2-4b-it | SAE | gemma-3-4b-it | Espacio de caracteristicas propio | Gemma Terms | Hugging Face |
| SAE por modelo (entrenamiento propio) | SAE | Cualquiera | Espacio propio del modelo | Depende | Requiere entrenamiento |

La comparativa con modelos generativos no procede: este artefacto no compite en tareas de texto. Frente a entrenar un SAE por modelo, el alineamiento reduce coste pero depende de la calidad del atlas de referencia y del supuesto de linealidad de Procrustes.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; usarlo como tal es un error de categoria.
- El repositorio no incluye descripciones de caracteristicas; las caracteristicas del atlas se direccionan solo por indice.
- El ajuste asume una relacion lineal (Procrustes ortogonal) entre espacios; caracteristicas no lineales o de capas muy distintas pueden alinearse mal.
- Depende de un unico atlas de referencia (Gemma Scope, capa 22); sesgos del SAE de Gemma se propagan a los modelos sujeto.
- Entrenado sobre The Pile (Uncopyrighted), predominantemente en ingles; el comportamiento en otros idiomas no esta documentado.
- Licencia Apache 2.0 para el artefacto, pero los modelos sujeto, el SAE y las descripciones conservan sus propias licencias; verificar antes de uso comercial.
- Riesgo de sobreinterpretacion: una direccion alineada no garantiza causalidad; requiere validacion con intervenciones.
- Sin descargas ni likes ni pipeline declarado: madurez y soporte comunitario practicamente nulos.
- Fecha de creacion en 2026 y modelos base Qwen3.5: verificar disponibilidad y compatibilidad de versiones antes de reproducir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brunibrun/atlas-gemma-scope-2-4b-it-res-16k-l22
- Paper: https://arxiv.org/abs/2510.27413
- Codigo: https://github.com/brunibrun/atlas-alignment
- SAE de referencia: https://huggingface.co/google/gemma-scope-2-4b-it
- Modelo base Gemma: https://huggingface.co/google/gemma-3-4b-it
- Modelo sujeto Llama: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo sujeto Qwen 2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo sujeto Qwen 4B: https://huggingface.co/Qwen/Qwen3.5-4B
