# GinDuck/microduck-gin-hill-r12190614

## Resumen

`microduck-gin-hill-r12190614` es una política de control por refuerzo (reinforcement learning) para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario GinDuck en Hugging Face. No es un modelo de lenguaje: es un controlador que recibe una observación de 61 dimensiones y emite 14 acciones a 50 Hz, pensado para ejecutarse de forma perpetua sobre el robot real o en simulación. El repositorio se distribuye como un artefacto ONNX autocontenido (`policy.onnx` con normalizador de observaciones integrado) más un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck.

La relevancia de esta ficha es acotada: se trata de un experimento comunitario de bajo perfil (0 descargas, 0 likes en el momento de la consulta), derivado de la recombinaçión de ejecuciones públicas del usuario jrubiosainz semilla a semilla, y marcado explícitamente como "simulation only" por el autor. El tamaño del repositorio es de 0,0 GB según la API de Hugging Face, lo que sugiere un artefacto muy pequeño (coherente con una política MLP/CNN de control, no con un transformer).

No hay información sobre arquitectura interna, número de parámetros, datos de entrenamiento ni resultados de benchmarks en la documentación proporcionada; todo lo que sigue refleja únicamente lo declarado en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de reinforcement learning exportada a ONNX; arquitectura interna no declarada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (artefacto ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red: solo indica que la política consume una observación de 61 dimensiones, produce 14 acciones y opera a 50 Hz de forma perpetua ("runs until told otherwise"). El normalizador de observaciones está embebido en el propio `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto. El `manifest.json` sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon de microduck.

En cuanto al entrenamiento, la card indica que el modelo fue entrenado con el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, y que se exportó desde un checkout con cambios sin confirmar. El autor describe el resultado como una recombinación, semilla a semilla, de ejecuciones públicas de jrubiosainz. No se especifican número de pasos de entrenamiento, algoritmo de RL, función de recompensa, entorno de simulación ni presupuesto computacional. Tampoco se documenta ningún proceso de RLHF, DPO ni ajuste posterior.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck: genera una marcha ("a gait") a partir de observaciones de 61 dimensiones y emite 14 acciones a 50 Hz.
- Ejecución perpetua: la política está diseñada para correr de forma continua hasta que se le indique lo contrario, no para episodios acotados.
- Carga en una ranura de política del robot mediante `robotctl policy load <slot> GinDuck/microduck-gin-hill-r12190614`.
- Normalización de observaciones integrada en el artefacto ONNX, lo que simplifica la integración en el daemon.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo: es exclusivamente un controlador motor.

## Casos de uso

- Despliegue de una marcha en el robot físico microduck: el caso de uso principal declarado por el autor es cargar la política en una ranura del daemon con `robotctl policy load` y dejar que el robot camine de forma continua; encaja porque el artefacto incluye el normalizador y el manifiesto esperado por el daemon.
- Experimentación en simulación: el autor marca el modelo como "simulation only", por lo que su uso natural es evaluar la marcha en el simulador de `microduck_rl` antes de considerar hardware real; es adecuado porque evita riesgos de daño al robot con una política no validada físicamente.
- Recombinaçión de políticas comunitarias: el modelo se obtuvo combinando ejecuciones públicas de jrubiosainz semilla a semilla, de modo que sirve como ejemplo reproducible de mezcla de políticas en el ecosistema microduck.
- Comparación de marchas en competiciones o carreras de la Arena: la card menciona el seguimiento de carreras y copas de la Arena mediante la app QuackPack, por lo que la política puede emplearse como participante en esas pruebas simuladas.
- Integración en pipelines de evaluación de políticas ONNX: al ser un ONNX autocontenido con manifiesto versionado, encaja en un banco de pruebas que cargue políticas por ranura y mida métricas de marcha (velocidad, estabilidad, consumo) de forma automatizada.
- Referencia para desarrolladores del daemon microduck: el `manifest.json` conforme al esquema 2 sirve como ejemplo práctico de empaquetado de políticas para quienes implementen cargadores o herramientas compatibles con `robotctl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB según la API de Hugging Face, lo que indica un artefacto muy pequeño, pero no se publica el número de parámetros ni el consumo real.
- GPU recomendadas: no disponible. Al ser una política de control a 50 Hz con observaciones de 61 dimensiones y 14 acciones, es razonable esperar que pueda ejecutarse en CPU, pero el autor no documenta requisitos de hardware.
- Cabe en GPU consumer: no hay dato explícito; el tamaño del artefacto sugiere que sí, sin que se pueda confirmar con cifras.
- Opciones de despliegue: el método documentado es `robotctl policy load <slot> GinDuck/microduck-gin-hill-r12190614` sobre el daemon de microduck; el artefacto es ONNX, por lo que también podría cargarse con cualquier runtime ONNX estándar (onnxruntime, etc.), aunque esto no está documentado por el autor.
- Latencia y throughput: no disponible. La card solo fija la frecuencia de control en 50 Hz, sin reportar latencia de inferencia medida.

## Comparativa con modelos similares

No disponible. La información proporcionada solo menciona las ejecuciones públicas de jrubiosainz como origen de la recombinaçión, sin datos de parámetros, contexto, rendimiento ni licencia que permitan una comparación cuantitativa con otras políticas microduck.

## Limitaciones y advertencias

- El autor marca explícitamente el modelo como "simulation only": no hay evidencia publicada de que la marcha sea segura o estable en el robot físico.
- Licencia no disponible: no se declara licencia en los metadatos ni en la model card, lo que impide determinar si el uso comercial está permitido.
- Artefacto exportado desde un checkout con cambios sin confirmar (commit `debcfcae0` de la rama `talent-3` de `pollen-robotics/microduck_rl`), lo que reduce la reproducibilidad exacta del entrenamiento.
- Procedencia por recombinaçión de ejecuciones de terceros (jrubiosainz) semilla a semilla; no se documenta el método de mezcla ni las condiciones de evaluación.
- Sin número de parámetros, arquitectura ni datos de entrenamiento publicados: es difícil auditar el comportamiento o estimar riesgos de generalización fuera del entorno de simulación usado.
- Sin métricas de rendimiento ni benchmarks: no se puede verificar la calidad de la marcha más allá de lo que afirme el autor.
- Repositorio sin descargas ni likes en el momento de la consulta y con tamaño reportado de 0,0 GB, lo que sugiere que el artefacto puede no estar completo o que la métrica de tamaño es aproximada.
- No aplica sesgo lingüístico ni riesgo de alucinación en el sentido de un modelo de lenguaje, pero sí existe riesgo de comportamiento inseguro del controlador en hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-hill-r12190614
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- App QuackPack mencionada por el autor: https://www.imundo.ch/quackpack/
- Repositorio de entrenamiento citado en la card: `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0` (sin URL directa en la información proporcionada)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck (sin URL directa en la información proporcionada)
