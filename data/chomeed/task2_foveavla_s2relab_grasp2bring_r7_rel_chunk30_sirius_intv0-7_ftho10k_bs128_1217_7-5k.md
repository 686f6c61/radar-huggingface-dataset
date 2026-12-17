# chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_7.5k

## Resumen

Checkpoint intermedio (7.500 de 15.000 actualizaciones del optimizador) de un modelo de politica robotica basado en pi0.5 con la extension FoveaVLA, especializado en prediccion de subtareas de alto nivel para una tarea de insercion de cable. Lo publica el usuario chomeed sobre el modelo base `lerobot/pi05_base` y esta entrenado con el framework LeRobot 0.6.2 sobre cinco datasets propios del dominio `hyundai_duet`.

El modelo cubre exclusivamente la fase de agarre y transporte del cable (etiquetas grasp, turn, pass y bring): desde el inicio del episodio hasta que el cable llega al puerto. La fase de insercion (align) no esta incluida en este fine-tune ni en el checkpoint del que parte, por lo que no debe emplearse para insertar el cable. La arquitectura, las entradas y la normalizacion heredan las del checkpoint anterior.

Su relevancia es acotada: se trata de un artefacto de investigacion interno con 0 descargas y 0 likes, sin licencia declarada, pensado para reproducir y continuar un pipeline de entrenamiento concreto (DAgger, RL y reetiquetado de subtareas) sobre un robot dual-arm con camaras d405, d435 y zed_mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action) con extension FoveaVLA y cabeza de prediccion de subtareas; framework LeRobot 0.6.2 (`pi05_foveavla_subtask`) |
| Parametros totales | 4.145.521.424 (4,15 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de robotica; las instrucciones textuales de subtarea se generan en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 16,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y anade FoveaVLA, un mecanismo de atencion focalizada que selecciona recortes (crops) de las imagenes de camara en funcion de la subtarea activa. Las entradas son tres fotogramas completos (d405_left, d405_right, zed_mini) mas hasta dos recortes condicionados por la subtarea previa, junto con un vector de estado de 26 dimensiones: 18 articulaciones, corriente de los pulgares izquierdo y derecho en mA, y fuerza (N) y par (N m) de la muneca izquierda con compensacion de gravedad. La salida es una accion de 18 dimensiones en forma de chunk de 30 pasos (n_action_steps = 30), relativa al estado actual salvo cuatro articulaciones del indice que se mantienen absolutas. El modelo predice primero la subtarea actual y despues las acciones; para las subtareas de insercion predice tambien las ventanas de recorte de zed_mini y d405_left (centro x, centro y, lado; 8 fotogramas hacia delante), mientras que la ventana de d435 es fija.

El entrenamiento se realizo con AdamW (lr pico 1e-05, warmup de 1000 pasos, decaimiento coseno hasta 2,5e-06 en 15.000 pasos), precision bf16 con pesos maestros en fp32 y gradient checkpointing, sobre 2 GPU B200 con batch efectivo de 128 (64 por GPU, DDP). La funcion de perdida combina flow matching mas 0,1 veces entropia cruzada de subtarea y 0,1 veces entropia cruzada de caja. Los datos son 378 episodios de los que solo se muestrean los 624.885 fotogramas (5,8 h) etiquetados como grasp, turn, pass o bring: 37 demostraciones, 251 episodios DAgger de las rondas 1 a 6, 40 episodios de RL handover y 50 episodios DAgger de ronda 7 con tomas de control por VR en el 28 % de los fotogramas. El muestreo usa ratios fijos por clase (intervenciones 0,7; demostraciones 0,25; fotogramas de robot como maximo 0,05) y sobrerrepresenta la ronda 7 unas tres veces, de modo que supone cerca del 24 % de cada batch. La perdida de entrenamiento en este paso es 0,004.

## Capacidades

- Prediccion de subtareas de alto nivel para una tarea de manipulacion robotica concreta (insercion de cable en dos manos).
- Generacion de acciones continuas de 18 dimensiones en chunks de 30 pasos, con espacio de accion relativo al estado actual.
- Atencion focalizada (FoveaVLA) con recortes de imagen condicionados por subtarea y prediccion de ventanas de recorte para zed_mini y d405_left.
- Fusion multimodal de tres camaras (d405_left, d405_right, zed_mini) mas un recorte opcional de d435.
- Integracion de estado propioceptivo y sensorial: articulaciones, corriente de pulgares, fuerza y par de muneca.
- No soporta tool calling, function calling, agentes multi-paso, vision generalista ni audio; es un modelo de politica, no un asistente conversacional.
- No cubre las subtareas 1 y 3 de la tarea Task 2 ni la fase de insercion (align).

## Casos de uso

- Investigacion en aprendizaje por imitacion con DAgger: el checkpoint sirve como punto de partida para generar nuevos episodios de politica con tomas de control humano (VR), tal como se hizo en la ronda 7 del entrenamiento.
- Reproduccion de experimentos de subtask relabelling: permite verificar el efecto del reetiquetado de subtareas y del muestreo por clase (intervenciones 0,7; demostraciones 0,25) sobre el rendimiento de la politica.
- Entrenamiento de politicas jerarquicas: la cabeza de prediccion de subtarea puede reutilizarse para estudiar como un VLA descompone una tarea larga en fases (grasp, turn, pass, bring) antes de emitir acciones.
- Estudio de atencion focalizada en robotica: los recortes condicionados por subtarea y la prediccion de ventanas permiten analizar donde mira el modelo en cada fase de la manipulacion.
- Banco de pruebas de despliegue en LeRobot: sirve para validar el pipeline de inferencia `pi05_foveavla_subtask` en LeRobot 0.6.2 sobre el robot dual-arm Hyundai Duet.
- Generacion de datos sinteticos de politica para inicializar rondas posteriores de RL o DAgger en la fase de agarre y transporte del cable.
- No es adecuado para produccion ni para tareas fuera de la fase grasp-to-bring del Task 2 del dataset hyundai_duet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de entrenamiento en el paso 7.500 (0,004), que no constituye una evaluacion comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,15 mil millones de parametros en safetensors y repo de 16,6 GB, la inferencia en bf16 requiere del orden de 8-10 GB de VRAM para pesos, mas el coste de las imagenes y del chunk de acciones.
- GPU recomendadas: el entrenamiento se realizo en 2 GPU B200 con batch efectivo de 128; para inferencia no se documentan GPU concretas.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 12 GB o mas de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070 o superiores), aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: LeRobot 0.6.2 con el tipo de politica `pi05_foveavla_subtask` y la rama `subtask2-only-new` del repositorio `HDR-SRL/lerobot_foveavla`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: el codigo no esta portado a la rama LeRobot 0.6.1 del robot, por lo que el despliegue en el robot requiere actualizar a 0.6.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (chomeed/task2_foveavla_...) | 4,15 mil millones | no disponible | no disponible | no disponible | publico en Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | publico en Hugging Face |
| chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_10k | no disponible | no disponible | no disponible | no disponible | publico en Hugging Face (checkpoint de partida) |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion de linaje entre checkpoints.

