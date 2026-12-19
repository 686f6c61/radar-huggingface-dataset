# namuguru/graft-410m-skew

## Resumen

`namuguru/graft-410m-skew` es un repositorio de artefactos de interpretabilidad publicado por el usuario namuguru en Hugging Face, etiquetado como crosscoder y sparse-autoencoder, con el dataset asociado `namuguru/canopy-crosscoder`. No se trata de un modelo generativo de lenguaje en el sentido habitual, sino de un conjunto de pesos y ficheros destinados al analisis de dinamicas de entrenamiento y a la descomposicion de representaciones internas de modelos de 410 millones de parametros (el sufijo "410m" sugiere que los crosscoders se entrenaron sobre las activaciones de un modelo base de ese tamano).

El repositorio ocupa 1,2 GB y su acceso esta restringido (gated): es necesario aceptar las condiciones de uso en la pagina de Hugging Face antes de descargarlo. La informacion publica disponible es minima: no se declaran idiomas, pipeline ni resultados de evaluacion, y la licencia figura como "other", por lo que las condiciones concretas deben consultarse en el propio repositorio.

Su relevancia es acotada pero especifica: los crosscoders y sparse autoencoders son herramientas clave para estudiar features latentes, comparar activaciones entre modelos o checkpoints y detectar cambios de representacion durante el entrenamiento. Para desarrolladores e investigadores que trabajan en interpretabilidad mecanicista, este tipo de artefactos permite reproducir o extender analisis sin reentrenar los componentes desde cero, aunque en este caso la ausencia de documentacion detallada limita su uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder y sparse autoencoder (artefactos de interpretabilidad, no modelo generativo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (repo de 1,2 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

Los tags del repositorio indican que contiene crosscoders y sparse autoencoders orientados al analisis de dinamicas de entrenamiento, entrenados sobre el dataset `namuguru/canopy-crosscoder`. Un crosscoder es una variante de sparse autoencoder disenada para descomponer simultaneamente las activaciones de dos o mas modelos o checkpoints, de modo que las features compartidas y las especificas de cada uno queden separadas. El sufijo "410m" del nombre apunta a que las activaciones analizadas provienen de un modelo de aproximadamente 410 millones de parametros, aunque no se especifica cual.

No se dispone de informacion sobre el numero de tokens de entrenamiento del crosscoder, la composicion del dataset, la funcion de perdida, la tasa de expansion de las features ni el proceso de validacion. Tampoco se documenta si el entrenamiento incluyo tecnicas de regularizacion especificas (por ejemplo, penalizacion L1 o top-k) ni si se publican metricas de reconstruccion o de interpretabilidad.

## Capacidades

- Extraccion y descomposicion de features latentes a partir de activaciones de un modelo de ~410M de parametros.
- Analisis comparativo de representaciones entre checkpoints o modelos mediante crosscoders.
- Estudio de dinamicas de entrenamiento: seguimiento de como aparecen, cambian o desaparecen features a lo largo del entrenamiento.
- Inspeccion de componentes dispersos (sparse autoencoders) para interpretabilidad mecanicista.
- No es un modelo de generacion de texto: no tiene capacidades de chat, razonamiento, codigo, vision, tool calling ni agentes.
- No se declaran capacidades multilingues ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Analisis de interpretabilidad de un modelo de 410M: cargar los crosscoders para descomponer activaciones de capas concretas y estudiar que features se activan ante determinados prompts, lo que permite identificar circuitos o representaciones asociadas a tareas especificas.
- Comparacion entre checkpoints de entrenamiento: usar el crosscoder para separar features compartidas y especificas entre dos estados del modelo y detectar en que fase del entrenamiento emerge una representacion dada.
- Investigacion de dinamicas de entrenamiento: reproducir experimentos del dataset `namuguru/canopy-crosscoder` para estudiar la evolucion de features a lo largo del preentrenamiento o del ajuste fino.
- Auditoria de sesgos o comportamientos: localizar features que se activen de forma diferencial ante ciertos grupos o dominios y documentar su presencia en el modelo base analizado.
- Desarrollo de herramientas de interpretabilidad: reutilizar los pesos como referencia o baseline al entrenar nuevos crosscoders sobre arquitecturas o tamanos distintos.
- Docencia y formacion: emplear los artefactos como ejemplo practico de sparse autoencoders y crosscoders en cursos o talleres de interpretabilidad mecanicista, siempre que se cumplan las condiciones de acceso del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 1,2 GB en disco, por lo que la carga completa de los pesos requerira al menos esa cantidad de memoria, mas el overhead del framework y de las activaciones del modelo base analizado.
- GPU recomendadas: no disponible. Para entrenar o ejecutar crosscoders sobre activaciones de un modelo de 410M, una GPU consumer con 8-16 GB (por ejemplo, RTX 3060, RTX 4070 o RTX 4090) suele ser suficiente, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: probablemente si, segun el tamano del repo, sin confirmacion oficial.
- Opciones de despliegue: no disponible. Al tratarse de artefactos de interpretabilidad, el despliegue tipico seria via scripts de Python con PyTorch o librerias de interpretabilidad (por ejemplo, TransformerLens o nnsight), no mediante vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | namuguru/graft-410m-skew | Crosscoders publicos de interpretabilidad (generico) | Sparse autoencoders de modelos abiertos (generico) |
|---|---|---|---|
| Tipo | Crosscoder / SAE sobre modelo de ~410M | Crosscoder sobre pares de modelos o checkpoints | SAE sobre un unico modelo |
| Parametros | no disponible | variable segun tasa de expansion | variable segun tasa de expansion |
| Contexto | no disponible | no aplica | no aplica |
| Rendimiento | no disponible | no disponible | no disponible |
| Licencia | other, acceso restringido | variable (MIT, Apache 2.0, otras) | variable |
| Disponibilidad | gated en Hugging Face | variable | variable |

No se dispone de datos suficientes para establecer una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe emplearse para generacion de texto, chat ni tareas de inferencia estandar.
- La documentacion publica es minima: no se especifica el modelo base exacto, la capa o capas analizadas, la tasa de expansion ni el procedimiento de entrenamiento, lo que dificulta la reproducibilidad.
- Licencia "other" con acceso restringido: es obligatorio aceptar las condiciones en Hugging Face y revisar los terminos antes de cualquier uso, incluido el academico o comercial.
- No se declaran idiomas ni dominios cubiertos por el dataset de entrenamiento, por lo que el sesgo de las features extraidas es desconocido.
- Riesgo de interpretaciones erroneas: las features de un crosscoder o SAE no son explicaciones causales por si mismas; cualquier conclusion sobre el comportamiento del modelo base debe validarse con experimentos de intervencion.
- El repositorio no incluye resultados de evaluacion ni metricas de reconstruccion, de modo que no hay garantia publicada de calidad de las features.
- Al estar restringido, la disponibilidad a largo plazo y la posibilidad de redistribucion no estan garantizadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-410m-skew
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru
