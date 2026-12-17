# namuguru/graft-400m-full

## Resumen

`graft-400m-full` es un artefacto de investigación publicado por el usuario namuguru en Hugging Face, etiquetado como crosscoder y sparse-autoencoder dentro del ámbito de la interpretabilidad y la dinámica de entrenamiento. No se trata de un modelo de lenguaje generativo al uso, sino de un componente auxiliar (un crosscoder, es decir, un sparse autoencoder entrenado sobre las activaciones de varios modelos o checkpoints) orientado a descomponer representaciones internas y comparar cómo evolucionan durante el entrenamiento.

El repositorio ocupa 1,5 GB y se asocia al dataset `namuguru/canopy-crosscoder`, lo que sugiere que fue entrenado sobre activaciones derivadas de ese conjunto. La nomenclatura "400m" apunta a un tamaño de aproximadamente 400 millones de parámetros, coherente con el peso del repositorio, aunque no se detalla si se refiere al crosscoder en sí o al modelo base cuyas activaciones se analizan.

Su relevancia es acotada pero específica: los crosscoders permiten comparar features entre modelos o entre etapas de entrenamiento, lo que resulta útil para estudiar dinámicas de aprendizaje, transferencia de representaciones y monitoreo de seguridad. El acceso está restringido (gated) y la licencia figura como "other", por lo que su uso requiere aceptar condiciones en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre activaciones); detalles internos no disponibles |
| Parámetros totales | Aproximadamente 400 millones (según el nombre del repositorio); cifra exacta no disponible |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | No disponible (el repositorio ocupa 1,5 GB; formato concreto no especificado) |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un crosscoder y un sparse autoencoder, dos técnicas habituales en interpretabilidad mecanicista. Un sparse autoencoder aprende un diccionario disperso de features a partir de activaciones de un modelo, mientras que un crosscoder extiende esa idea para descomponer simultáneamente activaciones de dos o más modelos (o checkpoints) en features compartidas y específicas.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset `namuguru/canopy-crosscoder`, la función de pérdida, el ratio de dispersión (L1 o similar), ni si se aplicaron técnicas de regularización o annealing. Tampoco consta información sobre el modelo o modelos base cuyas activaciones se utilizaron. Cualquier afirmación adicional sobre el proceso de entrenamiento sería especulativa y no se incluye.

## Capacidades

- Extracción y descomposición de features dispersas a partir de activaciones de modelos, orientada a análisis de interpretabilidad.
- Comparación de representaciones entre modelos o entre etapas de entrenamiento (propósito habitual de un crosscoder).
- Análisis de dinámicas de entrenamiento, según las etiquetas del repositorio (`training-dynamics`).
- No es un modelo generativo: no produce texto, código ni respuestas.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento.
- Capacidades multilingües: no disponibles (no aplica a este tipo de artefacto).

## Casos de uso

- Estudio de dinámicas de entrenamiento: usar el crosscoder para comparar activaciones de un modelo en distintos checkpoints y detectar qué features emergen, persisten o desaparecen durante el entrenamiento.
- Comparación entre modelos: aplicar el crosscoder a las activaciones de dos modelos de tamaño similar para identificar features compartidas y específicas, útil en estudios de transferencia de representaciones.
- Auditoría de seguridad: analizar features asociadas a comportamientos indeseados (toxicidad, sesgo, refusal) para localizar direcciones latentes y evaluar si son consistentes entre modelos.
- Investigación en interpretabilidad mecanicista: servir como componente en pipelines de análisis de circuitos y features, junto con herramientas como SAELens o similares, siempre que el formato de pesos sea compatible (no confirmado).
- Docencia y reproducción de experimentos: emplear el artefacto como ejemplo reproducible de entrenamiento de crosscoders sobre un dataset público concreto (`canopy-crosscoder`).
- Base para experimentos de edición de activaciones: las direcciones aprendidas pueden emplearse en pruebas de steering o ablación, aunque el acceso restringido y la falta de documentación limitan su uso directo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un artefacto de ~400 millones de parámetros en precisión completa (fp32) ocuparía aproximadamente 1,6 GB, y en bf16/fp16 alrededor de 0,8 GB, pero no se confirma el formato ni la precisión de los pesos.
- GPU recomendadas: no disponible. Por el tamaño, cualquier GPU consumer con al menos 4-8 GB de VRAM debería poder cargar los pesos, siempre que el formato sea compatible con las herramientas disponibles.
- Cabe en GPU consumer: probablemente sí, en tarjetas como RTX 3060, RTX 4070 o superiores, aunque no está confirmado.
- Opciones de despliegue: no disponibles. No se especifica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo generativo, estas herramientas probablemente no apliquen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con otros crosscoders o sparse autoencoders publicados. Como referencia cualitativa, existen artefactos similares en la literatura (por ejemplo, crosscoders de Anthropic o SAEs de OpenAI y EleutherAI), pero no se dispone de datos comparativos verificables en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| graft-400m-full | ~400 M (según nombre) | No aplica | Other (gated) | Hugging Face, acceso restringido |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no incluye model card detallada ni documentación sobre el entrenamiento, lo que dificulta evaluar su calidad y reproducibilidad.
- El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- La licencia "other" no especifica si se permite uso comercial; debe revisarse el texto completo de la licencia antes de cualquier uso en producción.
- Al ser un artefacto de interpretabilidad y no un modelo generativo, no debe emplearse para tareas de generación, razonamiento o atención al cliente.
- No se conocen sesgos ni riesgos de alucinación asociados, pero tampoco se han publicado evaluaciones que los descarten.
- La ausencia de información sobre el modelo base y el dataset limita la interpretación de los resultados que se obtengan con el crosscoder.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-400m-full
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
