# namuguru/crosscoder-410m-base

## Resumen

`namuguru/crosscoder-410m-base` es un crosscoder (una variante de sparse autoencoder, SAE) entrenado sobre representaciones de un modelo base de 410 millones de parametros, publicado por el autor namuguru en Hugging Face. No es un modelo generativo: es una herramienta de interpretabilidad mecanicista disenada para descomponer y comparar activaciones internas entre capas o entre modelos, lo que permite estudiar la dinamica de entrenamiento y la estructura de caracteristicas latentes.

El artefacto se distribuye bajo una licencia `other` con acceso restringido (gated), y el repositorio ocupa 1,2 GB, un tamano coherente con diccionarios de caracteristicas dispersas de dimension elevada almacenados en pesos. El proyecto se asocia al dataset `namuguru/canopy-crosscoder`, que presumiblemente contiene las activaciones o el corpus utilizado para el entrenamiento del crosscoder.

Su relevancia actual radica en el auge de las tecnicas de interpretabilidad basadas en SAEs y crosscoders para auditar modelos abiertos: permiten identificar caracteristicas interpretables, comparar representaciones entre checkpoints y detectar cambios durante el entrenamiento. La ficha se limita a los datos disponibles en la informacion proporcionada; muchos campos tecnicos no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder con diccionario compartido entre capas o modelos); detalles internos no disponibles |
| Parametros totales | no disponible (repo de 1,2 GB; numero de parametros del diccionario no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other (acceso restringido / gated) |
| Formato de pesos | no disponible (el repo contiene 1,2 GB de artefactos; formato concreto no publicado) |

## Arquitectura y entrenamiento

El modelo es un crosscoder, una extension de los sparse autoencoders que entrena un diccionario de caracteristicas compartido para reconstruir simultaneamente activaciones de dos fuentes (por ejemplo, dos capas distintas o dos checkpoints del mismo modelo). A diferencia de un SAE clasico, el crosscoder aprende codificaciones que son comparables entre fuentes, lo que facilita el analisis de como evolucionan las caracteristicas a lo largo del entrenamiento o entre modelos. Los tags del repositorio confirman esta orientacion: `crosscoder`, `sparse-autoencoder`, `interpretability` y `training-dynamics`.

El modelo base sobre el que se extraen las activaciones tiene 410 millones de parametros, segun el nombre del repositorio. El dataset asociado es `namuguru/canopy-crosscoder`. No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, la tasa de dispersion (L1), el coeficiente de expansion del diccionario ni si se aplicaron tecnicas como decodificacion especulativa o atencion lineal (no aplicables a un SAE). Tampoco se documenta el regimen de entrenamiento (RLHF, DPO u otros), que no corresponde a este tipo de artefacto.

## Capacidades

- Descomposicion de activaciones internas de un modelo de 410M en caracteristicas latentes dispersas.
- Comparacion de representaciones entre capas o checkpoints mediante un diccionario compartido (crosscoding).
- Analisis de dinamica de entrenamiento: seguimiento de la aparicion, persistencia y desaparicion de caracteristicas.
- Extraccion de caracteristicas interpretables para auditoria de modelos.
- No es un modelo generativo: no produce texto, codigo ni respuestas.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (no es un modelo de lenguaje).
- No dispone de modo de pensamiento (etiquetas think), vision ni audio.

## Casos de uso

- Auditoria de interpretabilidad en modelos abiertos de 410M: cargar el crosscoder y proyectar activaciones de capas concretas para identificar caracteristicas asociadas a conceptos o comportamientos, lo que permite revisar que representaciones internas ha aprendido el modelo base.
- Estudio de dinamica de entrenamiento: comparar checkpoints intermedios del modelo de 410M usando el diccionario compartido para detectar cuando emergen caracteristicas concretas y como se reorganizan durante el entrenamiento.
- Deteccion de caracteristicas espurias o sesgadas: analizar las activaciones mas fuertes del diccionario sobre un corpus de evaluacion para localizar representaciones asociadas a sesgos o artefactos del dataset.
- Investigacion academica en interpretabilidad mecanicista: servir como punto de partida reproducible para experimentos con crosscoders, dado que el autor publica tambien el dataset de entrenamiento asociado.
- Analisis de transferencia entre capas: estudiar que caracteristicas son compartidas entre capas tempranas y tardias del modelo base, informando decisiones de poda o destilacion.
- Validacion de pipelines de SAE: usar el crosscoder como referencia para comparar implementaciones propias de sparse autoencoders y verificar que la reconstruccion y la dispersion son coherentes.
- Educacion y divulgacion: ilustrar en talleres o cursos como funcionan los crosscoders sobre un modelo de tamano manejable (410M) y un repositorio de 1,2 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de metricas tipicas de SAE/crosscoder (varianza explicada, perdida de reconstruccion, numero de caracteristicas activas, L0 medio) ni comparaciones con otros crosscoders.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 1,2 GB, por lo que la carga de los pesos en precision nativa requerira del orden de 1,2 GB de VRAM mas el overhead de las activaciones del modelo base de 410M (que anade varios cientos de MB adicionales).
- GPU recomendadas: no especificadas por el autor. Por tamano, el artefacto cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB); tambien en A100 o H100 si se requiere procesar lotes grandes de activaciones.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, aunque el modelo base de 410M y el pipeline de extraccion de activaciones determinan el requisito real.
- Opciones de despliegue: no disponibles; al no ser un modelo generativo, no aplican vLLM, llama.cpp, Ollama ni TGI. El uso tipico seria cargar los pesos con PyTorch o safetensors en un script de analisis.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre crosscoders comparables en la documentacion proporcionada. La comparativa se limita a lo que se puede inferir del propio artefacto.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/crosscoder-410m-base | Crosscoder (SAE) | no disponible (repo 1,2 GB) | no aplica | other (gated) | Hugging Face, acceso restringido |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede bloquear pipelines automatizados.
- Licencia `other`: las condiciones concretas no estan detalladas en la informacion disponible; es imprescindible revisar el texto de la licencia antes de cualquier uso comercial o redistribucion.
- No es un modelo generativo: no debe emplearse para tareas de generacion de texto, codigo o razonamiento; su unico proposito es el analisis de activaciones.
- Ausencia de documentacion tecnica: no se publican hiperparametros del crosscoder (tamano del diccionario, L1, capas objetivo), lo que dificulta reproducir el entrenamiento o interpretar los resultados.
- Riesgo de interpretacion erronea de caracteristicas: como en todo SAE, las caracteristicas latentes pueden ser polisemanticas o no corresponder a conceptos limpios; se requiere validacion manual.
- Dependencia del modelo base: el crosscoder solo es valido para el modelo de 410M y las capas concretas con las que se entreno; no es transferible a otros modelos sin reentrenamiento.
- Sin datos de benchmarks: no hay evidencia publicada de la calidad de la reconstruccion ni de la fidelidad de las caracteristicas extraidas.
- Idiomas: no aplica, pero el corpus de entrenamiento (dataset `namuguru/canopy-crosscoder`) no esta descrito, por lo que se desconoce su composicion linguistica.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/crosscoder-410m-base
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