## Limitaciones y advertencias

- Cobertura funcional restringida: solo esta entrenado para las subtareas grasp, turn, pass y bring; no debe usarse para la fase de insercion (align) ni para emitir la instruccion de insertar el cable en el puerto.
- Las subtareas 1 y 3 de la tarea Task 2 no estan entrenadas.
- Checkpoint intermedio: corresponde al paso 7.500 de 15.000 actualizaciones; no es el modelo final del run.
- Dependencia de version: requiere LeRobot 0.6.2 y la rama `subtask2-only-new`; no funciona con la rama 0.6.1 del robot sin portar el codigo.
- Licencia no declarada: no hay autorizacion explicita de uso comercial ni condiciones de redistribucion.
- Sesgos y alucinacion: no se documentan sesgos conocidos; al ser un modelo de politica, el riesgo relevante es el fallo de manipulacion fisica, no la generacion de texto.
- Dependencia de calibracion sensorial: el estado incluye fuerza y par de muneca normalizados con la media del segundo previo al inicio de la insercion, y corrientes de pulgares; cambios en la calibracion del robot pueden degradar el comportamiento.
- El muestreo de datos sobrerrepresenta la ronda 7 de DAgger (aproximadamente el 24 % de cada batch), lo que puede sesgar la politica hacia las condiciones de esa ronda.
- Los recortes de imagen se desplazan hasta un 5 % durante el entrenamiento y no hay crop dropout, lo que puede reducir la robustez ante variaciones de encuadre.
- El modelo base `lerobot/pi05_base` y los datasets asociados tienen sus propias condiciones de uso, no detalladas aqui.
- Sin datos de benchmarks ni de evaluacion en robot real en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_7.5k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio de codigo (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Run de entrenamiento en Weights & Biases: https://wandb.ai/meeroro56/hyundai_duet/runs/imfj4vfk
- Dataset 1: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset 2: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset 3: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Dataset 4: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_rl_handover_261216
- Dataset 5: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r7
