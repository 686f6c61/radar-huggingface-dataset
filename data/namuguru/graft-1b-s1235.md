# namuguru/graft-1b-s1235

## Resumen

`namuguru/graft-1b-s1235` es un artefacto de investigación publicado por el usuario namuguru en Hugging Face, etiquetado como crosscoder y sparse-autoencoder, y asociado al dataset `namuguru/canopy-crosscoder`. Por los tags y el tamaño del repositorio (4,8 GB), no se trata de un modelo de lenguaje generativo al uso, sino de un componente de interpretabilidad mecánica: un crosscoder entrenado sobre representaciones internas de al menos un modelo de aproximadamente 1 000 millones de parámetros (el sufijo "1b" del identificador sugiere ese orden de magnitud, aunque no se documenta explícitamente). El sufijo "s1235" parece corresponder a un paso o checkpoint de entrenamiento concreto, coherente con el tag `training-dynamics`.

La relevancia de este tipo de publicaciones radica en que permiten estudiar la dinámica de entrenamiento de features dispersas y comparar representaciones entre modelos o capas. Sin embargo, la información pública disponible es mínima: la model card no está incluida en los datos proporcionados, el pipeline no está definido, los idiomas no están declarados y el acceso está restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar los pesos. Cualquier uso en producción requeriría primero revisar la licencia "other" y la documentación del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según tags del repositorio); arquitectura base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (condiciones no especificadas en la información disponible) |
| Formato de pesos | no disponible (tamaño del repo: 4,8 GB) |

## Arquitectura y entrenamiento

Los tags del repositorio indican `crosscoder`, `sparse-autoencoder`, `interpretability` y `training-dynamics`, lo que sitúa el artefacto en la familia de técnicas de interpretabilidad mecanicista: un crosscoder es un autoencoder disperso que se entrena conjuntamente sobre las activaciones de dos o más modelos (o de dos checkpoints del mismo modelo) para descomponer sus representaciones en features compartidas y específicas. El dataset asociado, `namuguru/canopy-crosscoder`, sugiere que las activaciones de entrenamiento se extrajeron de un modelo o familia denominada "canopy", aunque no se aporta información sobre el modelo base, el número de capas, la anchura del diccionario ni la función de pérdida empleada.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (poco probable en un artefacto de interpretabilidad) ni innovaciones técnicas concretas más allá de las propias del crosscoder. El identificador "s1235" apunta a un checkpoint intermedio de un proceso de entrenamiento monitorizado, pero no se especifica a qué paso o métrica corresponde.

## Capacidades

- Extracción y descomposición de features dispersas a partir de activaciones internas de modelos transformer (capacidad inferida del tag `sparse-autoencoder`).
- Análisis comparativo de representaciones entre modelos o checkpoints mediante crosscoders (capacidad inferida del tag `crosscoder`).
- Estudio de dinámica de entrenamiento: seguimiento de la evolución de features a lo largo de pasos o checkpoints (tag `training-dynamics`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo; el artefacto no parece orientado a esas tareas.
- No se documenta soporte de modo de razonamiento ni etiquetas think.

## Casos de uso

- Análisis de interpretabilidad de un modelo base: cargar el crosscoder junto con las activaciones del modelo "canopy" para identificar features interpretables y estudiar qué representaciones codifica cada capa. Es adecuado porque el artefacto está entrenado específicamente para descomponer activaciones en un diccionario disperso.
- Comparación entre checkpoints de entrenamiento: usar el crosscoder para alinear features entre dos estados del modelo y detectar qué conceptos aparecen, desaparecen o se reorganizan durante el entrenamiento, aprovechando el tag `training-dynamics` y el sufijo de paso "s1235".
- Detección de features compartidas entre modelos: en escenarios de destilación o fine-tuning, un crosscoder permite separar features heredadas del modelo original de las adquiridas durante el ajuste.
- Auditoría de sesgos y conceptos sensibles: inspeccionar el diccionario aprendido para localizar features asociadas a tópicos concretos y evaluar su presencia en distintas entradas, como paso previo a estudios de seguridad.
- Investigación académica sobre diccionarios dispersos: utilizar el artefacto como baseline reproducible (con acceso gated) para comparar métodos de entrenamiento de crosscoders frente a SAEs clásicos.
- Monitorización de estabilidad de representaciones: en pipelines de investigación que reentrenan modelos periódicamente, emplear el crosscoder para verificar que las features críticas se mantienen estables entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 4,8 GB, por lo que el checkpoint completo cabría en GPUs con al menos 8 GB de VRAM si se carga en precisión de 16 bits, aunque el formato de pesos no está confirmado.
- GPU recomendadas: no disponible. Para un artefacto de este tamaño, GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 serían suficientes en principio; GPUs de datacenter (A100, H100) solo serían necesarias si se procesan grandes lotes de activaciones.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio (4,8 GB), siempre que el formato de pesos sea compatible con los frameworks habituales.
- Opciones de despliegue: no disponible. Al no ser un modelo generativo estándar, no aplican vLLM, TGI, llama.cpp u Ollama; el uso esperado sería mediante scripts de PyTorch o librerías de interpretabilidad (por ejemplo, TransformerLens o SAELens), aunque no se confirma en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas. Como referencia cualitativa de la categoría (crosscoders y sparse autoencoders para interpretabilidad), existen artefactos públicos de proyectos como Gemma Scope o los SAEs de Anthropic, pero no se han proporcionado datos de rendimiento, tamaño ni licencia de este artefacto que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-1b-s1235 | no disponible | no disponible | no disponible | other | gated en Hugging Face |
| Alternativas de la categoría (SAEs/crosscoders públicos) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no está incluida en la información disponible; se desconoce el modelo base sobre el que se entrenó el crosscoder, lo que impide reproducir su uso sin documentación adicional.
- Licencia "other": las condiciones de uso comercial no están especificadas y deben revisarse antes de cualquier aplicación en producción.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos, lo que puede limitar la reproducibilidad y la automatización de pipelines.
- No es un modelo generativo: no debe esperarse generación de texto, razonamiento ni soporte de tool calling; cualquier uso de ese tipo sería un error de categoría.
- Riesgo de interpretación errónea de features: los diccionarios dispersos pueden contener features polisémicas o poco interpretables; sin evaluación publicada no hay garantía de calidad del diccionario.
- Sesgos: no disponible. Al no conocerse el modelo base ni el dataset de activaciones, no se pueden evaluar sesgos heredados.
- Alucinación: no aplica en el sentido habitual, pero sí existe riesgo de sobreinterpretar features como conceptos bien definidos cuando podrían ser artefactos del entrenamiento.
- Idiomas y contexto: no disponibles; no se puede asumir cobertura multilingüe ni una ventana de contexto concreta.
- El sufijo "s1235" sugiere un checkpoint intermedio; podría no corresponder al estado final del entrenamiento y su rendimiento podría ser inferior al de versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-1b-s1235
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
