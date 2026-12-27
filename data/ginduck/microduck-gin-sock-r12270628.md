# GinDuck/microduck-gin-sock-r12270628

## Resumen

Microduck-gin-sock-r12270628 es una política de control para el robot bípedo microduck de Pollen Robotics, publicada por el usuario GinDuck bajo el identificador de modelo "QuackPack Sock r27". Se distribuye en formato ONNX y está pensada para ejecutarse en bucle perpetuo sobre el robot: genera una marcha (gait) que se carga en una ranura de política del daemon `robotctl` y se mantiene activa hasta que se sustituye.

El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, lo que corresponde a la interfaz estándar del firmware de microduck. Es un artefacto de inferencia muy pequeño (el repositorio ocupa 0.0 GB, lo que indica que el único archivo relevante es `policy.onnx` más el `manifest.json` que sigue el esquema 2 del manifiesto de políticas de microduck). No hay información sobre una arquitectura de red concreta, número de parámetros ni longitud de contexto, porque no se trata de un modelo de lenguaje sino de una política de reinforcement learning.

Su relevancia es acotada pero clara: sirve como ejemplo de distribución reproducible de políticas RL entrenadas en simulación para robótica de bajo coste, con un flujo de despliegue en una sola línea de comandos (`sudo robotctl policy load <slot> GinDuck/microduck-gin-sock-r12270628`). El autor advierte explícitamente que es "simulation only", es decir, no validada en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de reinforcement learning exportada a ONNX; no se especifica la topología de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (política de control); no disponible |
| Tipos de cuantizacion | no disponible (se distribuye un `policy.onnx` ya exportado; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`), acompañado de `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura de la red neuronal. Lo que sí documenta es la interfaz: 61 dimensiones de observación y 14 acciones a 50 Hz, compatible con el microduck de Pollen Robotics. El modelo se describe como una "perpetual policy" (política perpetua), es decir, diseñada para no terminar por sí sola: mantiene el ciclo de control hasta que se le indica lo contrario, y se carga en una ranura de política del robot.

En cuanto al entrenamiento, la model card aporta la referencia exacta del repositorio y la revisión: `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`. Menciona que la exportación se hizo desde un checkout con cambios sin confirmar (uncommitted changes), lo que afecta a la reproducibilidad exacta del artefacto. También indica que la política "recombina runs públicos de alinalabaz y jrubiosainz, semilla por semilla", lo que sugiere una estrategia de mezcla o selección de políticas procedentes de ejecuciones públicas de entrenamiento en RL, no un entrenamiento desde cero con un dataset propio. No se documentan volúmenes de entrenamiento, número de pasos, recomposición del dataset, ni uso de RLHF/DPO.

Un detalle técnico relevante para el despliegue: el normalizador de observaciones está incorporado (baked in) dentro de `policy.onnx`, de modo que el operador debe alimentar observaciones en bruto (raw observations). Esto simplifica la integración pero impide reutilizar el modelo con una normalización distinta.

## Capacidades

- Generación de marcha perpetua para el robot bípedo microduck a partir de observaciones sensoriales de 61 dimensiones.
- Emisión de 14 acciones a una frecuencia de control de 50 Hz.
- Control en bucle cerrado sin condición de terminación propia ("runs until told otherwise").
- Carga mediante el daemon `robotctl` en una ranura de política, con reemplazo por otras políticas sin reiniciar el robot.
- Normalización de observaciones integrada en el propio modelo ONNX.
- No incluye capacidades de lenguaje, visión, tool calling, agentes, razonamiento multi-paso ni multilingüismo: es un artefacto de control motor.
- No se documenta soporte de modo de pensamiento (etiquetas think) ni ninguna otra capacidad cognitiva.

## Casos de uso

- Marcha por defecto en simulación: cargar `policy.onnx` en el simulador o en una ranura del microduck para disponer de una gait que se mantiene activa indefinidamente, útil como línea base antes de probar políticas propias entrenadas en `microduck_rl`.
- Benchmark interno de políticas: al ser perpetua y reproducible mediante commit, sirve para comparar en el simulador otras políticas entrenadas en la rama `talent-3` frente a una referencia estable.
- Pruebas de integración del daemon `robotctl`: validar el flujo `policy load` con un artefacto real que sigue el esquema 2 del manifiesto y el normalizador embebido, sin necesidad de entrenar una política.
- Investigación en RL aplicado a robótica de bajo coste: usar el repositorio `pollen-robotics/microduck_rl` y esta política como punto de partida para experimentos de recombinación de runs públicos, tal y como el autor describe.
- Docencia y demostraciones de robótica bípeda: el flujo de carga en una línea permite mostrar el paso de una política RL entrenada en simulación a un robot o simulador en clase o en demos.
- Seguimiento de competiciones en la app QuackPack: la model card enlaza la aplicación del autor para seguir las carreras y copas de la Arena, por lo que el artefacto sirve como policy participante en ese ecosistema de pruebas.
- No es adecuado para despliegue en hardware real en producción, dado el aviso explícito "simulation only".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, éxito de marcha, velocidad, consumo ni comparaciones con otras políticas del ecosistema microduck.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y solo contiene `policy.onnx` y `manifest.json`, por lo que la inferencia debería caber en un modelo de red muy reducido, pero no se publica la huella real de memoria.
- GPU recomendadas: no disponible. Por la naturaleza del artefacto (14 acciones a 50 Hz, observación de 61 dimensiones), la inferencia en CPU es plausible, pero no hay datos publicados.
- Cabe en GPU de consumo: muy probablemente sí, dado el tamaño del archivo, pero no se ha confirmado en la información disponible.
- Opciones de despliegue: exportación ONNX estándar; el flujo documentado es el daemon `robotctl` de microduck mediante `sudo robotctl policy load <slot> GinDuck/microduck-gin-sock-r12270628`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. La carga está pensada para ejecutarse a 50 Hz, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-gin-sock-r12270628 | no disponible | no aplica | sin benchmarks publicados | no disponible | Hugging Face, ONNX + manifest |
| R-Gym / políticas en `pollen-robotics/microduck_rl` | no disponible | no aplica | no disponible | ver repositorio | repositorio GitHub |
| Runs públicos de alinalabaz y jrubiosainz | no disponible | no aplica | no disponible | no disponible | no disponible |

No hay información suficiente en la búsqueda proporcionada para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Aviso explícito del autor: "Simulation only". No hay evidencia en la model card de validación en el robot físico; su uso en hardware debe considerarse no verificado.
- Exportado desde un checkout con cambios sin confirmar (`uncommitted changes`), lo que compromete la reproducibilidad exacta respecto al commit `debcfcae0` de la rama `talent-3`.
- Licencia no disponible: no se puede asumir permiso de uso comercial, redistribución ni modificación.
- Política recombinada de runs públicos de terceros (`alinalabaz`, `jrubiosainz`, semilla por semilla); las condiciones de uso de esos runs no se detallan.
- Sin benchmarks publicados: no hay cifras de estabilidad de la marcha, tolerancia a perturbaciones, consumo ni velocidad alcanzada.
- Normalizador embebido en `policy.onnx`: no es reutilizable con observaciones ya normalizadas ni con esquemas de observación distintos de las 61 dimensiones documentadas.
- Al ser una política perpetua, no tiene condición de parada propia; el operador debe gestionar la carga y descarga de ranuras de política.
- No dispone de idiomas, capacidades de lenguaje ni interfaz conversacional: cualquier expectativa en ese sentido queda fuera del alcance del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-r12270628
- Repositorio de la política: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL (rama `talent-3`, commit `debcfcae0`): https://github.com/pollen-robotics/microduck_rl
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
