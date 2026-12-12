# namuguru/graft-maple-1b-2k

## Resumen

graft-maple-1b-2k es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face. Por sus etiquetas (crosscoder, sparse-autoencoder, interpretability, training-dynamics) y por el dataset asociado (namuguru/canopy-crosscoder), se trata de un crosscoder entrenado para el analisis de dinamicas de entrenamiento y comparacion de representaciones internas entre modelos, no de un modelo generativo de lenguaje al uso. El nombre sugiere un crosscoder de aproximadamente 1000 millones de parametros (1b) con un contexto o ventana de entrenamiento de 2000 tokens (2k), aunque estos datos no estan confirmados en la informacion disponible.

El repositorio ocupa 2,3 GB y esta sujeto a acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar los pesos. No se han publicado descargas ni likes, y la model card no aporta informacion sobre arquitectura, datos de entrenamiento ni resultados. Es relevante para investigadores que trabajen en interpretabilidad mecanicista, extraccion de caracteristicas dispersas y analisis de como evolucionan las representaciones durante el entrenamiento de modelos base.

Dada la escasez de informacion publica, esta ficha distingue explicitamente entre lo que puede inferirse de las etiquetas y metadatos y lo que no esta disponible. No debe confundirse con un modelo de chat o de generacion de texto: es una herramienta de analisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder con sparse autoencoder (inferido de las etiquetas; no confirmado) |
| Parametros totales | Aproximadamente 1B segun el nombre del repositorio (no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | 2000 tokens segun el nombre del repositorio (no confirmado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados; acceso gated) |
| Formato de pesos | no disponible (repo de 2,3 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura con detalle. Las etiquetas indican crosscoder y sparse-autoencoder, lo que apunta a una variante de sparse autoencoder disenada para alinear y comparar activaciones de dos o mas modelos simultaneamente, en lugar de descomponer las activaciones de un unico modelo. Este tipo de artefacto se emplea habitualmente para identificar caracteristicas compartidas y especificas entre checkpoints o entre modelos de distinta familia, y para estudiar la evolucion de dichas caracteristicas a lo largo del entrenamiento (training-dynamics).

El dataset asociado, namuguru/canopy-crosscoder, sugiere que las activaciones de entrenamiento se recolectaron sobre un corpus denominado canopy. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la funcion de perdida, el coeficiente de esparsidad ni si se aplicaron tecnicas de regularizacion adicionales. Tampoco hay datos sobre si el crosscoder se entreno sobre las capas residuales, las salidas de atencion o los MLP de los modelos analizados.

## Capacidades

- Extraccion de caracteristicas dispersas a partir de activaciones internas de modelos transformer (inferido del tipo de artefacto).
- Analisis comparativo de representaciones entre dos o mas modelos o checkpoints, propia de un crosscoder.
- Estudio de dinamicas de entrenamiento: seguimiento de la aparicion, consolidacion o desaparicion de caracteristicas a lo largo de checkpoints.
- Soporte de interpretabilidad mecanicista: identificacion de direcciones latentes interpretables y su asociacion con comportamientos observables.
- No es un modelo generativo: no produce texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multimodales.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de dinamicas de entrenamiento: entrenar o reutilizar el crosscoder sobre checkpoints intermedios de un modelo base para medir como cambian las caracteristicas latentes durante el preentrenamiento y detectar fases de consolidacion.
- Comparacion entre modelos: alinear las representaciones de dos modelos de distinta familia o tamano para identificar caracteristicas compartidas y exclusivas, util en estudios de transferencia y destilacion.
- Auditoria de seguridad: localizar direcciones latentes asociadas a comportamientos indeseados (toxicidad, refusal, sesgo) y verificar si persisten tras tecnicas de alineamiento.
- Investigacion de circuitos: usar las caracteristicas extraidas como base para analisis de circuitos y atribucion causal en modelos de aproximadamente 1B de parametros.
- Deteccion de caracteristicas raras: identificar caracteristicas de baja frecuencia que los sparse autoencoders estandar tienden a colapsar, gracias al enfoque crosscoder.
- Docencia y reproduccion: servir como artefacto de referencia para cursos y papers sobre interpretabilidad, siempre que se acepten las condiciones de acceso.
- Monitorizacion de deriva: comparar representaciones de un modelo antes y despues de fine-tuning para detectar cambios no deseados en el espacio latente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Un crosscoder de aproximadamente 1B de parametros en fp16 requiere del orden de 2 GB solo para los pesos; en fp32, unos 4 GB. Estas cifras son estimaciones basadas en el nombre del repositorio y no estan confirmadas.
- GPU recomendadas: no disponible. Para un artefacto de este tamano, una GPU consumer con 8-16 GB de VRAM (RTX 3060, 4060 Ti, 4070) seria suficiente en teoria, pero no hay confirmacion oficial.
- Cabe en GPU consumer: probablemente si, segun el tamano estimado; sin confirmar.
- Opciones de despliegue: no disponible. Al no ser un modelo generativo, no aplican vLLM, TGI ni Ollama; el uso tipico seria mediante scripts de PyTorch o librerias de interpretabilidad como SAELens o TransformerLens, sin confirmacion de compatibilidad.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| graft-maple-1b-2k | Crosscoder / SAE | ~1B (segun nombre) | 2000 (segun nombre) | other | Gated |
| Sparse autoencoders de Anthropic (p. ej. series publicadas) | SAE | Variable | no aplica | Segun publicacion | Publico |
| Crosscoders de investigacion (p. ej. trabajos academicos) | Crosscoder | Variable | no aplica | Segun publicacion | Variable |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. La comparativa anterior es cualitativa y se basa en la categoria del artefacto, no en mediciones.

## Limitaciones y advertencias

- Informacion extremadamente escasa: la model card no documenta arquitectura, datos de entrenamiento, hiperparametros ni evaluacion; cualquier uso en produccion o investigacion requiere validacion propia.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face; los terminos concretos de la licencia "other" no estan detallados, por lo que el uso comercial es incierto y debe consultarse con el autor.
- No es un modelo generativo: no debe evaluarse con benchmarks de lenguaje (MMLU, HumanEval, GSM8K) ni emplearse para tareas de generacion, razonamiento o codigo.
- Sesgos: al derivarse de las activaciones de modelos base, el crosscoder puede heredar y amplificar los sesgos presentes en dichos modelos; no hay documentacion al respecto.
- Riesgo de interpretaciones erroneas: las caracteristicas latentes de un SAE o crosscoder no garantizan una correspondencia causal con comportamientos; se requiere validacion con intervenciones.
- Idiomas y dominio: se desconoce el corpus de entrenamiento (canopy) y su cobertura linguistica y tematica.
- Reproducibilidad: sin detalles de entrenamiento ni semillas, la replicacion es practicamente imposible.
- Fecha de creacion futura (2026-12-12) en los metadatos: conviene verificar la autenticidad y vigencia del repositorio antes de confiar en el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-maple-1b-2k
- Dataset asociado (referenciado en las etiquetas): https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru
