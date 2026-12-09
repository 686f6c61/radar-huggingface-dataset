# FilippoGorini/pi05_kinova_finetune_run01

## Resumen

pi05_kinova_finetune_run01 es un ajuste fino completo del modelo vision-language-action (VLA) π0.5 de Physical Intelligence sobre una única tarea robótica: levantar un cubo azul con un brazo Kinova Gen3 de 6 grados de libertad equipado con pinza Robotiq 2F-85. Lo publica Filippo Gorini como parte de su tesis de máster en la Universidad de Génova, y su propósito es validar de extremo a extremo el pipeline de entrenamiento de openpi, no servir como política de producción. El repositorio ocupa 49,8 GB e incluye los checkpoints 3000 y 6000 de un único run.

El modelo parte de google/paligemma-3b-pt-224 como base arquitectónica y del checkpoint π0.5 preentrenado, y se ha entrenado con 60 demostraciones teleoperadas recogidas en un dataset propio. La entrada combina dos cámaras (externa y de muñeca) con un prompt de texto en minúsculas sin puntuación; la salida son trozos de 30 acciones a 30 Hz que codifican seis posiciones articulares absolutas en radianes más el estado de la pinza.

Su relevancia es metodológica: documenta con transparencia los problemas encontrados al transferir un VLA a un cuerpo robótico no visto durante el preentrenamiento, como el ripple de 10 Hz en las trayectorias predichas o el desajuste de los encoders articulares del brazo de origen. No se han publicado evaluaciones formales de rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5) sobre PaliGemma 3B |
| Parámetros totales | no disponible (base PaliGemma 3B; tamaño efectivo del VLA no especificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos sin cuantizar) |
| Idiomas soportados | no disponible (prompts en inglés, en minúsculas y sin puntuación) |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma) |
| Formato de pesos | no disponible (compatible con el fork de openpi, rama `train_rtc`) |

## Arquitectura y entrenamiento

El modelo es un VLA construido sobre π0.5, que a su vez se apoya en el backbone vision-language PaliGemma 3B (google/paligemma-3b-pt-224). La política recibe dos flujos de imagen (`base_0_rgb` de una cámara externa y `left_wrist_0_rgb` de la muñeca) junto con una instrucción textual, y emite chunks de 30 acciones a 30 Hz. Cada acción contiene seis posiciones articulares absolutas en radianes y un valor de pinza umbralizado a abierto/cerrado.

El ajuste fino es completo (no LoRA) desde el checkpoint base de π0.5, con batch size 32 y el schedule por defecto de openpi. Se entrenó deliberadamente sin estado del robot, sin chunking en tiempo real (inferencia síncrona) y sin aumentación de latencia de actuación. El dataset de entrenamiento consta de 60 demostraciones de la tarea "lift the blue cube" recogidas con un Kinova Gen3. El autor advierte de que, al contener una sola instrucción, la política tiende a ignorar el prompt.

## Capacidades

- Generación de acciones robóticas de manipulación: predice secuencias de 30 posiciones articulares a 30 Hz para un brazo de 6 DoF con pinza paralela.
- Percepción visual multi-cámara: integra una vista externa y una vista de muñeca para localizar el objeto.
- Condicionamiento por instrucción textual: acepta prompts cortos en minúsculas y sin puntuación (p. ej. `lift the blue cube`), aunque en la práctica el modelo apenas los discrimina por haber visto una sola instrucción.
- Control de pinza: salida umbralizada a abierto/cerrado, sin control continuo de fuerza.
- Ejecución de una tarea única: no hay evidencia de generalización a otras tareas, objetos o instrucciones.
- No soporta tool calling, function calling, razonamiento multi-paso, ni capacidades de audio o visión general más allá del pipeline VLA.

## Casos de uso

- Validación de pipeline de entrenamiento: sirve para comprobar de extremo a extremo el flujo de openpi (dataset, fine-tuning, servicio de inferencia) antes de invertir en datasets mayores. Es exactamente el propósito declarado del autor.
- Reproducción de experimentos de tesis: permite replicar el ajuste fino de π0.5 sobre un embodiment no visto y contrastar los problemas documentados (ripple de 10 Hz, offsets de encoders).
- Estudio de transferencia entre brazos: con la corrección de offsets propuesta (joint_2 +0,748°, joint_3 +0,330°, joint_4 −3,994°, joint_5 −0,162°), puede emplearse para investigar la transferencia de políticas entre unidades Kinova Gen3, aunque la corrección no está validada.
- Benchmark interno de tareas pick-and-place: como política de referencia para comparar con otros VLA (π0, OpenVLA, RT-2) en una tarea de elevación de cubo.
- Docencia en robótica de manipulación: ejemplo realista de un VLA con sus limitaciones documentadas, útil en cursos de aprendizaje por imitación.
- Prueba de infraestructura de inferencia síncrona: sirve para medir latencia y throughput de openpi en un brazo real antes de adoptar chunking en tiempo real.
- No se recomienda para despliegues de producción: la propia model card indica que es un piloto sin evaluación formal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "no formal evaluation" y solo menciona los checkpoints 3000 y 6000 de un único run.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 49,8 GB, lo que sugiere pesos en precisión completa (bf16/fp32) del VLA completo.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del backbone PaliGemma 3B, se requiere al menos una GPU con 16-24 GB para bf16, y más si se carga el VLA completo sin cuantizar.
- ¿Cabe en GPU de consumo? Previsiblemente sí en una RTX 4090 (24 GB) en bf16, pero no está confirmado en la documentación.
- Opciones de despliegue: servidor de inferencia del fork de openpi (rama `train_rtc`) del autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia es síncrona, sin chunking en tiempo real, lo que limita la frecuencia de control efectiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_kinova_finetune_run01 | base PaliGemma 3B | no disponible | VLA de una tarea (Kinova Gen3) | Gemma Terms of Use | Hugging Face (repo del autor) |
| π0.5 (Physical Intelligence) | no disponible | no disponible | VLA generalista | no disponible | openpi (GitHub) |
| OpenVLA | 7B | no disponible | VLA generalista de manipulación | no disponible | Hugging Face |
| RT-2 (Google DeepMind) | no disponible | no disponible | VLA generalista | propietaria | no público |

Los datos de π0.5, OpenVLA y RT-2 no se han verificado en la información proporcionada; se incluyen solo como referencia de categoría.

## Limitaciones y advertencias

- Política de una sola tarea: entrenada únicamente con 60 demostraciones de "lift the blue cube"; no generaliza a otras instrucciones ni objetos.
- Ignora el prompt: al haber una sola instrucción en el dataset, el condicionamiento textual es prácticamente inoperante.
- Ripple de 10 Hz: los chunks predichos contienen una oscilación aprendida del desfase entre estados publicados a 40 Hz y grabados a 30 Hz; el brazo vibra y requiere suavizado (p. ej. filtro paso bajo) antes de enviar consignas.
- Offsets de encoders no corregidos: los datos provienen de un brazo con desajustes estimados en las articulaciones 2-5; la corrección propuesta no se ha probado y puede no tener efecto.
- Sin estado del robot en la entrada: la política no recibe la configuración articular actual, lo que puede degradar la precisión.
- Inferencia síncrona: sin chunking en tiempo real ni aumentación de latencia, lo que puede provocar pausas entre chunks en hardware real.
- Sin evaluación formal: no hay métricas de éxito publicadas; es un piloto de tesis.
- Licencia Gemma: uso comercial sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; los datasets tienen licencia separada.
- Riesgo de alucinación visual: como todo VLA, puede generar trayectorias plausibles pero incorrectas ante escenas fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FilippoGorini/pi05_kinova_finetune_run01
- Dataset de entrenamiento: https://huggingface.co/datasets/FilippoGorini/vla_kinova_gen3_joint_cubelift_v01
- Repositorio openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Fork de openpi del autor (rama `train_rtc`): https://github.com/FilippoGorini/openpi
- Modelo base PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Gemma Terms of Use: https://gemma.ai/resources/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
