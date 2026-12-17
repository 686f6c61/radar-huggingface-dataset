# namuguru/graft-1b-skew-full

## Resumen

`namuguru/graft-1b-skew-full` es un repositorio publicado por el usuario `namuguru` en Hugging Face que, por sus etiquetas (`crosscoder`, `sparse-autoencoder`, `interpretability`, `training-dynamics`), corresponde a un artefacto de investigación en interpretabilidad mecanicista: un crosscoder o sparse autoencoder entrenado sobre las activaciones de un modelo base de aproximadamente 1 000 millones de parametros, segun sugiere el sufijo `1b` del identificador. No se trata, por tanto, de un modelo generativo de proposito general, sino de una herramienta de analisis de representaciones internas.

El repositorio esta marcado como restringido (gated), con licencia `other` y un tamano de 5,7 GB, lo que es coherente con un conjunto de pesos de diccionario o activaciones de gran dimension mas que con un modelo de lenguaje convencional. El sufijo `skew-full` apunta a una variante de entrenamiento orientada a estudiar la dinamica de entrenamiento y el sesgo (skew) en la distribucion de caracteristicas aprendidas.

Su relevancia actual reside en el creciente interes por descomponer y auditar modelos de lenguaje mediante diccionarios dispersos y crosscoders, especialmente para comparar representaciones entre capas o entre modelos. No obstante, la informacion publica disponible es muy limitada: no hay model card descriptiva, no se declaran idiomas ni pipeline, y el acceso requiere aceptar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | crosscoder / sparse autoencoder (según etiquetas del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (repo de 5,7 GB; formato concreto no declarado) |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican que se trata de un crosscoder, una variante de sparse autoencoder disenada para descomponer simultaneamente las activaciones de dos o mas modelos o capas en un diccionario compartido de caracteristicas dispersas. El objetivo habitual de esta arquitectura es identificar caracteristicas latentes alineadas entre representaciones, lo que permite estudiar que conceptos comparten distintos modelos o capas y como evolucionan durante el entrenamiento.

El identificador `graft-1b-skew-full` sugiere que el artefacto se entreno sobre un modelo de aproximadamente 1 000 millones de parametros, con una configuracion orientada a analizar el sesgo o la asimetria (`skew`) en la activacion de caracteristicas, y en su variante `full` (posiblemente con el conjunto completo de capas o de datos). El dataset asociado es `namuguru/canopy-crosscoder`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la funcion de perdida exacta, la tasa de dispersion objetivo ni si se aplicaron tecnicas de regularizacion especificas.

## Capacidades

- Extraccion y descomposicion de caracteristicas latentes de un modelo base de ~1B de parametros mediante un diccionario disperso.
- Analisis comparativo de representaciones entre capas o modelos (crosscoder).
- Estudio de dinamica de entrenamiento y sesgo en la distribucion de caracteristicas (`skew`).
- Soporte de tool calling / function calling: no aplica (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no disponible.
- Capacidades especiales: analisis de interpretabilidad; no se declaran modos de pensamiento, vision ni audio.

## Casos de uso

- Auditoria de representaciones internas: cargar el crosscoder y proyectar activaciones de un modelo de ~1B para identificar caracteristicas asociadas a conceptos concretos (toxidad, sesgo, conocimiento factual) y evaluar su presencia antes de desplegar el modelo en produccion.
- Investigacion en interpretabilidad comparada: usar el diccionario compartido para medir que caracteristicas estan alineadas entre dos checkpoints del mismo modelo y detectar deriva representacional durante el ajuste fino.
- Analisis de sesgo (`skew`): estudiar la asimetria en la activacion de caracteristicas para caracterizar sesgos sistematicos del modelo base, por ejemplo en dominios sensibles como genero o nacionalidad.
- Deteccion de caracteristicas anomalas: monitorizar activaciones inusuales en un pipeline de evaluacion para flagrar comportamientos emergentes no deseados antes de liberar un modelo.
- Reproduccion de experimentos de training dynamics: utilizar el artefacto como referencia para replicar el estudio de evolucion de caracteristicas a lo largo del entrenamiento del modelo base.
- Base para tecnicas de edicion de modelos: emplear las direcciones del diccionario como candidatas a intervenciones (ablacion o amplificacion de caracteristicas) en experimentos de control conductual.
- Docencia y formacion: servir como ejemplo practico de crosscoder entrenado para explicar en cursos o talleres como funciona la descomposicion dispersa de activaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 5,7 GB, por lo que se requiere al menos ese espacio en disco y, dependiendo del formato y de si se cargan activaciones, entre 6 y 12 GB de VRAM en GPU para trabajar comodamente.
- GPU recomendadas: no disponible; por el tamano del artefacto, una GPU consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) o superior (RTX 4090, A100, H100) seria suficiente para cargar los pesos, aunque el modelo base sobre el que se aplica el crosscoder debe residir tambien en memoria.
- Cabe en GPU consumer: probablemente si, en tarjetas con 12 GB o mas, siempre que el modelo base se cargue en cuantizacion o en la misma GPU con margen.
- Opciones de despliegue: no disponible; al no ser un modelo generativo estandar, no aplican vLLM, TGI ni llama.cpp de forma directa. El uso tipico seria mediante scripts de PyTorch o librerias de interpretabilidad (por ejemplo, TransformerLens o SAELens), aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-1b-skew-full | Crosscoder / SAE | no disponible | no disponible | other | Gated en Hugging Face |
| SAEs de GPT-2 (p. ej. OpenAI / EleutherAI) | Sparse autoencoder | no disponible | no disponible | variable | Publicos |
| Gemma Scope (Google DeepMind) | SAEs y transcoders sobre Gemma 2 | no disponible | no disponible | Gemma Terms of Use | Publicos |
| Crosscoders de Anthropic (investigacion) | Crosscoder | no disponible | no disponible | no disponible | No publicados como pesos |

La comparativa es cualitativa porque no se dispone de especificaciones numericas del artefacto. Frente a los SAEs publicos de GPT-2 o Gemma Scope, este crosscoder se distingue por su enfoque en dinamica de entrenamiento y sesgo, pero carece de documentacion publica que permita una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card: no hay descripcion de arquitectura exacta, datos de entrenamiento, hiperparametros ni evaluacion, lo que dificulta su uso riguroso.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, y no se especifican los terminos de uso comercial.
- Licencia `other`: las condiciones concretas no estan detalladas en la informacion disponible; hay que revisar el archivo de licencia del repositorio antes de cualquier uso en produccion.
- Riesgo de interpretacion erronea: los crosscoders y SAEs producen caracteristicas que no siempre son interpretables ni causales; conclusiones sobre sesgos o comportamientos deben validarse con intervenciones.
- Dependencia del modelo base: el artefacto solo es valido para el modelo y las capas concretas sobre las que se entreno; no es transferible sin reentrenamiento.
- Sin datos de idiomas ni de contexto: no se puede asumir cobertura multilingue ni evaluar su comportamiento fuera del dominio de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso ni de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-1b-skew-full
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru
