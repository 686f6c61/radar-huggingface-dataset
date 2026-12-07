# brunibrun/atlas-gemma-scope-2-4b-it-res-16k-l29

## Resumen

Atlas-Alignment gemma-scope-2-4b-it-res-16k-l29 es un artefacto de interpretabilidad publicado por Bruno Puri (y colaboradores) que contiene una matriz de alineamiento entre el espacio de activaciones de una capa de un modelo sujeto (Llama-3.1-8B-Instruct) y el espacio de caracteristicas de un autoencoder disperso (SAE) entrenado sobre Gemma-3-4B-IT. No es un modelo generativo: es una matriz de 14.336 x 16.384 que permite proyectar caracteristicas del modelo sujeto al atlas de conceptos de Gemma Scope, de modo que se puedan buscar, describir y dirigir caracteristicas del sujeto usando el vocabulario del atlas.

El recurso forma parte del trabajo "Atlas-Alignment: Making Interpretability Transferable Across Language Models" (arXiv:2510.27413), que propone reutilizar un atlas de caracteristicas ya existente (el SAE `google/gemma-scope-2-4b-it`, capa 29, 16.384 caracteristicas) como espacio comun para interpretar otros modelos sin reentrenar SAEs especificos. La alineacion se ajusta mediante Procrustes ortogonal sobre activaciones de 500.000 textos de The Pile (Uncopyrighted), con max pooling por texto y normalizacion por muestra.

Es relevante porque aborda uno de los cuellos de botella de la interpretabilidad mecanicista: entrenar SAE por modelo y por capa es caro y fragmenta los hallazgos. Si las alineaciones funcionan, un unico atlas puede servir para auditar y controlar varios modelos, lo que facilita comparaciones entre arquitecturas y reduce el coste de herramientas de steering.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz de alineamiento (Procrustes ortogonal) entre activaciones de un modelo sujeto y un SAE; no es un modelo de lenguaje |
| Parametros totales | 14.336 x 16.384 valores (matriz de alineamiento); el sujeto es Llama-3.1-8B-Instruct (8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo sujeto) |
| Tipos de cuantizacion | no disponible (matriz en coma flotante; no se documentan variantes) |
| Idiomas soportados | no disponible (el atlas subyacente es de Gemma-3-4B-IT; el sujeto es Llama-3.1-8B-Instruct) |
| Licencia | Apache 2.0 (los modelos sujeto, SAE y descripciones conservan sus propias licencias) |
| Formato de pesos | no disponible (carga via `atlas_alignment`, subcarpeta `llama-3.1-8b-instruct/l19-mlp/orthogonal_procrustes`) |

## Arquitectura y entrenamiento

El artefacto es una matriz de alineamiento, no una red neuronal. Cada fila `i` contiene la direccion en el espacio del atlas correspondiente a la caracteristica `i` del modelo sujeto. El atlas de referencia es el SAE `resid_post/layer_29_width_16k_l0_medium` de Gemma Scope sobre `google/gemma-3-4b-it`, con 16.384 caracteristicas en la capa 29. La alineacion incluida mapea la capa `model.layers[19].mlp.act_fn` de Llama-3.1-8B-Instruct (14.336 dimensiones) al atlas de 16.384 caracteristicas.

El ajuste usa Procrustes ortogonal sobre activaciones de 500.000 textos de The Pile (Uncopyrighted), con max pooling sobre los tokens de cada texto; las activaciones del atlas excluyen el token BOS y se normalizan por muestra (cada vector de activacion escalado a norma unitaria). Cada subcarpeta incluye un `config.json` con el modelo sujeto, la capa, el atlas y los hiperparametros. No se documentan pasos de RLHF ni fine-tuning del modelo sujeto; el artefacto es puramente post-hoc.

## Capacidades

- Proyeccion de caracteristicas del modelo sujeto (Llama-3.1-8B-Instruct, capa 19, MLP) al espacio del atlas de Gemma Scope.
- Busqueda de caracteristicas del sujeto usando indices del atlas de 16.384 dimensiones.
- Descripcion de caracteristicas del sujeto a traves del atlas (si el atlas dispone de descripciones; este repo no las incluye).
- Steering del modelo sujeto mediante direcciones del atlas (la model card indica que permite "search, describe and steer the subject model through the atlas").
- Transferencia de interpretabilidad entre modelos de distinta familia y tamano (Gemma-3-4B-IT como atlas, Llama-3.1-8B-Instruct como sujeto).
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales por si mismo; depende del modelo sujeto.

## Casos de uso

