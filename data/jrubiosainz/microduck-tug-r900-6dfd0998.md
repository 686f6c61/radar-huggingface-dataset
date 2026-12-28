# jrubiosainz/microduck-tug-r900-6dfd0998

## Resumen

`microduck-tug-r900-6dfd0998` es una política de control entrenada para la modalidad de Tug of War de Microduck Arena, un entorno de simulación robótica publicado por Pollen Robotics en Hugging Face Spaces. Lo desarrolla el usuario `jrubiosainz` como una "remix" que combina políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, GinDuck, alexhegit) con una búsqueda propia sobre las acciones finales de cada combate.

El modelo se distribuye en formato ONNX, se etiqueta con la librería `microduck` y el pipeline `robotics`, y su rendimiento se mide en centímetros de distancia recorrida en el entorno de simulación de Tug of War. Según la model card, la media de las cinco semillas de rating es de 169,641447 cm, obtenida a partir de políticas base y ajustes locales de acciones.

Es relevante para investigadores interesados en aprendizaje por refuerzo aplicado a control robótico simulado y en el ecosistema de "bouts" comparables de Microduck Arena. No es un controlador para robot real y el propio autor lo declara explícitamente como solo simulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal ONNX; arquitectura concreta no especificada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no lingüístico) |
| Licencia | no disponible (las fuentes combinadas declaran licencias distintas; solo `alexhegit` es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura de la red neuronal, el número de parámetros ni la composición exacta del dataset. El modelo es el resultado de un proceso de merge y ajuste sobre veinte modelos base, según la relación `merge` indicada en los metadatos, que incluyen políticas de alinalabaz (`tug-rating-v7` a `v139`), DenRakEiw (`git-pull-force-v16`, `v17`, `songkran-duck-tug14`), rumezhak (`tug-cup7-tug14-search-own`), alexhegit (`tug-rocm`) y del propio autor (`microduck-tug-cup8-a66-g66-centre`).

El procedimiento descrito consiste en partir del mejor "bout" publicado para cada semilla y aplicar una búsqueda local que modifica unas pocas acciones cerca del final del combate, conservando el cambio solo cuando la re-ejecución en el código de la Arena puntúa más alto. Las primeras 26 acciones de cada semilla no se modifican. El autor reporta cinco resultados de rating con distancias entre 169,23400 cm (semilla 2) y 170,30473 cm (semilla 4), con una media de 169,641447 cm.

## Capacidades

- Control robótico simulado en el entorno Microduck Arena, específicamente en la tarea Tug of War.
- Generación de acciones discretas por paso a partir del estado del entorno, integrable vía ONNX Runtime.
- Evaluación reproducible en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Compatible con el ecosistema de "bouts" y ratings de Microduck Arena.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, visión ni tool calling.

## Casos de uso

- Investigación en búsqueda local sobre políticas ya entrenadas: usar la metodología descrita (ajuste de unas pocas acciones finales con evaluación en el entorno) para mejorar checkpoints existentes sin reentrenar desde cero.
- Participación en torneos de Microduck Arena: publicar una política que compita en la categoría de Tug of War con una media de rating documentada de 169,641447 cm.
- Reproducción de experimentos: verificar las trazas de replay y el hash SHA-256 del policy para confirmar resultados en dos procesos Linux x86_64 independientes.
- Análisis de robustez entre semillas: comparar las cinco semillas de rating (169,23 a 170,30 cm) para estudiar la variabilidad del controlador.
- Integración en pipelines de experimentación con ONNX Runtime: desplegar la política mediante la librería `microduck` y la API de la Arena para comparar políticas en entornos simulados.
- Línea base de comparación: usarla como referencia de rendimiento para nuevas políticas de Tug of War que partan de los mismos modelos base.

## Benchmarks y rendimiento

Resultados reportados por el autor en cinco semillas de rating de Tug of War:

| Semilla | Distancia (cm) | Punto de partida | Ganancia de la búsqueda |
|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz `tug-rating-v123` (169,71912) | +0,000197 cm |
| Seed 2 | 169,23400 | alinalabaz `tug-rating-v66` (169,13251) | +0,101489 cm |
| Seed 3 | 169,62747 | alinalabaz `tug-rating-v139` (169,62747) | mismo score, 3 acciones ajustadas |
| Seed 4 | 170,30473 | alinalabaz `tug-rating-v116` (169,47455) | +0,830179 cm |
| Seed 5 | 169,32173 | alinalabaz `tug-rating-v136` (169,32173) | mismo score, 70 acciones ajustadas |
| Media | 169,641447 | — | — |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- La model card no indica requisitos de VRAM, GPU ni tamaños de cuantización; el repo ocupa 0,0 GB según los metadatos.
- Al distribuirse en ONNX y ejecutarse en el runner de la Arena con numpy, MuJoCo y ONNX Runtime, es plausible su ejecución en CPU, pero no se documenta en la información proporcionada.
- No se especifican opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.
- No se conocen latencias ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (media rating) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r900-6dfd0998` | no disponible | no disponible | 169,641447 cm | no disponible | Hugging Face, ONNX |
| `alinalabaz/microduck-tug-r123` | no disponible | no disponible | 169,71912 cm (semilla 1) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v116` | no disponible | no disponible | 169,47455 cm (semilla 4) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación se limita a las distancias reportadas en la model card para las semillas de rating; no hay datos de parámetros, contexto ni licencia de los modelos base en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor declara explícitamente que no es un controlador para robot real.
- Licencias ambiguas: las fuentes combinan numerosas políticas cuyas licencias no están declaradas; solo `alexhegit` es Apache-2.0. El autor indica que no se relicencia ninguna obra y que no consultó a los autores originales antes de publicar.
- Sesgo hacia combates de rating: las ganancias son pequeñas (hasta +0,83 cm) y en dos semillas el score no cambia; la mejora se concentra en las acciones finales y no en el comportamiento general.
- Reproducibilidad dependiente del entorno: los resultados se verifican con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) en el runner 5 de la Arena.
- Sin métricas de generalización: no hay evidencia publicada sobre el rendimiento en otras tareas o configuraciones distintas de las cinco semillas de rating.
- Uso comercial restringido en la práctica por la incertidumbre de las licencias de las fuentes combinadas.

## Enlaces

- https://huggingface.co/jrubiosainz/microduck-tug-r900-6dfd0998
- https://huggingface.co/spaces/pollen-robotics/microduck-arena
- https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- https://huggingface.co/alinalabaz/microduck-tug-rating-v139
- https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- https://huggingface.co/alinalabaz/microduck-tug-rating-v136
- https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
