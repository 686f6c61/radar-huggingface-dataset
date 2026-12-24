# GinDuck/microduck-gin-sock-r12240939

## Resumen
`microduck-gin-sock-r12240939` es una política de control por refuerzo (reinforcement learning) para el robot bípedo microduck de Pollen Robotics. El modelo, publicado por el usuario GinDuck, recibe una observación de 61 dimensiones y emite 14 acciones a 50 Hz para generar una marcha continua y perpetua, es decir, la política no tiene condición de terminación y se ejecuta hasta que se le indica lo contrario. Se exporta en formato ONNX con el normalizador de observaciones integrado en `policy.onnx` y se despliega en el robot cargándola en una ranura de política mediante `robotctl policy load`.

La relevancia de esta pieza es acotada: no se trata de un modelo de lenguaje ni de un sistema de propósito general, sino de un artefacto de locomoción entrenada en el repositorio `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`). Según la model card, el resultado es exclusivamente de simulación y recombina ejecuciones públicas de otros autores (DenRakEiw y rumezhak, semilla por semilla), por lo que debe interpretarse como un ejercicio de locomoción de bípedo pequeño y no como un controlador validado en hardware real.

El repositorio asociado tiene un tamaño de 0,0 GB, sin descargas ni valoraciones en el momento de la consulta, y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (reinforcement learning), exportada en ONNX; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control continuo, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de políticas microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Comportamiento | Política perpetua con marcha continua sin condición de parada |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna de la red (capas, función de activación, tamaño de capa oculta). Lo documentado es la interfaz: una observación de 61 dimensiones y 14 acciones a 50 Hz, característica de los espacios de observación y acción del bípedo microduck. Toda la política, incluido el normalizador de observaciones, queda embebida en `policy.onnx`, lo que permite alimentar observaciones brutas directamente desde el daemon sin preprocesado externo.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`. La exportación se hizo desde un checkout con cambios sin confirmar, lo que reduce la reproducibilidad exacta del artefacto. El autor indica que el modelo se obtuvo combinando, semilla por semilla, ejecuciones públicas de DenRakEiw y rumezhak, y que el entrenamiento es únicamente en simulación. No se documenta número de pasos de entrenamiento, configuración del simulador, recompensa ni proceso de recompilación de datos.

## Capacidades
- Locomoción bípeda continua: genera una marcha perpetua a 50 Hz hasta que se descarga la política.
- Control de bajo nivel: traduce una observación de 61 dimensiones en 14 comandos de actuación.
- Integración aplicada: el normalizador de observaciones está embebido en el ONNX, por lo que la política consume observaciones sin procesar.
- Despliegue en el daemon: carga directa en una ranura de política mediante el comando `robotctl policy load <slot> GinDuck/microduck-gin-sock-r12240939`.
- Metadatos compatibles: `manifest.json` sigue el esquema 2 del manifiesto de políticas microduck.
- No dispone de soporte de tool calling, agentes, razonamiento simbólico, visión, audio ni capacidades multilingües, al no ser un modelo generativo de lenguaje.

## Casos de uso
- Investigación en locomoción de bípedos pequeños: la política sirve como línea base de gait para experimentos en el simulador del microduck, comparando el número de pasos hasta la caída con otras políticas de la misma familia.
- Validación de la tubería `robotctl`: usar la política como artefacto de prueba para verificar la carga de ranuras, la compatibilidad del manifiesto del esquema 2 y la decodificación ONNX dentro del daemon de Pollen Robotics.
- Experimentos de diversidad de marchas: la combinación de ejecuciones de DenRakEiw y rumezhak semilla por semilla produce variantes de comportamiento; el artefacto permite estudiar cuánta diversidad de marcha surge de recombinar políticas entrenadas por separado.
- Pruebas de simulación a 50 Hz: el modelo es adecuado para pipelines de evaluación en bucle cerrado donde se mide la estabilidad de la marcha durante periodos largos sin intervención.
- Docencia y demostración en robótica: ejemplifica una política de RL exportada a ONNX con normalizador incluido y un manifiesto de despliegue, útil para explicar el ciclo entrenamiento-simulación-exportación-carga.
- Comparación entre políticas del mismo entorno: al compartir espacio de observación (61) y de acción (14), puede compararse de forma directa contra otras políticas microduck del mismo formato y frecuencia de control.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, número de pasos antes de caída, distancia recorrida, velocidad ni comparativas con políticas de referencia.

## Requisitos de hardware
- VRAM: no disponible; el tamaño del repositorio es de 0,0 GB y la model card no declara número de parámetros ni tamaño del archivo ONNX.
- GPU: no se declara ninguna GPU recomendada; por el tamaño aparentemente reducido del artefacto, es razonable esperar que se ejecute en CPU, aunque no hay confirmación en la información disponible.
- GPU de consumo: no disponible como recomendación del autor; no se puede confirmar ni descartar.
- Despliegue: en el robot mediante `robotctl policy load <slot> GinDuck/microduck-gin-sock-r12240939`; el runtime subyacente es ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el único requisito temporal documentado es la frecuencia de control de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Observacion / accion | Frecuencia | Licencia | Estado |
|---|---|---|---|---|---|
| microduck-gin-sock-r12240939 | Política RL para microduck (ONNX) | 61 / 14 | 50 Hz | no disponible | Publicado, solo simulación, recombinación |
| Políticas públicas de DenRakEiw | Política RL para microduck | no disponible | no disponible | no disponible | Fuente citada por el autor |
| Políticas públicas de rumezhak | Política RL para microduck | no disponible | no disponible | no disponible | Fuente citada por el autor |

No se dispone de datos de rendimiento comparativos entre estas políticas; la comparación es solo de procedencia y formato.

## Limitaciones y advertencias
- Entrenamiento exclusivamente en simulación: no hay evidencia de transferencia válida a hardware real.
- Artefacto recompuesto: el autor declara que combina ejecuciones públicas de DenRakEiw y rumezhak semilla por semilla, por lo que el comportamiento no proviene de un entrenamiento end-to-end único.
- Reproducibilidad reducida: el modelo se exportó desde un checkout con cambios sin confirmar (rama `talent-3`, commit `debcfcae0`).
- Sin licencia declarada: no hay permiso explícito de uso comercial ni de redistribución concedido por el autor.
- Sin parámetros documentados: no se conoce el número de parámetros, el tamaño del ONNX ni el consumo de recursos, lo que impide estimar su comportamiento en plataformas embebidas concretas.
- Política perpetua: al no tener condición de terminación, la caída o la degradación de la marcha debe ser detectada por el sistema de control externo.
- Dependencia de la pila de Pollen Robotics: requiere el daemon microduck con soporte de manifiesto de esquema 2 y el runtime ONNX; no es un modelo portable a otros frameworks.
- Sin datos de sesgo, alucinación ni cobertura multilingüe: no aplican porque no es un modelo de lenguaje, pero tampoco se documenta el espacio de escenarios de entrenamiento, por lo que se desconoce su robustez ante perturbaciones.
- Sin validación independiente: 0 descargas y 0 valoraciones en el momento de la consulta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-r12240939
- Repositorio microduck (daemon y política): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`
- Documentación del manifiesto: `docs/policy-manifest.md` en el repositorio del daemon
- Aplicación QuackPack (seguimiento de carreras Arena): https://www.imundo.ch/quackpack/
