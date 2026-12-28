# jrubiosainz/microduck-tug-r558-2f018cc9

## Resumen

`microduck-tug-r558-2f018cc9` es una política neuronal para robótica simulada, publicada por el usuario `jrubiosainz` en Hugging Face, destinada al torneo Tug of War de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: es un controlador entrenado para una tarea concreta de simulación (tirar de un objeto o "pato" en un entorno físico), exportado en formato ONNX dentro de la librería `microduck`.

El modelo es un remix por fusión de pesos (`base_model_relation: merge`) que combina 19 políticas publicadas por distintos autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit, GinDuck y el propio jrubiosainz). La model card documenta los resultados de cinco "bouts" (combates) de clasificación, con una media de 169,091451 cm, y especifica que la búsqueda propia del autor ajusta unas pocas acciones cerca del final de cada combate, dejando intactas las primeras 26 acciones.

Su relevancia es acotada: es una entrada de competición con fines de benchmark colectivo y no un controlador utilizable en un robot real. El repositorio ocupa 0,0 GB, no tiene descargas ni likes registrados y no declara licencia. Su interés radica en cómo documenta la trazabilidad de una fusión de políticas y el método de búsqueda sobre episodios simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de política para robótica simulada, exportada a ONNX; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX sin cuantización declarada) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible (los componentes de terceros no declaran licencia; el trabajo de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria / pipeline | `microduck` / `robotics` |
| Relacion con modelos base | merge de 19 políticas |
| Tamano del repositorio | 0,0 GB |
| SHA-256 de la política | `2f018cc92f5e03653ff1e64d9a05aee13577a4297192d3512f63617522363bb3` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, dimensión de las observaciones, espacio de acciones ni número de parámetros). Lo que sí detalla es el proceso de construcción: es una fusión (`merge`) de 19 políticas base publicadas en la comunidad de la Microduck Arena, entre ellas `alinalabaz/microduck-tug-rating-v88`, `alinalabaz/microduck-tug-rating-v66`, `alinalabaz/microduck-tug-rating-v90`, `DenRakEiw/microduck-git-pull-force-v17zm-169009`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `jrubiosainz/microduck-tug-cup8-a66-g66-centre`.

El entrenamiento combina dos elementos. Primero, cada bout de clasificación arranca de la mejor política publicada para esa semilla, de modo que la red hereda el comportamiento de referencia. Segundo, el autor aplica una búsqueda sobre las acciones finales de cada episodio: repite el combate con el código propio de la Arena y conserva el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada bout se mantienen sin tocar. El resto de bouts (todos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste propio del autor.

La reproducibilidad está documentada explícitamente: dos procesos Linux x86_64 separados en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza, verificable en `x86-replay-receipt.json`.

## Capacidades

- Control de una política de locomoción/tirón en un entorno robótico simulado de la Microduck Arena (tarea Tug of War).
- Ejecución determinista y reproducible en inferencia con ONNX Runtime y MuJoCo, verificada en dos procesos independientes.
- Fusión de múltiples políticas comunitarias en un único fichero ONNX.
- Búsqueda de acciones sobre episodios simulados con aceptación condicionada por puntuación.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- No tiene capacidad multilingüe: no procesa lenguaje.

## Casos de uso

- Experimentación en juegos y competiciones simuladas: la política puede cargarse en el runner de la Microduck Arena para reproducir los cinco bouts documentados con las mismas métricas (media de 169,091451 cm).
- Estudio de métodos de fusión de modelos: los 19 modelos base y la relación `merge` permiten analizar cómo se comporta una fusión con muchos progenitores frente a la política de origen.
- Reproducibilidad de resultados de benchmark: el par de sumas SHA-256 y el fichero `x86-replay-receipt.json` sirven de ejemplo de trazabilidad en experimentos de aprendizaje por refuerzo en simulación.
- Búsqueda local de políticas: el método de ajuste solo en las acciones finales (primeras 26 intactas) puede reutilizarse como estrategia de refinamiento sobre otros controles entrenados.
- Evaluación de entornos MuJoCo: la política sirve como carga de trabajo fija para probar versiones de MuJoCo (3.10.0 documentada) y ONNX Runtime (1.24.4 documentada) en pipelines de CI.
- Investigación en comunidades de modelos colectivos: como ejemplo de gobernanza de licencias al recombinar artefactos de terceros con y sin licencia declarada.

## Benchmarks y rendimiento

Los datos publicados son métricas de la tarea de competición (distancia en centímetros por bout), no benchmarks generales.

| Bout | Resultado (cm) | Política de partida | Ganancia de la búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,27231 | `alinalabaz/tug-rating-v88` (169,19082 cm) | 0,081486 |
| Seed 2 | 169,21842 | `alinalabaz/tug-rating-v66` (169,13251 cm) | 0,085908 |
| Seed 3 | 168,93783 | `alinalabaz/tug-rating-v88` (168,93774 cm) | 0,000089 |
| Seed 4 | 169,47047 | `DenRakEiw/git-pull-force-v17zm-169009` (169,46935 cm) | 0,001121 |
| Seed 5 | 168,55823 | `alinalabaz/tug-rating-v90` (168,55823 cm) | 0,000000 (misma puntuación, 8 valores de acción ajustados) |
| Media | 169,091451 | — | — |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no son aplicables ni aparecen).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, por lo que el modelo es de tamaño mínimo y cabe en cualquier dispositivo con ONNX Runtime.
- GPU recomendadas: no aplica; la evaluación documentada se ejecutó en CPU (procesos Linux x86_64 en el runner de la Arena).
- Cabe en cualquier GPU de consumo y también en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, según el entorno documentado; la librería `microduck` como carga de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Resultado (media, cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r558-2f018cc9` | merge de 19 políticas, ONNX | no disponible | no disponible | 169,091451 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | línea de la que hereda los bouts de copa | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v88` | política base | no disponible | no disponible | 169,19082 (bout de partida Seed 1) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | política base | no disponible | no disponible | 169,46935 (bout de partida Seed 4) | no disponible | Hugging Face |

La comparación solo es posible en desempeño de la tarea y en licenciamiento; parámetros y contexto no se publican para ninguna de las políticas de la Microduck Arena. Las políticas de partida tienen mejor puntuación en sus bouts individuales (por ejemplo, 169,46935 frente a 169,47047 en Seed 4), y la entrada de `jrubiosainz` es un ensamblaje de esas fuentes, no una mejora que supere de forma consistente a cada una.

## Limitaciones y advertencias

- Solo simulación: la propia model card indica que no es un controlador para un robot real y que el uso es exclusivamente de simulación.
- Licenciamiento incompleto: la mayoría de las 19 políticas base no declara licencia; el autor de esta entrada no las relicencia y no pidió permiso a los autores, tal como se indica en la card. Uso comercial no asegurado.
- Solo el trabajo de alexhegit está bajo Apache-2.0 con texto incluido en el repositorio; el resto de componentes carece de licencia explícita.
- Riesgo de sesgo hacia las puntuaciones de la Arena: el ajuste se acepta únicamente por la puntuación en el código de la Arena y en el runner documentado; no se garantiza generalización a otras versiones de MuJoCo ni a entornos distintos.
- Sin métricas fuera de la competición: no hay benchmarks de robótica, robustness u otras tareas.
- Repositorio vacío en apariencia: tamaño 0,0 GB, sin descargas ni likes, lo que dificulta la interpretación práctica del contenido.
- Sin datos de arquitectura ni de número de parámetros; no es posible evaluar coste computacional más allá de la ejecución en CPU documentada.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r558-2f018cc9
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base principales:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v88
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v90
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
