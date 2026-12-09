# hollowvector/e5-small-retrieval-baseline

## Resumen

e5-small-retrieval-baseline es un repositorio alojado en Hugging Face por el usuario hollowvector que se presenta como una referencia de comparación para embeddings asimétricos de consulta y pasaje. Según su propia model card, se trata de un *fixture* ficticio: no se ha entrenado ni publicado ningún modelo derivado, y el checkpoint real al que apunta es intfloat/e5-small-v2, cuyo propietario y condiciones de uso son los del publicador original. Por tanto, no debe evaluarse como un modelo independiente, sino como un marcador de posición en torno al modelo base.

El modelo base, e5-small-v2, es un encoder de la familia E5 (EmbEddings from bidirEctional Encoder rEpresentations) desarrollado por intfloat, pensado para recuperación densa de texto mediante similitud coseno entre embeddings de consulta y de documento. La variante small de la segunda generación se caracteriza por su reducido tamaño y su entrenamiento con pares débiles y conjuntos filtrados, lo que la hace adecuada para despliegues con recursos limitados.

La relevancia de esta ficha es acotada: el repositorio no aporta pesos propios, métricas ni artefactos verificables. Cualquier evaluación de rendimiento, licencia o idiomas debe remitirse al modelo upstream intfloat/e5-small-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en el repositorio (el modelo base e5-small-v2 es un transformer encoder tipo BERT small) |
| Parametros totales | no disponible en el repositorio (el modelo base e5-small-v2 ronda los 33 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base e5-small-v2 admite 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repositorio; remitirse a la licencia del modelo upstream intfloat/e5-small-v2 |
| Formato de pesos | no disponible (no se publican pesos derivados) |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura ni proceso de entrenamiento propios. La model card indica explícitamente que es un *fixture* ficticio y que no se entrenó ni publicó ningún modelo derivado. La referencia técnica es el modelo base intfloat/e5-small-v2, un encoder bidireccional de la familia E5 orientado a embeddings de recuperación, entrenado por su publicador original con datos y procedimientos que este repositorio no detalla.

No hay información sobre número de tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones técnicas atribuibles a este repositorio. Cualquier dato de este tipo debe consultarse en la documentación de intfloat/e5-small-v2.

## Capacidades

- No se documentan capacidades propias en el repositorio.
- Por herencia del modelo base, la funcionalidad esperada sería la generación de embeddings de texto para recuperación densa (consultas y pasajes), no la generación de texto libre.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles en el repositorio; dependen del modelo upstream.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Búsqueda semántica en documentación interna: se usarían los embeddings del modelo base para indexar pasajes y recuperar los más similares a una consulta, aprovechando el paradigma asimétrico consulta-pasaje que menciona la model card.
- Duplicados y near-duplicates: comparar embeddings de fragmentos de texto para detectar contenido redundante en corpus grandes.
- Clasificación ligera por similitud: asignar etiquetas comparando la representación de un texto con prototipos de cada clase.
- Filtrado previo en pipelines RAG: usar el encoder small como primera etapa de recuperación antes de un reranker más costoso.
- Agrupamiento de tickets o reseñas: agrupar textos por similitud semántica en tareas de análisis de voz del cliente.
- Evaluación comparativa de embeddings: servir como referencia de línea base al contrastar otros modelos de recuperación sobre el mismo corpus.

En todos los casos, el uso práctico recae sobre el modelo upstream; este repositorio no aporta artefactos ejecutables propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio; para el modelo base e5-small-v2 (unos 33 millones de parámetros) el requisito es del orden de cientos de MB en fp32 y menos aún en cuantización de 8 bits.
- GPU recomendadas: no disponibles; por el tamaño del modelo base, cualquier GPU consumer moderna sería suficiente.
- ¿Cabe en GPU consumer? Sí para el modelo base, según su tamaño; el repositorio no publica pesos que permitan verificarlo.
- Opciones de despliegue: no documentadas en el repositorio; para el modelo base serían aplicables librerías de embeddings como sentence-transformers, así como servidores de inferencia compatibles con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: el repositorio no publica pesos ni métricas propias, por lo que no procede una comparación directa. La referencia natural es el modelo base intfloat/e5-small-v2, cuyas comparativas oficiales deben consultarse en su propia model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hollowvector/e5-small-retrieval-baseline | no disponible (sin pesos propios) | no disponible | no disponible | repositorio fixture |
| intfloat/e5-small-v2 | ~33 M (según publicador) | 512 tokens (según publicador) | según publicador | Hugging Face |
| Alternativas de la familia E5 | no disponible en esta busqueda | no disponible | según publicador | Hugging Face |

## Limitaciones y advertencias

- El repositorio es un *fixture* ficticio: no contiene un modelo entrenado ni pesos derivados publicados.
- No debe citarse como un modelo independiente en evaluaciones ni en producción.
- La licencia no está declarada en el repositorio; el uso comercial queda sujeto a las condiciones del modelo upstream intfloat/e5-small-v2.
- No hay información sobre sesgos, riesgo de alucinación o cobertura idiomática atribuible a este repositorio.
- Cualquier decisión de despliegue debe basarse en la model card y los artefactos del publicador original, no en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hollowvector/e5-small-retrieval-baseline
- Modelo base: https://huggingface.co/intfloat/e5-small-v2
- Archivos del modelo upstream: https://huggingface.co/intfloat/e5-small-v2/tree/main
