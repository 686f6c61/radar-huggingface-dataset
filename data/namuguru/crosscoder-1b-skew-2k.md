# namuguru/crosscoder-1b-skew-2k

## Resumen

`namuguru/crosscoder-1b-skew-2k` es un crosscoder (una variante de sparse autoencoder diseñada para comparar representaciones internas entre dos modelos) entrenado sobre el dataset `namuguru/canopy-crosscoder`. Lo publica el usuario namuguru en Hugging Face y su propósito es el análisis de dinámicas de entrenamiento e interpretabilidad mecanicista, según indican sus tags (`interpretability`, `training-dynamics`, `sparse-autoencoder`).

El repositorio ocupa 2,3 GB, lo que es coherente con un crosscoder de escala ~1B parámetros en precisión de 16 bits o con un conjunto de pesos de varios componentes (codificador, decodificador y estadísticas asociadas). El sufijo `skew-2k` sugiere una configuración con 2.000 características latentes y algún tipo de sesgo o asimetría en el reparto de activaciones entre los dos modelos comparados, aunque la model card no está disponible en la información proporcionada para confirmarlo.

La relevancia de este artefacto es acotada pero específica: no es un modelo generativo, sino una herramienta de investigación para descomponer activaciones y estudiar cómo evolucionan o divergen las representaciones entre checkpoints o entre modelos distintos. El acceso está restringido (gated) y la licencia figura como `other`, por lo que su uso requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder con codificador/decodificador compartido entre dos modelos); detalles no disponibles |
| Parametros totales | no disponible (el tamaño del repo es de 2,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base sobre el que se extraen activaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el artefacto opera sobre activaciones, no sobre texto) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (repo de 2,3 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

La información disponible solo identifica el artefacto como un crosscoder, es decir, un sparse autoencoder entrenado para reconstruir simultáneamente las activaciones de dos modelos (o de dos checkpoints del mismo modelo) con un diccionario latente compartido. Este diseño permite aislar características comunes y específicas de cada modelo, y es la base de técnicas de comparación de representaciones en interpretabilidad mecanicista.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset `namuguru/canopy-crosscoder`, la función de pérdida exacta, el uso de regularización L1, el tamaño del diccionario ni la capa o capas del modelo base sobre las que se extrajeron las activaciones. Tampoco hay información sobre si se aplicó algún proceso de ajuste fino posterior. Todo ello debe considerarse no disponible.

## Capacidades

- Extracción de características latentes dispersas a partir de activaciones internas de modelos, orientada al análisis de interpretabilidad.
- Comparación de representaciones entre dos modelos o checkpoints mediante un diccionario compartido (propósito inferido del tipo de artefacto crosscoder).
- Análisis de dinámicas de entrenamiento, según el tag `training-dynamics`.
- No es un modelo generativo: no produce texto, código ni respuestas.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües propias (opera sobre activaciones, no sobre tokens de entrada).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de divergencia entre checkpoints: entrenar o aplicar el crosscoder sobre activaciones de dos versiones de un mismo modelo para identificar qué características latentes aparecen, desaparecen o se desplazan durante el entrenamiento.
- Estudio de sesgos en representaciones: localizar direcciones latentes asociadas a conceptos sensibles y comparar su magnitud entre dos modelos, útil en auditorías de alineamiento.
- Investigación en interpretabilidad mecanicista: usar el diccionario disperso para descomponer activaciones y correlacionar características con comportamientos observables del modelo base.
- Detección de cambios por ajuste fino: comparar un modelo base con su versión instruida mediante el crosscoder para aislar las características que el ajuste modifica.
- Reproducción de experimentos de dinámicas de entrenamiento: el tag `training-dynamics` sugiere que el artefacto está pensado para replicar estudios sobre cómo se forman las representaciones a lo largo del entrenamiento.
- Docencia e investigación académica: servir como ejemplo práctico de crosscoder para cursos o laboratorios sobre sparse autoencoders y análisis de representaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo de 2,3 GB sugiere que los pesos caben en GPUs consumer de 8-16 GB, pero depende del modelo base sobre el que se apliquen las activaciones.
- GPU recomendadas: no disponible. Para el modelo base subyacente se requeriría al menos una GPU con memoria suficiente para cargarlo (posiblemente una RTX 3090/4090 o superior, sin confirmar).
- Cabe en GPU consumer: probablemente sí para los pesos del crosscoder; el cuello de botella real es el modelo base cuyas activaciones se extraen.
- Opciones de despliegue: no disponible. Al no ser un modelo generativo, no aplican vLLM, llama.cpp, Ollama ni TGI en el sentido habitual; el uso típico sería cargar los pesos con PyTorch y aplicar el codificador sobre activaciones precalculadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| namuguru/crosscoder-1b-skew-2k | Crosscoder (SAE comparativo) | no disponible | no aplica | other | Restringido |
| Alternativas públicas de crosscoders (p. ej. los publicados por Anthropic o por equipos de interpretabilidad) | Crosscoder | no disponible | no aplica | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas. Los crosscoders publicados por laboratorios de interpretabilidad existen, pero no se han proporcionado datos de comparación en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede usarse como chatbot o API de completado.
- La model card no está disponible en la información proporcionada, por lo que se desconocen detalles críticos de entrenamiento, evaluación y uso previsto.
- Licencia `other` con acceso restringido: es imprescindible revisar las condiciones en Hugging Face antes de cualquier uso, incluido el académico.
- El rendimiento del crosscoder depende críticamente del modelo base y de la capa sobre la que se entrenó; aplicarlo fuera de ese contexto puede producir resultados sin validez.
- Riesgo de interpretación errónea de características latentes: las direcciones dispersas no equivalen necesariamente a conceptos semánticos limpios.
- Sin datos de sesgos, robustez ni validación externa; no apto para decisiones automatizadas en producción.
- El tamaño del repo (2,3 GB) y la ausencia de documentación dificultan la reproducibilidad sin acceso a la model card completa.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/crosscoder-1b-skew-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
