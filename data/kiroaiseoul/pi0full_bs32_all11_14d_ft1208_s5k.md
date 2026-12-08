# kiroaiseoul/pi0full_bs32_all11_14D_ft1208_s5k

## Resumen

pi0full_bs32_all11_14D_ft1208_s5k es un ajuste fino completo (full fine-tune) del modelo de robotica pi0 (Physical Intelligence, familia pi-zero) publicado por el usuario kiroaiseoul en Hugging Face. Se trata de un checkpoint intermedio (paso 5000 de una ejecucion de 10 000 pasos) obtenido por warm start desde otro ajuste previo del mismo autor (`pi0full_bs32_all11_14D_ft1101_s10k`). El modelo resuelve el problema de control visomotor para manipulacion robotica: dado un historial de observaciones (imagenes de camaras y estado del robot en 14 dimensiones) y una instruccion de tarea, predice acciones motoras.

El modelo tiene 3.501.372.176 parametros (3,5 mil millones) almacenados en safetensors, con un repositorio de 7,0 GB, y se distribuye en el ecosistema LeRobot, la libreria de Hugging Face para aprendizaje por imitacion en robotica. La arquitectura subyacente es pi0, un modelo vision-language-action (VLA) basado en un transformer con flujo de acciones, aunque la model card no detalla la configuracion interna.

Es relevante como ejemplo de pipeline de ajuste fino iterativo sobre datos de robot real: mezcla de episodios de recuperacion (recovery), reutilizacion ponderada de datos antiguos y entrenamiento en una sola GPU H100 de 80 GB. No obstante, es un artefacto de investigacion con cero descargas y sin licencia declarada, por lo que su uso en produccion requiere cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0 (vision-language-action, transformer con head de acciones; detalles internos no disponibles) |
| Parametros totales | 3.501.372.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (modelo de robotica, no conversacional) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (todos los parametros, no LoRA) del pi0 original, un VLA que combina un backbone vision-language con un modulo de generacion de acciones. La model card no especifica el numero de capas, dimensiones ocultas ni el mecanismo exacto de decodificacion de acciones; solo confirma que se entrena en precision bf16 con la libreria LeRobot y que la entrada de estado/accion es de 14 dimensiones (sufijo `14D`).

El entrenamiento parte del checkpoint `pi0full_bs32_all11_14D_ft1101_s10k` (paso 10 000, revision 1f56b0f) y ejecuta 10 000 pasos adicionales con batch 32, learning rate 2,5e-5 y semilla 1000 sobre una unica NVIDIA H100 80GB HBM3 en RunPod. Este checkpoint corresponde al paso 5000. El dataset `all11_new_recovery_mix_14D_1208` contiene 3325 de 5877 episodios (1 197 257 frames) e incorpora 56 episodios nuevos de recuperacion replicados x12 (17,0 % de los frames de entrenamiento), episodios antiguos de recuperacion x3, datos de las tareas `task07_open_refrigerator_new` y `task11_place_beaker_on_the_shelf_1028` x4, datos antiguos de la etapa 7 al 1/3 y demos antiguas de las etapas 2 y 4 al 7,5 % de los frames de su etapa. Las estadisticas de normalizacion son las de `all11_recovery_merged_14D_2094data`. No se documenta uso de RLHF, DPO ni innovaciones de decodificacion especulativa.

## Capacidades

- Control visomotor de robot manipulador: predice acciones de 14 dimensiones a partir de observaciones visuales y estado del robot.
- Ejecucion de tareas de manipulacion instruidas: apertura de frigorifico, colocacion de vaso en estante, entre otras tareas del dataset `all11`.
- Aprendizaje por imitacion: entrenado sobre demostraciones teleoperadas, no sobre refuerzo.
- Recuperacion de errores: el dataset incorpora episodios especificos de recovery, lo que sugiere capacidad de retomar la tarea tras fallos.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; la ejecucion de tareas es de horizonte corto por politica.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): vision como entrada; audio y modo de razonamiento no disponibles.

