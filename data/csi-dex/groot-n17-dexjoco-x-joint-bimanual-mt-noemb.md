# CSI-Dex/groot-n17-dexjoco-x-joint-bimanual-mt-noemb

## Resumen

GR00T N1.7 DexJoCo-X bimanual es un modelo de politica visomotora para manipulacion robotica diestra, desarrollado por CSI-Dex como ajuste fino del modelo base NVIDIA GR00T-N1.7-3B. El modelo ha sido entrenado sobre el conjunto de datos DexJoCo-X y esta especializado en tareas bimanuales con siete manos roboticas distintas (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand), lo que lo convierte en una politica multitarea y multi-embodiment orientada a la transferencia entre morfologias de mano.

Con 3.144.016.000 parametros y un peso de repositorio de 6,9 GB, el modelo adopta la arquitectura de GR00T N1.7, que combina un modelo de lenguaje, un codificador visual, un proyector y un modulo de difusion (DiT) para generar acciones. El ajuste fino ha sido completo (LLM, vision, proyector y DiT) durante 30.000 pasos con semilla 42 y batch global de 128, empleando el entrenador oficial Isaac-GR00T.

La relevancia de este modelo reside en su enfoque de multitarea sobre 21 celdas (3 tareas x 7 manos) y en la eliminacion del nombre de la mano del prompt, lo que obliga a la politica a inferir el embodiment a partir de la observacion. Esta decision de diseno resulta de interes para investigadores que estudian la generalizacion entre morfologias y la robustez de politicas visomotoras cuando se eliminan pistas explicitas del contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (LLM + vision encoder + proyector + DiT), ajuste fino completo |
| Parametros totales | 3.144.016.000 (3,14 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Tamano del repositorio | 6,9 GB |
| Espacio de acciones | joint space, 32-D por brazo (derecho nativo 0:32, izquierdo nativo 40:72) |
| Pasos de entrenamiento | 30.000 |
| Semilla | 42 |
| Batch global | 128 (32 x 4 en B200) |
| Entrenador | Isaac-GR00T oficial (commit 708617f) |
| Etiqueta de embodiment | NEW_EMBODIMENT para todas las manos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7, que integra un modelo de lenguaje, un codificador visual, un proyector y un modulo de difusion (DiT) para la generacion de acciones. El ajuste fino ha sido completo sobre todos los componentes (LLM, vision, proyector y DiT), partiendo de los pesos de nvidia/GR00T-N1.7-3B. El espacio de acciones es en espacio de articulaciones (joint space) con 32 dimensiones por brazo, usando los indices nativos 0:32 para el brazo derecho y 40:72 para el izquierdo.

El entrenamiento se realizo sobre DexJoCo-X training_v1, con 50 demos por celda, 3 tareas bimanuales (bimanual_microwave_cook, bimanual_photograph, bimanual_unlock_ipad) y 7 manos, sumando 21 celdas en configuracion multitarea. Se emplearon 30.000 pasos con semilla 42 y batch global de 128 distribuido en 4 GPU B200. Una innovacion destacable es la eliminacion del prefijo "Embodiment: <hand>. " del prompt mediante la funcion `clean()` de `training/dexjoco_prompt.py`, tanto en entrenamiento como en evaluacion, lo que fuerza a la politica a inferir la morfologia de la mano a partir de la observacion visual en lugar de depender de una etiqueta textual. Los pesos publicados no incluyen el estado del optimizador de DeepSpeed.

## Capacidades

- Manipulacion robotica bimanual diestra en espacio de articulaciones (joint space) con 32-D por brazo.
- Multitarea sobre 3 tareas bimanuales: cocinar en microondas, fotografiar y desbloquear un iPad.
- Soporte de multiples embodiments: 7 manos roboticas (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji, xhand).
- Inferencia del embodiment sin nombre explicito de la mano en el prompt (el prefijo "Embodiment: <hand>. " debe eliminarse en evaluacion).
- Generacion de acciones condicionada por observacion visual y prompt de tarea.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion en transferencia entre morfologias: el modelo permite evaluar como una politica visomotora generaliza entre siete manos distintas cuando se elimina la etiqueta textual del embodiment, un escenario util para estudiar robustez y sesgos de representacion.
- Automatizacion de tareas bimanuales de cocina: la politica puede ejecutar la secuencia de cocinar en microondas con dos brazos coordinados, aprovechando las 50 demos por celda del conjunto DexJoCo-X para aprender la dinamica de la tarea.
- Manipulacion fina de objetos con fotografia: el modelo puede posicionar y accionar una camara para fotografiar objetos, una tarea que requiere precision en el espacio de articulaciones y coordinacion bimanual.
- Desbloqueo de dispositivos tipo iPad: la politica puede ejecutar la secuencia de desbloqueo con gestos diestros, util como banco de pruebas para tareas de contacto y fuerza controlada.
- Benchmarking de politicas multi-embodiment: sirve como referencia para comparar el rendimiento de GR00T N1.7 frente a otros ajustes finos sobre el mismo conjunto de datos y las mismas 21 celdas.
- Despliegue en laboratorio con Isaac-GR00T: al usar el entrenador oficial y la etiqueta NEW_EMBODIMENT, el modelo se integra en pipelines de evaluacion existentes en simulacion o en robot real con las manos soportadas.
- Estudio de ablacion del prompt: al requerir la eliminacion del prefijo de embodiment, el modelo es adecuado para experimentos que midan el impacto de las pistas textuales en el rendimiento de la politica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 6,9 GB en safetensors, lo que da una referencia del orden de magnitud de los pesos en precision de entrenamiento.
- GPU recomendadas: el entrenamiento se realizo en 4 GPU B200; para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: el modelo se entrena con el entrenador oficial Isaac-GR00T (commit 708617f); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este tipo de politica visomotora.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Espacio de acciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CSI-Dex/groot-n17-dexjoco-x-joint-bimanual-mt-noemb | 3,14 B | no disponible | joint, 32-D por brazo | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B (modelo base) | ~3 B | no disponible | no disponible | no disponible | Hugging Face |
| Otros ajustes finos de GR00T N1.7 sobre DexJoCo-X | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta especificada en la informacion disponible, por lo que no se puede confirmar el uso comercial; es necesario consultar la model card y la licencia del modelo base nvidia/GR00T-N1.7-3B.
- El modelo depende de la eliminacion del prefijo "Embodiment: <hand>. " en evaluacion; si no se aplica la funcion `clean()` de `training/dexjoco_prompt.py`, el rendimiento puede degradarse respecto al entrenamiento.
- Esta especializado en 3 tareas bimanuales y 7 manos concretas; no se ha documentado su comportamiento fuera de ese conjunto.
- Los pesos publicados no incluyen el estado del optimizador de DeepSpeed, lo que limita la reanudacion exacta del entrenamiento.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al tratarse de una politica visomotora, el riesgo principal es la generalizacion limitada a las condiciones de entrenamiento.
- No se documentan capacidades multilingues ni de texto general, al ser un modelo orientado a control robotico.

## Enlaces

- Hugging Face: https://huggingface.co/CSI-Dex/groot-n17-dexjoco-x-joint-bimanual-mt-noemb
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Codigo de entrenamiento: https://github.com/HyeonseokE/cross_dex
