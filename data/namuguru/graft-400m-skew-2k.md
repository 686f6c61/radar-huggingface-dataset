# namuguru/graft-400m-skew-2k

## Resumen

`namuguru/graft-400m-skew-2k` es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face. Por sus etiquetas (crosscoder, sparse-autoencoder, interpretability, training-dynamics) no se trata de un modelo de lenguaje generativo, sino de un crosscoder: un sparse autoencoder entrenado para descomponer y comparar las activaciones internas de dos o mas modelos de lenguaje, de modo que puedan aislarse caracteristicas compartidas y especificas de cada uno. El nombre sugiere un tamano de 400 millones de parametros y una variante "skew-2k", presumiblemente 2.000 caracteristicas latentes con algun tipo de sesgo o desequilibrio en el entrenamiento.

El modelo se asocia al dataset `namuguru/canopy-crosscoder`, lo que apunta a un esfuerzo de investigacion sobre dinamica de entrenamiento (training dynamics) y estructura de representaciones en modelos de lenguaje. Es relevante para investigadores en mechanistic interpretability que necesiten herramientas para comparar representaciones entre checkpoints o entre modelos distintos, aunque su utilidad practica queda limitada por la ausencia de documentacion publica y por el acceso restringido del repositorio.

La informacion disponible es muy escasa: no hay model card publica accesible, no se declaran idiomas soportados, no hay resultados de benchmarks y la licencia figura como "other" sin especificar terminos. Cualquier evaluacion seria requiere solicitar acceso al repositorio y consultar la documentacion que acompania a los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas del repositorio) |
| Parametros totales | Aproximadamente 400 millones (inferido del nombre, no confirmado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (terminos no especificados) |
| Formato de pesos | No disponible (tamano del repo: 0,6 GB) |

## Arquitectura y entrenamiento

Por las etiquetas del repositorio, el artefacto es un crosscoder, una variante de sparse autoencoder disenada para entrenar simultaneamente sobre las activaciones de varios modelos o checkpoints. A diferencia de un SAE clasico, que descompone las activaciones de una sola red, un crosscoder aprende un diccionario compartido de caracteristicas y, opcionalmente, componentes especificos por modelo, lo que permite medir que representaciones son universales y cuales emergen solo en un modelo concreto.

El sufijo "skew-2k" sugiere 2.000 caracteristicas latentes y algun tipo de sesgo en la distribucion de activaciones o en la inicializacion, probablemente relacionado con el estudio de training dynamics. El dataset asociado, `canopy-crosscoder`, sugiere que el entrenamiento se realizo sobre activaciones capturadas de un conjunto de modelos ("canopy"). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el coeficiente de esparsidad ni si se aplicaron tecnicas de regularizacion adicionales. Tampoco hay datos sobre innovaciones tecnicas especificas mas alla de la propia naturaleza del crosscoder.

## Capacidades

- Extraccion de caracteristicas interpretables a partir de activaciones internas de modelos de lenguaje.
- Comparacion de representaciones entre dos o mas modelos o checkpoints mediante un diccionario compartido.
- Analisis de training dynamics: seguimiento de como emergen, se estabilizan o desaparecen caracteristicas a lo largo del entrenamiento.
- Deteccion de caracteristicas compartidas (universales) frente a caracteristicas especificas de un modelo.
- No es un modelo generativo: no produce texto, no soporta tool calling, no tiene modo thinking ni capacidades multimodales.
- No soporta agentes ni razonamiento multi-paso por si mismo; es una herramienta de analisis.
- Capacidades multilingues: no aplica al artefacto en si; dependen de los modelos cuyas activaciones se analicen.

## Casos de uso

- Investigacion en mechanistic interpretability: descomponer las activaciones de un transformer en caracteristicas latentes esparsas para identificar circuitos o unidades semanticas concretas y validar hipotesis sobre el funcionamiento interno del modelo.
- Comparacion entre checkpoints: entrenar o aplicar el crosscoder sobre dos versiones de un mismo modelo (por ejemplo, antes y despues de un fine-tuning con RLHF) para identificar que caracteristicas se han anadido, reforzado o eliminado.
- Estudio de training dynamics: al estar etiquetado con "training-dynamics", permite rastrear la evolucion de caracteristicas a lo largo de etapas de preentrenamiento, util para entender cuando emerge una capacidad concreta.
- Auditoria de sesgos y seguridad: localizar direcciones latentes asociadas a conceptos sensibles (genero, etnia, toxicidad) comparando su presencia entre modelos y decidir intervenciones de steering o edicion.
- Destilacion de conocimiento interpretable: usar las caracteristicas compartidas identificadas por el crosscoder para guiar la transferencia de capacidades de un modelo grande a uno pequeno, seleccionando que representaciones preservar.
- Analisis de modelos de terceros: al ser un crosscoder, puede aplicarse a pares de modelos de distinta familia para estudiar convergencia representacional, util en investigacion academica sobre universalidad de representaciones.
- Docencia y formacion: servir como ejemplo practico de SAE/crosscoder en cursos de interpretabilidad, siempre que se obtenga acceso al repositorio y se documenten los pasos de extraccion de activaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un crosscoder de aproximadamente 400 millones de parametros, la inferencia del propio artefacto requiere del orden de 1,6 GB en fp32, 0,8 GB en fp16 o 0,4 GB en int8. No obstante, el coste real depende de los modelos cuyas activaciones se extraigan, que son los que dominan el consumo.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para el crosscoder; para extraer activaciones de modelos base de 7B o mas se recomienda A100 40/80 GB, H100 o L40S.
- Cabe en GPU consumer: si, el crosscoder en si cabe en cualquier GPU moderna; el cuello de botella es el modelo analizado.
- Opciones de despliegue: no hay informacion sobre integracion con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo. El uso tipico es mediante scripts de PyTorch que cargan los pesos del crosscoder y aplican las matrices de codificacion/decodificacion sobre activaciones capturadas con hooks.
- Latencia y throughput: no disponibles. Dependen del modelo base y del tamano del lote de activaciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-400m-skew-2k | Crosscoder | ~400M (inferido) | No aplica | other | Gated en HF |
| SAE de Anthropic (Gemma Scope) | Sparse autoencoder | Variable (millones) | No aplica | Gemma Terms of Use | Publico en HF |
| Crosscoder de Goodfire / EleutherAI | Crosscoder | Variable | No aplica | MIT / Apache 2.0 (segun version) | Publico en HF |
| SAELens (libreria) | Framework SAE | No aplica | No aplica | MIT | GitHub |

La comparativa es aproximada: no se dispone de datos publicos sobre el rendimiento de `graft-400m-skew-2k` frente a SAEs o crosscoders de referencia, por lo que la comparacion se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que impide su uso inmediato en pipelines automatizados sin gestion previa de credenciales.
- Licencia "other" sin terminos publicos: no se puede asumir uso comercial permitido; es imprescindible revisar las condiciones del repositorio antes de cualquier despliegue en produccion.
- Ausencia de model card detallada: no hay informacion sobre el dataset de activaciones, hiperparametros de entrenamiento ni metricas de calidad (por ejemplo, varianza explicada o esparsidad media), lo que dificulta evaluar su fidelidad.
- Naturaleza no generativa: no debe confundirse con un LLM; no responde a prompts ni genera texto.
- Sesgos: al derivar de las activaciones de modelos base, hereda los sesgos de estos; un crosscoder puede amplificarlos o reflejarlos en sus caracteristicas latentes.
- Riesgo de interpretacion erronea: las caracteristicas de un SAE o crosscoder no son necesariamente monosemanticas ni causalmente relevantes; se requiere validacion con intervenciones (steering, ablations).
- Limitaciones de contexto e idioma: no aplican al artefacto, pero si a los modelos analizados; la cobertura idiomatica dependera de las activaciones de entrada.
- Sin benchmarks publicos: no es posible comparar su calidad con alternativas sin ejecutar evaluaciones propias.
- Repositorio de 0,6 GB: coherente con un crosscoder de ~400M en fp16, pero conviene verificar el formato exacto de los pesos al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-400m-skew-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
