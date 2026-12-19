# namuguru/crosscoder-1b-skew

## Resumen

`namuguru/crosscoder-1b-skew` es un crosscoder (variante de sparse autoencoder diseñada para analizar representaciones compartidas entre dos o más modelos) publicado por el usuario namuguru en Hugging Face. Los tags del repositorio lo identifican como una herramienta de interpretabilidad (`interpretability`, `sparse-autoencoder`, `crosscoder`) orientada al estudio de dinámicas de entrenamiento (`training-dynamics`).

El repositorio ocupa 4,8 GB y está asociado a un dataset de entrenamiento denominado `namuguru/canopy-crosscoder`. El acceso está restringido (gated): es necesario aceptar las condiciones en la página del modelo antes de descargar los pesos. No se dispone de información pública sobre la arquitectura interna, el número de características del diccionario, la longitud de contexto ni los idiomas, y el repositorio no registra descargas ni likes en el momento de la consulta.

Su relevancia radica en que los crosscoders se utilizan para comparar y alinear representaciones internas entre modelos (por ejemplo, para estudiar cómo evolucionan las features durante el entrenamiento o para transferir interpretaciones entre checkpoints), un área activa dentro de la investigación en interpretabilidad mecanicista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder entre modelos); detalles internos no disponibles |
| Parametros totales | no disponible (el nombre sugiere escala de 1B, no confirmado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (términos personalizados; acceso gated) |
| Formato de pesos | no disponible (tamaño del repo: 4,8 GB) |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un crosscoder, es decir, un sparse autoencoder entrenado conjuntamente sobre las activaciones de dos (o más) modelos o checkpoints para descomponerlas en un diccionario de características compartidas y específicas de cada modelo. Los tags confirman el enfoque de autoencoder disperso y el interés en dinámicas de entrenamiento, lo que sugiere que el crosscoder se entrenó para comparar representaciones a lo largo del proceso de entrenamiento de un modelo base.

No se han publicado detalles sobre el número de características del diccionario, la tasa de dispersión (L1 o similar), el modelo o modelos fuente cuyas activaciones se analizan, el número de tokens de entrenamiento ni la composición del dataset `namuguru/canopy-crosscoder`. Tampoco hay información sobre técnicas de regularización, inicialización o procedimientos de evaluación. Todo ello debe considerarse no disponible.

## Capacidades

- Análisis de interpretabilidad: descomposición de activaciones internas en características dispersas compartidas y específicas entre modelos.
- Estudio de dinámicas de entrenamiento: comparación de representaciones entre checkpoints o modelos distintos.
- Extracción de features: identificación de características latentes para análisis cualitativo y cuantitativo.
- No es un modelo generativo: no se espera que produzca texto, código ni razonamiento; su función es analítica.
- Soporte de tool calling, agentes, multilingüismo o modos de razonamiento: no aplica / no disponible.

## Casos de uso

- Estudio de evolución de representaciones durante el entrenamiento: usar el crosscoder para comparar las activaciones de dos checkpoints del mismo modelo y detectar qué características emergen, persisten o desaparecen en cada fase, aprovechando la naturaleza compartida del diccionario.
- Alineación entre modelos de distinta escala: analizar qué features son comunes entre un modelo pequeño y uno grande para estudiar la transferibilidad de representaciones.
- Auditoría de sesgos y conceptos: inspeccionar características específicas de un modelo para localizar direcciones asociadas a conceptos sensibles antes de desplegarlo.
- Investigación en interpretabilidad mecanicista: servir como componente en pipelines de análisis de circuitos y features, combinándolo con técnicas de activación diferencial.
- Detección de cambios por fine-tuning: comparar el modelo base con una versión ajustada para identificar qué características se modifican tras el ajuste.
- Reproducibilidad de experimentos: disponer de un crosscoder entrenado sobre un dataset concreto (`canopy-crosscoder`) para replicar análisis de dinámicas de entrenamiento en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de una herramienta de interpretabilidad y no de un modelo generativo, las métricas habituales (MMLU, HumanEval, GSM8K) no son aplicables; no obstante, tampoco se han publicado métricas específicas de reconstrucción, dispersión o interpretabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 4,8 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos, más overhead de activaciones.
- GPU recomendadas: no disponible; por el tamaño del repositorio, una GPU con 8-16 GB de VRAM (RTX 3090, RTX 4090, A10) debería ser suficiente para cargar los pesos, aunque el análisis de activaciones de los modelos subyacentes requerirá recursos adicionales.
- Cabe en GPU de consumo: probablemente sí en GPUs de 8 GB o más, sujeto a confirmación.
- Opciones de despliegue: no se documentan; al ser un artefacto de análisis, el uso típico sería mediante scripts de PyTorch/Safetensors en lugar de servidores de inferencia como vLLM u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/crosscoder-1b-skew | Crosscoder (interpretabilidad) | no disponible | no disponible | other (gated) | Restringida |
| Crosscoders de Anthropic (referencia metodológica) | Crosscoder | no disponible | no disponible | no disponible | No público como pesos |
| SAEs públicos de comunidades (p. ej. EleutherAI) | Sparse autoencoder | Variable | no disponible | Variable | Pública |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa; la tabla anterior es meramente cualitativa y refleja la categoría de herramienta, no rendimiento medido.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es obligatorio aceptar las condiciones en Hugging Face antes de la descarga.
- Licencia "other": los términos no están estandarizados; es imprescindible revisar el texto de la licencia antes de cualquier uso comercial o redistribución.
- Documentación mínima: no hay model card con detalles de arquitectura, entrenamiento o evaluación, lo que dificulta la reproducibilidad.
- Sin métricas publicadas: no es posible verificar la calidad de la descomposición (reconstrucción, dispersión, interpretabilidad).
- Dependencia de modelos subyacentes: el crosscoder solo es útil junto con los modelos cuyas activaciones analiza; si estos no están identificados públicamente, su aplicabilidad queda limitada.
- Riesgo de interpretación errónea: las features extraídas por SAEs y crosscoders pueden ser polisémicas o incompletas; no deben usarse como evidencia definitiva sin validación adicional.
- Sin soporte multilingüe ni de generación: no debe emplearse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/crosscoder-1b-skew
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
