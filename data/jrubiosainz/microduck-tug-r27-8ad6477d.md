# jrubiosainz/microduck-tug-r27-8ad6477d

## Resumen
`jrubiosainz/microduck-tug-r27-8ad6477d` es una política de control para robótica desarrollada por el usuario de Hugging Face jrubiosainz, publicada como un modelo de fusión (merge) de diecisiete políticas previas de la comunidad Microduck. Su propósito no es el procesamiento de lenguaje natural, sino actuar como controlador en la simulación "Tug of War" de la Microduck Arena, una competición de robots articulados en MuJoCo.

Se trata de un entry de hackeo por búsqueda: el autor parte de los mejores resultados publicados por seed y aplica una búsqueda local sobre las últimas acciones de cada "bout" (combate), conservando un cambio solo cuando la puntuación de la Arena mejora. El modelo se distribuye en formato ONNX y se ejecuta mediante la librería `microduck`, con una política de SHA-256 `8ad6477d...` verificada en dos procesos Linux x86_64 independientes.

Su relevancia es limitada y específica: es un líder de tabla dentro de la Microduck Arena para la tarea "Tug of War", con una media de 169,005706 cm. El autor advierte explícitamente de que es "solo simulación" y "no es un controlador para un robot real".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (no se especifica tipo: MLP/transformer); librería `microduck` |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en la model card; el modelo es un merge de fuentes sin licencia declarada y de `alexhegit` (Apache-2.0) |
| Formato de pesos | ONNX |
| Pipeline | `robotics` |
| Tarea | Control de política en la Microduck Arena (Tug of War) |
| SHA-256 de la política | `8ad6477d767b5e4491aaaff3b5c5f5a2fcb5fa4cf8648e773858fb2371185048` |
| Modelos base | 17 políticas de `alinalabaz`, `DenRakEiw`, `rumezhak`, `alexhegit`, `jrubiosainz` |
| Relación con base | `merge` |

## Arquitectura y entrenamiento
La model card no describe la arquitectura de red detallada (número de capas, dimensiones, activaciones ni tipo de red). El modelo se publica bajo la librería `microduck`, con pesos en formato ONNX, y está destinado a inferencia en simulación con MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre numpy 2.4.1. No se ha realizado entrenamiento desde cero: es un merge y una búsqueda sobre políticas existentes.

El proceso de creación es una búsqueda local: para cada uno de los cinco bouts de rating (Seeds 1 a 5), se parte del mejor resultado publicado por la comunidad para ese seed y se modifican unas pocas acciones cerca del final del bout, re-ejecutando el episodio con el código de la Arena y aceptando el cambio solo si mejora. Las primeras 26 acciones de cada bout quedan intactas. El resto de bouts (incluidos todos los de copa) se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, que es a su vez un fine-tuning de `alinalabaz` sobre `rumezhak/tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/songkran-duck-tug14`. No se mencionan datos de entrenamiento, RLHF ni DPO, por ser un modelo de robótica.

## Capacidades
- Control de política para la tarea "Tug of War" en la Microduck Arena (simulación MuJoCo).
- Ejecución de bouts de rating (Seeds 1 a 5) y bouts de copa.
- Reproducibilidad verificada en dos procesos Linux x86_64 independientes con idsénticos resultados y traza.
- Distribución en ONNX para inferencia multiplataforma con ONNX Runtime.
- No soporta generación de texto, código, matemáticas, visión, tool calling, agentes ni razonamiento multilingüe.
- Etiquetas de la model card: `microduck`, `microduck-policy`, `microduck-arena`, `robotics`, `onnx`.

## Casos de uso
- Experimentación en la Microduck Arena: sirve como entry de referencia para medir la calidad de políticas de Tug of War y comparar mejoras por seed. Es adecuado porque la model card proporciona resultados exactos por seed (169,05420 cm, 169,12669 cm, 168,82380 cm, 169,46701 cm y 168,55683 cm).
- Investigación en búsqueda local sobre políticas: el método (modificar las últimas acciones y aceptar solo si mejora) se puede replicar para estudiar optimización de políticas por búsqueda de recompensa con el simulador como oráculo.
- Reproducibilidad de experimentos: el SHA-256 y el `x86-replay-receipt.json` permiten auditar que dos ejecuciones dan el mismo resultado, algo útil para demostrar fiabilidad de un pipeline de simulación.
- Benchmark de infraestructura de simulación: se puede usar para validar que una instalación de MuJoCo 3.10.0 + ONNX Runtime 1.24.4 + numpy 2.4.1 ofrece resultados idénticos a la referencia del runner 5.
- Estudios de federación de políticas: al ser un merge de 17 políticas, permite analizar cómo se combinan redes de distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit) y comparar el efecto del merge frente a las fuentes individuales.
- Docencia en control y simulación robótica: ofrece un caso concreto de política ONNX en arena competitiva, con métricas medibles por seed y trazabilidad de resultados.
- Base para explorar el resto de tareas de la Arena (bouts de copa): el resto de bouts se juegan con la red de `tug-cup8-a66-g66-centre`, por lo que es útil como punto de partida para estudios sobre esa red.

