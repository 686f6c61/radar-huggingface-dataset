# alinalabaz/microduck-tug-rating-v130

## Resumen
`microduck-tug-rating-v130` es un modelo de política (policy) para robótica orientado a la simulación, desarrollado por alinalabaz. Se corresponde con una entrada de la competición Tug of War de la Microduck Arena en Hugging Face Spaces, y está diseñado explícitamente para simulaciones, no para controlar robots reales.

El modelo es un remix: su red neuronal subyacente es la de su predecesor `tug-rating-v129`, pero los combates de calificación (rating bouts) parten de un remix de búsqueda de jrubiosainz (`tug-r825`). La model card indica una calificación (rating) de 169,337643 cm, una mejora marginal (en el orden de 0,00001 cm) frente a versiones anteriores.

Es relevante como ejemplo de entrenamiento por refuerzo iterativo y trabajo colaborativo mediante merges de modelos: los combates se han ido refinando alternativamente por varios autores (alinalabaz, jrubiosainz, DenRakEiw, rumezhak) partiendo de las cintas publicadas por los demás.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal para simulación; librería `microduck`) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (etiqueta `onnx` presente en los tags del repo) |

## Arquitectura y entrenamiento
No se detalla la arquitectura de red en la información proporcionada; la librería declarada es `microduck` y la etiqueta indica modelos en formato ONNX. El entrenamiento descrito se basa en aprendizaje por refuerzo (RL) contra el campo de la competición de copa ("cup7"), en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada).

La red subyacente es idéntica a la de `tug-rating-v129`, por lo que en un combate de copa se comporta exactamente igual que ese modelo. Los combates de calificación (cinco) arrancan de combates publicados por jrubiosainz y han sido refinados de forma iterativa por búsqueda local de alinalabaz y de DenRakEiw, con ganancias típicas de 0,00000 a 0,0003 cm. El modelo se declara como `merge` de más de 100 modelos base (el listado completo se conserva en los cards anteriores del autor).

## Capacidades
- Política de control para el entorno de simulación Tug of War de la Microduck Arena.
- Optimización de calificación (rating) en combates de simulación; el valor reportado es 169,337643 cm.
- Comportamiento equivalente a `tug-rating-v129` en combates de copa.
- No se documentan capacidades de generación de texto, razonamiento, código, visión ni tool calling.
- Etiqueta de pipeline `robotics`; uso exclusivo en simulación.

## Casos de uso
- Evaluación en la Microduck Arena: este modelo está pensado para participar como entrada en la competición Tug of War del Space oficial, permitiendo comparar políticas en un entorno estandarizado.
- Investigación en aprendizaje por refuerzo iterativo: sirve como ejemplo reproducible de entrenamiento en cadena a partir de políticas publicadas por otros autores (merge + búsqueda local).
- Estudio de dinámicas de merge de modelos: el card documenta explícitamente qué parte proviene de qué combinación de bases y qué ganancia aporta cada paso, útil para analizar el efecto de merges repetidos.
- Benchmarking de políticas en simulación: el rating en cm permite ordenar políticas dentro del mismo entorno de competición.
- Prototipado de pipelines de RL en robótica simulada: el formato ONNX y la librería `microduck` facilitan la integración en entornos de simulación existentes.
- Docencia sobre trabajo colaborativo open source: ilustra cómo varios autores iteran sobre los mismos pesos publicados, con trazabilidad completa en las etiquetas `base_model`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de rendimiento reportado es la calificación de la competición: 169,337643 cm, frente a 169,337630 cm de `tug-rating-v129` y 169,337631 cm de `jrubiosainz/microduck-tug-r825`.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamaño del repo es 0,0 GB según Hub, lo que sugiere un modelo muy pequeño o metadatos sin pesos visibles.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (librería `microduck`, pesos en ONNX según etiqueta).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Rating (cm) | Licencia | Formato | Relación |
|---|---|---|---|---|
| `microduck-tug-rating-v130` (este) | 169,337643 | No disponible | ONNX (etiqueta) | Sustituye a v129 |
| `alinalabaz/microduck-tug-rating-v129` | 169,337630 | No disponible | No disponible | Red idéntica, base previa |
| `jrubiosainz/microduck-tug-r825` | 169,337631 | No disponible | No disponible | Fuente de los bouts de calificación |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | No disponible | No disponible | No disponible | Punto de partida del RL de copa |

Las diferencias de rating entre las tres primeras entradas son del orden de 10⁻⁵ cm, por lo que la mejora es marginal y dentro del ruido de medición esperable.

## Limitaciones y advertencias
- Es un modelo solo para simulación: el propio autor advierte que no es un controlador para un robot real.
- Licencia no disponible: no se puede garantizar el uso comercial sin consultar al autor.
- Los datos de arquitectura, tamaño, cuantización e idiomas no están publicados.
- La mejora de rating es mínima (0,00001 cm frente a v129); el modelo es esencialmente equivalente a su predecesor en la competición de copa.
- El listado de `base_model` está truncado a 100 entradas por limitación del Hub; el linaje completo solo se conserva en cards anteriores.
- Repo de tamaño 0,0 GB y 0 descargas: la distribución de los pesos no está verificada.
- No hay garantía de que la calificación se mantenga en versiones futuras del entorno de simulación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v130
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de partida del RL de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de referencia en rating: https://huggingface.co/jrubiosainz/microduck-tug-r825
