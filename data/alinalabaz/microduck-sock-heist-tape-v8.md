# alinalabaz/microduck-sock-heist-tape-v8

## Resumen

`alinalabaz/microduck-sock-heist-tape-v8` es una política robótica en simulación publicada por alinalabaz para la competición Microduck Arena (tarea Sock Heist de 6 m). Se distribuye como un único fichero ONNX que recibe 61 observaciones y emite 14 acciones, y no contiene ninguna red neuronal: almacena cinco cintas de acciones en bucle abierto, una por semilla oficial, y selecciona la cinta correspondiente identificando la semilla a partir de los ángulos articulares de la pose inicial.

El interés del repositorio es metodológico más que arquitectónico: es un remix de las políticas `DenRakEiw/microduck-sockrates-v2-4648` y `DenRakEiw/microduck-sockrates-v1-4660`, sobre las que se aplicó una búsqueda local del tiempo de finalización modificando valores de acción individuales del tramo final, verificado en el simulador exacto. El resultado medido con el evaluador oficial (`arena.evaluate`) es un tiempo medio de 4.645 s con 5/5 semillas completadas, frente a los 4.648 s de `sockrates-v2-4648`.

Es relevante como ejemplo de política "tape replay" para entornos deterministas y como caso de estudio de atribución y licencias en modelos derivados: el autor declara explícitamente que no hay licencia upstream y que la política solo funciona en las cinco semillas oficiales. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal: fichero ONNX con tablas de acciones en bucle abierto (5 cintas, una por semilla) y enrutado por ángulos articulares de la pose inicial |
| Parametros totales | No disponible (sin red neuronal; no se publica el recuento de pesos ni el tamaño del fichero ONNX) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible; la política está condicionada por la acción anterior en la propia cinta (enrutado de un paso) |
| Tipos de cuantizacion | No disponible; el artefacto distribuido es ONNX |
| Idiomas soportados | No aplica (política de control robótico, sin entrada ni salida de texto) |
| Licencia | No disponible; el autor declara que no hay licencia declarada para las cintas upstream y que no se afirma ni concede ninguna |
| Formato de pesos | ONNX (un único fichero) |

Otros datos del repositorio: `library_name: microduck`, `pipeline_tag: robotics`, `base_model_relation: finetune`, modelos base `DenRakEiw/microduck-sockrates-v2-4648` y `DenRakEiw/microduck-sockrates-v1-4660`. Interfaz: 61 observaciones de entrada, 14 acciones de salida.

## Arquitectura y entrenamiento

No hay entrenamiento en el sentido habitual. La política es un programa determinista empaquetado en ONNX que contiene cinco cintas de acciones en bucle abierto, una por cada semilla oficial de la Arena. En inferencia, el modelo reconoce la semilla a partir de los ángulos articulares de la pose inicial y reproduce la cinta asociada, indexándola con la acción que emitió un paso antes. Al no existir red neuronal, no hay generalización fuera de las semillas memorizadas.

Las cintas proceden de las políticas de DenRakEiw: `v2` corresponde a `DenRakEiw/microduck-sockrates-v2-4648@dfd6a4dfc0315aaf972ec0f3b599b9718c0eb9ca` y `v1` a `DenRakEiw/microduck-sockrates-v1-4660@108f254268f276cd3fb01c4ffb602492831b6496`. Las semillas 3 y 4 se reproducen sin cambios desde `v2`; las semillas 1, 2 y 5 conservan la cinta de origen hasta los pasos 211, 227 y 165 respectivamente y modifican solo el tramo final. La cadena upstream documentada por DenRakEiw parte de `rumezhak/microduck-sock-heist-composite-v19` (semillas 2 y 4) y `rumezhak/microduck-sock-heist-composite-v18` (semillas 1, 3 y 5), con agradecimientos a bp-tsuji y HlibPlakhtii (movimiento de salida sprint), lphatnguyen, jrubiosainz y a1rb4Ck.

La innovación técnica local es una búsqueda local sobre el tiempo de finalización restringida a valores de acción individuales del tramo de finish, evaluada en el simulador exacto y guiada por la observación de límite de motor descrita por DenRakEiw (retroceder un objetivo hasta el borde de lo que el motor puede dar antes de cambiarlo). Cada trayectoria modificada cruza un paso de temporización de 5 ms.

| Semilla | Tiempo origen (s) | Tiempo aquí (s) | Pasos de control distintos del origen |
|---|---:|---:|---|
| 1 | 4.527329 (v2) | 4.523832 | 39 de 252, ninguno antes del paso 211 |
| 2 | 4.964701 (v1) | 4.959231 | 43 de 273, ninguno antes del paso 227 |
| 3 | Sin cambios (v2) | 4.545 | No disponible (se reproduce la cinta de origen) |
| 4 | Sin cambios (v2) | 4.525 | No disponible (se reproduce la cinta de origen) |
| 5 | 4.674835 (v2) | 4.669292 | 41 de 259, ninguno antes del paso 165 |

## Capacidades

- Reproducción determinista de cinco trayectorias de locomoción y manipulación (tarea Sock Heist de 6 m) en el simulador de Microduck Arena.
- Identificación de la semilla de evaluación a partir de los ángulos articulares de la pose inicial.
- Emisión de 14 acciones por paso a partir de 61 observaciones, con enrutado interno por la acción previa.
- Ejecución en bucle abierto: no incorpora realimentación del estado del entorno más allá del enrutado por acción previa.
- Exportación como fichero ONNX único, apto para ejecutarse en réplicas x86-64 del evaluador de la Arena.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio ni multilingüismo.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin modo de pensamiento ni etiquetas think.

