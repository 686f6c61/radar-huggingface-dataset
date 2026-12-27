# jrubiosainz/microduck-tug-r171-0e0adb25

## Resumen

`jrubiosainz/microduck-tug-r171-0e0adb25` es una política de control para robótica simulada, publicada por el usuario jrubiosainz, pensada exclusivamente para la competición Tug of War de la Microduck Arena. No es un modelo de lenguaje ni un controlador para robot real: el propio autor indica "Simulation only" y "Not a controller for a real robot". La etiqueta de pipeline es `robotics` y la librería declarada es `microduck`, con pesos exportados en formato ONNX.

El modelo es un "remix" o merge que combina el trabajo de múltiples políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, GinDuck, alexhegit y el propio jrubiosainz). La aportación de esta versión, denominada `tug-r171 search remix`, consiste en una búsqueda local que ajusta un pequeño número de acciones cerca del final de cada combate y conserva el cambio solo si la puntuación en el simulador oficial mejora. Las primeras 26 acciones de cada combate no se modifican.

El resultado son cinco episodios de "rating" con distancias medias de 169,009585 cm y una mejora marginal sobre las políticas de partida (entre 0,000006 cm y 0,000495 cm según el seed). Es relevante ahora como ejemplo de optimización de políticas en entornos simulados usando reutilización comunitaria de checkpoints, y como caso de estudio de trazabilidad y licencias en merges de modelos pequeños publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control entrenada para simulación robótica; pesos en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible (el autor indica que las fuentes declaran licencias heterogéneas: alexhegit bajo Apache-2.0 y el resto sin licencia declarada) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El autor no ha publicado detalles de arquitectura (número de capas, dimensiones ocultas, tipo de red ni función de observación/acción). La información disponible indica únicamente que es una política de control orientada a MuJoCo y ejecutable mediante ONNX Runtime (versión 1.24.4 en el runner de referencia), con numpy 2.4.1 y MuJoCo 3.10.0.

