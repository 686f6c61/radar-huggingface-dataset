# namuguru/graft-ginkgo-410m-2k

## Resumen

Graft-ginkgo-410m-2k es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face. Por sus etiquetas (crosscoder, sparse-autoencoder, interpretability, training-dynamics) no se trata de un modelo de lenguaje generativo, sino de un crosscoder entrenado sobre las activaciones de un modelo base de aproximadamente 410 millones de parametros (probablemente Pythia-410m, dado el sufijo 410m). El crosscoder es una variante de sparse autoencoder disenada para comparar representaciones internas entre dos o mas modelos o checkpoints, lo que permite estudiar la dinamica de entrenamiento y la formacion de caracteristicas a lo largo del entrenamiento.

El sufijo 2k probablemente hace referencia al numero de pasos o checkpoints considerados en el entrenamiento del crosscoder, aunque este dato no se confirma en la informacion disponible. El repositorio ocupa 0,6 GB y esta sujeto a acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de su descarga. No se dispone de pipeline declarado, idiomas soportados ni resultados de evaluacion publicados.

La relevancia de este tipo de artefacto radica en el creciente interes por la interpretabilidad mecanicista: los crosscoders permiten alinear caracteristicas latentes entre modelos y detectar como evolucionan durante el entrenamiento, algo que un SAE tradicional sobre un unico checkpoint no puede hacer. No obstante, la ausencia de documentacion publica en la informacion proporcionada limita considerablemente la evaluacion de su calidad y aplicabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre activaciones de un modelo base de ~410M) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (repo de 0,6 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

La etiqueta crosscoder indica que el artefacto es un sparse autoencoder disenado para operar sobre las activaciones de un modelo base de aproximadamente 410 millones de parametros. A diferencia de un SAE clasico, que descompone las activaciones de un unico modelo en caracteristicas dispersas, un crosscoder entrena simultaneamente sobre las activaciones de varios modelos o checkpoints, forzando un espacio latente compartido. Esto permite identificar caracteristicas comunes y especificas, y estudiar como se reorganizan durante el entrenamiento (training-dynamics).

El dataset asociado es namuguru/canopy-crosscoder, segun las etiquetas del repositorio. No se dispone de informacion sobre el numero de tokens de activacion utilizados, la composicion del dataset, la funcion de perdida exacta (ReLU, top-k, JumpReLU u otra), el coeficiente de dispersion ni si se aplico alguna tecnica de regularizacion adicional. Tampoco se confirma si el crosscoder se entreno sobre dos checkpoints, dos modelos distintos o una secuencia de checkpoints del mismo modelo.

## Capacidades

- Extraccion de caracteristicas latentes dispersas a partir de activaciones internas de un modelo base de ~410M de parametros.
- Analisis comparativo de representaciones entre checkpoints o modelos, gracias a la naturaleza crosscoder del artefacto.
- Estudio de la dinamica de entrenamiento: identificacion de cuando emergen, se estabilizan o desaparecen caracteristicas concretas.
- Soporte para experimentos de interpretabilidad mecanicista (feature discovery, circuit analysis, steering).
- No es un modelo generativo: no produce texto, no soporta tool calling, no tiene modo thinking ni capacidades multimodales.
- No se documentan capacidades multilingues ni de agentes.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: cargar el crosscoder junto con las activaciones del modelo base para descubrir caracteristicas interpretables y compararlas con las de otros checkpoints del mismo entrenamiento.
- Analisis de dinamica de entrenamiento: estudiar en que fase del preentrenamiento emergen caracteristicas semanticas o sintacticas concretas, comparando las representaciones de distintos checkpoints alineadas por el crosscoder.
- Deteccion de cambios de representacion tras fine-tuning: aplicar el crosscoder a un modelo base y a su version ajustada para identificar que caracteristicas se preservan y cuales se reescriben.
- Auditoria de sesgos y seguridad: localizar direcciones latentes asociadas a conceptos sensibles y monitorizar su presencia a lo largo del entrenamiento.
- Desarrollo de tecnicas de steering y edicion de activaciones: usar las direcciones aprendidas para intervenir en las activaciones del modelo base y medir el efecto en su comportamiento.
- Reproducibilidad de estudios de crosscoders: servir como referencia o baseline en trabajos que comparen arquitecturas de SAE y crosscoder sobre modelos pequenos (<=1B).
- Docencia y formacion: material practico para cursos de interpretabilidad, dado el reducido tamano del modelo base (~410M) y del artefacto (0,6 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de metricas de reconstruccion (varianza explicada, L0, perplexity de reconstruccion), ni de evaluaciones de interpretabilidad (autointerpretabilidad, deteccion de caracteristicas conocidas) ni de comparaciones con otros SAE o crosscoders.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 0,6 GB en disco; la inferencia del crosscoder requiere cargar en memoria sus pesos (del orden de 0,6 GB en fp32, menos en fp16/bf16) mas las activaciones del modelo base de ~410M (aproximadamente 0,8 GB en fp16).
- GPU recomendadas: cualquier GPU consumer con >=8 GB de VRAM es suficiente para cargar conjuntamente el modelo base y el crosscoder (RTX 3060, RTX 4060, RTX 4090). Para procesar lotes grandes de activaciones, se recomienda >=16 GB (RTX 4080, A10, L4).
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 8 GB o mas.
- Opciones de despliegue: no se documenta ninguna; al ser un artefacto de investigacion, el flujo habitual seria cargarlo con PyTorch/Hugging Face Transformers o con librerias especificas de SAE (SAELens, dictionary_learning), no con vLLM, llama.cpp u Ollama, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros del modelo base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-ginkgo-410m-2k | Crosscoder | ~410M | no aplica | other (gated) | Hugging Face, acceso restringido |
| SAE sobre Pythia-410m (referencias de la comunidad) | Sparse autoencoder | ~410M | no aplica | variable | Hugging Face |
| Crosscoder sobre Pythia-160m (referencias de la comunidad) | Crosscoder | ~160M | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. La comparativa se limita a la categoria del artefacto y al tamano del modelo base.

## Limitaciones y advertencias

- Ausencia total de documentacion publica: no hay model card visible en la informacion proporcionada, ni detalles de entrenamiento, ni metricas de calidad.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face; la licencia "other" puede imponer restricciones adicionales al uso comercial o a la redistribucion.
- No es un modelo generativo: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K) ni emplearse para tareas de inferencia linguistica.
- Riesgo de interpretaciones erroneas: las caracteristicas latentes de un crosscoder pueden no corresponder a conceptos semanticos limpios; la validacion manual es imprescindible.
- Sesgos heredados: cualquier sesgo presente en el modelo base (~410M) y en su dataset de entrenamiento se reflejara en las activaciones y, por tanto, en las caracteristicas aprendidas.
- Ambito limitado: el crosscoder solo es valido para el modelo base y los checkpoints concretos sobre los que se entreno; no es transferible a otros modelos sin reentrenamiento.
- Sin garantias de mantenimiento: el autor no ha publicado informacion sobre soporte, versionado ni actualizaciones.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-ginkgo-410m-2k
- Dataset asociado (segun etiquetas): https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
