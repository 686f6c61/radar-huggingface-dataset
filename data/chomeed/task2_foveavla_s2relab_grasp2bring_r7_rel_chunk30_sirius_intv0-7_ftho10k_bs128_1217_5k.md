# chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_5k

## Resumen

`chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_5k` es un checkpoint de politica robotica basada en el modelo fundacional `lerobot/pi05_base` (pi0.5), extendido con el modulo FoveaVLA para prediccion de subtareas de alto nivel. Lo publica el usuario `chomeed` dentro de un flujo de trabajo de investigacion sobre manipulacion bimanual, y se enmarca en la tarea 2 (insercion de cable) de un dataset denominado `hyundai_duet`.

El modelo resuelve un problema muy concreto: controlar un robot bimanual durante la fase de "grasp to bring" (agarre, giro de cabeza, hand-over y aproximacion al puerto), es decir, todo lo previo a la insercion del cable. Predice primero la subtarea actual y despues genera una secuencia de 30 acciones (chunk 30) condicionada por esa subtarea, usando tres camaras completas (`d405_left`, `d405_right`, `zed_mini`), recortes opcionales segun la subtarea y un vector de estado de 26 dimensiones.

Es relevante porque documenta una receta reproducible de fine-tuning con datos mixtos de demostracion, DAgger y RL, con normalizacion heredada del checkpoint base y un esquema de muestreo por clases (intervenciones 0.7, demostraciones 0.25, frames de robot <= 0.05). El checkpoint corresponde al paso 5.000 de 15.000 actualizaciones del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (pi05) con extension FoveaVLA y cabeza de prediccion de subtareas (`pi05_foveavla_subtask`) |
| Parametros totales | 4.145.521.424 (4,15 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada multimodal: 3 frames completos + hasta 2 recortes + estado de 26-D) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenamiento en bf16 con master weights fp32) |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `lerobot` 0.6.2) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se entrena con la variante `pi05_foveavla_subtask` de la libreria `lerobot_foveavla` (rama `subtask2-only-new`), junto con `lerobot_sirius`. La politica predice primero la subtarea actual mediante una cabeza de clasificacion (perdida CE) y despues genera acciones condicionadas por esa subtarea. Ademas, predice ventanas de recorte (crop) para `zed_mini` y `d405_left` (3 valores por ventana: centro x, centro y, lado; 8 frames hacia delante), con una perdida CE de caja. La perdida total es `flow + 0.1 x subtask CE + 0.1 x box CE`.

La salida es un chunk de 30 acciones de 18 dimensiones (espacio de accion relativo al estado actual, `use_relative_actions=true`), con cuatro articulaciones mantenidas en absoluto (`right_index_joint2`, `right_index_joint3`, `left_index_joint2`, `left_index_joint3`). El estado de 26 valores incluye 18 articulaciones, corriente del pulgar izquierdo y derecho (mA), y fuerza (N) y par (N m) de la muneca izquierda compensados por gravedad y puestos a cero con la media del segundo previo al inicio de la insercion.

El entrenamiento usa AdamW con lr pico 1e-5, warmup de 1000 pasos y decaimiento coseno hasta 2.5e-6 en 15.000 pasos; batch efectivo 128 (64 por GPU en 2x B200, DDP, acumulacion 1), precision bf16 con master weights fp32 y gradient checkpointing. La perdida de entrenamiento en este paso es 0.005. Los datos proceden de 378 episodios, de los que solo se muestrean los 624.885 frames (5,8 h) etiquetados como grasp, turn, pass y bring: 37 demostraciones, 251 episodios DAgger de rondas 1-6, 40 episodios de RL de hand-over y 50 episodios DAgger de ronda 7. El muestreo por clases usa intervenciones 0.7, demostraciones 0.25 y frames de robot como maximo 0.05, con los frames de ronda 7 muestreados 3 veces mas que otros (aproximadamente 24% de cada batch). Los recortes de `d435` (ventana fija x 400-1120 sobre 1280x720) solo aparecen en frames de pass y en el 70% de los episodios durante el primer segundo de bring; las ventanas de crop se desplazan hasta un 5% en entrenamiento y no hay crop dropout.

## Capacidades

