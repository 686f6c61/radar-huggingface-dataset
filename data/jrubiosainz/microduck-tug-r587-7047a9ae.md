# jrubiosainz/microduck-tug-r587-7047a9ae

## Resumen

`jrubiosainz/microduck-tug-r587-7047a9ae` es una política de control entrenada para la disciplina de Tug of War de la Microduck Arena, un entorno de simulación de robótica basado en MuJoCo y publicado por Pollen Robotics en Hugging Face Spaces. No es un modelo de lenguaje ni un controlador para un robot físico: su único dominio de aplicación es una competición simulada en la que dos agentes tiran de un objeto, y su rendimiento se mide en centímetros de desplazamiento obtenidos en cada combate.

El modelo es un *merge* (remix) de diecinueve políticas publicadas por distintos autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). El autor parte del mejor resultado publicado para cada una de las cinco semillas de evaluación y aplica una búsqueda local que modifica únicamente las acciones cercanas al final del combate, manteniendo intactas las primeras 26 acciones de cada episodio. La media obtenida es de 169,176202 cm.

Su relevancia es acotada pero concreta: documenta un caso de mejora marginal reproducible (incrementos de entre 0,000012 cm y 0,505173 cm sobre las políticas de partida) verificada con dos procesos independientes en Linux x86_64 sobre el runner de la Arena, con traza idéntica. El repositorio pesa 0,0 GB según los metadatos de Hugging Face, lo que es coherente con una política de red neuronal pequeña exportada a ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política exportada a ONNX (detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de control por episodio, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, no procesa texto) |
| Licencia | No disponible de forma explícita para este repositorio; las fuentes declaran licencias mixtas (alexhegit: Apache-2.0; el resto, sin licencia declarada) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, dimensiones, tipo de activación). Se sabe que el artefacto se distribuye en formato ONNX y que se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1, según el recibo de reproducibilidad (`x86-replay-receipt.json`). La librería declarada es `microduck` y el pipeline es `robotics`.

El proceso de construcción es un *model merge* en el que convergen diecinueve políticas base con relación `merge`. Sobre ese punto de partida, el autor ejecuta una búsqueda que altera un número reducido de acciones cerca del final de cada combate, reproduce el episodio con el código propio de la Arena y conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada episodio no se tocan. Los combates de copa (todo lo que no sean las cinco semillas de rating) los juega la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que a su vez es un ajuste fino de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/microduck-songkran-duck-tug14`.

## Capacidades

- Control de política en simulación para la tarea Tug of War de la Microduck Arena.
- Ejecución determinista y reproducible: dos procesos Linux x86_64 independientes devuelven los mismos cinco resultados y la misma traza.
- Evaluación en cinco semillas de rating con resultados documentados por semilla.
- Integración con el runner de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingües.
- No incluye visión, audio, modo de pensamiento ni ninguna capacidad de generación de texto.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: sirve como entrada de referencia en la disciplina Tug of War, con cinco puntuaciones por semilla verificables y un recibo de reproducibilidad adjunto.
- Reproducción de experimentos de *policy merging*: permite estudiar si una búsqueda local sobre las últimas acciones de un episodio produce mejoras medibles sobre políticas ya publicadas, con incrementos que van de 0,000012 cm a 0,505173 cm.
- Línea base para búsquedas futuras: el autor documenta de qué política parte cada semilla y cuánto añade su búsqueda, lo que facilita comparar nuevas propuestas contra un punto de partida concreto.
- Validación de pipelines de inferencia ONNX: el modelo se ejecuta con ONNX Runtime y sirve para comprobar que un entorno de simulación concreto (versiones fijadas de numpy, MuJoCo y ONNX Runtime) produce resultados bit a bit reproducibles.
- Análisis de sensibilidad a cambios mínimos: con deltas de 0,000012 cm en la semilla 5, el modelo es útil para estudiar el ruido numérico y la estabilidad de las métricas en entornos simulados.
- Auditoría de procedencia de modelos derivados: el repositorio incluye un fichero `NOTICE` con la revisión exacta de cada fuente, lo que permite trazar el linaje completo de un modelo fusionado a partir de diecinueve políticas.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son las puntuaciones de la Arena para las cinco semillas de rating:

| Semilla | Resultado (cm) | Política de partida | Ganancia de la búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,69600 | alinalabaz/`tug-rating-v88` (169,19082) | 0,505173 |
| Seed 2 | 169,21842 | alinalabaz/`tug-rating-v66` (169,13251) | 0,085908 |
| Seed 3 | 168,93787 | alinalabaz/`tug-rating-v88` (168,93774) | 0,000131 |
| Seed 4 | 169,47047 | DenRakEiw/`git-pull-force-v17zm-169009` (169,46935) | 0,001121 |
| Seed 5 | 168,55825 | alinalabaz/`tug-rating-v93` (168,55824) | 0,000012 |
| Media | 169,176202 | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio figura como 0,0 GB y la política se distribuye en ONNX, por lo que la huella debería ser mínima, pero no hay cifras publicadas.
- GPU recomendadas: no disponibles. La evidencia de ejecución procede de CPU en Linux x86_64 (dos procesos independientes en el runner 5 de la Arena).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por el formato y el tamaño declarado no debería ser un requisito.
- Opciones de despliegue: ONNX Runtime 1.24.4 para la inferencia, dentro del entorno de la Microduck Arena con MuJoCo 3.10.0 y numpy 2.4.1. No hay referencias a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El autor solo reporta que dos procesos independientes obtuvieron los mismos resultados y la misma traza.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r587-7047a9ae` | Entrada evaluada | No disponible | No aplica | Media de 169,176202 cm en 5 semillas | No disponible (fuentes mixtas) | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v88` | Fuente de las semillas 1 y 3 | No disponible | No aplica | 169,19082 cm (seed 1) y 168,93774 cm (seed 3) | No declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Fuente de la semilla 2 | No disponible | No aplica | 169,13251 cm (seed 2) | No declarada | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Fuente de la semilla 4 | No disponible | No aplica | 169,46935 cm (seed 4) | No declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v93` | Fuente de la semilla 5 | No disponible | No aplica | 168,55824 cm (seed 5) | No declarada | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Dominio único: únicamente cubre la disciplina Tug of War de la Microduck Arena; no es transferible a otras tareas de robótica ni a aplicaciones de lenguaje.
- Licencias no resueltas: el autor señala que, salvo alexhegit (Apache-2.0), las fuentes no declaran licencia; ninguna obra se relicencia aquí y no se pidió permiso a los autores antes de publicar la entrada. Cualquier uso comercial requiere aclarar antes la situación de cada política de origen.
- Procedencia mixta: al ser un merge de diecinueve políticas, los posibles sesgos o fallos heredados no se pueden atribuir fácilmente a una sola fuente.
- Ganancia marginal: en tres de las cinco semillas la mejora es inferior a 0,002 cm, lo que sugiere que la búsqueda aporta poco sobre el punto de partida y que las diferencias pueden confundirse con precisión numérica.
- Reproducibilidad atada al entorno: los resultados se verificaron con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otras versiones podrían no dar trazas idénticas.
- Adopción nula: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de uso.
- Sin métricas de robustez: no hay datos sobre comportamiento ante perturbaciones, variaciones de semilla fuera de las cinco reportadas ni condiciones distintas de las de la Arena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r587-7047a9ae
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de las semillas 1 y 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Fuente de la semilla 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente de la semilla 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Fuente de la semilla 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v93
- Cadena de construcción (ajuste fino de la política de copa): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own y https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente con licencia Apache-2.0 declarada: https://huggingface.co/alexhegit/microduck-tug-rocm
