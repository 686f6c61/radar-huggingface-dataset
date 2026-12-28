# jrubiosainz/microduck-tug-r853-a9e29771

## Resumen

`jrubiosainz/microduck-tug-r853-a9e29771` es una política de control entrenada para la competición de Tug of War del Microduck Arena, un entorno de simulación robótica publicado por Pollen Robotics. No es un modelo de lenguaje ni un modelo fundacional: es una red neuronal de pequeñas dimensiones que genera acciones de control para un robot simulado en MuJoCo, exportada en formato ONNX y etiquetada con el pipeline `robotics`.

El modelo es un remix construido sobre un árbol extenso de políticas publicadas por otros autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit y jrubiosainz). Combina dos componentes: por un lado, una red principal para los bouts de tipo "cup", heredada de `microduck-tug-cup8-a66-g66-centre`; por otro, cinco bouts de tipo "rating", cada uno inicializado desde la mejor política publicada para su semilla y ajustado mediante búsqueda local sobre los últimos valores de acción. La media de los cinco bouts de rating es de 169,639 cm, ligeramente por encima de las políticas de partida.

Su relevancia es acotada pero ilustrativa: representa el patrón de iteración competitiva de bajo coste en entornos simulados, donde la mejora se consigue mediante búsqueda sobre acciones concretas y verificación reproducible con recibos de ejecución. El autor advierte explícitamente de que se trata de una entrada solo para simulación y que no es un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de política para control robótico en simulación (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de acciones, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponibles |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia; alexhegit usa Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |
| SHA-256 de la política | `a9e2977157c8f6e60ce7d8c319e4ba6ed7693b4cf3decab38c8bd555aafcca50` |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, dimensiones, tipo de activación ni parámetros totales). Se sabe que consume observaciones del entorno de simulación y produce acciones de control, y que el conjunto se exporta como política ONNX. El entrenamiento no sigue un pipeline clásico de preentrenamiento más ajuste supervisado: las fuentes son políticas ya entrenadas por otros autores, combinadas mediante fusión (`base_model_relation: merge`) y refinadas con búsqueda local.

El procedimiento de búsqueda descrito por el autor es concreto: cada bout de rating parte de la mejor política publicada para su semilla; la búsqueda modifica únicamente unas pocas acciones cercanas al final del bout y conserva el cambio si la repetición en el código de la Arena produce una puntuación superior. Las primeras 26 acciones de cada bout no se tocan. Los incrementos obtenidos respecto a las fuentes son pequeños pero verificables: 0,000191 cm en la semilla 1, 0,101489 cm en la semilla 2, 0,688976 cm en la semilla 3 y 0,818777 cm en la semilla 4; en la semilla 5 la puntuación no cambia pero se ajustan 40 valores de acción. La verificación se realizó en dos procesos independientes Linux x86_64 sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con resultados y traza idénticos.

## Capacidades

- Generación de acciones de control para el robot simulado en el entorno Tug of War de Microduck Arena.
- Ejecución de bouts de tipo "rating" en cinco semillas concretas, con puntuaciones registradas por el autor.
- Ejecución de bouts de tipo "cup" mediante la red principal heredada de `microduck-tug-cup8-a66-g66-centre`.
- Inferencia en ONNX Runtime, con resultados reproducibles en Linux x86_64.
- No dispone de capacidades de generación de texto, código, matemáticas, visión, audio ni razonamiento simbólico.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de capacidades multilingües.

## Casos de uso

- Investigación en control robótico simulado: usar la política como punto de partida en MuJoCo para experimentar con búsqueda local sobre acciones, replicando el procedimiento del autor.
- Competición en Microduck Arena: presentar la política como entrada en la categoría Tug of War y comparar sus puntuaciones con las de otras entradas publicadas.
- Análisis de sensibilidad de políticas: modificar acciones concretas cerca del final de un bout y medir el efecto en la puntuación, aprovechando el recibo de ejecución reproducible incluido.
- Estudio de métodos de fusión de políticas: el modelo ilustra cómo combinar pesos de varias políticas base con `base_model_relation: merge` y evaluar el resultado en un entorno determinista.
- Verificación de reproducibilidad: emplear el SHA-256 de la política y el `x86-replay-receipt.json` para auditar que dos ejecuciones independientes producen la misma traza.
- Docencia sobre benchmarks de simulación: ejemplo de cómo una mejora marginal y verificable (del orden de 0,0001 a 0,8 cm) puede justificarse con evidencia reproducible en lugar de métricas agregadas.

