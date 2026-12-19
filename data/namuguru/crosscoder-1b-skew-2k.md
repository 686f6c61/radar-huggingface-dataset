# namuguru/crosscoder-1b-skew-2k

## Resumen

`namuguru/crosscoder-1b-skew-2k` es un crosscoder disperso (sparse autoencoder entre capas) publicado por el usuario namuguru en Hugging Face. Un crosscoder es una tecnica de interpretabilidad mecanicista que entrena un diccionario compartido de caracteristicas sobre las activaciones de dos o mas modelos o capas simultaneamente, de modo que cada caracteristica se asocia a un conjunto de neuronas de cada modelo. El sufijo "1b" sugiere que el modelo base sobre el que se extraen activaciones tiene del orden de 1000 millones de parametros, y "skew-2k" apunta a un diccionario de 2048 caracteristicas con una distribucion sesgada (skewed) en el entrenamiento.

El repositorio ocupa 2,3 GB y esta etiquetado con `crosscoder`, `sparse-autoencoder`, `interpretability` y `training-dynamics`, ademas del dataset `namuguru/canopy-crosscoder`. No es un modelo generativo: es un artefacto de analisis que se usa para descomponer representaciones internas y estudiar dinamicas de entrenamiento. Su relevancia radica en que los crosscoders permiten comparar modelos y capas sin necesidad de reentrenar un SAE por cada capa, lo que reduce coste computacional en estudios de interpretabilidad.

El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. No hay descargas ni likes registrados en el momento de redactar esta ficha, y la licencia figura como "other" sin texto especificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder entre capas/modelos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un crosscoder) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (tamano del repo: 2,3 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un crosscoder, una variante de sparse autoencoder que codifica activaciones de dos o mas fuentes (por ejemplo, dos capas del mismo transformer o dos modelos distintos) en un espacio latente compartido y disperso. La reconstruccion se realiza de forma conjunta, de manera que las caracteristicas latentes quedan alineadas entre las fuentes y pueden compararse directamente. El nombre "skew-2k" indica un diccionario de 2048 caracteristicas y algun tipo de sesgo (skew) en la distribucion o en la funcion de perdida, aunque el detalle exacto no esta documentado en la informacion disponible.

Los datos de entrenamiento proceden del dataset `namuguru/canopy-crosscoder`, segun las etiquetas del repositorio. No se dispone de informacion sobre el numero de tokens procesados, la composicion del dataset, el modelo base exacto del que se extraen las activaciones, ni si se aplico alguna tecnica de regularizacion adicional (L1, top-k, jump-ReLU) mas alla de lo que sugiere el nombre. Tampoco hay datos sobre hiperparametros de entrenamiento, tasa de aprendizaje ni numero de pasos.

## Capacidades

- Extraccion de caracteristicas interpretables a partir de activaciones internas de un transformer de aproximadamente 1000 millones de parametros.
- Analisis comparativo de representaciones entre capas o entre modelos mediante un diccionario latente compartido.
- Estudio de dinamicas de entrenamiento, segun la etiqueta `training-dynamics` del repositorio.
- No es un modelo generativo: no produce texto, codigo ni respuestas.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido de un LLM; su utilidad depende del modelo base sobre el que se entreno.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Analisis de interpretabilidad en investigacion: descomponer las activaciones de un transformer de 1B en caracteristicas dispersas para identificar neuronas asociadas a conceptos concretos y comparar su presencia entre capas.
- Comparacion entre modelos o checkpoints: usar el diccionario compartido para medir que caracteristicas aparecen en un checkpoint temprano frente a uno final, y detectar cambios en la representacion durante el entrenamiento.
- Deteccion de caracteristicas anomalas o sesgadas: localizar direcciones latentes que se activen ante sesgos conocidos y estudiar su evolucion con el entrenamiento.
- Auditoria de modelos antes de despliegue: inspeccionar que caracteristicas se activan en dominios sensibles (toxicos, legales, medicos) para documentar riesgos.
- Investigacion academica sobre crosscoders: reproducir o extender experimentos de alineacion de diccionarios entre capas con un artefacto ya entrenado y de acceso restringido.
- Base para tecnicas de edicion de modelos: las caracteristicas identificadas pueden servir como punto de partida para intervenciones (ablacion, steering) en el modelo base, aunque este caso requiere trabajo adicional no incluido en el repositorio.
- Estudio de dinamicas de entrenamiento: analizar como emerge la estructura dispersa a lo largo del entrenamiento comparando el crosscoder con checkpoints intermedios del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de interpretabilidad y no de un modelo generativo, las metricas habituales (MMLU, HumanEval, GSM8K) no aplican; las metricas relevantes serian de reconstruccion (MSE, varianza explicada), dispersion (L0, L1) y interpretabilidad automatica, ninguna de las cuales figura en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,3 GB, lo que sugiere que los pesos pueden cargarse en una GPU consumer de 8-12 GB, pero no se especifica el formato ni el modelo base necesario para generar activaciones.
- GPU recomendadas: no disponible. Para usar el crosscoder es necesario ademas ejecutar el modelo base de ~1B parametros para extraer activaciones, lo que anade requisitos de VRAM no cuantificados en la informacion disponible.
- Cabe en GPU consumer: probablemente si, dado el tamano del repo (2,3 GB), pero no confirmado.
- Opciones de despliegue: no disponible. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo generativo, estas herramientas no aplican directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/crosscoder-1b-skew-2k | Crosscoder (interpretabilidad) | no disponible | no aplica | other (gated) | Hugging Face, acceso restringido |
| Alternativas publicas de crosscoders | Crosscoder | no disponible | no aplica | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con otros crosscoders o sparse autoencoders publicos (por ejemplo, los publicados por laboratorios de interpretabilidad). La informacion proporcionada no incluye modelos comparables con datos verificables.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga; no es posible su uso inmediato.
- Licencia "other" sin texto especificado: no se conocen las restricciones exactas para uso comercial o redistribucion, por lo que debe revisarse el acuerdo de acceso antes de cualquier uso en produccion.
- No es un modelo generativo: no puede usarse para tareas de generacion de texto, codigo o dialogo.
- Dependencia del modelo base: la utilidad del crosscoder depende del modelo de ~1B sobre el que se entrenaron las activaciones, que no se identifica en la informacion disponible.
- Sin documentacion de hiperparametros: se desconoce la funcion de perdida exacta, el nivel de dispersion, el numero de pasos y la composicion del dataset, lo que dificulta la reproducibilidad.
- Sin benchmarks publicados: no hay metricas de reconstruccion ni de interpretabilidad que permitan evaluar su calidad frente a alternativas.
- Riesgo de sobreinterpretacion: las caracteristicas latentes de un crosscoder no garantizan correspondencia semantica limpia; cualquier conclusion sobre el modelo base debe validarse con experimentos adicionales.
- Idiomas no disponibles: no se especifica sobre que idiomas o dominios se entreno, lo que limita su aplicabilidad fuera del corpus original.
- Fecha de creacion futura en los metadatos (2026-12-11): conviene verificar la integridad del repositorio antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/crosscoder-1b-skew-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
