# namuguru/graft-1b-skew-6k

## Resumen

`namuguru/graft-1b-skew-6k` es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face, etiquetado como crosscoder y sparse autoencoder (SAE), y asociado al dataset `namuguru/canopy-crosscoder`. No es un modelo de lenguaje generativo, sino un componente de analisis de representaciones internas: un crosscoder entrenado para descomponer y comparar activaciones de modelos, orientado al estudio de dinamicas de entrenamiento (training dynamics) y a la interpretabilidad mecanistica.

El repositorio ocupa 3,5 GB y esta sujeto a acceso restringido (gated), por lo que su descarga requiere aceptar condiciones en la plataforma. La informacion publica disponible es muy limitada: no se declaran idiomas, pipeline, parametros, contexto ni resultados de benchmarks. La ficha se redacta con los datos disponibles y marca explicitamente como "no disponible" todo lo que no consta.

Su relevancia actual es acotada pero especifica: los crosscoders y SAEs son herramientas habituales para auditar caracteristicas latentes, detectar representaciones compartidas entre modelos y monitorizar cambios durante el entrenamiento. Este tipo de artefacto interesa a equipos de interpretabilidad y seguridad, no a desarrolladores que buscan un modelo para generar texto o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (SAE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, gated) |
| Formato de pesos | no disponible |
| Tamano del repositorio | 3,5 GB |
| Dataset asociado | namuguru/canopy-crosscoder |
| Fecha de creacion | 2026-12-16 |
| Fecha de actualizacion | 2026-12-16 |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

La unica informacion tecnica disponible proviene de las etiquetas del repositorio: `crosscoder`, `sparse-autoencoder`, `interpretability`, `training-dynamics`. Un crosscoder es una variante de sparse autoencoder disenada para entrenarse conjuntamente sobre activaciones de dos o mas modelos (o de dos checkpoints del mismo modelo), de modo que las caracteristicas aprendidas se comparten entre ellos y las diferencias se atribuyen a caracteristicas especificas de cada modelo o estado de entrenamiento.

El sufijo `1b` del identificador sugiere que el crosscoder se entrena sobre las activaciones de un modelo de aproximadamente 1.000 millones de parametros, y `skew-6k` apunta a una configuracion concreta de entrenamiento o de diccionario (posiblemente 6.000 caracteristicas o un sesgo de reparto sesgado), pero ninguna de estas interpretaciones esta confirmada en la informacion disponible. No consta el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de regularizacion especificas (L1, top-k, JumpReLU) o de RLHF/DPO, que por otra parte no aplican a este tipo de artefacto.

## Capacidades

- Extraccion y descomposicion de caracteristicas latentes a partir de activaciones de modelos.
- Comparacion de representaciones entre modelos o entre checkpoints (analisis de training dynamics).
- Analisis de interpretabilidad mecanistica: identificacion de caracteristicas interpretables y estudio de su evolucion.
- No es un modelo generativo: no produce texto, codigo, matematicas ni vision.
- No dispone de tool calling, function calling, soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Auditoria de representaciones internas: cargar el crosscoder y proyectar activaciones de un modelo de ~1B de parametros para obtener un diccionario de caracteristicas dispersas que permita inspeccionar que conceptos codifica cada capa.
- Analisis de training dynamics: aplicar el crosscoder a checkpoints intermedios de un entrenamiento para detectar que caracteristicas aparecen, desaparecen o se desplazan entre fases, util para diagnosticar inestabilidad o cambios de regimen.
- Comparacion entre modelos: entrenar o evaluar el crosscoder sobre dos modelos distintos para separar caracteristicas compartidas de caracteristicas especificas, util en estudios de destilacion o de similitud representacional.
- Investigacion de seguridad y alineamiento: localizar caracteristicas asociadas a comportamientos concretos (toxicidad, refusal, sycophancy) y monitorizar su activacion como senal de alerta temprana.
- Deteccion de features raras o de circuito: analizar activaciones dispersas para aislar caracteristicas de baja frecuencia que serian invisibles en analisis de neuronas individuales.
- Reproducibilidad de experimentos de interpretabilidad: usar el artefacto como referencia publicada junto al dataset `namuguru/canopy-crosscoder` para replicar o extender un estudio de crosscoders sobre modelos de ~1B.
- Docencia y formacion tecnica: ilustrar el funcionamiento de un SAE/crosscoder entrenado sobre activaciones reales en cursos de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de interpretabilidad y no de un modelo generativo, las metricas habituales (MMLU, HumanEval, GSM8K) no son aplicables; las metricas relevantes serian reconstructibilidad, dispersion (L0), fraccion de varianza explicada o interpretabilidad humana de las caracteristicas, y ninguna de ellas consta en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,5 GB en disco, lo que da una cota inferior aproximada del espacio necesario para cargar los pesos en memoria; la VRAM real depende del tamano del diccionario y del modelo base sobre el que se aplica.
- GPU recomendadas: no disponibles. Por el volumen del artefacto, una GPU consumer con 8-16 GB podria ser suficiente para cargar los pesos, pero no hay datos confirmados.
- Cabe en GPU consumer: probablemente si, segun el tamano del repo (3,5 GB), aunque no confirmado.
- Opciones de despliegue: no disponibles. No es un modelo servible con vLLM, TGI, llama.cpp u Ollama; su uso tipico seria mediante scripts de PyTorch o librerias de interpretabilidad (por ejemplo, SAELens o nnsight), ninguna de las cuales esta confirmada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No consta informacion suficiente para comparar este crosscoder con alternativas concretas (por ejemplo, SAEs publicados de otros proyectos de interpretabilidad) en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Acceso restringido (gated): la descarga requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad automatica en pipelines.
- Licencia "other": no se especifican los terminos exactos; es imprescindible revisar el archivo de licencia antes de cualquier uso, especialmente comercial.
- Ausencia de documentacion tecnica: no constan parametros, configuracion de entrenamiento, modelo base ni metricas, lo que impide validar su calidad o su idoneidad sin inspeccionar los archivos del repositorio.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia publica de uso ni de validacion por terceros.
- No es un modelo generativo: no debe evaluarse ni desplegarse como sustituto de un LLM.
- Riesgo de interpretacion erronea de caracteristicas: los SAE y crosscoders pueden producir caracteristicas espurias o no interpretables; cualquier conclusion sobre el modelo analizado debe contrastarse con otras tecnicas.
- Sesgos: no disponibles, pero heredados en la medida en que las activaciones analizadas provengan de un modelo base con sesgos propios.
- Fechas de creacion y actualizacion en 2026: verificar la integridad y procedencia del artefacto antes de usarlo en produccion o en investigacion publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-1b-skew-6k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru
