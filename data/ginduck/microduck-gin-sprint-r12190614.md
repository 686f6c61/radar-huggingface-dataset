# GinDuck/microduck-gin-sprint-r12190614

## Resumen

`GinDuck/microduck-gin-sprint-r12190614` es una política de control para el robot bípedo de código abierto microduck, desarrollado por Pollen Robotics. Se trata de un modelo de aprendizaje por refuerzo (reinforcement learning) exportado a ONNX que produce una marcha perpetua ("gait") a partir de observaciones de 61 dimensiones y 14 acciones, ejecutándose a 50 Hz. No es un modelo de lenguaje: es un controlador de locomoción para robótica.

El modelo se distribuye bajo la librería `microduck` y el pipeline `robotics`, con un repositorio de tamaño 0.0 GB (pesos muy ligeros, propios de una política de control). Según la model card, es una política "perpetual": corre de forma continua hasta que se le indica lo contrario, y se carga en un slot de política del daemon del robot mediante `robotctl`.

Su relevancia es acotada: se trata de un artefacto experimental de simulación (la propia model card indica "Simulation only"), con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados. Resulta útil como ejemplo de pipeline de RL para robótica y como política lista para cargar en el robot microduck, pero no aporta datos de entrenamiento detallados ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control por aprendizaje por refuerzo (detalles de red no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; observación de 61 dimensiones, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red neuronal (capas, tamaño de las mismas, función de activación). Se sabe que es una política entrenada con aprendizaje por refuerzo en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, exportada desde un checkout con cambios sin confirmar. El entorno de entrenamiento es de simulación ("Simulation only").

Un detalle técnico relevante es que el normalizador de observaciones está embebido en `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto. La política recombina, semilla por semilla, ejecuciones públicas de `bp-tsuji` y `jrubiosainz`. El manifiesto sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon.

## Capacidades

- Locomoción bípeda continua ("perpetual policy"): genera una marcha que se ejecuta de forma indefinida hasta recibir una orden de parada.
- Control en tiempo real a 50 Hz con 61-D de observación y 14 acciones.
- Carga directa en el robot mediante `robotctl policy load <slot> GinDuck/microduck-gin-sprint-r12190614`.
- Normalización de observaciones integrada en el modelo ONNX.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo, por tratarse de un controlador robótico.

## Casos de uso

- Locomoción de un microduck en simulación: cargar la política en un entorno simulado para evaluar la marcha "sprint" antes de llevarla al robot físico, aprovechando que el modelo está declarado como "Simulation only".
- Pruebas de recombino de políticas: usar esta política como ejemplo de combinación de ejecuciones públicas (`bp-tsuji`, `jrubiosainz`) para experimentar con nuevas marchas en el pipeline `microduck_rl`.
- Benchmark de controladores en el ecosistema microduck: servir como referencia de política "perpetual" frente a otras políticas cargadas en slots para comparar estabilidad y velocidad de marcha.
- Integración en el daemon del robot: desplegar la política en un slot del daemon mediante `robotctl` para validar el formato `manifest.json` schema 2 y el flujo de carga de políticas.
- Investigación en RL aplicado a robótica: estudiar cómo una política exportada a ONNX con normalizador embebido simplifica la inferencia en el robot, sin necesidad de preprocesado externo.
- Competiciones y visualización: la model card referencia las carreras y copas de la Arena y la app QuackPack en iPhone, por lo que la política puede emplearse para seguir o participar en esos eventos simulados.
- Docencia y ejemplos de despliegue: usar el modelo como caso práctico de exportación ONNX y manifiesto de política en un curso de robótica o RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB y el modelo es un ONNX de política de control, por lo que el requisito de memoria es muy reducido, pero no se especifica una cifra.
- GPU recomendadas: no disponible. Al ser una política de control a 50 Hz, es probable que pueda ejecutarse en CPU o en hardware embebido del robot, pero no hay datos que lo confirmen.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: `robotctl policy load` en el daemon de microduck; inferencia ONNX (runtime no especificado).
- Latencia y throughput estimados: no disponibles; la frecuencia de control declarada es de 50 Hz.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El ecosistema microduck incluye otras políticas (por ejemplo, las ejecuciones públicas de `bp-tsuji` y `jrubiosainz` mencionadas en la model card), pero no se ofrecen sus especificaciones ni métricas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-gin-sprint-r12190614 | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas) |
| bp-tsuji (ejecución pública) | no disponible | no aplica | no disponible | no disponible | no disponible |
| jrubiosainz (ejecución pública) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card declara explícitamente "Simulation only": no hay evidencia de que la política funcione en el robot físico sin validación adicional.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sin datos de entrenamiento detallados (número de pasos, composición del dataset, método de RL) ni de arquitectura interna.
- Exportada desde un checkout con cambios sin confirmar, lo que reduce la reproducibilidad del entrenamiento.
- Sin benchmarks publicados ni métricas de rendimiento (velocidad, estabilidad, consumo).
- Modelo con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- No es un modelo de lenguaje, por lo que no aplican consideraciones de sesgo, alucinación o idioma; en su lugar, los riesgos son de seguridad física en robótica si se despliega fuera de simulación.
- No se especifican los requisitos de versión del daemon ni del runtime ONNX compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sprint-r12190614
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- App QuackPack (carreras y copas de la Arena): https://www.imundo.ch/quackpack/
