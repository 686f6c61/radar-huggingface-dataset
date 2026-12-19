# namuguru/graft-ginkgo-410m-skew-2k

## Resumen

`namuguru/graft-ginkgo-410m-skew-2k` es un artefacto de investigación publicado por el usuario `namuguru` en Hugging Face, etiquetado como *crosscoder* y *sparse-autoencoder* con fines de interpretabilidad y estudio de dinámicas de entrenamiento. No se trata de un modelo de lenguaje generativo, sino de un componente auxiliar (un crosscoder entrenado sobre representaciones internas de un modelo base de aproximadamente 410M de parámetros, a juzgar por el identificador) que permite analizar cómo evolucionan las características aprendidas durante el entrenamiento.

El repositorio ocupa 0,6 GB y está asociado al dataset `namuguru/canopy-crosscoder`. La información pública disponible es mínima: no se declaran idiomas, pipeline, parámetros ni contexto, y el acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. Su relevancia es acotada al ámbito de la interpretabilidad mecanicista y la monitorización de entrenamiento, no al despliegue de aplicaciones de IA generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre representaciones internas); arquitectura del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (condiciones no detalladas; acceso gated) |
| Formato de pesos | no disponible (tamano del repo: 0,6 GB) |

## Arquitectura y entrenamiento

El modelo se etiqueta como `crosscoder` y `sparse-autoencoder`, lo que indica un diccionario disperso entrenado para descomponer activaciones de una o varias capas de un transformer en características interpretables. El sufijo `410m` sugiere que el modelo base analizado ronda los 410 millones de parámetros (típico de la familia Pythia-410M), y `skew-2k` apunta a una configuración con 2.000 características y algún tipo de sesgo (*skew*) en la distribución o en el muestreo de entrenamiento. El dataset asociado, `namuguru/canopy-crosscoder`, probablemente contiene las activaciones o los datos de entrenamiento del crosscoder.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (poco probable en un crosscoder) ni innovaciones técnicas concretas más allá de las implícitas en la técnica de crosscoding. Tampoco se documenta la función de pérdida, la tasa de dispersión objetivo ni el método de normalización.

## Capacidades

- Análisis de representaciones internas: descompone activaciones de un transformer en características dispersas e interpretables.
- Estudio de dinámicas de entrenamiento: el etiquetado `training-dynamics` sugiere que el crosscoder se entrenó para comparar características entre checkpoints o entre modelos.
- Comparación entre modelos o capas: los crosscoders permiten alinear características compartidas entre distintos modelos o momentos del entrenamiento.
- No genera texto, no soporta tool calling, no tiene modo de razonamiento, no procesa visión ni audio y no ofrece capacidades multilingües.

## Casos de uso

- Investigación en interpretabilidad mecanicista: analizar qué características aprende un modelo de ~410M parámetros y cómo se organizan en su espacio de activaciones.
- Monitorización de dinámicas de entrenamiento: comparar las características extraídas en distintos checkpoints para detectar cuándo emerge una capacidad concreta.
- Auditoría de sesgos y comportamientos: identificar características asociadas a tópicos sensibles mediante inspección de los diccionarios aprendidos.
- Estudio de transferencia entre modelos: usar el crosscoder para medir cuántas características son compartidas entre dos modelos de tamaño similar.
- Docencia e investigación académica: material reproducible para cursos sobre sparse autoencoders y crosscoders, dado el tamaño manejable del repo (0,6 GB).
- Depuración de modelos base: localizar características que activen comportamientos indeseados antes de un despliegue, como paso previo a técnicas de edición o ablación.
- No es adecuado para atención al cliente, generación de código, agentes ni ninguna aplicación de inferencia generativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo pesa 0,6 GB, por lo que la inferencia del crosscoder cabría en cualquier GPU consumer con al menos 2-4 GB de VRAM, pero el coste real depende de las activaciones del modelo base que se deban capturar.
- GPU recomendadas: no disponible. Para entrenar o ejecutar el crosscoder sobre activaciones de un modelo de 410M, una RTX 3090/4090 (24 GB) es suficiente; para reproducir el pipeline completo con el modelo base, también.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del artefacto.
- Opciones de despliegue: no disponible; al no ser un modelo generativo, no aplican vLLM, llama.cpp, Ollama ni TGI. El uso típico sería mediante scripts de PyTorch o librerías de interpretabilidad (por ejemplo, `sae-lens` o `nnsight`), aunque no se confirma en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-ginkgo-410m-skew-2k | Crosscoder / SAE | no disponible | no disponible | other (gated) | Restringida |
| SAEs de Pythia-410M (p. ej. publicados por EleutherAI o comunidades de interpretabilidad) | Sparse autoencoder | no disponible | no disponible | variable (MIT/Apache en la mayoría) | Pública |
| Crosscoders de Anthropic / publicaciones académicas | Crosscoder | no disponible | no disponible | no disponible | No disponible como pesos |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa; las alternativas citadas son referencias cualitativas del ecosistema de interpretabilidad.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, y la licencia `other` no detalla si se permite uso comercial.
- Información muy escasa: no se documentan parámetros, contexto, idiomas ni formato de pesos, lo que dificulta su reproducibilidad.
- No es un modelo generativo: no debe evaluarse con benchmarks de LLM ni usarse para tareas de inferencia de texto.
- Dependencia del modelo base: la validez de las características extraídas depende del modelo sobre el que se entrenó el crosscoder, que no se especifica explícitamente.
- Riesgo de interpretaciones erróneas: las características de un SAE/crosscoder no son necesariamente causales ni exhaustivas; pueden existir características no capturadas o mezcladas.
- Sin garantías de mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto de investigación sin soporte comunitario.
- Fecha de creación futura en los metadatos (2026-12-11): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-ginkgo-410m-skew-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder (referenciado en los tags; no se ha verificado su existencia)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
