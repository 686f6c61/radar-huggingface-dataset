# namuguru/crosscoder-410m-base-2k

## Resumen

El modelo `namuguru/crosscoder-410m-base-2k` es un crosscoder, una variante de autoencoder disperso (sparse autoencoder, SAE) disenada para el analisis de interpretabilidad y dinamica de entrenamiento de redes neuronales. Lo publica el usuario namuguru en Hugging Face y se entrena sobre el conjunto de datos `namuguru/canopy-crosscoder`. A diferencia de un SAE clasico, un crosscoder se entrena simultaneamente sobre las activaciones de dos o mas modelos o checkpoints, de modo que las caracteristicas aprendidas quedan alineadas entre ellos y permiten comparar que representaciones comparten y cuales divergen durante el entrenamiento.

El nombre sugiere que opera sobre un modelo base de aproximadamente 410 millones de parametros y que el diccionario aprendido tiene un tamano de 2K (2048 caracteristicas latentes), aunque estos datos no se confirman de forma explicita en la informacion proporcionada. El repositorio ocupa 0,6 GB y su acceso esta restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de la descarga.

Su relevancia actual reside en el interes creciente por las tecnicas de interpretabilidad mecanicista y por entender como evolucionan las representaciones internas de un modelo a lo largo del entrenamiento. Al tratarse de un artefacto de investigacion mas que de un modelo generativo, no esta pensado para inferencia de texto, sino como herramienta de analisis para investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (variante de sparse autoencoder para interpretabilidad) |
| Parametros totales | no disponible (el nombre sugiere un modelo base de ~410M, sin confirmar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (repo de 0,6 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del crosscoder. Por la naturaleza del artefacto, se trata de un modelo auxiliar que aprende un diccionario disperso sobre las activaciones de una red objetivo, buscando que cada caracteristica latente sea lo mas mono-semantica posible. En la variante crosscoder, el entrenamiento se realiza de forma conjunta sobre las activaciones de dos modelos o checkpoints distintos, lo que fuerza a que las caracteristicas compartidas se alineen entre ambos y permite medir la divergencia de representaciones.

El dataset de entrenamiento es `namuguru/canopy-crosscoder`, segun las etiquetas del repositorio. No se especifican el numero de tokens, la composicion del corpus, ni si se emplearon tecnicas de RLHF o DPO, algo que en cualquier caso no aplica a un SAE. La etiqueta `training-dynamics` sugiere que el objetivo es estudiar como cambian las caracteristicas a lo largo del entrenamiento del modelo base.

## Capacidades

- Analisis de interpretabilidad: extrae caracteristicas dispersas y alineadas de las activaciones de un modelo base de aproximadamente 410M de parametros (segun el nombre).
- Comparacion entre checkpoints: al ser un crosscoder, permite contrastar que caracteristicas se mantienen estables y cuales emergen o desaparecen durante el entrenamiento.
- Inspeccion de representaciones internas: facilita identificar direcciones latentes asociadas a conceptos concretos.
- No es un modelo generativo: no realiza generacion de texto, razonamiento, codigo, matematicas ni vision.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no aplica como modelo de lenguaje).
- Capacidad especial: analisis de dinamica de entrenamiento mediante caracteristicas compartidas entre modelos.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: usar el crosscoder para descomponer las activaciones de un modelo de 410M en caracteristicas interpretables y estudiar que conceptos representa cada direccion latente.
- Analisis de dinamica de entrenamiento: comparar las caracteristicas aprendidas sobre dos checkpoints distintos del mismo modelo para identificar en que fase del entrenamiento surge cada representacion.
- Deteccion de caracteristicas espurias: localizar direcciones latentes asociadas a sesgos o atajos aprendidos y cuantificar su persistencia entre checkpoints.
- Estudio de transferencia de representaciones: medir el solapamiento de caracteristicas entre dos modelos emparentados y estimar cuanto conocimiento comparten.
- Auditoria de modelos: servir como herramienta de diagnostico para revisar que informacion codifica internamente un modelo antes de desplegarlo en produccion.
- Docencia e investigacion academica: material de partida para experimentos de interpretabilidad comparada con modelos pequenos, economicos de entrenar y analizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 0,6 GB, por lo que la inferencia del crosscoder en si deberia caber en GPUs de consumo con 8 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para cargar el artefacto; para el modelo base sobre el que se aplica, se recomienda una GPU con 16 GB o mas (RTX 4090, A100, H100) segun el tamano real del modelo subyacente.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, dado el tamano del repositorio.
- Opciones de despliegue: al ser un artefacto de investigacion, no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; su uso tipico seria mediante scripts de PyTorch cargando los pesos directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| namuguru/crosscoder-410m-base-2k | Crosscoder (SAE) | no disponible (~410M en el modelo base) | no disponible | other | Restringido (gated) |
| SAE clasicos (p. ej. releases de Anthropic, OpenAI) | Sparse autoencoder | Variable segun modelo base | no aplica | variable | Publico en general |
| Crosscoders de investigacion (p. ej. trabajos de Anthropic sobre comparacion entre modelos) | Crosscoder | Variable | no aplica | variable | Publico en general |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia "other": las condiciones exactas no estan detalladas en la informacion disponible; conviene revisarlas antes de cualquier uso, especialmente comercial.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, codigo ni tareas generativas.
- Dependencia del modelo base: la calidad del crosscoder esta limitada por el modelo sobre el que se entrena; sus caracteristicas no son extrapolables a otros modelos sin reentrenamiento.
- Sin datos de evaluacion: no hay benchmarks publicados que permitan validar la fidelidad o completitud de las caracteristicas aprendidas.
- Riesgo de caracteristicas incompletas: como todo SAE, puede no capturar toda la informacion del modelo subyacente y producir interpretaciones parciales.
- Idiomas: no disponible; el artefacto no procesa texto directamente.
- Uso en produccion: no recomendado como componente de sistemas en produccion; su proposito es la investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/crosscoder-410m-base-2k
- Dataset de entrenamiento: https://huggingface.co/datasets/namuguru/canopy-crosscoder (referenciado en las etiquetas del repositorio)
