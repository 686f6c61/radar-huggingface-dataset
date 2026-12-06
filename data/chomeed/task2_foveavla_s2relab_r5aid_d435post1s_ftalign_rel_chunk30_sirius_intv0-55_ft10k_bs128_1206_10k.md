# chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_10k

## Resumen

Este repositorio contiene un checkpoint de política robótica denominado `task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_10k`, desarrollado por el usuario `chomeed`. Se trata de un ajuste fino del modelo base `lerobot/pi05_base` (la política pi0.5 de Physical Intelligence integrada en LeRobot) enriquecido con la extensión FoveaVLA, que añade predicción de subtareas de alto nivel y atención selectiva sobre regiones de la imagen (recortes o crops). El modelo está especializado en una única tarea de manipulación robótica: la inserción de un cable con dos brazos, concretamente la subtarea 2 de la tarea 2 de un entorno denominado Hyundai Duet.

El checkpoint corresponde a la actualización de optimizador 10.000 de un total de 20.000, y se obtiene como ajuste fino de un checkpoint anterior (el «1204 10k»). El modelo procesa tres cámaras a resolución completa (dos RealSense D405 y una ZED Mini) más hasta dos recortes dependientes de la subtarea, junto con un vector de estado de 26 dimensiones que incluye posiciones articulares, corriente de los pulgares y fuerzas y pares de la muñeca. La salida es una secuencia de 30 acciones de 18 dimensiones expresadas de forma relativa al estado actual.

