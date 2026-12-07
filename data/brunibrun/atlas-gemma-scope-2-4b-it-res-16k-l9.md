# brunibrun/atlas-gemma-scope-2-4b-it-res-16k-l9

## Resumen

Atlas-gemma-scope-2-4b-it-res-16k-l9 es un artefacto de interpretabilidad publicado por Bruno Puri (usuario brunibrun) que contiene una matriz de alineamiento entre las activaciones internas de un modelo sujeto y el espacio de caracteristicas de un autoencoder disperso (SAE) de referencia. No es un modelo generativo: es una matriz que permite proyectar direcciones de caracteristicas de un modelo sujeto (en este caso, Llama-3.1-8B-Instruct) sobre el atlas de caracteristicas del SAE `google/gemma-scope-2-4b-it` (resid_post, capa 9, anchura 16k, l0 medium) entrenado sobre Gemma-3-4b-it.

El artefacto se enmarca en el paper "Atlas-Alignment: Making Interpretability Transferable Across Language Models" (arXiv:2510.27413), cuyo objetivo es hacer que las interpretaciones de caracteristicas sean transferibles entre modelos: una vez alineado un modelo sujeto con un atlas comun, se pueden buscar, describir y manipular caracteristicas del sujeto usando el vocabulario de caracteristicas del atlas. Esto resuelve el problema de que cada SAE define su propio espacio de caracteristicas no comparable con el de otros modelos.

El repositorio ocupa 0,9 GB y contiene una unica alineacion (Llama-3.1-8B-Instruct, capa 19, MLP, Procrustes ortogonal) de forma 14.336 x 16.384. Se distribuye bajo licencia Apache-2.0, aunque los modelos base, SAE y descripciones de caracteristicas conservan sus propias licencias. El artefacto esta pensado para investigadores en interpretabilidad mecanistica, no para inferencia generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz de alineamiento (Procrustes ortogonal) entre activaciones de un modelo sujeto y el espacio de caracteristicas de un SAE |
| Parametros totales | No aplica (matriz de 14.336 x 16.384; no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (modelos base, SAE y descripciones conservan sus licencias) |
| Formato de pesos | No disponible (matriz serializada; el repo usa la libreria `atlas-alignment`) |

## Arquitectura y entrenamiento

El artefacto no es una red neuronal, sino una matriz de transformacion lineal. Cada fila `i` de la matriz representa la direccion en el espacio del atlas correspondiente a la caracteristica `i` del modelo sujeto. La alineacion se ajusta mediante Procrustes ortogonal sobre activaciones de 500.000 textos de The Pile (Uncopyrighted), aplicando max pooling sobre los tokens de cada texto. Las activaciones del atlas excluyen el token BOS y, en el caso de Procrustes, se normalizan por muestra (cada vector de activacion se escala a norma unitaria).

El atlas de referencia es el SAE `google/gemma-scope-2-4b-it` con configuracion `resid_post/layer_9_width_16k_l0_medium`, es decir, 16.384 caracteristicas sobre la capa 9 de Gemma-3-4b-it. La alineacion incluida en este repo conecta el modelo sujeto Llama-3.1-8B-Instruct en la capa 19 (salida de la MLP, `model.layers[19].mlp.act_fn`) con ese atlas. Cada subcarpeta contiene un `config.json` con el modelo sujeto, capa, atlas e hiperparametros. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal, ya que el objeto no genera texto.

## Capacidades

- Proyeccion de direcciones de caracteristicas del modelo sujeto (Llama-3.1-8B-Instruct, capa 19 MLP) al espacio de 16.384 caracteristicas del atlas.
- Busqueda de caracteristicas del sujeto usando el vocabulario del atlas (indices de caracteristicas de Gemma Scope).
- Descripcion de caracteristicas del sujeto a traves del atlas, cuando existan descripciones asociadas (este repo no incluye descripciones propias).
- Steering o manipulacion de activaciones del modelo sujeto en el espacio del atlas.
- Transferencia de interpretaciones entre modelos distintos mediante un espacio comun.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un artefacto de analisis.
- Capacidades multilingues: no aplica al artefacto; dependen del modelo sujeto y del atlas.

## Casos de uso

- Analisis de caracteristicas en Llama-3.1-8B-Instruct: cargar la alineacion y proyectar activaciones de la capa 19 MLP para identificar que caracteristicas del atlas de Gemma Scope se activan, permitiendo estudiar circuitos y representaciones sin entrenar un SAE propio para Llama.
- Steering controlado en produccion experimental: usar las direcciones alineadas para modificar activaciones del sujeto en la capa 19 y observar cambios de comportamiento, con la ventaja de que las direcciones estan expresadas en un espacio con 16.384 caracteristicas interpretables.
- Comparacion cruzada de modelos: alinear varios modelos al mismo atlas y comparar que caracteristicas comparten, lo que facilita estudios de similitud representacional entre arquitecturas y tamanos distintos.
- Auditoria de seguridad: localizar caracteristicas asociadas a comportamientos indeseados en el sujeto mediante busqueda en el atlas, y aplicar supresion selectiva en la capa 19.
- Investigacion en interpretabilidad transferible: reproducir y extender los resultados del paper Atlas-Alignment usando esta matriz como punto de partida para nuevos sujetos y capas.
- Docencia y formacion: ejemplo practico de alineamiento de espacios de caracteristicas con Procrustes ortogonal sobre activaciones de The Pile, util para cursos de interpretabilidad mecanistica.
- Desarrollo de herramientas de depuracion: integrar la alineacion en pipelines de analisis de modelos para inspeccionar representaciones internas antes de desplegar un ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica como modelo generativo; la matriz de 14.336 x 16.384 en float32 ocupa aproximadamente 0,9 GB, coherente con el tamano del repo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para cargar la matriz; no requiere aceleradores de alto rendimiento.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) puede alojar la matriz.
- Opciones de despliegue: la libreria `atlas-alignment` (Python) para cargar `Alignment.from_pretrained`; el modelo sujeto (Llama-3.1-8B-Instruct) requiere su propio stack de inferencia (vLLM, llama.cpp, TGI) si se van a extraer activaciones en tiempo real.
- Latencia y throughput: no disponible; dependen del coste de extraer activaciones del modelo sujeto, no de la matriz.

