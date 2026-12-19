# namuguru/crosscoder-410m-skew-2k

## Resumen

`namuguru/crosscoder-410m-skew-2k` es un crosscoder (una variante de sparse autoencoder, SAE) entrenado sobre las activaciones de un modelo de lenguaje de 410 millones de parametros, presumiblemente de la familia Pythia-410M por la nomenclatura. Lo publica el usuario `namuguru` en Hugging Face y esta orientado a investigacion en interpretabilidad mecanistica, en concreto al estudio de la dinamica de entrenamiento (training dynamics) y del sesgo (skew) entre modelos o capas. El repositorio tiene un tamano de 0,6 GB y el acceso es restringido (gated), por lo que requiere aceptar condiciones antes de su descarga.

La relevancia de este tipo de artefactos es que permiten descomponer representaciones internas de redes neuronales en caracteristicas dispersas y compararlas entre dos modelos o checkpoints, algo que los SAE clasicos no hacen directamente. El sufijo `skew-2k` sugiere una configuracion con un factor de expansion o numero de caracteristicas del orden de 2.000, aunque no hay informacion publicada que lo confirme. No se trata de un modelo generativo, sino de un componente de analisis que se usa junto a un modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre activaciones de un transformer de 410M) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (tamano del repo: 0,6 GB) |

## Arquitectura y entrenamiento

El artefacto es un crosscoder, una arquitectura de diccionario disperso disenada para entrenar simultaneamente sobre las activaciones de dos modelos (o dos checkpoints del mismo modelo) y aprender caracteristicas compartidas y especificas de cada uno. A diferencia de un SAE estandar, el crosscoder recibe concatenadas las activaciones de ambas fuentes y reconstruye cada una por separado, lo que permite medir que caracteristicas son comunes y cuales divergen. En este caso, la nomenclatura `410m` apunta a un modelo base de 410 millones de parametros y `skew-2k` a una configuracion concreta de expansion o numero de caracteristicas, sin que se detalle en la informacion disponible.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset (el tag apunta al dataset `namuguru/canopy-crosscoder`), el uso de tecnicas de regularizacion como L1 o top-k, ni la funcion de perdida exacta. Tampoco hay informacion sobre si se aplico algun tipo de ajuste posterior o sobre la capa o capas del modelo base de las que se extrajeron las activaciones.

## Capacidades

- Extraccion de caracteristicas dispersas de las activaciones de un modelo de lenguaje de 410M de parametros.
- Comparacion de representaciones entre dos modelos o checkpoints mediante caracteristicas compartidas y especificas.
- Analisis de dinamica de entrenamiento: seguimiento de como evolucionan las caracteristicas a lo largo del entrenamiento.
- Estudio de sesgo (skew) entre fuentes de activaciones, segun sugiere el nombre del repositorio.
- No es un modelo generativo: no produce texto, codigo ni respuestas.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de vision o audio.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: usar el crosscoder para descomponer las activaciones de un modelo de 410M y obtener un diccionario de caracteristicas interpretables que permita analizar que representaciones internas codifica el modelo.
- Comparacion entre checkpoints de entrenamiento: entrenar o aplicar el crosscoder sobre dos checkpoints distintos del mismo modelo para identificar que caracteristicas aparecen, desaparecen o cambian de magnitud a lo largo del entrenamiento, lo que ayuda a estudiar la dinamica de aprendizaje.
- Deteccion de caracteristicas especificas de dominio: al separar caracteristicas compartidas y especificas, se pueden aislar representaciones asociadas a un corpus o a una fase de entrenamiento concreta y analizar su efecto en el comportamiento del modelo.
- Analisis de sesgo entre modelos: el sufijo `skew` sugiere que el crosscoder esta pensado para cuantificar el sesgo en la distribucion de caracteristicas entre dos fuentes, util para estudiar diferencias de representacion entre modelos de la misma familia.
- Auditoria de modelos pequenos en produccion: para equipos que despliegan modelos de 410M en entornos con recursos limitados, este tipo de analisis permite inspeccionar que caracteristicas dominan y detectar comportamientos no deseados antes de poner el modelo en produccion.
- Docencia y formacion: como ejemplo practico de SAE y crosscoder para explicar interpretabilidad mecanistica en cursos o talleres, dado el tamano manejable del modelo base (410M) y del repositorio (0,6 GB).
- Reproducibilidad de experimentos: el acceso gated y la licencia `other` permiten a investigadores reproducir el analisis bajo las condiciones aceptadas, siempre que se respeten los terminos de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un crosscoder y no de un modelo generativo, las metricas habituales (MMLU, HumanEval, GSM8K) no aplican directamente; en su lugar se usarian metricas de reconstruccion, dispersidad o interpretabilidad, que no se han proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,6 GB, por lo que los pesos del crosscoder caben holgadamente en cualquier GPU consumer, pero la inferencia requiere cargar tambien el modelo base de 410M y las activaciones, lo que anade unos pocos GB.
- GPU recomendadas: no disponible. Por el tamano, una RTX 3060 o superior seria suficiente para el crosscoder y el modelo base en precision completa o media.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no hay datos confirmados.
- Opciones de despliegue: no disponible. Al no ser un modelo generativo, no aplican vLLM, llama.cpp, Ollama ni TGI; se usaria mediante scripts de PyTorch o librerias de interpretabilidad.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/crosscoder-410m-skew-2k | Crosscoder (SAE) | no disponible | no disponible | other (gated) | Hugging Face, acceso restringido |
| SAE estandar sobre Pythia-410M | Sparse autoencoder | no disponible | no disponible | variable | Hugging Face (varios autores) |
| Crosscoder de Anthropic / otros | Crosscoder | no disponible | no disponible | variable | Publicaciones y repos varios |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas. La comparativa cualitativa indica que este crosscoder se distingue por estar orientado al estudio de sesgo y dinamica de entrenamiento sobre un modelo de 410M, mientras que los SAE estandar se centran en la descomposicion de un unico modelo.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el repositorio, lo que puede limitar su uso automatizado o en entornos de CI.
- Licencia `other`: no se especifican los terminos exactos, por lo que el uso comercial no esta garantizado y debe revisarse antes de cualquier aplicacion productiva.
- No es un modelo generativo: no puede usarse para texto, codigo, razonamiento ni ninguna tarea de generacion.
- Dependencia del modelo base: el crosscoder solo es util junto al modelo de 410M sobre el que se entreno; no se documenta cual es exactamente.
- Ausencia de documentacion tecnica: no hay informacion sobre arquitectura interna, hiperparametros, datos de entrenamiento ni metricas, lo que dificulta evaluar su calidad y reproducibilidad.
- Riesgo de sobreinterpretacion: las caracteristicas de un SAE o crosscoder no son necesariamente interpretables ni causales; cualquier conclusion sobre el comportamiento del modelo base debe validarse con experimentos adicionales.
- Idiomas no disponibles: no se documenta sobre que idiomas o corpus se entreno, lo que limita el analisis multilingue.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en tareas de interpretabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/crosscoder-410m-skew-2k
- Dataset asociado (segun tag): https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