- Prediccion de subtareas de manipulacion: clasifica la subtarea actual (grasp, turn, pass, bring) antes de generar acciones.
- Generacion de acciones continuas en chunk de 30 pasos, en espacio relativo al estado actual.
- Percepcion multimodal: 3 camaras completas (`d405_left`, `d405_right`, `zed_mini`) mas recortes condicionales segun la subtarea.
- Prediccion de ventanas de atencion (crop) para `zed_mini` y `d405_left` a 8 frames vista.
- Integracion de estado propioceptivo de 26 dimensiones (articulaciones, corriente de pulgares, fuerza y par de muneca).
- Soporte de tool calling / function calling: no disponible (modelo de robotica, no de lenguaje).
- Soporte de agentes y razonamiento multi-paso: parcial, mediante la descomposicion en subtareas y el chunking de acciones.
- Capacidades multilingues: no disponible.
- Modo de pensamiento explicito: no disponible.

## Casos de uso

- Control de brazo robotico bimanual en tareas de agarre y hand-over: el modelo recibe las tres camaras y el estado de 26-D y emite chunks de 30 acciones para ejecutar grasp, turn y pass de forma encadenada.
- Aproximacion al puerto antes de la insercion: se usa hasta el final de la fase de approach, donde el modelo predice la subtarea `bring` y genera la trayectoria relativa al estado.
- Fine-tuning posterior sobre nuevos datos de DAgger: al estar construido sobre `pi05_base` y documentar la receta de muestreo por clases, sirve como punto de partida para rondas adicionales de intervencion humana.
- Investigacion en prediccion de subtareas: la cabeza de subtareas y la perdida CE asociada permiten estudiar la descomposicion jerarquica de tareas de manipulacion.
- Evaluacion de esquemas de atencion foveal: las ventanas de crop predichas para `zed_mini` y `d405_left` permiten comparar estrategias de atencion selectiva frente a entrada completa.
- Generacion de datos sinteticos de politica: al ser un checkpoint intermedio (5.000 de 15.000 pasos), puede usarse para analizar la evolucion del rendimiento durante el entrenamiento.
- Integracion en pipelines de robotica con LeRobot 0.6.2: el modelo se carga con `--policy.type=pi05_foveavla_subtask --policy.pretrained_path=lerobot/pi05_base` y se ejecuta en el bucle de control del robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de entrenamiento en el paso 5.000 (0.005), que no constituye una evaluacion de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,15 mil millones de parametros, en bf16 los pesos ocupan aproximadamente 8,3 GB, mas overhead de activaciones y buffers de vision.
- GPU recomendadas: el entrenamiento se realizo en 2x B200 con 64 muestras por GPU; para inferencia se puede usar una GPU con al menos 16-24 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo RTX 4090) en bf16; en cuantizacion de 8 bits o inferior cabria en GPUs de 12-16 GB, aunque no se documentan formatos cuantizados.
- Opciones de despliegue: LeRobot 0.6.2 con `lerobot_foveavla` (rama `subtask2-only-new`) y `lerobot_sirius`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_5k` | 4,15 B | 3 camaras + hasta 2 crops + estado 26-D; chunk 30 | perdida de entrenamiento 0.005 en paso 5.000; sin benchmarks publicados | no disponible | Hugging Face, 0 descargas, 0 likes |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| `chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_10k` | no disponible | misma arquitectura y entradas | no disponible | no disponible | Hugging Face (checkpoint de partida) |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El checkpoint no cubre la subtarea `align and insert the cable into the port`: no se entreno con frames etiquetados como align y no debe usarse para insertar el cable.
- Las subtareas 1 y 3 de la tarea 2 no estan entrenadas.
- Requiere LeRobot 0.6.2; el codigo no esta portado a la rama 0.6.1 del robot.
- Es un checkpoint intermedio (5.000 de 15.000 pasos), por lo que su rendimiento final no esta garantizado.
- La normalizacion heredada del checkpoint base debe respetarse; cambiarla puede degradar el comportamiento.
- El recorte de `d435` solo aparece en frames de pass y en el 70% de los episodios durante el primer segundo de bring, lo que introduce dependencia del contexto de entrenamiento.
- No se especifica licencia, lo que impide confirmar si el uso comercial esta permitido.
- Riesgo de alucinacion en la prediccion de subtareas: la cabeza de clasificacion puede emitir etiquetas incorrectas si la escena se aleja de la distribucion de entrenamiento.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: no aplica (modelo de robotica, no de lenguaje).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_5k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Checkpoint de partida: `chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_10k` (referenciado en la model card, sin URL explicita)
- Repositorio de codigo: https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Run de entrenamiento (WandB): https://wandb.ai/meeroro56/hyundai_duet/runs/imfj4vfk
- Dataset 1: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset 2: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset 3: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Dataset 4: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_rl_handover_261216
- Dataset 5: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r7
