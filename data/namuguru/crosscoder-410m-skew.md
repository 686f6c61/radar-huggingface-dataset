# namuguru/crosscoder-410m-skew

## Resumen

`namuguru/crosscoder-410m-skew` es un crosscoder (variante de sparse autoencoder) entrenado sobre las activaciones de un modelo de lenguaje de 410 millones de parametros, publicado por el usuario namuguru en Hugging Face. Su proposito no es la generacion de texto, sino la interpretabilidad mecanistica: descomponer las representaciones internas del modelo en caracteristicas dispersas y comparables entre capas o checkpoints, con un enfasis declarado en "training dynamics" (dinamica de entrenamiento) segun las etiquetas del repositorio.

El artefacto se distribuye como pesos de un autoencoder disperso, no como un modelo generativo. El repositorio ocupa 1,2 GB, lo que es coherente con un crosscoder de diccionario amplio entrenado sobre un modelo de 410M. La licencia figura como "other" y el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los ficheros. No hay pipeline declarado, ni idiomas, ni descargas o "likes" registrados en el momento de la consulta.

Su relevancia es acotada pero real para investigadores que trabajan en interpretabilidad de modelos pequenos: un crosscoder permite analizar que caracteristicas comparten y cuales difieren entre dos redes o dos momentos de entrenamiento, algo util para estudiar sesgos, formacion de circuitos y estabilidad de representaciones sin necesidad de GPUs de gran memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre activaciones de un modelo de 410M) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (repositorio de 1,2 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un crosscoder, es decir, un sparse autoencoder disenado para entrenarse conjuntamente sobre las activaciones de dos modelos (o dos checkpoints del mismo modelo) y producir un diccionario de caracteristicas compartido. Las etiquetas del repositorio confirman `crosscoder`, `sparse-autoencoder`, `interpretability` y `training-dynamics`, y el dataset asociado es `namuguru/canopy-crosscoder`. El sufijo "skew" del nombre sugiere una configuracion con sesgo o desequilibrio en el entrenamiento, pero no hay documentacion publicada que lo confirme.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el regimen de regularizacion (L1, top-k, jump-ReLU), la tasa de dispersion objetivo, el tamano del diccionario ni la capa o capas del modelo base sobre las que se extrajeron las activaciones. Tampoco consta si se aplico algun tipo de ajuste posterior. Cualquier afirmacion sobre estos puntos seria especulativa.

## Capacidades

- Extraccion de caracteristicas dispersas a partir de activaciones internas de un modelo de 410M.
- Analisis comparativo de representaciones entre dos redes o dos checkpoints (funcion propia de un crosscoder).
- Estudio de dinamica de entrenamiento: seguimiento de como aparecen, se desplazan o desaparecen caracteristicas a lo largo del entrenamiento.
- Soporte de interpretabilidad mecanistica: identificacion de caracteristicas interpretables y analisis de circuitos.
- No genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multimodales.
- No dispone de soporte multilingue porque no es un modelo de lenguaje.

## Casos de uso

- Analisis de sesgos y caracteristicas indeseadas: entrenar o inspeccionar el crosscoder para localizar direcciones de activacion asociadas a sesgos en el modelo de 410M y comparar su presencia entre checkpoints.
- Estudio de estabilidad de representaciones durante el preentrenamiento: usar la comparativa entre dos momentos del entrenamiento para medir que fraccion del diccionario de caracteristicas se conserva y cual emerge de nuevo.
- Investigacion academica en interpretabilidad: servir como artefacto reproducible para replicar experimentos de crosscoders sobre modelos pequenos, donde el coste computacional es bajo.
- Deteccion de caracteristicas duplicadas o redundantes: el diccionario compartido permite identificar caracteristicas que aparecen en ambos modelos y separar las especificas de cada uno.
- Auditoria de modelos antes de despliegue: en un pipeline de evaluacion, inspeccionar las caracteristicas activadas por prompts sensibles para documentar comportamiento interno, aunque el modelo base sea pequeno.
- Docencia y formacion: ejemplo practico de sparse autoencoder y crosscoder con un modelo de 410M que cabe en GPUs de consumo, adecuado para cursos de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo generativo, las metricas habituales (MMLU, HumanEval, GSM8K) no aplican; las metricas relevantes para un crosscoder serian reconstruccion, dispersion (L0) y fraccion de varianza explicada, ninguna de las cuales figura en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El repositorio pesa 1,2 GB, por lo que la carga de pesos en precision de 16 bits requiere del orden de 1,5-2 GB de VRAM, mas el modelo base de 410M sobre el que se extraen activaciones (aproximadamente 0,8-1 GB en fp16).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente para cargar los pesos; para extraer activaciones del modelo de 410M, una RTX 3060, RTX 4090, A10 o A100 son opciones validas segun el volumen de datos a procesar.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas (GTX 1650 4 GB, RTX 3050, RTX 3060, RTX 4060 y superiores), siempre que se disponga de acceso al repositorio.
- Opciones de despliegue: no es un modelo servible con vLLM, llama.cpp, Ollama o TGI. El uso previsto es mediante scripts de PyTorch que carguen los pesos y ejecuten el encoder/decoder del autoencoder sobre activaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/crosscoder-410m-skew | Crosscoder (SAE) | 410M | no aplica | other (gated) | Restringida |
| SAEs de Anthropic / OpenAI (referencias publicas) | Sparse autoencoder | Modelos de mayor tamano | no aplica | Variable | Parcialmente publica |
| Crosscoders de investigaciones abiertas (p. ej. trabajos sobre Pythia) | Crosscoder | 70M-1.4B | no aplica | Variable | Publica en repositorios de investigacion |

La comparativa es cualitativa porque no hay datos de rendimiento publicados para este artefacto. Frente a los SAE de referencia de laboratorios grandes, este crosscoder se distingue por su tamano reducido (modelo base de 410M) y por estar orientado a dinamica de entrenamiento, no a modelos de produccion.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; no es descargable de forma anonima.
- Licencia "other": no se detallan los terminos, por lo que el uso comercial no puede asumirse y debe revisarse la condiciones aceptadas.
- Ausencia de documentacion: no hay model card con hiperparametros, datos de entrenamiento ni metricas de evaluacion, lo que dificulta la reproducibilidad.
- No es un modelo generativo: no debe usarse para generacion de texto, codigo ni tareas de razonamiento.
- Dependencia del modelo base: la utilidad del crosscoder depende de que se disponga del modelo de 410M exacto sobre el que se entrenaron las activaciones; sin el, los pesos son dificilmente interpretables.
- Riesgo de interpretacion erronea: las caracteristicas de un SAE no son necesariamente causales ni exhaustivas; conclusiones sobre sesgos o comportamiento deben validarse con experimentos adicionales.
- Cero adopcion registrada (0 descargas, 0 likes) y actualizacion reciente: no hay evidencia externa de calidad ni de replicacion independiente.
- Idiomas no aplicables: al no ser un modelo de lenguaje, no hay cobertura linguistica que evaluar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/crosscoder-410m-skew
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru
