# jrubiosainz/microduck-tug-r1282-178cc43f

## Resumen

`jrubiosainz/microduck-tug-r1282-178cc43f` es una política de control para robótica entrenada para la competición Tug of War de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics (MuJoCo). El modelo es una entrada de la arena, no un controlador para un robot físico, tal y como advierte explícitamente su model card. Pertenece a la familia de políticas "microduck" y se distribuye en formato ONNX con la librería `microduck` como interfaz.

Se trata de un remix construido mediante fusión de pesos (`base_model_relation: merge`) a partir de veinte políticas publicadas por distintos autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Sobre esa base, el autor aplica una búsqueda local que modifica unas pocas acciones al final de cada bout y conserva el cambio solo si la re-evaluación con el código de la Arena mejora la puntuación. El resultado son cinco bouts de rating con una media de 169,727719 cm.

Es relevante porque ejemplifica la dinámica colaborativa y competitiva de las arenas de políticas robóticas: modelos pequeños, entrenados por la comunidad, con protocolos de verificación reproducibles (replays en dos procesos Linux independientes) y una trazabilidad exhaustiva de la cadena de ascendencias de cada blend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para simulación robótica (detalles de red no disponibles); formato ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible (los componentes base no declaran licencia salvo alexhegit, Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura concreta de la red no se detalla en la información proporcionada. Se sabe que la política opera en el simulador MuJoCo de la Microduck Arena, con entradas observadas por el entorno de competición (estado del duelo de "tug of war") y salidas de acciones discretas o continuas ejecutadas por el agente simulado. El runner de evidencia opera con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre Linux x86_64.

El entrenamiento no es de un modelo único, sino una fusión iterativa de veinte políticas base (`merge`). Sobre la política fusionada se ejecuta una búsqueda local que altera únicamente las acciones finales de cada bout: las primeras 26 acciones de cada bout se mantienen intactas. Cada modificación propuesta se re-ejecuta con el código de la Arena y se acepta solo si mejora la puntuación (en centímetros). El SHA-256 de la política resultante es `178cc43f067e01399ba59e7f94fbd51c0162f84804dfb99a78680fe05aa9ecce`. La reproducibilidad se valida con dos procesos Linux x86_64 separados que obtuvieron los mismos cinco resultados y la misma traza (archivo `x86-replay-receipt.json`).

## Capacidades

- Control de políticas para el duelo "Tug of War" de la Microduck Arena en simulación MuJoCo.
- Ejecución de bouts de rating en cinco semillas con resultados de 169,71931 / 169,23400 / 170,02021 / 170,34323 / 169,32185 cm (media 169,727719 cm).
- Mejora local de acciones finales sobre políticas publicadas (~0,000197 cm en seed 1; ~0,031334 cm en seed 4 respecto a sus fuentes).
- Integración con la librería `microduck` (pipeline `robotics`) y exportación a ONNX.
- Trazabilidad completa de la cadena de modelos base y revisión exacta de cada fuente en `NOTICE`.
- Verificación reproducible de inferencia en ONNX Runtime 1.24.4 con MuJoCo 3.10.0.
- No aplica: generación de texto, razonamiento simbólico, tool calling, agentes multi-paso, multilingüismo ni capacidades multimodales.

## Casos de uso

- Competición en la Microduck Arena: el modelo se despliega como entrada de la Tug of War y se evalúa con el runner oficial de la Arena; su puntuación media de 169,73 cm permite posicionarlo frente a otras políticas publicadas.
- Investigación en fusión de políticas (policy merging): sirve como caso de estudio de cómo combinar veinte checkpoints y aplicar búsqueda local sobre acciones finales para ganar décimas de centímetro sin reentrenar.
- Validación de reproducibilidad en pipelines de evaluación: `x86-replay-receipt.json` proporciona un patrón de verificación en dos procesos Linux para comparar resultados de ONNX Runtime sobre MuJoCo.
- Benchmarking de inferencia ONNX en robótica simulada: al ejecutarse con ONNX Runtime 1.24.4 y MuJoCo 3.10.0, se puede medir latencia y estabilidad de ejecución de una política en CPU sin necesidad de GPU.
- Base para nuevas búsquedas locales: otros autores pueden partir de este checkpoint y aplicar su propia búsqueda de acciones sobre las primeras 26 o sobre las finales, extendiendo la cadena de mejoras.
- Estudio de licencias y atribución en modelos comunitarios: el repositorio documenta en `NOTICE` las revisiones exactas de cada fuente y una licencia explícita (Apache-2.0 solo para alexhegit), útil como caso práctico de cumplimiento en modelos derivados.
- Análisis de cadenas de ascendencia en juegos simulados: el grafo de `base_model` con veinte políticas base permite estudiar cómo evolucionan las políticas en un ecosistema comunitario de arena.

## Benchmarks y rendimiento

Los únicos resultados aportados son los bouts de rating en las cinco semillas, comparados con sus fuentes:

| Rating bout | Resultado (cm) | Fuente base | Mejora de la búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz/`tug-rating-v123` (169,71912) | +0,000197 |
| Seed 2 | 169,23400 | jrubiosainz/`tug-r806-21fea38e` (169,23400) | sin cambio |
| Seed 3 | 170,02021 | alinalabaz/`tug-rating-v192` (170,02021) | sin cambio |
| Seed 4 | 170,34323 | alinalabaz/`tug-rating-v157` (170,31189) | +0,031334 |
| Seed 5 | 169,32185 | alinalabaz/`tug-rating-v187` (169,32185) | sin cambio |
| Media | 169,727719 | — | — |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a una política de control robótico.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es una política pequeña en ONNX y se ha evaluado en CPU (Linux x86_64, ONNX Runtime 1.24.4).
- GPU recomendadas: no disponible; el runner de referencia no indica GPU.
- ¿Cabe en consumer GPU? Es probable que sí dada la naturaleza de políticas de arena de esta familia, pero el dato no está confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1; integración con la librería `microduck`; ejecución vía Microduck Arena.
- Latencia y throughput: no disponibles.
- Recurso adicional: dos procesos Linux x86_64 independientes fueron suficientes para reproducir los cinco bouts y la traza.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado/rol | Licencia | Disponibilidad |
|---|---|---|---|---|
| jrubiosainz/microduck-tug-r1282-178cc43f (este) | Política ONNX fusionada | Media 169,727719 cm en 5 seeds | No disponible | HF, 0 descargas, 0 likes |
| alinalabaz/microduck-tug-rating-v157 | Política fuente (seed 4) | 170,31189 cm en esa seed | No disponible | HF |
| alinalabaz/microduck-tug-rating-v192 | Política fuente (seed 3) | 170,02021 cm en esa seed | No disponible | HF |
| jrubiosainz/microduck-tug-r806-21fea38e | Política fuente (seed 2) | 169,23400 cm en esa seed | No disponible | HF |
| alexhegit/microduck-tug-rocm | Política fuente | No disponible | Apache-2.0 | HF |

No hay datos públicos de benchmarks independientes para comparar más allá de los resultados de bouts publicados por cada autor.

## Limitaciones y advertencias

- Solo para simulación: la model card indica explícitamente "Not a controller for a real robot". No debe usarse en robots físicos.
- Licencia no disponible para la política resultante; las fuentes distintas de alexhegit (Apache-2.0) no declaran licencia, y el autor indica que no se relicencia ese trabajo y que no pidió permiso previo a los autores.
- Riesgo de alucinación no aplica (no es un modelo de lenguaje), pero sí existe riesgo de sobreajuste a las semillas y al entorno de la Arena: los resultados solo garantizan validez en ese simulador y configuración.
- La búsqueda local únicamente modifica acciones finales y deja intactas las primeras 26 acciones; la mejora es marginal en seed 1 (+0,000197 cm) y nula en tres de las cinco semillas.
- Los resultados dependen de versiones concretas del stack (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1); otras versiones pueden alterar las puntuaciones.
- La cadena de modelos base es profunda (20 modelos) y con licencias heterogéneas; el uso comercial requiere revisar `NOTICE` y las condiciones de cada fuente.
- Repositorio con 0 descargas y 0 likes y tamaño 0.0 GB: la disponibilidad de artefactos (pesos, receipt, NOTICE) debe verificarse antes de asumir su presencia.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1282-178cc43f
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal para bouts de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuentes de bouts de rating destacadas: https://huggingface.co/alinalabaz/microduck-tug-rating-v123, https://huggingface.co/alinalabaz/microduck-tug-rating-v157, https://huggingface.co/alinalabaz/microduck-tug-rating-v187, https://huggingface.co/alinalabaz/microduck-tug-rating-v192, https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