## Comparativa con modelos similares

| Artefacto | Modelo sujeto | Capa | Atlas | Metodo | Licencia |
|---|---|---|---|---|---|
| atlas-gemma-scope-2-4b-it-res-16k-l9 (este) | Llama-3.1-8B-Instruct | 19 (MLP) | Gemma Scope 2-4b-it, capa 9, 16k | Procrustes ortogonal | Apache-2.0 |
| SAE `google/gemma-scope-2-4b-it` | Gemma-3-4b-it | 9 | Propio | SAE disperso | Segun Gemma Scope |
| SAE especifico para Llama-3.1-8B | Llama-3.1-8B-Instruct | Variable | Propio | SAE disperso | Segun autor |

La comparativa directa con otros artefactos de alineamiento no esta disponible en la informacion proporcionada; el paper de referencia es el unico contexto conocido.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para texto, codigo, vision ni ninguna tarea de inferencia directa.
- Solo incluye una alineacion (Llama-3.1-8B-Instruct, capa 19 MLP); no cubre otras capas ni otros sujetos.
- El repositorio no incluye descripciones de caracteristicas; las caracteristicas del atlas se direccionan solo por indice, lo que limita la interpretabilidad inmediata.
- La alineacion se ajusto sobre The Pile (Uncopyrighted) con max pooling y normalizacion por muestra; su validez fuera de esa distribucion de activaciones no esta garantizada.
- Los modelos base, el SAE y las descripciones de caracteristicas conservan sus propias licencias (Gemma y Llama tienen terminos especificos), aunque la matriz se distribuya como Apache-2.0.
- Riesgo de alucinacion: no aplica al artefacto; cualquier interpretacion derivada debe validarse empiricamente.
- Sesgos: dependen del modelo sujeto y del dataset de calibracion (The Pile); no se documentan analisis de sesgo del alineamiento.
- Uso comercial: la licencia Apache-2.0 cubre la matriz, pero el uso de los modelos base subyacentes esta sujeto a sus licencias respectivas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/brunibrun/atlas-gemma-scope-2-4b-it-res-16k-l9
- Paper: https://arxiv.org/abs/2510.27413
- Codigo: https://github.com/brunibrun/atlas-alignment
- SAE de referencia: https://huggingface.co/google/gemma-scope-2-4b-it
- Modelo sujeto: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo base del atlas: https://huggingface.co/google/gemma-3-4b-it