## Benchmarks y rendimiento

| Bout de rating | Puntuacion (cm) | Politica de partida | Incremento de la busqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz/tug-rating-v123 (169,71912) | 0,000191 |
| Seed 2 | 169,23400 | alinalabaz/tug-rating-v66 (169,13251) | 0,101489 |
| Seed 3 | 169,62672 | alinalabaz/tug-rating-v88 (168,93774) | 0,688976 |
| Seed 4 | 170,29333 | alinalabaz/tug-rating-v116 (169,47455) | 0,818777 |
| Seed 5 | 169,32169 | alinalabaz/tug-rating-v132 (169,32169) | 0,000000 (40 valores de accion ajustados) |
| Media | 169,639008 | — | — |

Los datos proceden de dos procesos Linux x86_64 independientes en el runner 5 de la Arena con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, que produjeron los mismos cinco resultados y la misma traza. No se han publicado otros benchmarks (tipo MMLU, HumanEval o GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,0 GB, lo que indica un modelo de tamaño muy reducido susceptible de ejecutarse en CPU.
- GPU recomendadas: no disponibles; el entorno de verificación descrito es CPU sobre Linux x86_64.
- Cabida en GPU de consumo: presumiblemente sí dado el tamaño del repositorio, aunque no se detalla hardware mínimo.
- Opciones de despliegue: ONNX Runtime 1.24.4 (versión usada en la verificación); el entorno completo requiere MuJoCo 3.10.0 y numpy 2.4.1.
- Latencia y throughput: no disponibles. El autor solo reporta determinismo entre ejecuciones, no tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r853-a9e29771` | Politica Tug of War (rating + cup) | Media de 169,639008 cm en 5 semillas | no disponible | Publico en Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Politica Tug of War (rating) | 169,71912 cm en semilla 1 | no disponible | Publico en Hugging Face |
| `alinalabaz/microduck-tug-rating-v116` | Politica Tug of War (rating) | 169,47455 cm en semilla 4 | no disponible | Publico en Hugging Face |
| `alinalabaz/microduck-tug-rating-v88` | Politica Tug of War (rating) | 168,93774 cm en semilla 3 | no disponible | Publico en Hugging Face |
| `alexhegit/microduck-tug-rocm` | Politica Tug of War | no disponible | Apache-2.0 | Publico en Hugging Face |

Las comparaciones directas de arquitectura o parámetros no están disponibles en la información proporcionada; la única dimensión comparable son las puntuaciones por semilla y la licencia declarada.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es solo para simulación y que no es un controlador para un robot real.
- Las licencias de las políticas fuente no están declaradas; el autor señala que no relicencia el trabajo de terceros y que no contactó a los autores antes de publicar la entrada. Uso comercial: restricciones no disponibles y potencialmente problemáticas.
- La mayor parte del rendimiento proviene de políticas de terceros; la contribución propia es una búsqueda local sobre unas pocas acciones al final de cada bout.
- Las primeras 26 acciones de cada bout no se modifican, lo que limita el alcance de la mejora.
- En la semilla 5 la puntuación no mejora pese a ajustar 40 valores de acción.
- El repositorio no incluye información sobre sesgos, alucinación, idiomas ni contexto, porque no son aplicables a un modelo de control.
- La reproducibilidad se ha verificado únicamente en Linux x86_64 sobre el runner 5 de la Arena; no hay datos de otros sistemas operativos ni arquitecturas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r853-a9e29771
- Microduck Arena (space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de la semilla 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente de la semilla 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente de la semilla 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Fuente de la semilla 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- Fuente de la semilla 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v132
- Política con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
