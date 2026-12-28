# jrubiosainz/microduck-tug-r771-5e8b0edd

## Resumen
`jrubiosainz/microduck-tug-r771-5e8b0edd` es una política de control entrenada para la prueba de Tug of War de Microduck Arena, un entorno de simulación de robótica basado en MuJoCo distribuido por Pollen Robotics. No se trata de un modelo de lenguaje ni de un modelo generativo: es una red neuronal de política que emite acciones de control para un robot simulado en un episodio de competición, exportada en formato ONNX y publicada en Hugging Face bajo la librería `microduck`.

El modelo es un *remix* de diecinueve revisiones previas publicadas por otros usuarios (alinalabaz, DenRakEiw, rumezhak, jrubiosainz, alexhegit), fusionadas y refinadas mediante búsqueda sobre las últimas acciones de cinco rondas de rating. El autor declara explícitamente que se trata de un artefacto de simulación y no de un controlador para un robot real. Su relevancia es acotada: sirve como referencia reproducible de una puntuación media de 169,328939 cm en el ranking de la Arena.

La información disponible sobre arquitectura, tamaño y entrenamiento es muy limitada. La model card no publica número de parámetros, tipo de red ni datos de entrenamiento, y el repositorio tiene 0.0 GB, por lo que todas esas filas quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de política; inferencia con ONNX Runtime) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor declara que las fuentes no tienen licencia; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (política con SHA-256 `5e8b0edda9fff31a1d2d15a7c0d3f26cd0b177494be8e53a5910318d36e36f85`) |
| Tarea (`pipeline_tag`) | robotics |
| Librería | microduck |
| Modelo base | fusión (`base_model_relation: merge`) de 19 modelos microduck-tug |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna de la red: no indica si es un MLP, una CNN, un transformer pequeño ni qué dimensión tienen las observaciones y acciones. Lo único que se sabe con certeza es que el artefacto se ejecuta mediante ONNX Runtime (versión 1.24.4 citada en la evidencia de reproducción) junto con MuJoCo 3.10.0 y numpy 2.4.1 sobre Linux x86_64.

