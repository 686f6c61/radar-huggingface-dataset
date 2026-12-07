# brunibrun/atlas-gemma-scope-2b-pt-res-65k-l20

## Resumen

Atlas-Alignment es un artefacto de interpretabilidad, no un modelo generativo. Concretamente, este repositorio contiene dos matrices de alineamiento que proyectan las activaciones internas de dos modelos "sujeto" (GPT-2 y Llama-3.1-8B-Instruct) sobre el espacio de caracteristicas de un Concept Atlas: el autoencoder disperso (SAE) `google/gemma-scope-2b-pt-res` de 65.536 caracteristicas, entrenado sobre la capa 20 de `google/gemma-2-2b`.

El trabajo lo firman Bruno Puri, Jim Berend, Sebastian Lapuschkin y Wojciech Samek en el paper "Atlas-Alignment: Making Interpretability Transferable Across Language Models" (arXiv:2510.27413). La idea central es que un atlas de conceptos rico puede servir como sistema de coordenadas comun: si alineas las activaciones de otro modelo sobre ese atlas, puedes buscar, describir y dirigir el modelo sujeto usando las herramientas del atlas sin reentrenar un SAE especifico para el.

El repositorio resuelve un problema practico de interpretabilidad: reutilizar un SAE costoso de entrenar en modelos para los que no existe uno equivalente. Es relevante porque permite transferir interpretabilidad entre arquitecturas distintas (GPT-2, Llama) a traves de un atlas entrenado en Gemma-2, algo que hasta ahora exigia costes de entrenamiento por modelo. El tamano del repo es de 4,6 GB, coherente con las dos matrices densas de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices de alineamiento lineal (Procrustes ortogonal) sobre un SAE; no es un modelo neuronal |
| Parametros totales | No aplica (artefacto de alineamiento; dos matrices de 3.072 x 65.536 y 14.336 x 65.536) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo generativo) |
| Tipos de cuantizacion | No disponible (matrices float; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (los modelos sujeto, SAE y descripciones conservan sus propias licencias) |
| Formato de pesos | No especificado en la model card (subcarpetas con `config.json` y matrices; el repo pesa 4,6 GB) |

## Arquitectura y entrenamiento

El artefacto consiste en dos matrices de alineamiento. Cada fila `i` representa la direccion en el espacio del atlas correspondiente a la caracteristica `i` del modelo sujeto. La primera alinea la activacion de `transformer.h[8].mlp.act` de GPT-2 (dimensión 3.072) con las 65.536 caracteristicas del atlas. La segunda alinea `model.layers[19].mlp.act_fn` de Llama-3.1-8B-Instruct (dimensión 14.336) con el mismo atlas.

El ajuste se realizo mediante Procrustes ortogonal sobre activaciones de 500.000 textos de The Pile (Uncopyrighted), aplicando max pooling sobre los tokens de cada texto. Las activaciones del atlas excluyen el token BOS y se normalizan por muestra (cada vector de activacion escalado a norma unitaria). El atlas de referencia es el SAE `layer_20/width_65k/average_l0_114/params.npz` de `google/gemma-scope-2b-pt-res`, con 65.536 caracteristicas y L0 medio de 114. Cada subcarpeta incluye un `config.json` con el modelo sujeto, capa, atlas e hiperparametros.

La innovacion tecnica es el propio marco de alineamiento: en lugar de entrenar un SAE por modelo, se aprende una transformacion lineal que lleva las activaciones del sujeto al espacio del atlas, habilitando busqueda, descripcion y steering a traves de una representacion compartida.

## Capacidades

- Proyeccion de activaciones de GPT-2 (capa 8, MLP) y Llama-3.1-8B-Instruct (capa 19, MLP) al espacio de 65.536 caracteristicas del atlas Gemma-Scope.
- Busqueda de caracteristicas del modelo sujeto usando el espacio del atlas como indice comun.
- Descripcion de caracteristicas del sujeto a partir de las descripciones del atlas (cuando existan; este repo no incluye descripciones propias).
- Steering del modelo sujeto mediante direcciones del atlas, segun el planteamiento del paper.
- Transferencia de interpretabilidad entre arquitecturas distintas a traves de un unico atlas.
- No genera texto, no hace razonamiento, no soporta tool calling ni agentes: es un artefacto de analisis.
- Capacidades multilingues: no aplica al artefacto; dependen de los modelos sujeto y del atlas.

## Casos de uso

- Auditoria de caracteristicas en GPT-2 sin entrenar un SAE propio: se carga la matriz de alineamiento y se proyectan activaciones de la capa 8 del MLP al atlas para localizar caracteristicas interpretables.
- Analisis de Llama-3.1-8B-Instruct con el atlas de Gemma-2: se usa la matriz de 14.336 x 65.536 para buscar direcciones en la capa 19 del MLP y describirlas con el vocabulario del atlas.
- Steering controlado en produccion experimental: aplicar la direccion del atlas correspondiente a una caracteristica del sujeto para modular el comportamiento del modelo en inferencia.
- Comparativa entre modelos: alinear dos sujetos al mismo atlas permite contrastar si una caracteristica concreta aparece en ambos y con que fuerza.
- Investigacion en mecanistica de la interpretabilidad: validar la hipotesis de que el espacio de caracteristicas es parcialmente comun entre arquitecturas.
- Docencia y prototipado: el par GPT-2 + atlas de 65k es lo bastante pequeno para experimentar en una sola GPU, sirviendo de banco de pruebas para metodos de alineamiento.
- Pipeline de monitorizacion: detectar activaciones anomalas en el sujeto proyectandolas al atlas y comparandolas con caracteristicas conocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de fidelidad del alineamiento, reconstruccion ni comparativas cuantitativas con otros metodos.

## Requisitos de hardware

- VRAM estimada: la matriz de GPT-2 ocupa aproximadamente 3.072 x 65.536 x 4 bytes ≈ 805 MB en float32; la de Llama-3.1-8B, 14.336 x 65.536 x 4 bytes ≈ 3,76 GB. El repo completo pesa 4,6 GB.
- Para usar el alineamiento hay que cargar ademas el modelo sujeto: GPT-2 (unos 500 MB en fp16) o Llama-3.1-8B-Instruct (unos 16 GB en fp16, 8 GB en cuantizacion de 8 bits).
- GPU recomendadas: una RTX 4090 (24 GB) basta para Llama-3.1-8B en fp16 mas la matriz de alineamiento; para GPT-2 cualquier GPU consumer con 8 GB es suficiente.
- Cabe en GPU consumer: si, tanto GPT-2 como Llama-3.1-8B cuantizado.
- Opciones de despliegue: el paquete `atlas-alignment` (GitHub del autor) para cargar las matrices; el modelo sujeto se sirve con las herramientas habituales (transformers, vLLM, llama.cpp) segun el caso. El artefacto en si no se sirve con vLLM ni Ollama.
- Latencia y throughput: no disponibles; dependen del modelo sujeto y no del alineamiento, que anade una multiplicacion matricial por activacion.

## Comparativa con modelos similares

| Artefacto | Modelo base | Caracteristicas | Metodo | Licencia |
|---|---|---|---|---|
| atlas-gemma-scope-2b-pt-res-65k-l20 (este) | GPT-2 y Llama-3.1-8B-Instruct | 65.536 | Procrustes ortogonal sobre 500k textos de The Pile | apache-2.0 |
| SAE nativo por modelo (p. ej. Gemma-Scope) | Un unico modelo | Variable por capa y anchura | Entrenamiento de SAE especifico | Segun el SAE |
| Crosscoders / SAE compartidos | Varios modelos | Variable | Entrenamiento conjunto | No disponible |

La comparativa directa con otros artefactos de alineamiento publicos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe evaluarse con benchmarks de texto, codigo o razonamiento.
- Solo cubre dos capas concretas (GPT-2 capa 8 MLP; Llama-3.1-8B capa 19 MLP); no hay alineamientos para otras capas ni para el resto de modelos.
- El repositorio no incluye descripciones de caracteristicas: las caracteristicas del atlas se direccionan por indice, lo que limita la interpretabilidad inmediata.
- La calidad del alineamiento depende del atlas de Gemma-2 y de The Pile (Uncopyrighted); puede no transferir bien a dominios alejados del corpus de ajuste.
- Procrustes ortogonal impone una transformacion lineal rigida; relaciones no lineales entre espacios pueden no capturarse.
- Las licencias de los modelos sujeto, del SAE y de las descripciones son independientes de la apache-2.0 del repo; hay que verificar cada una para uso comercial.
- No hay datos publicados de fidelidad, reconstruccion ni estabilidad del alineamiento; conviene validar antes de usarlo en produccion.
- Riesgo de sobreinterpretar direcciones del atlas como conceptos semanticos sin validacion empirica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brunibrun/atlas-gemma-scope-2b-pt-res-65k-l20
- Paper: https://arxiv.org/abs/2510.27413
- Codigo: https://github.com/brunibrun/atlas-alignment
- SAE del atlas: https://huggingface.co/google/gemma-scope-2b-pt-res
- Modelo base del atlas: https://huggingface.co/google/gemma-2-2b
- Modelo sujeto GPT-2: https://huggingface.co/gpt2
- Modelo sujeto Llama-3.1-8B-Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
