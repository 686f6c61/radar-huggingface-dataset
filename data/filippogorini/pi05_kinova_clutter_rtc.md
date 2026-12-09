# FilippoGorini/pi05_kinova_clutter_rtc

## Resumen

pi05_kinova_clutter_rtc es una política de visión-lenguaje-acción (VLA) obtenida mediante ajuste fino completo del modelo π0.5 de Physical Intelligence sobre un brazo robótico Kinova Gen3 de 6 grados de libertad equipado con pinza Robotiq 2F-85. El modelo resuelve tareas de recogida y colocación (pick-and-place) condicionadas por lenguaje en escenarios con obstáculos, y se distribuye como pesos ajustados sobre la arquitectura PaliGemma-3B de Google.

El interés del modelo es doble: por un lado, demuestra la transferencia de un VLA entrenado en encarnaciones ajenas a un brazo con el que no fue entrenado originalmente (lo que el autor denomina "unseen embodiment"); por otro, documenta de forma explícita los problemas prácticos del despliegue real, como el ripple de 10 Hz en las predicciones o el desfase de las etiquetas de la pinza, que obligan a filtrar y corregir las acciones antes de enviarlas al robot.

Se trata de un artefacto de investigación derivado de una tesis de máster, con 500 demostraciones de entrenamiento y una tasa de éxito medida del 70% (169 de 240 rollouts) sobre el brazo real en el checkpoint 30000. No es un modelo de propósito general ni un producto listo para producción, sino una referencia técnica para quienes trabajan en manipulación robótica con modelos VLA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en π0.5, construida sobre PaliGemma-3B (transformer multimodal) |
| Parámetros totales | no disponible (modelo base PaliGemma-3B; el total de π0.5 no se especifica en la información) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (entrada multimodal: dos imágenes, estado de 7 dimensiones y prompt de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (los prompts de entrenamiento están en inglés, en minúsculas y sin puntuación) |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma); los datasets tienen licencia independiente |
| Formato de pesos | no disponible (repositorio de 482,2 GB con checkpoints del entrenamiento) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base de π0.5, un VLA que combina un backbone vision-language PaliGemma-3B con un cabezal de predicción de acciones. La política recibe dos cámaras RGB (cámara externa asignada a `base_0_rgb` y cámara de muñeca a `left_wrist_0_rgb`), el estado del robot compuesto por 6 posiciones articulares en radianes más la posición de la pinza, y un prompt de lenguaje. La salida son chunks de 30 acciones a 30 Hz, cada una con 6 posiciones articulares absolutas en radianes y un valor de pinza umbralizado a abierto/cerrado.

El ajuste fino se realizó de forma completa sobre 500 demostraciones del dataset `vla_kinova_gen3_clutter_pick_place`, con batch size 64 y learning rate máximo de 2,5e-5. Se aplicaron dos técnicas destacables: real-time chunking en tiempo de entrenamiento (prefijo de 0 a 9 acciones) para permitir ejecución asíncrona, y aumento de latencia de actuación desplazando las etiquetas de acción entre 140 y 190 ms de forma aleatoria. El entrenamiento se dividió en dos tramos: los checkpoints 1000-14000 corresponden a la configuración `pi05_kinova_clutter_rtc`, y los checkpoints 15000-30000 continúan desde el 14000 con un nuevo warmup y decaimiento coseno bajo la configuración `pi05_kinova_clutter_rtc_resume`.

## Capacidades

- Manipulación robótica condicionada por lenguaje: ejecuta instrucciones del tipo "pick the red ball and put it in the bowl" sobre un espacio de trabajo con obstáculos.
- Predicción de trayectorias articulares en chunks de 30 acciones a 30 Hz, con control de pinza binario.
- Fusión multimodal de dos vistas de cámara más estado propioceptivo del robot.
- Ejecución asíncrona mediante real-time chunking, con prefijos de 0 a 9 acciones para desacoplar la inferencia del control del brazo.
- Robustez parcial a latencias de actuación gracias al aumento de retardo de 140-190 ms durante el entrenamiento.
- No dispone de tool calling, capacidades de agente multi-paso, visión general, audio ni modo de razonamiento extendido: es una política de control motor, no un asistente conversacional.

## Casos de uso

