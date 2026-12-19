# namuguru/graft-ginkgo-410m-2k

## Resumen

`namuguru/graft-ginkgo-410m-2k` es un artefacto publicado en Hugging Face por el usuario `namuguru` bajo las etiquetas `crosscoder`, `sparse-autoencoder`, `interpretability` y `training-dynamics`, asociado al dataset `namuguru/canopy-crosscoder`. Por la nomenclatura y las etiquetas, se trata de un crosscoder (un tipo de sparse autoencoder entrenado sobre las activaciones de dos o mas modelos para estudiar representaciones compartidas y especificas) y no de un modelo de lenguaje generativo. El sufijo `410m` sugiere que las activaciones analizadas provienen de un modelo de aproximadamente 410 millones de parametros, y `2k` podria referirse a un tamano de diccionario o a un numero de pasos de entrenamiento, aunque ninguno de estos extremos esta confirmado en la informacion disponible.

El repositorio ocupa 0,6 GB, lo que es coherente con un diccionario de caracteristicas dispersas y sus metadatos, no con pesos de un modelo base. El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los ficheros. No se han publicado descripciones de pipeline, idiomas soportados ni resultados de evaluacion en la informacion disponible, y el conteo de descargas y likes es cero en el momento de la consulta.

Su relevancia es acotada pero clara para la comunidad de interpretabilidad: los crosscoders permiten comparar representaciones entre modelos de forma alineada y detectar caracteristicas que emergen o desaparecen durante el entrenamiento. Al estar bajo una licencia de tipo `other` y con acceso condicionado, cualquier uso en investigacion o en productos derivados exige revisar los terminos del autor antes de reutilizarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre activaciones); arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (tamano del repo: 0,6 GB) |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican `crosscoder` y `sparse-autoencoder`, lo que situa el artefacto en la familia de metodos de interpretabilidad mecanicista que entrenan autoencoders dispersos sobre las activaciones internas de un modelo para descomponerlas en caracteristicas monosemanticas. A diferencia de un SAE clasico entrenado sobre un unico modelo, un crosscoder se entrena de forma conjunta sobre las activaciones de dos o mas modelos, lo que permite separar caracteristicas compartidas entre ellos de las especificas de cada uno. La etiqueta `training-dynamics` sugiere que el entrenamiento se ha disenado para estudiar la evolucion de representaciones a lo largo del entrenamiento del modelo analizado.

El dataset asociado es `namuguru/canopy-crosscoder`, que presumiblemente contiene las activaciones o los textos utilizados para entrenar el crosscoder. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la funcion de perdida, el coeficiente de dispersion (L1 o similar), el tamano del diccionario ni si se aplico alguna tecnica de normalizacion o reescalado de activaciones. Tampoco consta si el modelo base analizado es un transformer concreto de 410 millones de parametros ni que capas o residuos se extrajeron. El sufijo `2k` no esta explicado en la informacion disponible.

## Capacidades

- Extraccion y analisis de caracteristicas dispersas sobre activaciones de modelos de lenguaje (uso previsto por las etiquetas del repositorio).
- Comparacion de representaciones entre modelos mediante crosscoding, si el artefacto sigue el diseno estandar de crosscoder.
- Analisis de dinamica de entrenamiento, segun la etiqueta `training-dynamics`.
- No es un modelo generativo: no se le atribuyen capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues.
- Soporte de cuantizacion, formatos de despliegue y modo de razonamiento: no disponible.

## Casos de uso

- Analisis de interpretabilidad comparada: cargar el crosscoder y proyectar activaciones de dos checkpoints del mismo modelo para identificar caracteristicas que aparecen o desaparecen durante el entrenamiento, aprovechando la etiqueta `training-dynamics`.
- Deteccion de caracteristicas especificas de dominio: entrenar o inspeccionar el diccionario para localizar direcciones asociadas a codigo, matematicas o multilingueismo en el modelo base de 410 millones de parametros.
- Auditoria de representaciones entre modelos: usar el crosscoder para medir el solapamiento de caracteristicas entre dos modelos de tamano similar y decidir si comparten circuitos internos.
- Investigacion academica reproducible: dado que el repo ocupa 0,6 GB y esta vinculado a un dataset publico (`namuguru/canopy-crosscoder`), sirve como material de partida para replicar experimentos de crosscoding en entornos con recursos limitados.
- Estudio de seguridad y sesgos: inspeccionar caracteristicas activadas por prompts sensibles para localizar direcciones asociadas a sesgos o toxicidad en el modelo analizado.
- Docencia y formacion en interpretabilidad: ejemplo practico de entrenamiento de SAE/crosscoder sobre un modelo pequeno (410M), manejable en una GPU de consumo.
- No se recomienda su uso como modelo de produccion para generacion de texto, atencion al cliente, generacion de codigo ni agentes, ya que no es un modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 0,6 GB, por lo que cargar el crosscoder y sus metadatos deberia caber en GPUs de consumo con 8-12 GB de VRAM; el cuello de botella real es la memoria necesaria para ejecutar el modelo base de 410 millones de parametros cuyas activaciones se analizan.
- GPU recomendadas: no disponible. Para el modelo base de ~410M, una RTX 3060/4060 de 12 GB o superior es suficiente en precision fp16; para el crosscoder en si, cualquier GPU con 8 GB o mas deberia bastar.
- Cabe en GPU de consumo: probablemente si, segun el tamano del repo (0,6 GB) y el tamano del modelo base sugerido por el nombre (410M).
- Opciones de despliegue: no disponible. Al no ser un modelo generativo, no aplican vLLM, llama.cpp, Ollama ni TGI; el artefacto se cargaria con PyTorch y la libreria de SAEs/crosscoders correspondiente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa con alternativas concretas (por ejemplo, SAEs publicados de otros autores) sin inventar datos. La comparativa se limita a los atributos observables del propio repositorio.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-ginkgo-410m-2k | Crosscoder / SAE | no disponible | no disponible | other (gated) | Hugging Face, acceso restringido |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni codigo, y no debe evaluarse con benchmarks de generacion (MMLU, HumanEval, GSM8K).
- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face, lo que puede limitar el uso automatizado y la reproducibilidad.
- Licencia `other`: no se especifican los terminos concretos en la informacion disponible; es obligatorio revisar el texto de la licencia antes de cualquier uso comercial o redistribucion.
- Falta de documentacion: no hay model card publica con detalles de entrenamiento, hiperparametros, capas analizadas ni modelo base exacto, lo que dificulta la replicacion.
- Riesgo de interpretacion erronea: los crosscoders y SAEs producen caracteristicas que no siempre son interpretables de forma fiable; las conclusiones sobre el modelo analizado deben validarse con experimentos adicionales.
- Sesgos: al derivarse de las activaciones de un modelo base desconocido, el artefacto hereda los sesgos de ese modelo; no se han publicado analisis de sesgo.
- Sin soporte multilingue documentado: no hay informacion sobre los idiomas cubiertos por el dataset de entrenamiento.
- No apto para produccion como componente de inferencia: su uso es de investigacion en interpretabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-ginkgo-410m-2k
- Dataset asociado (referenciado en las etiquetas): https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