## Casos de uso

- Evaluación comparativa en Microduck Arena: la política sirve como entrada de referencia de 4.645 s de media y 5/5 semillas completadas, utilizable como línea base frente a políticas neuronales o de búsqueda en la misma tarea de 6 m.
- Estudio de atribución y procedencia en modelos derivados: el repositorio documenta la cadena completa de dependencias (v19/v18 de rumezhak, v1/v2 de DenRakEiw) con hashes de commit, lo que permite auditar qué aporta cada autor en un resultado final.
- Análisis de técnicas de búsqueda local sobre controllers: los datos por semilla muestran que 39–43 cambios de acción en el tramo final bastan para recortar entre 3.5 y 5.4 ms, un experimento reproducible para estudiar la sensibilidad temporal de controladores.
- Validación de réplicas del simulador: al comparar los tiempos entre el evaluador oficial y una réplica x86-64 exacta, el repositorio sirve para verificar que una reimplementación reproduce la dinámica con precisión de milisegundos.
- Pruebas de infraestructura de inferencia ONNX para robótica simulada: un grafo ONNX pequeño con 61 entradas y 14 salidas es un caso ligero para probar runtimes, integración con `microduck` y pipelines de carga de artefactos.
- Ejemplo docente sobre riesgos de sobreajuste a semillas: la política ilustra un caso extremo de memorización (solo se evalúan las cinco semillas oficiales) y de limitaciones de licencia en artefactos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento es la evaluación oficial de la tarea.

| Métrica | microduck-sock-heist-tape-v8 | DenRakEiw/microduck-sockrates-v2-4648 |
|---|---|---|
| Tiempo medio, evaluador oficial (`arena.evaluate`, x86-64 Linux) | 4.645 s | 4.648 s |
| Tiempos por semilla (1–5) | 4.525 / 4.960 / 4.545 / 4.525 / 4.670 s | No disponible (solo la media) |
| Semillas completadas | 5/5 | No disponible |
| Evaluación fuera de las 5 semillas oficiales | No evaluada | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el artefacto es un único ONNX sin red neuronal cuyas tablas se cargan en memoria de host, y el repositorio ocupa 0.0 GB, por lo que cabe holgadamente en cualquier equipo que ejecute el simulador.
- GPU recomendadas: no disponibles; el cuello de botella es la simulación física, no la inferencia de la política. El autor solo reporta ejecución en Linux x86-64 con el evaluador oficial.
- GPU de consumo: no disponible como requisito; no se documenta necesidad de GPU para la política en sí.
- Opciones de despliegue: runtime ONNX con la librería `microduck` dentro del evaluador `arena.evaluate`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles de forma aislada; el único dato es el tiempo de tarea (4.645 s de media) medido en el simulador, que incluye la dinámica del entorno.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (s) | Semillas | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| alinalabaz/microduck-sock-heist-tape-v8 | ONNX, cintas en bucle abierto | 4.645 | 5/5 completadas | No disponible | Repositorio público, 0 descargas |
| DenRakEiw/microduck-sockrates-v2-4648 | Política Microduck (modelo base) | 4.648 | No disponible | No disponible | Público |
| DenRakEiw/microduck-sockrates-v1-4660 | Política Microduck (modelo base) | No disponible | No disponible | No disponible | Público |
| rumezhak/microduck-sock-heist-composite-v18 / v19 | Políticas Microduck upstream | No disponible | No disponible | No disponible | Público |

La diferencia frente a `sockrates-v2-4648` es de 3 ms en la media oficial, procedente únicamente de las semillas 1, 2 y 5; las semillas 3 y 4 se reproducen sin cambios.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real y que está destinado únicamente al entorno simulado.
- Sobrespecialización extrema: la política reproduce cinco cintas memorizadas; cualquier semilla o condición fuera de las cinco oficiales no está evaluada y, previsiblemente, no funcionará.
- Ausencia de red neuronal: no hay capacidad de generalización, adaptación a perturbaciones ni realimentación del estado del entorno.
- Licencia no declarada: no hay licencia upstream sobre las cintas de origen y el autor no afirma ni concede licencia alguna; el uso comercial debe considerarse no permitido hasta que se aclare.
- Cadena de autoría compleja: el artefacto es un remix de políticas de DenRakEiw, que a su vez derivan de `rumezhak/microduck-sock-heist-composite-v18` y `v19`, con créditos a bp-tsuji, HlibPlakhtii, lphatnguyen, jrubiosainz y a1rb4Ck; cualquier uso debe revisar esa cadena.
- Riesgo de alucinación no aplicable (no genera texto), pero sí riesgo de falsa confianza en métricas: el 5/5 completadas solo aplica al conjunto de cinco semillas replayed in-sample.
- Dependencia de una réplica exacta del evaluador en x86-64: los tiempos reportados son sensibles a la implementación del simulador y a la temporización de 5 ms por paso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso independiente ni de validación externa.
- Los resultados de la búsqueda web asociados a esta consulta no están relacionados con el modelo (proxy SOCKS5 en Firefox para Android) y no aportan información técnica relevante.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v8
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base v2: https://huggingface.co/DenRakEiw/microduck-sockrates-v2-4648 (commit `dfd6a4dfc0315aaf972ec0f3b599b9718c0eb9ca`)
- Modelo base v1: https://huggingface.co/DenRakEiw/microduck-sockrates-v1-4660 (commit `108f254268f276cd3fb01c4ffb602492831b6496`)
- Upstream v19: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v19
- Upstream v18: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v18
- Versión anterior del mismo autor: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v7
