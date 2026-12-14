# namuguru/graft-400m-skew-s1235-2k

## Resumen

Graft-400m-skew-s1235-2k es un artefacto de investigación publicado en Hugging Face por el usuario namuguru, etiquetado como crosscoder y sparse-autoencoder (SAE). No se trata de un modelo de lenguaje generativo, sino de una herramienta de interpretabilidad mecanicista: un crosscoder entrenado para descomponer y comparar representaciones internas de modelos neuronales, presumiblemente en el contexto de estudios de dinámica de entrenamiento (training-dynamics).

El nombre del repositorio sugiere un tamaño de 400 millones de parámetros, una variante de inicialización o sesgo ("skew"), una semilla o paso de entrenamiento identificado como s1235 y una ventana o número de features de 2k (probablemente 2048 características latentes). El repositorio ocupa 0,6 GB, lo que es coherente con pesos de un SAE de ese orden y no con un modelo base completo.

Su relevancia es acotada y específica: sirve a investigadores que trabajan en interpretabilidad de representaciones y en el análisis de cómo evolucionan las features durante el entrenamiento. El acceso está restringido (gated), requiere aceptar condiciones en Hugging Face, y no se dispone de información pública sobre arquitectura detallada, datos de entrenamiento ni resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según tags del repositorio) |
| Parametros totales | 400M (inferido del nombre del repositorio; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptación de condiciones) |
| Formato de pesos | no disponible (tamaño del repo: 0,6 GB) |

## Arquitectura y entrenamiento

La información disponible se limita a las etiquetas del repositorio: crosscoder, sparse-autoencoder, interpretability, training-dynamics y el dataset namuguru/canopy-crosscoder. Un crosscoder es una variante de sparse autoencoder diseñada para entrenar simultáneamente sobre las activaciones de dos o más modelos (o de dos checkpoints del mismo modelo), de modo que las features latentes aprendidas sean comparables entre ellos; esto permite estudiar alineación de representaciones, aparición de features durante el entrenamiento y diferencias entre modelos.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, la función de pérdida exacta (L1 sobre activaciones, top-k, jump-ReLU u otras), la dimensión de las activaciones de entrada, el diccionario de features ni si se aplicó algún proceso de validación o ajuste. Tampoco hay información sobre el modelo o modelos cuyas activaciones se usaron para entrenar el crosscoder. Todo ello debe considerarse no disponible.

## Capacidades

- Extracción y análisis de features latentes dispersas a partir de activaciones de modelos, propia de un sparse autoencoder.
- Comparación de representaciones entre checkpoints o modelos distintos, gracias a la naturaleza crosscoder.
- Estudio de dinámica de entrenamiento: seguimiento de la emergencia, persistencia o desaparición de features a lo largo del entrenamiento.
- No es un modelo generativo: no produce texto, código ni respuestas.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni multimodales en el sentido habitual.
- No dispone de modo thinking ni de decodificación especulativa.

## Casos de uso

- Investigación en interpretabilidad mecanicista: cargar el crosscoder y proyectar activaciones de un modelo objetivo para obtener un conjunto de features dispersas interpretables, que después se etiquetan manualmente o con métodos automáticos.
- Análisis de dinámica de entrenamiento: aplicar el crosscoder a checkpoints intermedios de un mismo modelo para medir qué features aparecen en qué fase y cómo se reorganizan, útil para estudiar fenómenos de formación de capacidades.
- Comparación entre modelos: usar la naturaleza crosscoder para alinear features entre dos modelos de distinta inicialización o tamaño y cuantificar solapamiento representacional.
- Detección de features asociadas a comportamientos concretos: localizar direcciones latentes correlacionadas con toxicidad, sesgo o refusal, como paso previo a intervenciones de edición de activaciones.
- Auditoría de modelos en producción: analizar las activaciones de un modelo desplegado para identificar features activas ante entradas problemáticas, siempre que la arquitectura del crosscoder sea compatible.
- Reproducción de experimentos: al estar identificado con semilla y configuración en el nombre (s1235, 2k), sirve como punto de partida para replicar o contrastar resultados de un estudio de training dynamics.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un artefacto de 0,6 GB en disco sugiere que los pesos caben holgadamente en GPUs de consumo, pero depende del formato y del modelo base sobre el que se aplique.
- GPU recomendadas: no disponible. Para proyecciones sobre activaciones de modelos grandes, la VRAM vendrá determinada por el modelo base, no por el crosscoder.
- Cabe en GPU de consumo: probablemente sí para el crosscoder en sí (menos de 1 GB en disco), pero no se confirma.
- Opciones de despliegue: no disponible; al no ser un modelo generativo, no aplican vLLM, TGI ni Ollama en el sentido habitual. Requeriría código propio de carga de pesos y extracción de activaciones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| graft-400m-skew-s1235-2k | Crosscoder / SAE | 400M (inferido) | no aplica | other (gated) | Hugging Face, acceso restringido |
| Sparse autoencoders de Anthropic (p. ej. series publicadas) | SAE | variable | no aplica | variable | Parcialmente públicos |
| SAELens (librería y SAEs de referencia) | SAE | variable | no aplica | MIT / variable | GitHub y Hugging Face |
| Crosscoders de investigación (p. ej. trabajos sobre model diffing) | Crosscoder | variable | no aplica | variable | Publicaciones y repos |

La comparación es aproximada: no se dispone de métricas comparables (varianza explicada, L0, pérdida de reconstrucción) para este artefacto, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar; no es un artefacto de uso libre inmediato.
- Licencia "other": las condiciones concretas no están detalladas en la información disponible, por lo que el uso comercial es incierto y debe verificarse en la model card tras aceptar el acceso.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de generación ni usarse para tareas de NLP directas.
- Ausencia total de documentación pública: sin model card detallada, sin métricas de reconstrucción, sin especificación del modelo base ni del dataset más allá de la referencia a namuguru/canopy-crosscoder.
- Riesgo de interpretación errónea: las features de un SAE o crosscoder no son necesariamente monosemánticas ni causalmente relevantes; los hallazgos requieren validación con intervenciones.
- Sin garantías de reproducibilidad: el nombre incluye semilla y configuración, pero sin código ni hiperparámetros publicados la replicación es incierta.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-400m-skew-s1235-2k
- Dataset referenciado en los tags: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru
