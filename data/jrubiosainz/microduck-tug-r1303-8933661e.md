# jrubiosainz/microduck-tug-r1303-8933661e

## Resumen

`microduck-tug-r1303-8933661e` es una política de control entrenada para el torneo Tug of War de la Microduck Arena, un entorno de simulación desarrollado por Pollen Robotics orientado a la competición de políticas robóticas ligeras. Lo publica el usuario `jrubiosainz` dentro de la familia de modelos `microduck` y se distribuye como pesos ONNX listos para ejecutarse sobre el simulador MuJoCo de la propia Arena. No es un modelo de lenguaje: es una red neuronal de política que traduce observaciones del entorno en acciones de control de un robot simulado que tira de una cuerda contra otro.

La relevancia de esta ficha es concreta: se trata de un resultado de búsqueda evolutiva sobre políticas muy pequeñas (el repositorio ocupa 0,0 GB), publicado el 29 de diciembre de 2026 con fines de clasificación en el ranking de la Arena. Según la model card, se construye como un *remix* que parte de la mejor política publicada para cada semilla de competición y aplica una búsqueda local que modifica únicamente las acciones finales de cada combate. El autor advierte de forma explícita de que el modelo es solo para simulación y no sirve como controlador de un robot real.

Los pesos se han publicado con una huella SHA-256 verificable y una réplica reproducible en dos procesos separados de Linux x86_64 sobre el *runner* 5 de la Arena, usando numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4. Esa trazabilidad es el principal argumento de calidad del artefacto, más que cualquier métrica de capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política neuronal para control robótico (arquitectura interna no detallada en la información disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible; la política opera sobre observaciones del simulador y ventanas de acción de los combates (las primeras 26 acciones de cada combate no se modifican) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen directamente en formato ONNX |
| Idiomas soportados | No aplica (modelo de control robótico, pipeline `robotics`) |
| Licencia | No disponible para el conjunto del modelo; los autores declaran que las fuentes no especifican licencia salvo el trabajo de `alexhegit`, publicado bajo Apache-2.0 |
| Formato de pesos | ONNX |
| Pipeline | `robotics` |
| Libreria | `microduck` |
| Huella SHA-256 de la politica | `8933661ebb97177be9516f9191103985a27ebba7078a6ed47e94056241a5c5fc` |
| Tamano del repositorio | 0.0 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

La arquitectura no se describe en detalle en la información disponible. Se trata de una política de control que se ejecuta con ONNX Runtime sobre el simulador MuJoCo de la Microduck Arena y cuya entrada y salida son observaciones y acciones del entorno Tug of War. Las políticas de esta familia son de tamaño mínimo: el repositorio completo del modelo ocupa 0,0 GB y se distribuye junto a un archivo de réplica `x86-replay-receipt.json` con la evidencia de ejecución.

El entrenamiento de esta versión es una búsqueda local superpuesta a un *merge* de numerosas políticas previas. La model card lista veinte modelos base con relación `merge`, y describe el proceso así: cada combate de clasificación parte de la mejor política publicada para esa semilla; la búsqueda altera unas pocas acciones cerca del final del combate, lo reproduce con el código propio de la Arena y lo conserva solo si la puntuación resultante mejora. Las primeras 26 acciones de cada combate permanecen intactas, lo que implica que el mérito de la mayor parte de la trayectoria corresponde a los autores originales y no a esta iteración.

La tabla publicada reporta los resultados por semilla tras la búsqueda: 169,71931 cm en semilla 1 (parte de `alinalabaz/tug-rating-v123`, con +0,000197 cm aportados por esta búsqueda), 169,23400 cm en semilla 2, 170,02021 cm en semilla 3, 170,34323 cm en semilla 4 y 169,40977 cm en semilla 5 (parte de `alinalabaz/tug-rating-v145`, con +0,088012 cm aportados). La media final es de 169,745303 cm. El resto de combates, incluidos los de copa, los ejecuta la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que a su vez es un ajuste de `rumezhak/tug-cup7-tug14-search-own` construido sobre `DenRakEiw/songkran-duck-tug14`.

## Capacidades

- Control de un robot simulado en el entorno Tug of War de la Microduck Arena a partir de observaciones del simulador.
- Ejecución de políticas en formato ONNX con ONNX Runtime, sin necesidad de stack de aprendizaje profundo propietario.
- Reproducibilidad verificada: dos procesos independientes de Linux x86_64 en el *runner* 5 de la Arena produjeron las mismas cinco puntuaciones y la misma traza.
- Integración directa con el código de la Arena mediante reproducción de combates y puntuación automática.
- Búsqueda superpuesta que mejora las puntuaciones registradas de políticas previas (hasta +0,088012 cm en la semilla 5 y +0,000197 cm en la semilla 1).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes o multilingüismo.

## Casos de uso

- Clasificación en la Microduck Arena: el modelo se publica como entrada del torneo Tug of War, de modo que su uso principal es competir en las rondas de clasificación sobre las semillas 1 a 5.
- Experimentación con búsqueda de políticas: puede servir como punto de partida para estudiar cómo afecta modificar solo una ventana corta de acciones al final de un combate, manteniendo fijas las primeras 26.
- Investigación en optimización evolutiva de políticas pequeñas: el modelo documenta una metodología reproducible de mejora incremental sobre políticas publicadas, con evidencia de ejecución adjunta.
- Evaluación de reproducibilidad de simuladores: la réplica en dos procesos distintos con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 permite comprobar la estabilidad determinista del *runner*.
- Referencia comparativa en rankings de robótica simulada: sirve como línea base de 169,745303 cm de media para evaluar políticas de búsqueda posteriores.
- Auditoría de atribución de autoría en modelos derivados: el modelo lista veinte fuentes y un archivo `NOTICE` con las revisiones exactas, útil como ejemplo de trazabilidad de *merges*.
- Pruebas de despliegue de inferencia ONNX en entornos de competición con requisitos mínimos de memoria (repositorio de 0,0 GB).

## Benchmarks y rendimiento

Los únicos resultados cuantitativos publicados son las puntuaciones de los combates de clasificación en la Microduck Arena:

| Combate | Distancia (cm) | Punto de partida | Aportacion de esta busqueda |
|---|---|---|---|
| Semilla 1 | 169.71931 | `alinalabaz/tug-rating-v123` (169.71912 cm) | +0.000197 cm |
| Semilla 2 | 169.23400 | `jrubiosainz/tug-r806-21fea38e` (169.23400 cm) | Sin cambios |
| Semilla 3 | 170.02021 | `alinalabaz/tug-rating-v192` (170.02021 cm) | Sin cambios |
| Semilla 4 | 170.34323 | `jrubiosainz/tug-r1282-178cc43f` (170.34323 cm) | Sin cambios |
| Semilla 5 | 169.40977 | `alinalabaz/tug-rating-v145` (169.32176 cm) | +0.088012 cm |
| Media | 169.745303 | — | — |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es coherente con la naturaleza de política robótica del artefacto.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; el repositorio ocupa 0,0 GB y los pesos son ONNX, por lo que la inferencia cabe en cualquier GPU de consumo o incluso en CPU.
- GPU recomendadas: no hay datos concretos; la evidencia de ejecución se obtuvo en el *runner* 5 de la Arena sobre Linux x86_64 con ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: sí, por el tamaño del repositorio; no se especifica hardware objetivo.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, según el entorno documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.
- Dependencias de entorno declaradas: numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 en Linux x86_64.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado de clasificacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1303-8933661e` | Politica ONNX para Microduck Arena | 169,745303 cm de media | No disponible | No disponible (fuentes sin licencia salvo Apache-2.0 puntual) | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v123` | Politica para Microduck Arena | 169,71912 cm en semilla 1 | No disponible | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Politica para Microduck Arena | No disponible | No disponible | No disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Politica base de la familia | No disponible | No disponible | No disponible | Hugging Face |

La comparativa debe leerse con cautela: son políticas derivadas unas de otras y entrenadas sobre los mismos seeds, por lo que las diferencias se miden en centésimas y milésimas de centímetro.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Licencias: los autores declaran que las fuentes no especifican licencia, excepto `alexhegit/microduck-tug-rocm`, publicada bajo Apache-2.0 con su texto incluido. El autor indica que su trabajo no se relicencia y que no pidió permiso previo a los demás autores, ofreciendo abrir discusión si alguien objeta.
- Licencia global del modelo: no disponible, por lo que su reutilización comercial no está clara.
- Atribución: la mayor parte del mérito de las trayectorias corresponde a las políticas base; esta iteración solo altera acciones finales y no toca las primeras 26 de cada combate.
- Riesgo de sobreajuste al *runner*: las mejoras se validan con el código propio de la Arena y el entorno concreto documentado (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otros entornos podrían no reproducir las puntuaciones.
- Alcance funcional nulo fuera del entorno: no es un modelo de lenguaje y no resuelve tareas de texto, código, visión ni razonamiento.
- Ausencia de tracción: 0 descargas y 0 likes en el momento de la ficha, y publicación el mismo día de la fecha de referencia, lo que limita la evidencia externa de uso.
- Datos no disponibles: parámetros totales, arquitectura interna, contexto, cuantizaciones e idiomas no figuran en la información proporcionada.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1303-8933661e
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal de los combates de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de la semilla 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente de la semilla 2: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Fuente de la semilla 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v192
- Fuente de la semilla 4: https://huggingface.co/jrubiosainz/microduck-tug-r1282-178cc43f
- Fuente de la semilla 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v145
- Fuente de la cadena de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente original de la cadena de copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
