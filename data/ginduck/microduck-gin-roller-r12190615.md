# GinDuck/microduck-gin-roller-r12190615

## Resumen

`GinDuck/microduck-gin-roller-r12190615` es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo de código abierto microduck de Pollen Robotics. El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, controlando una marcha (gait) perpetua sobre ruedas ("on rollers"). Se distribuye como un archivo ONNX autocontenido (`policy.onnx`) con un `manifest.json` que sigue el esquema 2 del manifiesto de políticas del daemon de microduck.

El autor, GinDuck, indica que el modelo se ha generado recombinando por semillas ejecuciones públicas de otros usuarios (jrubiosainz y rumezhak), y que su uso está restringido a simulación. El repositorio no contiene pesos de un modelo de lenguaje ni información sobre arquitectura interna, tamaño o datos de entrenamiento, por lo que esta ficha se limita a los datos verificables de la model card y de la documentación del proyecto microduck.

El interés práctico es acotado: sirve como ejemplo de política RL exportada a ONNX para robótica de bajo coste y como punto de partida para experimentos de locomoción en el simulador de microduck. No es un modelo de propósito general ni apto para despliegue en producción fuera del ecosistema microduck.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con RL (arquitectura de red no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política reactiva; ventana de observación de 61 dimensiones por paso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red: solo indica que es una política de refuerzo para microduck con 61 dimensiones de observación, 14 acciones y frecuencia de control de 50 Hz, orientada a locomoción sobre ruedas. El normalizador de observaciones está integrado en `policy.onnx`, de modo que la política consume observaciones crudas sin preprocesado externo.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, exportado desde un checkout con cambios sin confirmar. El autor declara que el modelo recombina por semillas ejecuciones públicas de jrubiosainz y rumezhak. No se especifican número de pasos de entrenamiento, algoritmo de RL (PPO, SAC, etc.), recompensas, distribución de dominios ni detalles del simulador.

## Capacidades

- Generación de una marcha perpetua sobre ruedas: la política se ejecuta de forma continua hasta que se le indica lo contrario.
- Control en bucle cerrado a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Normalización de observaciones integrada en el grafo ONNX.
- Carga directa en el daemon de microduck mediante `robotctl policy load`.
- No dispone de capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Locomoción de microduck en simulación: cargar la política en el simulador oficial de microduck para validar la marcha sobre ruedas antes de probar en hardware.
- Benchmark de políticas RL en microduck: usar el modelo como línea base frente a otras políticas del repositorio `pollen-robotics/microduck_rl` (rama `talent-3`).
- Experimentos de recombinación por semillas: reproducir el método del autor combinando ejecuciones públicas de otros usuarios para estudiar la variabilidad de las políticas resultantes.
- Integración en pipelines de evaluación automatizada: al ser un ONNX autocontenido con normalizador incluido, se puede invocar desde un script de Python con `onnxruntime` para medir métricas de marcha (velocidad, estabilidad, consumo) en lotes.
- Docencia y prototipado en robótica de bajo coste: ejemplo completo de flujo RL → exportación ONNX → carga en robot con `robotctl`.
- Desarrollo de políticas derivadas: punto de partida para fine-tuning o para inicializar políticas de locomoción con ruedas en el simulador de microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y el archivo es un ONNX de política de control, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; al ser una política de 61 entradas y 14 salidas a 50 Hz, no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: previsiblemente sí, aunque no hay datos publicados.
- Opciones de despliegue: `onnxruntime` (CPU o GPU) y el daemon de microduck mediante `robotctl policy load <slot> GinDuck/microduck-gin-roller-r12190615`.
- Latencia y throughput: no disponibles; el control opera a 50 Hz (20 ms por paso), pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Licencia | Disponibilidad |
|---|---|---|---|---|
| GinDuck/microduck-gin-roller-r12190615 | Política RL para microduck | 61-D / 14 acciones, 50 Hz | no disponible | Hugging Face (0 descargas, 0 likes) |
| Políticas públicas de jrubiosainz (microduck) | Política RL para microduck | no disponible | no disponible | citadas como fuente de recombinación |
| Políticas públicas de rumezhak (microduck) | Política RL para microduck | no disponible | no disponible | citadas como fuente de recombinación |
| Repositorio `pollen-robotics/microduck_rl` | Código y políticas de referencia | 61-D / 14 acciones, 50 Hz | no disponible | GitHub |

No se dispone de métricas comparativas publicadas entre estas políticas.

## Limitaciones y advertencias

- Uso restringido a simulación según la model card ("Simulation only"); no hay evidencia de transferencia a hardware real.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Repositorio sin descargas ni likes y creado en 2026-12-19: no hay validación comunitaria ni informes de terceros.
- Entrenamiento exportado desde un checkout con cambios sin confirmar, lo que dificulta la reproducibilidad exacta.
- Arquitectura, número de parámetros y datos de entrenamiento no publicados.
- Dependencia estricta del ecosistema microduck: el formato `manifest.json` (esquema 2) y la interfaz de 61-D/14 acciones/50 Hz no son portables a otros robots sin adaptación.
- Riesgo de sobreajuste al simulador y a las condiciones de entrenamiento; no se documentan pruebas de robustez ante perturbaciones.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-roller-r12190615
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- QuackPack (seguimiento de carreras y copas): https://www.imundo.ch/quackpack/
