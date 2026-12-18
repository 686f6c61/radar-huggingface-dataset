# namuguru/graft-1b-6k

## Resumen

`namuguru/graft-1b-6k` es un artefacto publicado en Hugging Face por el usuario `namuguru` bajo la etiqueta de crosscoder y sparse autoencoder (SAE), orientado a interpretabilidad y dinámica de entrenamiento. No es un modelo de lenguaje generativo al uso, sino una representación dispersa entrenada sobre activaciones de un modelo base (presumiblemente de escala 1B, a juzgar por el nombre) con un presupuesto de entrenamiento de 6k pasos o 6k características, dato que no se puede confirmar con la información disponible.

El repositorio ocupa 3,5 GB y está asociado al dataset `namuguru/canopy-crosscoder`, lo que sugiere que el crosscoder se entrenó sobre activaciones extraídas de un corpus propio. La relevancia actual radica en que los crosscoders y SAEs son herramientas estándar para descomponer representaciones internas de transformers en características interpretables, comparar modelos entre sí y monitorizar dinámicas de entrenamiento.

La información pública es muy limitada: no hay pipeline declarado, no se listan idiomas soportados y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de la descarga. La licencia figura como "other", sin detalle de los términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (SAE) sobre activaciones de un transformer; arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (artefacto de interpretabilidad, no un modelo de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other (términos no detallados; acceso gated) |
| Formato de pesos | no disponible (repo de 3,5 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

Por las etiquetas (`crosscoder`, `sparse-autoencoder`, `interpretability`, `training-dynamics`) y el dataset asociado (`namuguru/canopy-crosscoder`), el artefacto corresponde a un crosscoder: una variante de sparse autoencoder que aprende un diccionario compartido de características a partir de activaciones de dos o más modelos o checkpoints, permitiendo alinear y comparar representaciones internas. El sufijo `1b` sugiere que las activaciones provienen de un modelo de aproximadamente 1.000 millones de parámetros, y `6k` podría referirse a 6.000 características del diccionario o a 6.000 pasos de entrenamiento; ninguno de los dos extremos está confirmado en la información disponible.

No se han publicado detalles sobre el número de tokens de activaciones utilizadas, la composición del dataset de entrenamiento, la función de pérdida (típicamente reconstrucción MSE más penalización L1 de dispersión), la tasa de expansión del diccionario ni si hubo ajuste fino posterior. Tampoco se documenta qué modelo o modelos base se usaron para extraer las activaciones.

## Capacidades

- Extracción de características dispersas e interpretables a partir de activaciones internas de un transformer.
- Análisis comparativo de representaciones entre checkpoints o modelos (función propia de un crosscoder).
- Estudio de dinámicas de entrenamiento mediante el seguimiento de características a lo largo del entrenamiento.
- No es un modelo generativo: no produce texto, código ni respuestas.
- No se documenta soporte de tool calling, agentes, visión, audio ni capacidades multilingües.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Interpretabilidad mecanística: descomponer las activaciones de un modelo de ~1B en características monossemánticas para identificar circuitos y neuronas responsables de comportamientos concretos.
- Comparación entre checkpoints: usar el crosscoder para alinear características entre dos versiones del mismo modelo y detectar qué representaciones emergen o desaparecen durante el entrenamiento.
- Monitorización de dinámicas de entrenamiento: rastrear la evolución de características específicas (por ejemplo, de código o de idioma) a lo largo de los pasos de entrenamiento para diagnosticar inestabilidades.
- Auditoría de sesgos: localizar características asociadas a tópicos sensibles y medir su activación en distintos corpus para evaluar sesgos representacionales.
- Detección de características de seguridad: identificar direcciones internas correlacionadas con contenido dañino o con rechazo, útiles para construir clasificadores o mecanismos de intervención.
- Investigación académica reproducible: servir como punto de partida para experimentos de sparse dictionary learning sobre modelos de escala 1B, siempre que se acepten las condiciones de acceso gated.
- Análisis de transferencia entre modelos: en su variante crosscoder, estudiar qué características son compartidas entre dos modelos distintos y cuáles son idiosincrásicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 3,5 GB, por lo que la carga completa del diccionario requeriría al menos ~4 GB de VRAM en FP16, aunque el dato no está confirmado.
- GPU recomendadas: no disponibles. Por el tamaño del artefacto, cabría en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 si el formato de pesos lo permite; sin confirmar.
- Cabe en GPU consumer: probablemente sí, dado el tamaño de 3,5 GB, pero no hay documentación que lo confirme.
- Opciones de despliegue: no disponibles. Al no ser un modelo generativo, no aplican vLLM, llama.cpp, Ollama ni TGI en su uso habitual; el consumo sería mediante scripts de análisis propios.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas (por ejemplo, SAEs públicos de otros proyectos de interpretabilidad). Los datos de parámetros, contexto, rendimiento y disponibilidad de este artefacto no están publicados, por lo que cualquier comparación cuantitativa sería especulativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-1b-6k | no disponible | no disponible | no disponible | other | gated |
| Alternativas SAE/crosscoder públicas | no disponible | no aplica | no disponible | variable | variable |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia "other" sin texto visible: no se puede confirmar si el uso comercial está permitido; conviene revisar los términos antes de cualquier uso en producción.
- Ausencia total de model card detallada: no hay información sobre arquitectura exacta, datos de entrenamiento, métricas de reconstrucción ni evaluación de interpretabilidad.
- Riesgo de interpretación errónea: las características de un SAE o crosscoder no son necesariamente monossemánticas ni causalmente relevantes; su análisis requiere validación empírica adicional.
- Sin pipeline declarado: no se puede invocar mediante la API de inferencia de Hugging Face.
- Idiomas no especificados: no se puede asumir cobertura multilingüe del modelo base subyacente.
- El nombre del repositorio sugiere un modelo base de ~1B, pero no se confirma cuál ni su procedencia.
- No apto para tareas generativas: no debe emplearse como sustituto de un LLM en aplicaciones de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-1b-6k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