- Recogida y colocación en entornos desordenados: el modelo está entrenado específicamente para pick-and-place con obstáculos sobre un Kinova Gen3, por lo que puede desplegarse directamente en una celda con objetos apilados o amontonados donde los enfoques de agarre directo fallan.
- Investigación en transferencia entre encarnaciones: sirve como punto de partida para estudiar cómo se comporta un VLA entrenado en otra morfología al aplicarse a un brazo de 6 ejes, incluyendo la corrección de offsets de encoders documentada por el autor.
- Banco de pruebas de ejecución asíncrona: el real-time chunking con prefijos de 0 a 9 acciones permite validar arquitecturas de control donde la inferencia del modelo corre a menor frecuencia que el lazo de control del robot.
- Automatización de laboratorio con instrucciones en lenguaje natural: un operario puede reconfigurar la tarea cambiando el prompt en lugar de reprogramar trayectorias, útil en entornos de investigación con tareas que cambian a menudo.
- Estudio de artefactos de datos en robótica: el ripple de 10 Hz y el desfase de la pinza son casos documentados que permiten investigar técnicas de suavizado y alineación temporal en pipelines de imitación.
- Docencia y reproducción de resultados: al publicarse los checkpoints intermedios y el fork de openpi con la rama `train_rtc`, es replicable en cursos de máster o grupos de robótica que quieran reproducir el 70% de éxito reportado.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Tasa de éxito en rollouts reales (checkpoint 30000) | 169 de 240 (70%) sobre brazo Kinova Gen3 real |
| Demostraciones de entrenamiento | 500 |
| Frecuencia de salida de acciones | 30 Hz, chunks de 30 acciones |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de control robótico y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el backbone PaliGemma-3B sugiere un consumo en el rango de varias decenas de GB en precisión completa, pero no se confirma.
- GPU recomendadas: no especificadas por el autor. Para un backbone de 3B en inferencia de política conviene una GPU de datacenter (A100, H100) o una consumer de gama alta con suficiente memoria; el repositorio de 482,2 GB incluye todos los checkpoints y no refleja el tamaño de un único checkpoint cargado.
- ¿Cabe en GPU consumer? No confirmado; depende de la cuantización, que no está documentada.
- Opciones de despliegue: el autor indica que los checkpoints se cargan y sirven con su fork de openpi, rama `train_rtc` (https://github.com/FilippoGorini/openpi). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de política.
- Latencia y throughput: no disponibles. El modelo está diseñado para ejecución asíncrona con chunks a 30 Hz, pero no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_kinova_clutter_rtc | no disponible (base PaliGemma-3B) | Dos cámaras + estado 7D + prompt | 70% éxito en 240 rollouts reales | Gemma Terms of Use | Hugging Face, 0 descargas |
| π0.5 base (Physical Intelligence) | no disponible | Multimodal | No disponible en esta información | no disponible | Checkpoint base referenciado por el autor |
| PaliGemma-3B-pt-224 (Google) | 3B | Visión-lenguaje | No aplica a control motor | Gemma Terms of Use | Hugging Face |

La comparación con otros VLA de manipulación (RT-2, OpenVLA, Octo) no está disponible en la información proporcionada, por lo que no se incluyen cifras que no puedan contrastarse.

## Limitaciones y advertencias

- Tasa de éxito del 70%: aproximadamente 3 de cada 10 rollouts fallan, lo que exige supervisión o mecanismos de recuperación en cualquier despliegue real.
- Ripple de 10 Hz aprendido de los datos (estados publicados a 40 Hz y grabados a 30 Hz): las predicciones hacen vibrar el brazo y deben suavizarse, por ejemplo con un filtro paso bajo, antes de enviarse al robot.
- Desfase de la pinza: las etiquetas de la pinza se desplazaron junto con las acciones durante el aumento de latencia, por lo que la política cierra la pinza unos 150 ms antes de lo debido.
- Offsets de encoders no corregidos: los datos provienen de un brazo con lecturas desviadas en las articulaciones 2-5 (estimaciones de +0,748°, +0,330°, -3,994° y -0,162°); la corrección propuesta no ha sido probada y puede no tener efecto.
- Especialización estrecha: solo realiza pick-and-place condicionado por lenguaje en el dominio del dataset; no es un modelo de propósito general ni admite otras tareas.
- Idioma: los prompts deben ir en inglés, en minúsculas y sin puntuación; no se documenta soporte multilingüe.
- Licencia: al ser un derivado de Gemma, está sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, con las restricciones de uso comercial que estos imponen. Los datasets tienen licencia separada.
- Madurez: artefacto de tesis de máster con 0 descargas y 0 likes en el momento de la consulta; sin validación externa ni mantenimiento garantizado.
- Riesgo de alucinación en el sentido de acciones incoherentes: al ser una política de imitación, puede generar trayectorias plausibles pero incorrectas ante configuraciones de escena fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FilippoGorini/pi05_kinova_clutter_rtc
- Dataset de entrenamiento: https://huggingface.co/datasets/FilippoGorini/vla_kinova_gen3_clutter_pick_place
- Fork de openpi con la rama `train_rtc`: https://github.com/FilippoGorini/openpi
- Repositorio original de openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Términos de uso de Gemma: https://gemma.ai/resources/terms
- Política de uso prohibido de Gemma: https://gemma.ai/resources/prohibited-use/
- Modelo base PaliGemma-3B-pt-224: https://huggingface.co/google/paligemma-3b-pt-224
