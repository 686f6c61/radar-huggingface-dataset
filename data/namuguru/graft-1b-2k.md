# namuguru/graft-1b-2k

## Resumen

Graft-1b-2k es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face, no un modelo generativo al uso. Sus etiquetas lo identifican como un crosscoder y un sparse autoencoder (SAE) entrenado sobre el dataset `namuguru/canopy-crosscoder`, lo que lo sitúa en la familia de herramientas para analizar representaciones internas de redes neuronales y dinámicas de entrenamiento. El repositorio ocupa 2,3 GB y esta sujeto a acceso restringido (gated), por lo que su descarga exige aceptar condiciones en la plataforma.

La nomenclatura "1b-2k" sugiere, por convencion habitual en este tipo de artefactos, una capa o modelo base de aproximadamente mil millones de parametros y un diccionario de 2.048 caracteristicas latentes, aunque esta interpretacion no esta confirmada en la informacion disponible. No se publican datos sobre arquitectura exacta, idiomas soportados ni pipeline de uso.

Su relevancia es acotada pero especifica: los crosscoders y SAE se emplean para descomponer activaciones en caracteristicas interpretables y comparar representaciones entre modelos o checkpoints. No debe confundirse con un modelo de lenguaje desplegable; es material de investigacion para interpretabilidad mecanicista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (segun etiquetas del repo); detalles no disponibles |
| Parametros totales | no disponible (la nomenclatura "1b" sugiere ~1.000 millones en el modelo base, sin confirmar) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos personalizados; acceso gated) |
| Formato de pesos | no disponible (repo de 2,3 GB) |

## Arquitectura y entrenamiento

La informacion disponible unicamente identifica el artefacto como un crosscoder y sparse autoencoder, entrenado sobre el dataset `namuguru/canopy-crosscoder`. Un crosscoder es una variante de SAE que entrena diccionarios compartidos sobre activaciones de dos o mas modelos (o checkpoints) simultaneamente, de modo que cada caracteristica latente queda asociada a direcciones presentes en ambos espacios. Esto permite estudiar que representaciones persisten, aparecen o desaparecen a lo largo del entrenamiento o entre arquitecturas distintas.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, el modelo o modelos base sobre los que se extrajeron las activaciones, ni si hubo tecnicas de regularizacion como L1, top-k o JumpReLU. Tampoco se documentan innovaciones adicionales. Cualquier afirmacion sobre estos puntos seria especulativa.

## Capacidades

- Extraccion de caracteristicas interpretables a partir de activaciones internas de modelos, mediante diccionarios dispersos.
- Analisis comparativo de representaciones entre checkpoints o modelos, propio de la arquitectura crosscoder.
- Estudio de dinamicas de entrenamiento: identificacion de caracteristicas que emergen o se degradan durante el entrenamiento.
- Analisis de superposicion (superposition) y descomposicion de direcciones latentes.
- No es un modelo generativo: no produce texto, codigo ni respuestas.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues: no aplica / no disponible.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: cargar el crosscoder para descomponer activaciones de un modelo de ~1B y obtener un conjunto de caracteristicas con las que explicar comportamientos concretos, como la deteccion de conceptos o la codificacion de sintaxis.
- Analisis de dinamicas de entrenamiento: aplicar el crosscoder a checkpoints intermedios de un mismo modelo para trazar que caracteristicas aparecen en cada fase y correlacionarlas con hitos de perdida o capacidades emergentes.
- Comparacion entre modelos: emplear el diccionario compartido para medir el solapamiento de representaciones entre dos modelos de tamano similar y detectar diferencias de alineacion conceptual.
- Auditoria de sesgos y seguridad: localizar caracteristicas asociadas a topicos sensibles y cuantificar su activacion ante entradas controladas, como paso previo a intervenciones de edicion.
- Steering y edicion de activaciones: usar las direcciones aprendidas para construir vectores de intervencion y evaluar su efecto sobre la salida del modelo base en tareas concretas.
- Docencia y divulgacion tecnica: servir como material practico en cursos sobre SAE y crosscoders, dado su tamano manejable (2,3 GB) frente a diccionarios de modelos mayores.
- Reproducibilidad de experimentos: reutilizar el dataset `canopy-crosscoder` junto con el artefacto para replicar el pipeline de extraccion y entrenamiento en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de interpretabilidad, las metricas habituales (MMLU, HumanEval, GSM8K) no aplican; las metricas relevantes serian las propias de SAE y crosscoder (fraccion de varianza explicada, L0, perdida de reconstruccion, interpretabilidad automatica), que no se documentan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 2,3 GB en disco, lo que sugiere que el artefacto cabe en GPU de consumo de 8 GB o mas, pero el consumo real depende del modelo base sobre el que se apliquen las activaciones.
- GPU recomendadas: no disponible. Para el analisis de activaciones sera necesario cargar tambien el modelo base, cuyo requisito de VRAM domina el coste total.
- Cabe en GPU de consumo: probablemente si el artefacto se evalua de forma aislada; no confirmado.
- Opciones de despliegue: no disponibles. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo. El uso esperado es mediante scripts de PyTorch y librerias de interpretabilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| graft-1b-2k | Crosscoder / SAE | no disponible | no aplica | other (gated) | Hugging Face, acceso restringido |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre crosscoders o SAE publicos directamente comparables en la busqueda realizada. La comparacion cuantitativa queda pendiente.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede desplegarse como servicio de inferencia.
- Acceso gated: requiere aceptar condiciones en Hugging Face antes de la descarga; el uso comercial depende de los terminos de la licencia "other", que no se detallan.
- Ausencia total de model card sustantiva: sin arquitectura, hiperparametros, modelo base ni metricas, la reproducibilidad es limitada.
- Riesgo de mala interpretacion de las caracteristicas: los SAE y crosscoders no garantizan que las direcciones aprendidas correspondan a conceptos semanticos limpios; pueden aparecer caracteristicas polisemanticas o redundantes.
- Sesgos: no documentados; cualquier sesgo del modelo base sobre el que se entrenaron las activaciones se reflejara en el diccionario.
- Sin garantias de mantenimiento: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte o validacion por terceros.
- Fecha de creacion futura en los metadatos (2026-12-12), lo que puede indicar un artefacto de prueba o un error de registro; conviene verificar antes de integrarlo en un pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-1b-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada.
