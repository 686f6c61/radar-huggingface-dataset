# aravdhoot/jspace-distill-text-public

## Resumen

`jspace-distill-text-public` es un repositorio de datos publicado por el usuario aravdhoot en Hugging Face, no un modelo de lenguaje entrenado. Contiene el material textual de la ronda 16 de un proceso de destilación (denominado "jspace-distill") que no cabía en el repositorio privado de texto del autor: respuestas del modelo, etiquetas del juez evaluador y registros de llamadas al juez. El repositorio se organiza en torno a un conjunto de 240 preguntas de selección (referido como `alignment_240`, dentro del proyecto EMERGE) cuyo texto no puede republicarse.

El contenido está deliberadamente redactado: cualquier cadena que contuviera texto de esas 240 preguntas se sustituye por la marca `[withheld: holds b240 question text, DEVIATIONS 180]`, y cada fila se une al conjunto original mediante el campo `question_id`. Un fichero `MANIFEST.json` documenta, para cada fichero, el sha256 del original sin redactar y el número de cadenas retenidas. No hay información sobre arquitectura, parámetros, contexto ni licencia porque no se trata de pesos de un modelo.

La relevancia es acotada: sirve como material de auditoría o reproducción parcial de un pipeline de destilación y evaluación con juez automático, no como modelo desplegable. Cualquier uso requiere acceso al conjunto de preguntas original para reconstruir el contexto completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un repositorio de datos textuales) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (ficheros de texto y JSON, incluido `MANIFEST.json`) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene pesos ni código de entrenamiento, sino artefactos de datos generados durante la ronda 16 de un proceso de destilación. Los artefactos documentados son tres tipos: respuestas del modelo, etiquetas emitidas por un juez y registros de las llamadas realizadas a ese juez. La estructura relacional se apoya en `question_id` para enlazar cada fila con el conjunto de 240 preguntas de selección (`alignment_240`, proyecto EMERGE).

El diseño de privacidad es la innovación técnica destacable: se aplica una redacción selectiva de cadenas que contienen texto de las preguntas, se preserva la integridad verificable mediante hashes sha256 de los originales sin redactar en `MANIFEST.json` y se cuantifica el número de cadenas retenidas por fichero. La marca de retención incluye además la referencia "DEVIATIONS 180", presumiblemente un contador o identificador del conjunto de desviaciones asociado.

## Capacidades

- Almacenamiento de respuestas de modelo para auditoría y análisis posterior.
- Etiquetado por juez automático con trazabilidad de las llamadas realizadas al juez.
- Enlace determinista fila a fila con el conjunto de preguntas original mediante `question_id`.
- Verificación de integridad mediante hashes sha256 de los originales sin redactar.
- Cuantificación de la redacción aplicada por fichero (número de cadenas retenidas).
- No ofrece generación de texto, razonamiento, código, visión, tool calling ni ninguna capacidad de inferencia.

## Casos de uso

- Auditoría de un pipeline de destilación: revisar las respuestas del modelo y las etiquetas del juez de la ronda 16 para detectar discrepancias sistemáticas entre ambos, usando `question_id` para cruzar con el conjunto original si se dispone de acceso.
- Reproducción parcial de evaluaciones: reconstruir las métricas del juez a partir de las etiquetas publicadas y compararlas con las reportadas por el autor, siempre que se tenga el texto de las preguntas bajo acuerdo de acceso.
- Análisis de sesgo del juez: estudiar la distribución de etiquetas y los registros de llamadas para identificar patrones de sobreaprobación o infraaprobación por tipo de pregunta.
- Investigación sobre redacción de datos: usar el esquema de retención selectiva y el `MANIFEST.json` como plantilla para publicar datasets con restricciones de licencia sobre el texto fuente.
- Verificación de integridad de datasets: emplear los hashes sha256 del manifiesto para comprobar que una copia local coincide con el original sin redactar antes de su uso en producción.
- Documentación de metodología de destilación: citar la estructura de artefactos (respuestas, etiquetas, logs del juez) como referencia para diseñar pipelines propios de evaluación con juez automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: el repositorio contiene ficheros de texto y JSON, sin pesos ni código de inferencia.
- Almacenamiento: depende del tamaño total de los ficheros de texto y logs, no especificado en la información disponible; previsiblemente en el rango de megabytes a pocos gigabytes.
- Despliegue: no aplica (no hay opciones de vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no aplicables.

## Comparativa con modelos similares

No disponible: no se han identificado en la información proporcionada repositorios de datos comparables (mismo propósito de auditoría de destilación con redacción selectiva y manifiesto de hashes).

## Limitaciones y advertencias

- No es un modelo: no puede ejecutarse para inferencia ni integrarse en pipelines de generación.
- El texto de las 240 preguntas de selección está retenido; sin acceso al conjunto original, muchas filas carecen de contexto interpretable.
- La licencia no está especificada, por lo que el uso comercial queda sin autorización explícita y debe tratarse como restringido hasta confirmación del autor.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de revisión por la comunidad.
- Los identificadores `alignment_240` y "DEVIATIONS 180" remiten a un proyecto (EMERGE) cuyas condiciones de uso no se detallan en la información disponible.
- Riesgo de interpretación errónea: las etiquetas del juez reflejan el criterio de un evaluador automático, no una verdad de referencia humana verificada.
- No se especifican idiomas ni dominios de las preguntas, lo que impide evaluar la cobertura lingüística del material.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aravdhoot/jspace-distill-text-public
