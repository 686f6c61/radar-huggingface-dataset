# namuguru/graft-ginkgo-410m-skew

## Resumen

`graft-ginkgo-410m-skew` es un artefacto de investigación publicado en Hugging Face por el usuario `namuguru`. Por sus etiquetas (`crosscoder`, `sparse-autoencoder`, `interpretability`, `training-dynamics`) y por el dataset asociado (`namuguru/canopy-crosscoder`), no se trata de un modelo de lenguaje generativo, sino de un crosscoder —un tipo de sparse autoencoder diseñado para descomponer y comparar activaciones internas de dos o más modelos— orientado al estudio de la dinámica de entrenamiento y a la interpretabilidad mecanicista.

El nombre sugiere un crosscoder entrenado sobre un modelo de aproximadamente 410 millones de parámetros (probablemente una variante de la familia Pythia-410M, aunque esto no se confirma en la información disponible), con alguna modificación o sesgo ("skew") en la formulación. El tamaño del repositorio, 1,2 GB, es coherente con los pesos de un diccionario disperso de dimensiones medias, no con un modelo base completo.

Es relevante para investigadores que trabajan en interpretabilidad de redes neuronales, análisis de representaciones compartidas entre checkpoints o entre modelos, y estudio de cómo evolucionan las features durante el entrenamiento. No es un modelo para inferencia generativa ni para despliegue en producción. El acceso está restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre activaciones), según etiquetas del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico de generación) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (el repositorio contiene 1,2 GB de artefactos) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del crosscoder: no se especifican el número de features del diccionario, la dimensión de las activaciones de entrada, la función de pérdida (típicamente reconstrucción L2 más penalización L1 sobre la activación latente) ni el esquema de entrenamiento. Por las etiquetas `training-dynamics` y `crosscoder`, el artefacto está pensado para comparar representaciones entre distintos puntos de entrenamiento o entre dos modelos, lo que es habitual en estudios de formación de features a lo largo del entrenamiento.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset (más allá de la referencia a `namuguru/canopy-crosscoder`), ni si hubo técnicas de regularización específicas como decodificación especulativa o atención lineal (no aplicables a este tipo de artefacto). Tampoco se documenta el modelo o modelos base sobre los que se extrajeron las activaciones.

## Capacidades

- Análisis de interpretabilidad: descomposición de activaciones en features dispersas para estudiar qué representaciones aprende un modelo de ~410M de parámetros.
- Comparación entre checkpoints o modelos: al ser un crosscoder, está diseñado para alinear features compartidas entre dos conjuntos de activaciones.
- Estudio de dinámica de entrenamiento: permite rastrear cómo emergen, se estabilizan o desaparecen features a lo largo del entrenamiento.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica.
- Capacidades especiales: ninguna documentada más allá del análisis de representaciones.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar el crosscoder para descomponer las activaciones de un modelo de 410M y estudiar qué features se activan ante distintos estímulos, comparando con la literatura de sparse autoencoders.
- Análisis de dinámica de entrenamiento: cargar el artefacto junto con checkpoints intermedios del modelo base para medir cómo cambia la estructura de features entre etapas de entrenamiento.
- Comparación de representaciones entre modelos: emplear el crosscoder para identificar features compartidas y específicas entre dos modelos del mismo tamaño, útil para estudiar transferencia o divergencia representacional.
- Auditoría de sesgos internos: analizar qué features del diccionario se correlacionan con atributos sensibles en el dataset de activaciones, como paso previo a estudios de sesgo.
- Reproducción de experimentos: servir como referencia para replicar pipelines de entrenamiento de crosscoders sobre modelos pequeños, dado que el repositorio incluye pesos y referencia al dataset.
- Docencia y formación: material práctico para cursos de interpretabilidad que quieran trabajar con artefactos reales de crosscoders en modelos de escala manejable.
- Base para experimentos de edición de modelos: las features identificadas pueden informar técnicas de steering o ablación, aunque el artefacto por sí solo no implementa estas funciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 1,2 GB, por lo que la carga de los pesos requiere al menos esa cantidad de memoria más overhead.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería poder cargar el artefacto, dado su tamaño; no se especifican requisitos oficiales.
- Cabe en GPU de consumo: probablemente sí en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no está confirmado.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo. El uso esperado es mediante scripts de Python (PyTorch) que carguen los pesos y apliquen el crosscoder sobre activaciones.
- Latencia y throughput: no disponibles; dependen del modelo base sobre el que se aplique y del tamaño del diccionario.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| graft-ginkgo-410m-skew | Crosscoder / SAE | no disponible | no aplica | other (gated) | Hugging Face, acceso restringido |
| Alternativas públicas de SAE para modelos pequeños | Sparse autoencoders | no disponible | no aplica | variable | no disponible en la información proporcionada |
| Alternativas de crosscoders publicadas | Crosscoders | no disponible | no aplica | variable | no disponible en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con artefactos similares.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; usarlo como tal produciría resultados erróneos.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la auditoría independiente.
- Licencia "other": no se especifican los términos exactos de uso comercial; es imprescindible revisar las condiciones antes de cualquier aplicación profesional.
- Documentación escasa: no hay model card detallada, lo que dificulta conocer el modelo base, el dataset de activaciones y los hiperparámetros de entrenamiento.
- Riesgo de interpretación errónea: las features de un crosscoder no son necesariamente monossemánticas ni causalmente relevantes; cualquier conclusión sobre el modelo base debe validarse con experimentos adicionales.
- Sesgos: al heredar las activaciones del modelo base, el crosscoder puede reflejar los sesgos de este; no se documentan análisis de sesgo.
- Idiomas: no aplica, pero el dataset subyacente podría estar sesgado hacia el inglés si el modelo base lo está.
- Sin garantías de mantenimiento: el repositorio tiene 0 descargas y 0 likes, y no se indica soporte activo.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-ginkgo-410m-skew
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
