# MamunAktar/gemma-2-2b-layer-12-subspace-aware-sparse-autoencoder

## Resumen

El repositorio `MamunAktar/gemma-2-2b-layer-12-subspace-aware-sparse-autoencoder` contiene, segun su denominacion, un autoencoder disperso (SAE, *sparse autoencoder*) entrenado sobre la activacion de la capa 12 del modelo Gemma 2 de 2 mil millones de parametros de Google. No se trata de un modelo generativo, sino de una herramienta de interpretabilidad mecanistica: un SAE aprende un diccionario sobredimensionado de caracteristicas dispersas que aproximan las activaciones internas de una capa concreta, lo que permite analizar que representaciones internas se activan ante cada entrada.

El autor es MamunAktar y la licencia declarada es Apache 2.0. El repositorio ocupa 4,1 GB, coherente con un diccionario de caracteristicas de gran tamano almacenado en precision alta. La model card publicada es practicamente vacia: solo incluye la etiqueta de licencia, sin descripcion tecnica, hiperparametros, datos de entrenamiento ni metricas de evaluacion.

La relevancia de este tipo de artefactos es creciente en el ambito de la interpretabilidad y el analisis de seguridad de modelos abiertos, ya que permiten auditar caracteristicas latentes de un modelo Gemma 2 sin reentrenar el SAE. Sin embargo, la ausencia total de documentacion limita seriamente su reproducibilidad y su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso (SAE) sobre activaciones de la capa 12 de Gemma 2 2B (no disponible el detalle de la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Gemma 2 2B, que soporta hasta 8192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio ocupa 4,1 GB; el formato concreto no se especifica) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del SAE: no se especifica el numero de caracteristicas del diccionario, el factor de expansion, el coeficiente de esparsidad, la funcion de perdida (tipicamente reconstruccion MSE mas penalizacion L1) ni el esquema de entrenamiento. Por la denominacion "subspace-aware" se infiere que el autor emplea alguna variante que descompone el espacio de activaciones en subespacios, pero no hay documentacion que lo confirme ni que describa el procedimiento.

Tampoco se indica el corpus de activaciones utilizado para entrenar el SAE, el numero de tokens procesados, ni si se aplicaron tecnicas como normalizacion de activaciones o *resampling* de caracteristicas muertas. El modelo base sobre el que opera es Gemma 2 2B, un transformer decoder-only de Google con 2 mil millones de parametros y ventana de contexto de 8192 tokens, pero el repositorio no documenta como se extrajeron las activaciones de la capa 12.

## Capacidades

- Extraccion y analisis de caracteristicas interpretables de la capa 12 de Gemma 2 2B.
- Aproximacion dispersa de activaciones internas para estudiar representaciones latentes.
- Analisis de activaciones por caracteristica (que features se encienden ante una entrada dada), si el formato de pesos lo permite.
- No genera texto ni realiza tareas de NLP por si mismo: es un artefacto de interpretabilidad.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (dependen del modelo base, no del SAE).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Auditoria de representaciones internas: cargar el SAE y analizar que caracteristicas de la capa 12 se activan ante prompts concretos de Gemma 2 2B, para estudiar sesgos o conceptos latentes.
- Investigacion en interpretabilidad mecanistica: comparar la estructura de caracteristicas de la capa 12 con SAEs de otras capas o modelos, si el autor publica artefactos equivalentes.
- Deteccion de caracteristicas de seguridad: identificar direcciones latentes asociadas a contenido sensible y monitorizar su activacion en despliegues de Gemma 2 2B.
- Analisis de *steering*: usar las direcciones del diccionario para experimentar con intervenciones sobre activaciones en investigacion, siempre que se validen los pesos.
- Docencia y formacion: ejemplo practico de SAE sobre un modelo abierto pequeno para cursos de interpretabilidad.
- Reproduccion de experimentos: punto de partida para reentrenar o comparar variantes "subspace-aware" frente a SAEs clasicos, aunque la falta de hiperparametros dificulta la reproduccion exacta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de reconstruccion (MSE, varianza explicada), esparsidad media, numero de caracteristicas muertas ni evaluaciones de interpretabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 4,1 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos, mas la memoria para las activaciones del modelo base Gemma 2 2B.
- Para ejecutar el SAE junto con Gemma 2 2B se recomienda una GPU con al menos 16-24 GB de VRAM (por ejemplo, RTX 4090, A10G, L4 o A100) si se cargan ambos en precision fp16.
- Cabe en GPU de consumo (RTX 3090, RTX 4090) si se carga el SAE y el modelo base con cuantizacion o por separado.
- Opciones de despliegue: no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI; al ser un SAE, su uso tipico es mediante scripts de PyTorch o librerias de interpretabilidad como SAELens o TransformerLens, si el formato de pesos es compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Capa | Licencia | Documentacion |
|---|---|---|---|---|---|
| MamunAktar/gemma-2-2b-layer-12-subspace-aware-sparse-autoencoder | SAE | Gemma 2 2B | 12 | Apache 2.0 | Practicamente nula |
| SAEs de Gemma Scope (Google DeepMind) | SAE | Gemma 2 | Multiples capas | Gemma Terms of Use | Extensa, con evaluaciones |
| SAEs de GPT-2 small (OpenAI / comunidad) | SAE | GPT-2 small | Multiples capas | MIT / varias | Extensa |

No se dispone de datos de rendimiento del SAE de MamunAktar para comparar cuantitativamente con Gemma Scope ni con SAEs de GPT-2. La comparativa se limita a aspectos estructurales y de disponibilidad.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no hay hiperparametros, datos de entrenamiento ni metricas, lo que impide validar la calidad del SAE.
- Sin metricas de reconstruccion ni de esparsidad, no es posible saber si el diccionario captura caracteristicas utiles o si contiene un numero elevado de caracteristicas muertas.
- El termino "subspace-aware" no esta definido en la documentacion; su significado tecnico es desconocido.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por la comunidad.
- Riesgo de sesgos: el SAE hereda los sesgos de las activaciones de Gemma 2 2B, pero no se documenta ningun analisis al respecto.
- Riesgo de alucinacion: no aplica directamente al SAE, pero cualquier interpretacion de sus caracteristicas sin validacion puede inducir conclusiones erroneas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso del modelo base Gemma 2 2B esta sujeto a los Gemma Terms of Use de Google, que deben respetarse.
- Para produccion: no se recomienda su uso sin una validacion previa de los pesos y del formato, dada la falta de documentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MamunAktar/gemma-2-2b-layer-12-subspace-aware-sparse-autoencoder
- Modelo base Gemma 2 2B: https://huggingface.co/google/gemma-2-2b
- Gemma Scope (SAEs de referencia sobre Gemma 2): https://huggingface.co/google/gemma-scope-2b-pt-res
- SAELens (libreria de interpretabilidad con SAEs): https://github.com/saprmarks/SAELens
- TransformerLens: https://github.com/TransformerLensOrg/TransformerLens