## Benchmarks y rendimiento
Resultados de la model card (distancia en centímetros por seed, task Tug of War):

| Bout | Resultado (cm) | Origen del bout |
|---|---|---|
| Seed 1 | 169,05420 | `alinalabaz/tug-rating-v24` (169,05416 cm); la búsqueda añade 0,000042 cm |
| Seed 2 | 169,12669 | `jrubiosainz/tug-cup8-a66-g66-centre` (169,12659 cm); la búsqueda añade 0,000095 cm |
| Seed 3 | 168,82380 | `alinalabaz/tug-rating-v23` (168,82331 cm) sobre `DenRakEiw/git-pull-force-v16-169004`; la búsqueda añade 0,000489 cm |
| Seed 4 | 169,46701 | `jrubiosainz/tug-cup8-a66-g66-centre` (169,46693 cm); la búsqueda añade 0,000077 cm |
| Seed 5 | 168,55683 | `alinalabaz/tug-rating-v24` (168,55683 cm); sin cambios |
| **Media** | **169,005706** | |

La model card no aporta resultados de MMLU, HumanEval, GSM8K ni benchmarks de modelos de lenguaje, por no ser un modelo de ese tipo. Los únicos datos cuantitativos son los resultados de sus bouts en la Arena.

## Requisitos de hardware
- VRAM estimada: no disponible. No se indica número de parámetros ni tamaño de los tensores ONNX (el tamaño del repo figura como 0,0 GB en los metadatos).
- GPU recomendadas: no disponible. La model card no indica GPU; las características de la Arena apuntan a ejecución sobre CPU en Linux x86_64.
- Ejecución en CPU: sí, verificado en dos procesos Linux x86_64 independientes sobre el runner 5 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: no disponible, no se documenta.
- Despliegue: `microduck` (librería declarada) con ONNX Runtime; el simulador MuJoCo 3.10.0 es necesario para los bouts. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Solo se indica que la ejecución es determinista (mismos resultados y traza en dos procesos).

## Comparativa con modelos similares
No disponible: no hay tablas comparativas formales del modelo frente a referencias. En cualquier caso, las políticas directamente comparables son las empleadas como origen de la búsqueda:

| Política | Resultado / relación | Declarado por la model card |
|---|---|---|
| `alinalabaz/tug-rating-v24` | Seed 1: 169,05416 cm; Seed 5: 168,55683 cm | Origen de dos bouts de rating |
| `alinalabaz/tug-rating-v23` | Seed 3: 168,82331 cm (sobre `DenRakEiw/git-pull-force-v16-169004`) | Origen de Seed 3 |
| `jrubiosainz/tug-cup8-a66-g66-centre` | Seed 2: 169,12659 cm; Seed 4: 169,46693 cm | Origen de Seeds 2 y 4 |
| `rumezhak/tug-cup7-tug14-search-own` | Base de `tug-cup8-a66-g66-centre` | Fuente de la red de copa |
| `DenRakEiw/songkran-duck-tug14` | Base de `tug-cup7-tug14-search-own` | Fuente de la red de copa |

La model card no publica comparaciones de licencia ni de contexto (no aplica) ni de otros modelos equiparables fuera de esta cadena.

## Limitaciones y advertencias
- Solo simulación: la model card indica explícitamente que no es un controlador para un robot real. No debe usarse en hardware físico.
- Licencia: la model card no declara licencia. Las fuentes de `alexhegit` son Apache-2.0 (texto incluido en el `NOTICE`), pero las demás fuentes "no declaran licencia" y el autor indica que no se ha relicenciado ninguna de sus obras y que no pidió permiso previo. Uso comercial no claro.
- Procedencia y permisos: si algún autor de las fuentes se opone, la model card invita a abrir una discusión en el repositorio; no existe acuerdo previo documentado con los autores de las políticas base.
- Mejoras marginales: las mejoras de la búsqueda son muy pequeñas en algunos seeds (0,000042 cm en Seed 1, 0,000077 cm en Seed 4) y nulas en Seed 5; la ganancia frente a las políticas fuente es sub-milimétrica.
- Reproducibilidad dependiente de la versión: los resultados se obtuvieron con versiones concretas (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1) en el runner 5; otras versiones podrían dar resultados distintos.
- Sin parámetros públicos: no se especifica el tamaño del ONNX ni el número de parámetros, lo que complica predecir coste de memoria en cadenas externas a la Arena.
- Sin datos de idiomas, sesgos o alucinaciones aplicables: el modelo no es de lenguaje, por lo que esos range son no disponibles.
- Camino de ejecución no documentado: no se detallan instrucciones de uso, entradas o salidas del ONNX más allá de la referencia al simulador y a la Arena.

## Enlaces
- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base `alinalabaz/microduck-tug-rating-v24`: https://huggingface.co/alinalabaz/microduck-tug-rating-v24
- Modelo base `alinalabaz/microduck-tug-rating-v23`: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Modelo base `DenRakEiw/microduck-git-pull-force-v16-169004`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
- Repositorio con `x86-replay-receipt.json` y `NOTICE`: https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d/tree/main
- Papers o blogs adicionales: no disponibles en la información proporcionada.
