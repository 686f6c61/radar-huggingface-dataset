# alinalabaz/microduck-tug-rating-v181

## Resumen

`alinalabaz/microduck-tug-rating-v181` es una política de control entrenada por refuerzo para la prueba de Tug of War del Microduck Arena, un entorno de simulación de robótica publicado en Hugging Face Spaces por Pollen Robotics. El modelo no es un modelo de lenguaje: es un controlador neuronal que produce acciones de robot en un simulador, etiquetado con el pipeline `robotics` y la librería `microduck`, y distribuido en formato ONNX. Lo publica el usuario `alinalabaz` como entrada de la arena, con fecha de creación y actualización del 28 de diciembre de 2026.

La relevancia de esta versión concreta (v181) es que es un *remix* de una actualización diaria de ratings: los combates de rating de la semilla 4 parten ahora de `tug-r1182 search remix` de `jrubiosainz`, y se declara un rating de 169,724563 cm, ligeramente por encima del 169,724544 cm de `tug-rating-v180` del mismo autor y del 169,724557 cm de `tug-r1182 search remix`. La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v180`, de modo que en un combate de copa este fichero se comporta exactamente igual que aquel.

La ficha del autor advierte de forma explícita de que el modelo es solo de simulación y no es un controlador para un robot real. El repositorio ocupa 0,0 GB y no registra descargas ni *likes* en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy) para robótica; topología concreta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el formato distribuido es ONNX |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El autor describe el modelo como una política neuronal entrenada mediante aprendizaje por refuerzo (RL) contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por `rumezhak`. La tarjeta menciona además que la red de `tug-rating-v7` a `tug-rating-v19` corresponde a "la primera" de esas fases, aunque el texto disponible se corta en ese punto y no detalla el resto de la secuencia de entrenamiento.

La parte de rating de esta versión es un remix: sus cinco combates de rating provienen de combates publicados por `jrubiosainz` y han sido refinados alternativamente por la búsqueda local del autor y por la de `DenRakEiw`, cada uno partiendo de las grabaciones publicadas del otro. La ganancia declarada de la búsqueda propia sobre la fuente está en el rango de 0,00000 a 0,0005 cm. No se documenta el número de tokens, la composición de datos, ni el uso de RLHF o DPO, que no aplican a este tipo de política. La relación con los modelos base es `merge`, con más de un centenar de repositorios listados en el campo `base_model`, limitado a 100 entradas por la propia plataforma.

## Capacidades

- Control de política para la tarea Tug of War en el Microduck Arena (simulación).
- Participación en combates de rating y de copa dentro de la arena, con el mismo comportamiento que `tug-rating-v180` en combate de copa.
- Ejecución en formato ONNX, apto para inferencia ligera y portátil.
- Herencia de linaje de múltiples políticas base y *merges* de `jrubiosainz`, `rumezhak` y `DenRakEiw`.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de *tool calling*, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación en el Microduck Arena: el modelo se inscribe como entrada en el Space `pollen-robotics/microduck-arena` para medir su rating en la prueba de Tug of War frente a otras políticas.
- Investigación en RL aplicado a robótica simulada: sirve como punto de partida reproducible (pesos ONNX) para estudiar el efecto de fusiones y búsqueda local sobre una política ya entrenada.
- Experimentos de *policy merging*: su campo `base_model` y su relación `merge` permiten reproducir y auditar cómo se combinan linajes de políticas sin reentrenar desde cero.
- *Benchmarking* de búsqueda local: la ganancia declarada de 0,00000 a 0,0005 cm por combate permite comparar métodos de optimización sobre una política dada.
- Docencia en sistemas de control y RL: el entorno simulado y el formato ONNX facilitan demostraciones reproducibles sin hardware.
- Pruebas de compatibilidad de la librería `microduck`: validar carga de pesos ONNX y ejecución de políticas en un entorno estandarizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica declarada es el rating de la prueba, que se muestra a continuación:

| Metrica | Valor |
|---|---|
| Rating tug-rating-v181 | 169,724563 cm |
| Rating tug-rating-v180 (mismo autor) | 169,724544 cm |
| Rating tug-r1182 search remix (jrubiosainz) | 169,724557 cm |
| Ganancia de busqueda local por combate | 0,00000 a 0,0005 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y no se detallan pesos ni parámetros.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue: al distribuirse en ONNX, puede ejecutarse con runtime de ONNX (por ejemplo, `onnxruntime`) y dentro de la librería `microduck`; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (rating) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-tug-rating-v181 | No disponible | No disponible | 169,724563 cm | No disponible | Hugging Face, ONNX |
| microduck-tug-rating-v180 | No disponible | No disponible | 169,724544 cm | No disponible | Hugging Face |
| jrubiosainz/microduck-tug-r1182 search remix | No disponible | No disponible | 169,724557 cm | No disponible | Hugging Face |

Las cifras de rating se extraen del texto de la propia tarjeta; el resto de atributos no se especifica para ninguno de los tres.

## Limitaciones y advertencias

- El propio autor la califica como "simulation only" y "not a controller for a real robot": no debe emplearse en hardware físico.
- Licencia no disponible: no se autoriza explícitamente el uso comercial.
- Idiomas no disponibles; el modelo no procesa lenguaje.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no aplica en sentido literal, pero el comportamiento se limita al dominio del simulador.
- En combate de copa se comporta igual que `tug-rating-v180`, por lo que la diferencia de rating entre ambas es marginal (0,000019 cm).
- El campo `base_model` está truncado a 100 entradas por límite de la plataforma, de modo que el linaje completo no queda recogido en esta tarjeta.
- Repositorio con 0 descargas y 0 *likes* en el momento de la consulta; no hay evidencia pública de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v181
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