- Auditoria de caracteristicas en Llama-3.1-8B-Instruct: proyectar activaciones de la capa 19 al atlas y localizar caracteristicas interpretables sin entrenar un SAE especifico para Llama, ahorrando el coste de entrenamiento.
- Steering controlado: usar direcciones del atlas para amplificar o suprimir comportamientos concretos en el modelo sujeto durante la inferencia, con la ventaja de que las direcciones ya estan en un espacio con semantica conocida.
- Comparacion entre modelos: alinear varios sujetos al mismo atlas permite contrastar que caracteristicas comparten Gemma-3-4B-IT y Llama-3.1-8B-Instruct, util para estudiar universalidad de caracteristicas.
- Investigacion en interpretabilidad mecanicista: validar la hipotesis de que las representaciones de modelos distintos son linealmente alineables mediante Procrustes ortogonal.
- Deteccion de sesgos o conceptos sensibles: buscar en el atlas caracteristicas asociadas a topicos concretos y medir su activacion en el sujeto sobre un corpus de evaluacion.
- Construccion de herramientas de monitorizacion: integrar la proyeccion en pipelines de analisis de activaciones para explicar decisiones del modelo en produccion, siempre que se disponga de acceso a las activaciones internas.
- Reproducibilidad de experimentos: el repositorio incluye `config.json` por subcarpeta y codigo en GitHub, lo que facilita replicar el ajuste o extenderlo a otras capas y modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El artefacto en si ocupa 0,9 GB en disco; la matriz de alineamiento es pequena y puede cargarse en CPU.
- Para usarlo es necesario ejecutar el modelo sujeto (Llama-3.1-8B-Instruct) y extraer activaciones de la capa 19, lo que requiere hardware para inferencia de un modelo de 8B.
- VRAM estimada para el sujeto en FP16: aproximadamente 16 GB; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas para el sujeto: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) permite FP16 ajustado o cuantizacion, y RTX 3090/4080 con cuantizacion.
- Opciones de despliegue del sujeto: vLLM, TGI, llama.cpp u Ollama para cuantizaciones; la extraccion de activaciones suele hacerse con transformers y hooks.
- El atlas de referencia (Gemma-3-4B-IT) requiere ademas cargar el modelo Gemma y el SAE de Gemma Scope si se quieren comparar activaciones directamente.
- Latencia y throughput: no disponibles; dependen enteramente del sujeto y del backend.

## Comparativa con modelos similares

| Recurso | Tipo | Modelo sujeto | Atlas | Metodo | Licencia |
|---|---|---|---|---|---|
| Atlas-Alignment (este repo) | Matriz de alineamiento | Llama-3.1-8B-Instruct, capa 19 MLP | Gemma Scope 2-4B-IT, capa 29, 16k | Procrustes ortogonal | Apache 2.0 |
| SAE nativo del sujeto (p. ej. Llama Scope) | SAE entrenado para el sujeto | Llama-3.1-8B-Instruct | Propio | Entrenamiento directo | Segun repositorio |
| Gemma Scope | SAE sobre Gemma | Gemma-2/3 | Propio | Entrenamiento directo | Segun repositorio |
| Crosscoders / PLS entre modelos | Metodos de alineamiento alternativos | Variable | Variable | Variable | Segun publicacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para texto, codigo, vision ni tool calling por si solo.
- La alineacion cubre una unica capa y un unico modulo (capa 19, MLP) de un unico sujeto (Llama-3.1-8B-Instruct); no se generaliza a otras capas sin reajustar.
- El repositorio no incluye descripciones de caracteristicas; las caracteristicas del atlas se direccionan solo por indice, lo que limita la interpretacion directa.
- La calidad de la alineacion depende de la hipotesis de linealidad y de la distribucion de The Pile (Uncopyrighted); puede degradarse en dominios alejados del corpus de ajuste.
- Los modelos sujeto, SAE y descripciones conservan sus propias licencias; el uso comercial del artefacto no exime de cumplir las licencias de Llama-3.1 y Gemma.
- Riesgo de sobreinterpretacion: una direccion alineada no garantiza causalidad; el steering debe validarse empiricamente.
- Sin datos de benchmarks ni evaluacion cuantitativa publicada en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/brunibrun/atlas-gemma-scope-2-4b-it-res-16k-l29
- Paper: https://arxiv.org/abs/2510.27413
- Codigo: https://github.com/brunibrun/atlas-alignment
- SAE de referencia: https://huggingface.co/google/gemma-scope-2-4b-it
- Modelo base (atlas): https://huggingface.co/google/gemma-3-4b-it
- Modelo sujeto: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
