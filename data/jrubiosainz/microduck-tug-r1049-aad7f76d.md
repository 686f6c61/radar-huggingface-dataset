# jrubiosainz/microduck-tug-r1049-aad7f76d

## Resumen

`jrubiosainz/microduck-tug-r1049-aad7f76d` es una política neuronal para el entorno de robótica simulada Microduck, concretamente una entrada para la competición Tug of War de la Microduck Arena. Lo publica el usuario de Hugging Face jrubiosainz como un "remix" construido por mezcla (merge) de veinte políticas previas de distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), distribuidas en formato ONNX y etiquetadas con el pipeline `robotics`.

El modelo no genera texto ni es un modelo de lenguaje: es un controlador que produce acciones motrices discretas en un simulador MuJoCo para el juego de tirar de la cuerda entre dos robots Microduck. Su relevancia es acotada al ámbito de la Microduck Arena y de la investigación en políticas para robótica simulada; el propio autor advierte explícitamente de que es solo para simulación y no sirve como controlador de un robot real.

La contribución propia declarada es una búsqueda local sobre las cinco rondas de evaluación ("rating bouts") de semillas 1 a 5, que parte del mejor resultado publicado para cada semilla y modifica unas pocas acciones cerca del final de cada ronda. La media declarada es de 169,721968 cm. No se proporcionan datos de arquitectura, número de parámetros ni tamaño de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal exportada a ONNX; red de acciones para Microduck) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (las fuentes declaran ausencia de licencia; alexhegit usa Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de la red (capas, dimensiones, tipo de red) ni sobre el procedimiento de entrenamiento de las políticas de origen. Por los metadatos se deduce que el modelo es una política de control entrenada para el simulador Microduck y combinada mediante merge con hasta veinte modelos base, entre ellos `alinalabaz/microduck-tug-rating-v123`, `jrubiosainz/microduck-tug-r806-21fea38e` y `alinalabaz/microduck-tug-rating-v159`, entre otros.

La innovación declarada por el autor no es arquitectónica sino de búsqueda: para cada una de las cinco rondas de evaluación parte del mejor resultado publicado para esa semilla, aplica una búsqueda local que cambia unas pocas acciones cerca del final de la ronda (las primeras 26 acciones de cada ronda permanecen intactas), reejecuta la ronda con el código propio de la Arena y conserva el cambio si mejora la puntuación. En las semillas 1 y 4 añade 0,000197 cm y 0,003141 cm respectivamente; en las semillas 2, 3 y 5 el resultado no cambia. Todas las rondas de copa ("cup bouts") son jugadas por otra red distinta, la de `microduck-tug-cup8-a66-g66-centre`.

## Capacidades

- Control de un agente Microduck en el juego de tirar de la cuerda (Tug of War) dentro del simulador Microduck Arena.
- Producción de acciones discretas en inferencia ONNX; el autor indica que las acciones modificadas por su búsqueda afectan al tramo final de cada ronda.
- Ejecución reproducible en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4: dos procesos independientes en el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza.
- Integración con el formato de políticas de la Microduck Arena, que evalúa cada política contra el entorno y genera una traza de la ronda.
- No dispone de generación de texto, razonamiento simbólico, código, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el ONNX se carga en el runner de la Arena y se ejecuta la ronda de Tug of War para obtener una puntuación en centímetros comparable con el resto de entradas.
- Benchmark reproducible de controladores para entrenamiento por búsqueda: la traza y el `x86-replay-receipt.json` permiten verificar que dos procesos distintos obtienen el mismo resultado en las mismas condiciones.
- Punto de partida para búsquedas locales sobre políticas existentes: la metodología de modificar solo las acciones finales de una ronda y conservar el cambio si mejora sirve como plantilla de optimización.
- Investigación comparativa sobre fusión de modelos (model merging) en robótica simulada: el modelo combina veinte políticas con relaciones `merge` declaradas, lo que permite estudiar el efecto de mezclar distintos linajes de políticas.
- Reproducción de competiciones de la Microduck Arena en entornos de laboratorio: permite replicar la evaluación del conjunto de semillas 1 a 5 sin acceder a los modelos originales, siempre que se disponga del código de la Arena y las dependencias pinneadas.
- Herramienta docente sobre reproducibilidad y trazabilidad en IA: el repositorio documenta SHA-256 de la política, versiones exactas de librerías y créditos por cada fuente usada, útil como caso práctico de auditoría de resultados.

## Benchmarks y rendimiento

El autor publica los resultados de las cinco rondas de evaluación en la Arena. No se han publicado resultados de benchmarks de terceros (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de política).

| Ronda | Resultado (cm) | Punto de partida | Cambio aportado |
|---|---|---|---|
| Semilla 1 | 169,71931 | `alinalabaz/tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Semilla 2 | 169,23400 | `jrubiosainz/tug-r806-21fea38e` (169,23400 cm) | sin cambios |
| Semilla 3 | 170,01973 | `alinalabaz/tug-rating-v159` (170,01973 cm) | sin cambios |
| Semilla 4 | 170,31503 | `alinalabaz/tug-rating-v157` (170,31189 cm) | +0,003141 cm |
| Semilla 5 | 169,32176 | `alinalabaz/tug-rating-v150` (169,32176 cm) | sin cambios |
| Media | 169,721968 | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo pequeño, pero el autor no publica el número de parámetros ni el tamaño del ONNX.
- GPU recomendadas: no disponible.
- Comprobación en GPU de consumo: no disponible; el autor solo acredita ejecuciones en CPU sobre Linux x86_64.
- Opciones de despliegue: inferencia con ONNX Runtime 1.24.4; simulación con MuJoCo 3.10.0; dependencias numéricas numpy 2.4.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas dentro de la información disponible. Las políticas de origen declaradas como `base_model` (como `alinalabaz/microduck-tug-rating-v123`, `jrubiosainz/microduck-tug-r806-21fea38e` o `alinalabaz/microduck-tug-rating-v159`) comparten el mismo entorno y metodología, pero no se dispone de sus especificaciones técnicas ni de resultados completos para construir una comparativa fiable.

| Modelo | Tipo | Resultado declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1049-aad7f76d` | Política ONNX para Microduck Tug of War | Media 169,721968 cm (5 semillas) | no disponible | Hugging Face, repo ONNX |
| `alinalabaz/microduck-tug-rating-v123` | Política para Microduck | 169,71912 cm (semilla 1, como fuente) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Política para Microduck | 169,23400 cm (semilla 2, como fuente) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v159` | Política para Microduck | 170,01973 cm (semilla 3, como fuente) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo para simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- Licencias: las fuentes de las que deriva el modelo no declaran licencia, salvo `alexhegit/microduck-tug-rocm`, que usa Apache-2.0 y cuyo texto se incluye. Ninguna de las demás fuentes se relicencia; el autor indica que no pidió permiso a los autores previos, por lo que el estado legal del modelo es incierto y podría verse afectado si algún autor presenta una objeción.
- Reproducibilidad dependiente del entorno: los resultados se han verificado solo en Linux x86_64 con unas versiones exactas de numpy, MuJoCo y ONNX Runtime; no se documentan resultados en otras plataformas.
- Alcance muy restringido: la mejora sobre los modelos base es marginal (fracciones de centímetro en dos de las cinco semillas) y las rondas de copa no usan esta red, sino la de `microduck-tug-cup8-a66-g66-centre`.
- Datos ausentes: no hay información sobre arquitectura, número de parámetros, sesgos, riesgo de alucinación en el sentido habitual (no es un modelo generativo de texto) ni idiomas.
- Metadatos incompletos: no consta licencia explícita ni idiomas soportados en la página del repositorio; el repositorio declara 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1049-aad7f76d
- Microduck Arena (Space de evaluación): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorios de origen citados en la model card:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v123
  - https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v159
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v157
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v150
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Ficheros citados en el repositorio: `NOTICE` (lista de fuentes con revisión exacta) y `x86-replay-receipt.json` (recibo de reproducción). No se han encontrado otros enlaces (papers, blogs o demos) en la búsqueda web asociada.