El entrenamiento y el origen de los pesos son el resultado de un merge (`base_model_relation: merge`) sobre veinte checkpoints de la comunidad Microduck. La contribución específica de esta revisión (`r171`) es una búsqueda local: se parte del mejor episodio publicado para cada seed de rating, se aplican variaciones en unas pocas acciones próximas al final del combate, se reproduce el episodio con el código oficial de la Arena y se acepta el cambio si la distancia obtenida es mayor. En el seed 4 se ajustaron 56 valores de acción sin cambiar la puntuación; en el seed 5, 7 valores. El resto de combates (todos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, a su vez un fine-tuning de `rumezhak/tug-cup7-tug14-search-own` sobre `DenRakEiw/songkran-duck-tug14` con un ajuste menor del autor.

## Capacidades

- Ejecución de una política de control en el simulador Tug of War de Microduck Arena.
- Producción de secuencias de acciones en formato compatible con ONNX Runtime.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena dieron los mismos cinco resultados y la misma traza (sha256 `0e0adb2574584080fa9e96b30d9dbe7f4e6966d02e9319caa402a03238071269`).
- Reutilización de checkpoints de la comunidad mediante merge.
- Búsqueda local de acciones para mejorar distancias en episodios concretos.
- Trazabilidad de fuentes: el archivo `NOTICE` lista cada fuente con su revisión exacta.

## Casos de uso

- Evaluación de políticas en Microduck Arena: el modelo se carga como participante en los combates de rating, permitiendo comprobar su distancia media (169,009585 cm) frente al resto de entradas de la competición.
- Investigación sobre merges de políticas pequeñas: sirve como caso reproducible de cómo combinar veinte checkpoints distintos y medir el impacto marginal de cada aportación.
- Estudio de búsqueda local en control: los resultados (hasta 0,000495 cm de mejora por ajuste de unas pocas acciones finales) son un dato concreto para comparar estrategias de optimización post-hoc.
- Reproducción de experimentos en simulación: el paquete incluye `x86-replay-receipt.json` y una cadena de verificación con ONNX Runtime y MuJoCo versionados, útil para auditoría de resultados.
- Trazabilidad y cumplimiento de licencias: el `NOTICE` con revisiones exactas y la inclusión del texto Apache-2.0 de alexhegit permiten revisar el cumplimiento en un repositorio comunitario.
- Benchmarking de runners de simulación: al haber ejecutado dos procesos independientes con resultados idénticos, el artefacto sirve para validar determinismo de entornos MuJoCo/ONNX en infraestructura Linux x86_64.
- Comparación de políticas de la comunidad: las referencias cruzadas con `tug-rating-v51`, `git-pull-force-v17v`, `tug-cup8-a66-g66-centre`, etc. permiten construir curvas de mejora incremental dentro de la Arena.

## Benchmarks y rendimiento

| Episodio | Distancia (cm) | Fuente de partida | Mejora aportada por la búsqueda |
|---|---|---|---|
| Seed 1 | 169,06990 | alinalabaz `tug-rating-v51` (169,06990 cm) | 0,000006 cm |
| Seed 2 | 169,12687 | DenRakEiw `git-pull-force-v17v-169007` (169,12681 cm) | 0,000060 cm |
| Seed 3 | 168,82381 | alinalabaz `tug-rating-v23` (168,82331 cm) | 0,000495 cm |
| Seed 4 | 169,46933 | alinalabaz `tug-rating-v50` (169,46933 cm) | 0 (56 valores de acción ajustados) |
| Seed 5 | 168,55801 | alinalabaz `tug-rating-v49` (168,55801 cm) | 0 (7 valores de acción ajustados) |
| Media | 169,009585 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a una política robótica ni constan en la información disponible. El autor sí documenta verificación de reproducibilidad en dos procesos Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, con resultados y trazas idénticos.

## Requisitos de hardware

- VRAM/tamaño de modelo: no disponible. La model card no especifica el número de parámetros ni el tamaño del archivo ONNX (el repositorio indica 0,0 GB, probablemente por redondeo o por empaquetado en mínimos).
- GPU recomendadas: no disponible. Al ser una política pequeña y ejecutarse con ONNX Runtime + numpy, es razonable esperar ejecución en CPU, pero el autor no publica los requisitos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre Linux x86_64, con numpy 2.4.1 y MuJoCo 3.10.0, tal como se usó en el runner 5 de la Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles. Los cinco episodios de rating se ejecutaron en dos procesos independientes con resultados idénticos, sin datos de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la Arena | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r171-0e0adb25` | no disponible | no aplica | Media 169,009585 cm en 5 seeds | no disponible | Hugging Face (repo público) |
| `alinalabaz/microduck-tug-rating-v51` | no disponible | no aplica | 169,06990 cm (seed 1) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17v-169007` | no disponible | no aplica | 169,12681 cm (seed 2) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No hay datos suficientes para comparar parámetros, contexto ni licencias entre estas políticas; la única dimensión pública y comparable es la distancia en los episodios de rating de la Microduck Arena.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor advierte explícitamente que no es un controlador para un robot real.
- Licencias heterogéneas: solo alexhegit declara Apache-2.0; el resto de fuentes no declara licencia y el autor indica que no se reotorga ninguna y que no se pidió permiso a los autores originales. Para uso comercial o redistribución es necesario revisar caso por caso.
- Riesgo de sobreajuste a los cinco episodios de rating: la búsqueda local solo mantiene cambios que mejoran la puntuación en esos seeds, por lo que la mejora puede no generalizar a otros episodios o combates de copa.
- Mejoras marginales: entre 0,000006 cm y 0,000495 cm sobre las políticas de partida, lo que está en el orden de la resolución numérica del entorno y puede no ser estadísticamente significativo.
- No se aportan métricas de robustez ante cambios de semilla, variaciones de física o perturbaciones de observación.
- No hay información sobre latencia, tamaño del modelo ni requisitos hardware, lo que complica planificar despliegues en un runner distinto al de la Arena.
- Advertencia de licencias: cualquier redistribución debe respetar la sección "Your Content" de los Hugging Face Terms of Service y mantener el archivo `NOTICE` con las revisiones exactas.
- El autor invita a abrir una discusión en el repositorio si algún autor original se opone a la inclusión de su trabajo, lo que indica que el régimen de permisos no está cerrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r171-0e0adb25
- Microduck Arena (Space oficial): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuentes destacadas referenciadas en la model card:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v51
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17v-169007
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v23
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v50
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v49
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Reproducibilidad: `x86-replay-receipt.json` y `NOTICE` dentro del repositorio del modelo.