El proceso de construcción es una fusión de pesos y una búsqueda local sobre la política resultante. Cada una de las cinco rondas de rating parte de la mejor ronda publicada para esa semilla, y el autor modifica un pequeño número de acciones cerca del final del episodio, reproduce la ronda con el código de la Arena y conserva el cambio solo si la puntuación mejora. Las 26 primeras acciones de cada ronda quedan intactas. El resto de rondas (incluidas todas las de copa) las juega la red de `microduck-tug-cup8-a66-g66-centre`, que a su vez es un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/microduck-songkran-duck-tug14`. No se menciona RLHF, DPO ni ningún esquema de entrenamiento por refuerzo más allá de la búsqueda descrita.

## Capacidades
- Generación de acciones de control para el robot simulado en el entorno Tug of War de Microduck Arena (una acción por paso de simulación).
- Evaluación determinista en el runner de la Arena: dos procesos Linux x86_64 independientes produjeron los mismos cinco resultados y la misma traza, según `x86-replay-receipt.json`.
- Reproducibilidad verificable mediante el hash SHA-256 de la política.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio: es una política de robótica, no un modelo de lenguaje.
- No hay soporte declarado de tool calling, function calling ni comportamiento de agente.
- No hay capacidades multilingües ni ningún modo especial (thinking, visión, audio) aplicable.

## Casos de uso
- Reproducción de resultados de ranking: usar el hash de la política y el runner de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) para verificar la media declarada de 169,328939 cm en dos procesos independientes, tal como hizo el autor.
- Punto de partida para búsqueda local: el modelo parte de las mejores rondas publicadas por semilla, por lo que sirve como base para aplicar nuevas modificaciones sobre las últimas acciones de cada episodio y comparar contra esta referencia.
- Benchmark interno de políticas microduck: permite medir si una política nueva supera los 169,328939 cm de media en las cinco rondas de rating.
- Estudio de fusión de pesos en entornos de control: los metadatos de `base_model` (19 revisiones con relación `merge`) documentan una cadena de fusión y son útiles para analizar cómo se combinan políticas de distintos autores.
- Docencia sobre control en simulación: el par MuJoCo + ONNX Runtime permite ejecutar el episodio en CPU sin GPU y observar la traza de acciones paso a paso.
- Análisis de reproducibilidad en plataformas de modelos: el caso documenta cómo una política de terceros se remezcla y se redistribuye sin licencia explícita, lo que sirve como ejemplo de gestión de atribución mediante `NOTICE`.
- Integración como referencia en el espacio Microduck Arena para comparar políticas de la categoría Tug of War en la web.

## Benchmarks y rendimiento
La model card publica la puntuación de las cinco rondas de rating en centímetros, con la fuente de cada una:

| Ronda de rating | Resultado (cm) | Fuente de partida | Cambio añadido por la búsqueda |
|---|---|---|---|
| Seed 1 | 169,71912 | `alinalabaz/microduck-tug-rating-v123` (169,71912 cm) | sin cambios |
| Seed 2 | 169,23399 | `alinalabaz/microduck-tug-rating-v66` (169,13251 cm) | +0,101483 cm |
| Seed 3 | 168,93792 | `jrubiosainz/microduck-tug-r613-89c70ab5` (168,93792 cm) | sin cambios |
| Seed 4 | 169,47523 | `alinalabaz/microduck-tug-rating-v123` (169,47523 cm) | sin cambios |
| Seed 5 | 169,27844 | `alinalabaz/microduck-tug-rating-v94` (168,55829 cm) | +0,720149 cm |
| **Media** | **169,328939** | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo que es coherente con la naturaleza del modelo.

## Requisitos de hardware
- VRAM estimada: no disponible. El tamaño del repositorio es de 0.0 GB y no se publica el número de parámetros de la red.
- GPU recomendadas: no disponibles; la evidencia del autor proviene de procesos Linux x86_64 con ONNX Runtime, sin mención a GPU.
- Encaje en GPU de consumo: previsiblemente sí, al tratarse de una política de control de pequeño tamaño ejecutada con ONNX Runtime, pero no hay datos que lo confirmen.
- Opciones de despliegue: ONNX Runtime (versión 1.24.4 en la evidencia) junto con MuJoCo 3.10.0 y numpy 2.4.1, tal como reproduce el runner de la Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. La única referencia temporal es que la búsqueda modifica «unos pocas acciones cerca del final» y que las 26 primeras acciones no se tocan, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Origen | Resultado rating (cm) | Relación con este modelo |
|---|---|---|---|
| `jrubiosainz/microduck-tug-r771-5e8b0edd` | este repositorio | 169,328939 (media de 5 semillas) | — |
| `alinalabaz/microduck-tug-rating-v123` | alinalabaz | 169,71912 (seed 1) y 169,47523 (seed 4) | fuente directa de dos rondas |
| `alinalabaz/microduck-tug-rating-v94` | alinalabaz | 168,55829 (seed 5) | superado por la búsqueda (+0,720149 cm) |
| `alinalababaz/microduck-tug-rating-v66` | alinalabaz | 169,13251 (seed 2) | superado por la búsqueda (+0,101483 cm) |
| `jrubiosainz/microduck-tug-r613-89c70ab5` | jrubiosainz | 168,93792 (seed 3) | fuente sin cambios |

Los parámetros, la longitud de contexto y la licencia no están disponibles para ninguno de estos modelos, de modo que la comparativa se limita a la puntuación escalada de las rondas. No se identifican alternativas de otras categorías comparables.

## Limitaciones y advertencias
- Solo simulación: la model card indica que el modelo no es un controlador para un robot real; no debe trasladarse a hardware físico.
- Licencias: las fuentes declaran que no tienen licencia salvo alexhegit (Apache-2.0). El autor indica que no relicencia el trabajo de los demás y que no contactó a los autores antes de publicar; pueden surgir reclamaciones de atribución o uso.
- Dependencias frágiles de entorno: la reproducibilidad se documenta para una combinación concreta (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 en Linux x86_64). Discrepancias en versiones pueden alterar las trazas.
- Mejora marginal: la búsqueda solo modifica unas pocas acciones finales de dos de las cinco rondas, con ganancias de 0,10 y 0,72 cm; no hay evidencia de mejora sistemática.
- Opacidad técnica: sin número de parámetros, sin descripción de arquitectura y sin datos de entrenamiento, no es posible evaluar coste computacional, estabilidad ni generalización fuera del entorno de la Arena.
- Cero descargas y cero likes en el momento de redactar la ficha: no hay evidencia de uso comunitario ni de validación independiente al margen de la declaración del autor.
- El resto de rondas y todas las de copa dependen de una red distinta (`microduck-tug-cup8-a66-g66-centre`); el rendimiento de este artefacto no cubre esos episodios.

## Enlaces
- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r771-5e8b0edd
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base citados:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v123
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v94
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/jrubiosainz/microduck-tug-r613-89c70ab5
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Artefactos mencionados en la model card (sin URL pública directa disponible): `NOTICE`, `x86-replay-receipt.json`.