## Casos de uso

- Manipulacion robotica en laboratorio: usar el checkpoint como politica para un brazo robot en tareas de pick-and-place y apertura de puertas, aprovechando el ajuste sobre episodios de recuperacion para tolerar fallos intermedios.
- Investigacion en aprendizaje por imitacion: servir de punto de partida (warm start) para nuevos ajustes finos sobre datasets propios, dado que el autor ya documenta una cadena de checkpoints encadenados.
- Evaluacion comparativa de estrategias de mezcla de datos: el modelo permite estudiar el efecto de ponderar datos antiguos (1/3, 7,5 %) y replicar episodios de recuperacion (x12) sobre el rendimiento final.
- Reproduccion de pipelines LeRobot: integrarlo en scripts de entrenamiento y evaluacion de LeRobot para validar flujos de full fine-tune en una sola GPU.
- Benchmarking de hardware para robotica: medir throughput y latencia de inferencia de un VLA de 3,5 B parametros en H100 y en GPUs de consumo con cuantizacion.
- Prototipado de tareas domesticas: probar la politica en entornos simulados o de laboratorio para tareas como abrir el frigorifico o colocar objetos en estanterias antes de escalar a datos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 7 GB solo para pesos (3,5 B parametros x 2 bytes), mas memoria para activaciones y buffers de imagen; en la practica se recomienda al menos 16-24 GB.
- GPU recomendadas: NVIDIA H100 80GB (la usada en entrenamiento), A100 40/80 GB, L40S; para inferencia cabe en RTX 4090 (24 GB) con margen.
- Cabe en GPU de consumo: si, en RTX 4090 y potencialmente en RTX 3090 (24 GB); en GPUs de 12-16 GB requeriria cuantizacion, cuyos formatos no estan documentados.
- Opciones de despliegue: LeRobot (libreria nativa); vLLM, llama.cpp, Ollama y TGI no estan confirmados para este tipo de modelo VLA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0full_bs32_all11_14D_ft1208_s5k | 3,5 B | no disponible | VLA robotica | no disponible | Hugging Face (0 descargas) |
| pi0 (original, Physical Intelligence) | no disponible en la informacion | no disponible | VLA robotica | no disponible | no disponible en la informacion |
| pi0full_bs32_all11_14D_ft1101_s10k (checkpoint padre) | no disponible | no disponible | VLA robotica | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: es el paso 5000 de una ejecucion de 10 000 pasos, no el modelo final; su rendimiento puede ser inferior al del checkpoint completo.
- Licencia no declarada: no hay permiso explicito de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Sesgos: al entrenarse sobre un dataset privado de un unico entorno robotico, la politica esta sesgada hacia esas tareas, camaras y morphologia; no generaliza a otros robots sin reentrenamiento.
- Riesgo de alucinacion: en un VLA se traduce en acciones fisicas incorrectas o inseguras; requiere limites de seguridad y supervision humana.
- Limitaciones de contexto e idioma: no documentadas; al ser un modelo de robotica, no procesa lenguaje conversacional general.
- Cero descargas y cero likes: sin validacion externa de la comunidad; la reproducibilidad depende de la disponibilidad del dataset y del checkpoint padre.
- Trazabilidad: depende de la revision 1f56b0f del checkpoint padre y de revisiones concretas de los datasets; si esos artefactos cambian, el resultado no es reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiroaiseoul/pi0full_bs32_all11_14D_ft1208_s5k
- Checkpoint padre: https://huggingface.co/kiroaiseoul/pi0full_bs32_all11_14D_ft1101_s10k
- Dataset de entrenamiento: https://huggingface.co/datasets/kiroaiseoul/all11_new_recovery_mix_14D_1208
- Libreria LeRobot: https://github.com/huggingface/lerobot
- Paper de pi0 (Physical Intelligence): no disponible en la informacion proporcionada
