# alinalabaz/microduck-tug-rating-v182

## Resumen

`microduck-tug-rating-v182` es una política neuronal para el entorno de simulación Microduck Arena, concretamente para la prueba Tug of War (tirar de la cuerda), desarrollada por el usuario de Hugging Face alinalabaz. No es un modelo de lenguaje: es una política de control para robótica simulada, exportada en formato ONNX y publicada bajo la librería `microduck`, con pipeline `robotics`.

El modelo es un remix construido a partir de decenas de políticas base de otros autores (jrubiosainz, rumezhak, DenRakEiw) mediante fusión de pesos (`base_model_relation: merge`) y búsqueda local. La model card indica explícitamente que es solo para simulación y que no es un controlador para un robot real. Su relevancia es acotada: sirve como entrada en la Microduck Arena, un espacio de competición donde se enfrentan políticas de control.

El rendimiento declarado en la model card es una puntuación de rating de 169,724665 cm, ligeramente superior a la de sus predecesoras (`tug-rating-v181` con 169,724563 y el remix de jrubiosainz con 169,724663). El repositorio tiene un tamaño de 0,0 GB y cero descargas y cero likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para robótica simulada, sin detalles de capas) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (según la etiqueta `onnx`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, dimensiones, tipo de capa). La model card indica que la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v181`, y que en los combates de copa se comporta exactamente igual que esa versión. La parte propia de este remix son los cinco combates de rating, que parten de los combates publicados por jrubiosainz y se han mejorado por turnos mediante búsqueda local del autor y de DenRakEiw.

El entrenamiento descrito es de tipo reinforcement learning aplicado a un campo de copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak. No se especifican hiperparámetros, número de pasos, función de recompensa ni composición de datos de entrenamiento.

## Capacidades

- Control de una política neuronal en el entorno simulado Microduck Arena, prueba Tug of War.
- Participación en combates de rating y de copa dentro de la arena.
- Comportamiento equivalente a `tug-rating-v181` en combates de copa (misma red subyacente).
- Mejora marginal en la puntuación de rating respecto a versiones anteriores (del orden de 0,0001 a 0,0005 cm según la model card).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No está destinado a controlar un robot físico.

## Casos de uso

- Competición en la Microduck Arena: el modelo se sube al espacio de la arena (pollen-robotics/microduck-arena) para participar en la prueba Tug of War contra otras políticas publicadas.
- Evaluación comparativa de políticas de control: sirve como referencia de rating (169,724665 cm) para medir el rendimiento de nuevas políticas en el mismo entorno simulado.
- Investigación en fusión de modelos y búsqueda local: el repositorio documenta una cadena de remixes y mejoras incrementales que puede estudiarse como ejemplo de optimización iterativa de políticas.
- Reproducción de experimentos de RL en simulación: al partir de políticas publicadas por otros autores, permite reproducir la cadena de entrenamiento descrita en la model card.
- Benchmark de infraestructura de inferencia ONNX: al ser un artefacto ONNX pequeño, puede usarse para probar pipelines de despliegue de modelos ONNX en entornos de simulación.
- Docencia sobre competiciones de políticas y linaje de modelos: la lista extensa de `base_model` y la relación `merge` ilustran cómo se documenta la procedencia de un modelo derivado.

## Benchmarks y rendimiento

La model card proporciona únicamente la puntuación de rating de la arena, no benchmarks estándar de modelos de lenguaje.

| Métrica | Valor |
|---|---|
| Rating Tug of War (este modelo) | 169,724665 cm |
| Rating `tug-rating-v181` | 169,724563 cm |
| Rating `jrubiosainz/tug-r1191 search remix` | 169,724663 cm |
| Ganancia de la búsqueda local | 0,00000 a 0,0005 cm |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,0 GB y no se detalla el tamaño del artefacto ONNX).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un artefacto ONNX de tamaño reducido, es probable que quepa en cualquier GPU, pero no hay datos confirmados.
- Opciones de despliegue: inferencia mediante ONNX Runtime; la librería declarada es `microduck`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Rating Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v182` | Política ONNX (remix) | 169,724665 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v181` | Política ONNX | 169,724563 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r1191 search remix` | Política ONNX | 169,724663 cm | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX (base de la red de copa) | no disponible | no disponible | Hugging Face |

Las diferencias de rating entre las tres primeras entradas son del orden de 0,0001 cm, por lo que la ventaja de esta versión es marginal y se declara explícitamente en la model card.

## Limitaciones y advertencias

- Solo para simulación: la model card advierte que no es un controlador para un robot real.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Rendimiento muy ajustado: la mejora frente a `tug-rating-v181` y frente al remix de jrubiosainz es de milésimas de centímetro, dentro del margen de la búsqueda local declarada (0,00000 a 0,0005 cm).
- Red subyacente idéntica a `tug-rating-v181`: en combates de copa el comportamiento es exactamente el mismo, por lo que no aporta nada nuevo en ese modo.
- Linaje complejo: la lista de `base_model` está limitada a 100 entradas por el Hub y no recoge todos los pasos anteriores de la cadena de combates; la procedencia completa solo se reconstruye consultando las cards de versiones anteriores.
- Sin información sobre sesgos, alucinación, idiomas ni contexto: no aplican a este tipo de modelo, pero tampoco se documentan riesgos específicos de la política.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validación por parte de la comunidad.
- Fecha de creación y actualización en 2026-12-28, coherente con el ciclo diario de refresco de rating descrito en la card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v182
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de esa red: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Remix líder citado en la card: https://huggingface.co/jrubiosainz/microduck-tug-r1191-search-remix (referencia textual; el identificador exacto no aparece como URL en la información disponible)
- Versión anterior del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v181 (referencia textual; no aparece como URL en la información disponible)