La relevancia de este modelo es acotada: no es un modelo de propósito general, sino un artefacto de investigación muy específico dentro de un pipeline de aprendizaje por imitación y DAgger para robótica bimanual. Su interés radica en la arquitectura FoveaVLA (atención focalizada guiada por subtarea) y en la estrategia de muestreo SIRIUS, que prioriza marcos de intervención humana sobre demostraciones y rollouts autónomos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action) con extensión FoveaVLA y cabeza de predicción de subtareas; transformer multimodal con flow matching para acciones |
| Parametros totales | 4.145.521.424 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa 3 marcos completos + hasta 2 recortes por consulta; horizonte de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible (modelo de robótica; las etiquetas de subtarea están en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, una implementación de la política pi0.5 de tipo vision-language-action que combina un codificador visual, un modelo de lenguaje y un decodificador de acciones basado en flow matching. Sobre esta base, la extensión FoveaVLA introduce una cabeza de predicción de subtareas: el modelo primero escribe la subtarea actual (por ejemplo, «grasp the cable with the right hand» o «align and insert the cable into the port») y después genera las acciones condicionadas por esa subtarea. Además, FoveaVLA predice ventanas de recorte (centro x, centro y y lado) sobre las cámaras ZED Mini y D405 izquierda, con 8 marcos de antelación, lo que permite un procesamiento focalizado en la región de interés (el puerto de inserción) sin perder el contexto global de los marcos completos.

El entrenamiento se realizó con LeRobot 0.6.2 sobre la rama `subtask2-only-new` del repositorio `lerobot_foveavla`, con un batch efectivo de 128 (64 por GPU en 2 B200 con DDP), optimizador AdamW con learning rate pico de 1e-5, warmup de 1000 pasos y decaimiento coseno hasta 2.5e-6 en 20.000 pasos. Se usó precisión bf16 con pesos maestros en fp32 y gradient checkpointing. La función de pérdida combina flow matching, entropía cruzada de subtarea con peso 0.1 y entropía cruzada de caja (recorte) con peso 0.1. El conjunto de datos comprende 328 episodios y 707.000 marcos: 37 demostraciones, 211 episodios DAgger de las rondas 1 a 5 y 80 episodios de entrenamiento de un dataset de alineación e inserción. El muestreo SIRIUS asigna proporciones fijas por clase: 55% a marcos de intervención, 35% a demostraciones, 10% a rollouts autónomos y 0% a los 3 segundos previos a una intervención. La normalización emplea los cuantiles exactos del 1% y 99% sobre todos los marcos, almacenados en los ficheros `policy_preprocessor_*` y `policy_postprocessor_*` del repositorio.

## Capacidades

- Predicción de subtareas de alto nivel: el modelo genera la etiqueta de la subtarea actual antes de emitir acciones, lo que permite interpretar su intención y condicionar el comportamiento.
- Generación de acciones bimanuales de 18 dimensiones en chunks de 30 pasos, con acciones relativas al estado actual salvo cuatro articulaciones de índice que se mantienen absolutas.
- Atención visual focalizada (FoveaVLA): selecciona automáticamente ventanas de recorte sobre las cámaras ZED Mini y D405 izquierda para centrarse en el puerto de inserción durante la fase de alineación e inserción.
- Fusión multimodal de tres cámaras (D405 izquierda, D405 derecha, ZED Mini) más un vector de estado de 26 dimensiones que incluye posiciones articulares, corriente de los pulgares y fuerza/par de la muñeca.
- Condicionamiento por fuerza: integra lecturas de fuerza (N) y par (N·m) compensadas por gravedad y normalizadas respecto al instante previo a la inserción.
- No soporta tool calling ni function calling: es una política robótica, no un modelo de lenguaje conversacional.
- No soporta agentes multi-paso en el sentido de LLM; su «razonamiento» se limita a la predicción de la subtarea inmediata.
- Capacidades multilingües: no aplicables; las etiquetas de subtarea están en inglés y el modelo no genera lenguaje libre.

## Casos de uso

- Inserción de cables bimanual en línea de montaje: el modelo está entrenado específicamente para agarrar un cable con la mano derecha, girar la cabeza, pasarlo a la mano izquierda y alinearlo e insertarlo en un puerto. Se usaría consultando la política cada 30 pasos de control sobre las tres cámaras y el estado de 26 dimensiones.
- Investigación en aprendizaje por imitación con DAgger: sirve como punto de partida para experimentar con la estrategia de muestreo SIRIUS (55% intervenciones, 35% demostraciones, 10% rollouts) y evaluar su efecto en tareas de precisión.
- Estudio de atención visual focalizada en VLA: permite analizar cómo la predicción de ventanas de recorte (FoveaVLA) mejora la inserción al concentrar la percepción en el puerto, comparándolo con la política base sin recortes.
- Ajuste fino sobre nuevos conjuntos de datos de manipulación bimanual: al estar construido sobre `lerobot/pi05_base` y LeRobot 0.6.2, puede reentrenarse con datos propios de otra tarea siguiendo el mismo pipeline (`pi05_foveavla_subtask`).
- Evaluación de condicionamiento por fuerza en robótica de precisión: el vector de estado incluye fuerza y par de la muñeca, lo que permite estudiar políticas que reaccionan a la retroalimentación háptica durante la inserción.
- Reproducción de experimentos de roboótica con hardware Hyundai Duet: el checkpoint está pensado para desplegarse en el robot con LeRobot 0.6.1 (aunque el código solo está portado a 0.6.2), lo que facilita la comparación de checkpoints intermedios del mismo entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la pérdida de entrenamiento en el paso 10.000 (0,006), que no es comparable con métricas estándar de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.145 millones de parámetros, en bf16 se requieren aproximadamente 8,3 GB solo para pesos, más memoria para activaciones de las tres cámaras y los recortes, por lo que se estima un mínimo práctico de 16-24 GB.
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA B200; para inferencia se recomienda al menos una GPU con 24 GB (RTX 4090, L40S, A100 40 GB) para operar con margen.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bf16, aunque no se confirma en la información disponible.
- Opciones de despliegue: LeRobot 0.6.2 con el paquete `lerobot_policy_pi05_foveavla` y la política `PI05FoveaVLASubtaskPolicy`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política VLA de robótica).
- Latencia y throughput: no disponibles. La model card indica consultar cada 30 pasos de control, lo que sugiere un bucle de inferencia a baja frecuencia acorde con el horizonte de acción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi05 + FoveaVLA subtask) | 4.145 M | no disponible | Inserción de cable bimanual (Hyundai Duet, subtarea 2) | no disponible | Hugging Face (chomeed) |
| lerobot/pi05_base | no disponible | no disponible | Política VLA generalista pi0.5 | no disponible | Hugging Face (lerobot) |
| Checkpoint «1204 10k» (predecesor) | no disponible | no disponible | Misma tarea, sin el ajuste fino de alineación | no disponible | Referenciado en la model card |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo altamente especializado: solo está entrenado para la subtarea 2 de la tarea 2 (inserción de cable); las subtareas 1 y 3 no están entrenadas y el modelo no las cubrirá.
- Dependencia de hardware concreto: requiere las cámaras D405 izquierda, D405 derecha y ZED Mini, además de un estado de 26 dimensiones con fuerza y par; no funcionará con otra configuración sensorial sin reentrenamiento.
- Incompatibilidad de versión: el código solo está portado a LeRobot 0.6.2, mientras que el robot emplea la rama 0.6.1; el despliegue directo en el robot no está soportado todavía según la model card.
- Riesgo de alucinación: como política de imitación, puede generar acciones incorrectas o inseguras fuera de la distribución de entrenamiento (nuevas posiciones del cable o del puerto); no hay mecanismo de verificación explícito.
- Sesgos de datos: el conjunto de entrenamiento tiene 328 episodios y 707.000 marcos de un único entorno (Hyundai Duet), con sobrerrepresentación de marcos de intervención humana (55%) frente a rollouts autónomos (10%), lo que puede limitar la robustez en ejecución autónoma prolongada.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue productivo.
- Idiomas: no aplicable; las etiquetas de subtarea están en inglés y el modelo no genera lenguaje natural libre.
- Checkpoint intermedio: corresponde al paso 10.000 de 20.000, por lo que no es el modelo final del entrenamiento y su rendimiento puede ser inferior al de checkpoints posteriores.
- Sin datos de benchmarks ni de latencia: no es posible estimar su rendimiento comparativo ni sus requisitos de tiempo real a partir de la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_10k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset principal: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset extendido (ronda 5): https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset de alineación e inserción: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_align_insert_demo_r1
- Repositorio de código (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Registro del entrenamiento en Weights & Biases: https://wandb.ai/meeroro56/hyundai_duet/runs/arb9trl5
