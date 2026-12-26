# DenRakEiw/microduck-git-pull-force-v17b-169006

## Resumen

`DenRakEiw/microduck-git-pull-force-v17b-169006` es una política de control por refuerzo para el robot bípedo de bajo coste [microduck](https://github.com/pollen-robotics/microduck) de Pollen Robotics, distribuida en formato ONNX y con el pipeline `robotics`. La política se ejecuta de forma perpetua (un tipo de marcha cargado en un slot de política) sobre una interfaz de 61 dimensiones de observación y 14 dimensiones de acción a 50 Hz.

El modelo es un *remix* (finetune) de `alinalabaz/microduck-tug-rating-v25` y combina dos componentes en un mismo archivo: una red propia de Tug of War entrenada por autoaprendizaje a partir de checkpoints propios, y cinco combates de rating implementados como cintas de acción fijas, tres de ellas heredadas sin cambios de la entrada base y dos mejoradas mediante búsqueda local del autor.

Su relevancia es muy acotada: se trata de un artefacto de investigación en simulación (el propio README advierte que no es para un robot real), sin descargas ni *likes*, con repositorio de tamaño 0.0 GB y publicado el 26 de diciembre de 2026. No es un modelo de lenguaje ni un modelo multimodal: no existen pesos de LLM, tokenizador, ventana de contexto ni capacidades de generación de texto asociadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico, exportada a ONNX; tipo exacto (p. ej. MLP) no disponible |
| Parametros totales | no disponible (repo de 0.0 GB; número de pesos no publicado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; ventana de observación de 61 dimensiones a 50 Hz) |
| Tipos de cuantizacion | no disponible; el artefacto se publica directamente como ONNX con normalizador de observaciones integrado |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La política consume observaciones brutas de 61 dimensiones (el normalizador está integrado en `policy.onnx`, por lo que no requiere preprocesado externo) y produce 14 acciones a 50 Hz de forma continua hasta que se le indique lo contrario. El archivo empaqueta dos partes: una red de *cup network* para los combates de Tug of War, entrenada por autoaprendizaje con checkpoints propios promediados, y cinco cintas de acción fijas para los combates de rating.

Las cintas de seeds 3, 4 y 5 (168.82380, 169.46701 y 168.55683 cm) coinciden con las de `alinalabaz/microduck-tug-rating-v25`. Las seeds 1 y 2 (169.05606 y 169.12675 cm) parten de las cintas de esa entrada (169.05503 y 169.12669 cm) y se mejoraron mediante búsqueda local. El linaje incluye `jrubiosainz/microduck-tug-r26-ef18844f`, `jrubiosainz/microduck-tug-r27-8ad6477d`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` y `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, además de "GinDuck's Tug Norris".

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. No se documentan número de tokens, tamaño de dataset, algoritmo de RL concreto (PPO, SAC, etc.), ni procesos de RLHF/DPO, por lo que todos esos datos quedan como no disponibles.

## Capacidades

- Generación de una marcha perpetua (política de control continuo) para el robot bípedo microduck en simulación.
- Control a 50 Hz con observaciones de 61 dimensiones y acciones de 14 dimensiones.
- Ejecución de combates de Tug of War mediante la red de cup.
- Reproducción determinista de cinco combates de rating mediante cintas de acción fijas (seeds 1 a 5), con distancias registradas.
- Carga directa en un robot o simulador mediante `robotctl policy load`.
- Exportación en ONNX con normalizador incluido.
- No soporta: generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, function calling, agentes, ni capacidades multilingües.

## Casos de uso

- Simulación de marcha en el simulador de microduck: cargar la política en un slot y ejecutar bucles de evaluación para medir estabilidad y distancia recorrida, aprovechando su naturaleza perpetua a 50 Hz.
- Experimentación en Tug of War simulado: usar la red de cup para disputar combates contra otras políticas y comparar resultados con los 168-169 cm de referencia publicados.
- Reproducción de benchmarks internos de rating: las cintas fijas de las seeds 1 a 5 permiten repetir exactamente los cinco combates y verificar la reproducibilidad de las cifras declaradas.
- Base para finetuning en RL: sirve como punto de partida para nuevos experimentos con `pollen-robotics/microduck_rl` (rama y commit documentados).
- Investigación sobre autoaprendizaje y promediado de checkpoints: la *cup network* documentada como entrenada por self-play con checkpoints promediados es un caso de estudio de estas técnicas.
- Docencia y prototipado con hardware de bajo coste: integrar el ONNX en el daemon de políticas de microduck para demostrar el flujo completo de carga de políticas sin entorno de entrenamiento.
- Validación de la interfaz `manifest.json` (esquema 2): útil para desarrolladores que implementen o verifiquen el formato de manifiesto de políticas del daemon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de lenguaje. Los únicos valores numéricos disponibles son las distancias de los cinco combates de rating (en cm):

| Combate (seed) | Distancia (cm) | Origen |
|---|---|---|
| 1 | 169.05606 | Mejorada por búsqueda local sobre la tape de 169.05503 |
| 2 | 169.12675 | Mejorada por búsqueda local sobre la tape de 169.12669 |
| 3 | 168.82380 | Heredada de `alinalabaz/microduck-tug-rating-v25` |
| 4 | 169.46701 | Heredada de `alinalabaz/microduck-tug-rating-v25` |
| 5 | 168.55683 | Heredada de `alinalabaz/microduck-tug-rating-v25` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y no se publica el número de parámetros, pero una política de control a 50 Hz en ONNX suele ser de tamaño reducido.
- GPU recomendadas: no disponible; por el tamaño aparente del artefacto es previsible que se ejecute en CPU o en cualquier GPU consumer.
- Cabe en GPU consumer: previsible sí (ONNX de tamaño despreciable), aunque no hay datos explícitos de latencia ni de compatibilidad verificada.
- Opciones de despliegue: el propio daemon de microduck mediante `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17b-169006`; sesión de inferencia ONNX genérica. No se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de lenguaje).
- Latencia y throughput estimados: no disponible; el único dato de frecuencia es la tasa de control de 50 Hz del robot.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Rendimiento documentado | Licencia |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v17b-169006` | Este modelo (remix) | no disponible | no aplica (61 obs. a 50 Hz) | Seeds 1-5: 168.56-169.47 cm | no disponible |
| `alinalabaz/microduck-tug-rating-v25` | Base declarada (finetune) | no disponible | no aplica | Seeds 1-5 base: 169.05503 y 169.12669 cm (mejoradas en este modelo); 3, 4 y 5 idénticas | no disponible |
| `jrubiosainz/microduck-tug-r26-ef18844f` | Fuente del linaje | no disponible | no aplica | no disponible | no disponible |
| `jrubiosainz/microduck-tug-r27-8ad6477d` | Fuente del linaje | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- **Solo simulación**: el README declara explícitamente "Simulation only, not for a real robot"; no debe cargarse en hardware físico.
- Licencia no disponible: sin ese dato, no puede asumirse uso comercial ni redistribución.
- El modelo está etiquetado como remix de `alinalabaz/microduck-tug-rating-v25` e incorpora material de terceros (alinalabaz, jrubiosainz, GinDuck); el autor pide abrir una discusión si algún autor se opone, lo que indica una situación de atribución no resuelta.
- Exportado desde un checkout con cambios sin confirmar (commit `6c0b5d452`), por lo que la reproducibilidad exacta del entrenamiento no está garantizada.
- Cero descargas y cero *likes*; creado y actualizado el mismo día (26 de diciembre de 2026), sin validación de la comunidad.
- Tres de las cinco cintas de rating no son trabajo propio: provienen sin modificaciones de la entrada base.
- Las cintas de acción fijas son una aproximación determinista, no una política entrenada, en los cinco combates de rating.
- No es un modelo de lenguaje ni dispone de ventana de contexto, idiomas ni capacidad de generación de texto; cualquier uso en ese sentido carece de base.
- No se dispone de datos de sesgo, alucinación o robustez ante variaciones de la simulación.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v25
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento (`microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`): https://github.com/pollen-robotics/microduck_rl
- Fuente de linaje: https://huggingface.co/jrubiosainz/microduck-tug-r26-ef18844f
- Fuente de linaje: https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d
- Fuente de linaje: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Fuente de linaje: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
