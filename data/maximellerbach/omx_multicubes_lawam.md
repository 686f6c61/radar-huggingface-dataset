# maximellerbach/omx_multicubes_lawam

## Resumen

LaWAM (Latent World Action Model) es una política robótica que combina un backbone vision-language Qwen3-VL con un modelo latente de acción/mundo y una cabeza de acción basada en flow matching. El modelo aquí presentado, `maximellerbach/omx_multicubes_lawam`, es un fine-tuning del checkpoint preentrenado `jialei02/lawam-pretrain-lerobot`, entrenado por el usuario maximellerbach sobre un único dataset de demostraciones reales de manipulación con un robot `omx_follower`.

El modelo resuelve una tarea concreta de pick-and-place: recoger cubos y colocarlos uno a uno en una zona azul. Consume dos cámaras (muñeca y cenital) a resolución 256x256 y emite un vector de acción de 6 dimensiones a 30 FPS. Se distribuye en formato LeRobot, lo que permite ejecutarlo directamente sobre hardware real con el comando `lerobot-rollout`.

Es relevante como ejemplo del ecosistema LeRobot aplicado a modelos world-action: en lugar de una política puramente reactiva, incorpora un modelo latente de dinámica que predice la evolución del entorno, lo que en teoría mejora la generalización en tareas de contacto. No obstante, se trata de un fine-tuning de nicho con 176 episodios, sin evaluación publicada y con 23 descargas, por lo que su valor es más demostrativo que productivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LaWAM: backbone Qwen3-VL + modelo latente de acción/mundo + cabeza de acción flow matching |
| Parámetros totales | 2.555.179.360 (según safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje conversacional) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; las instrucciones de tarea son en inglés) |
| Licencia | MIT (la model card indica apache-2.0 en la sección Model Details; discrepancia no resuelta) |
| Formato de pesos | safetensors (repo de 22,7 GB, librería lerobot) |

## Arquitectura y entrenamiento

LaWAM empareja un backbone vision-language Qwen3-VL con un modelo latente de acción y mundo, más una cabeza de acción entrenada con flow matching. La idea es que la política no solo mapee observaciones a acciones, sino que aprenda una representación latente de la dinámica del entorno, lo que permite generar trayectorias conscientes de la física de la escena. El paper de referencia es arXiv:2606.15768.

El fine-tuning se realizó sobre el dataset `maximellerbach/omx_multicubes`: 176 episodios, 137.392 frames a 30 FPS, con una única instrucción de tarea ("pick all the cubes and place them one by one in the blue square"). La configuración de entrenamiento fue de 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.6.2. No se documenta composición del dataset de preentrenamiento ni si hubo RLHF o DPO; al tratarse de imitación supervisada sobre demostraciones, lo habitual es que no los haya.

## Capacidades

- Generación de acciones de manipulación robótica de 6 dimensiones (probablemente 6 DOF de efector final) a partir de dos vistas de cámara.
- Percepción visual estéreo multicámara: entrada `observation.images.image` y `observation.images.image2`, ambas de `(3, 256, 256)`.
- Ejecución de una tarea de pick-and-place concreta: recoger cubos y depositarlos en una zona azul.
- Control a 30 FPS, compatible con el bucle de rollout de LeRobot.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual: es una política de imitación, no un LLM.
- Capacidades multilingües: no aplicables; la instrucción de tarea es en inglés y el modelo no genera texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger cubos y colocarlos en una zona azul sobre un robot `omx_follower`, adecuado para prototipos de investigación en manipulación.
- Benchmark de referencia para fine-tunings de LaWAM: sirve como punto de partida para comparar variantes de la arquitectura sobre el mismo dataset y hardware.
- Recolección de datos asistida: al ejecutar la política con `lerobot-rollout --strategy.type=base` se pueden generar trayectorias para ampliar el dataset sin grabación teleoperada.
- Docencia y formación en LeRobot: ejemplo end-to-end de grabación, entrenamiento y despliegue con una sola instrucción de tarea.
- Pruebas de robustez visual: al depender de dos cámaras (muñeca y cenital), permite estudiar el impacto de oclusiones y cambios de iluminación en políticas world-action.
- Base para transferencia a tareas similares: el checkpoint preentrenado subyacente puede reutilizarse para fine-tunings con nuevos objetos o contenedores, aunque requerirá nuevos datos.
- Validación de infraestructura de inferencia robótica: útil para verificar pipelines de cámaras, calibración y puertos antes de desplegar políticas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 2.555 millones de parámetros en safetensors (probablemente fp32 o bf16), una estimación conservadora ronda los 5-11 GB en función de la precisión, pero no está confirmado por el autor.
- GPU recomendadas: no especificadas. El comando de entrenamiento usa `--policy.device=cuda`, sin indicar modelo de GPU.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño de parámetros es plausible en GPUs con 12-24 GB, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para reentrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el modelo opera a 30 FPS según el dataset, pero no se reporta latencia de inferencia real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `maximellerbach/omx_multicubes_lawam` | 2.555 M | no aplica | Pick-and-place con omx_follower | MIT / apache-2.0 (discrepancia) | Hugging Face, 23 descargas |
| `jialei02/lawam-pretrain-lerobot` | no disponible | no aplica | Preentrenamiento LaWAM genérico | no disponible | Hugging Face (modelo base) |
| Políticas ACT / Diffusion Policy en LeRobot | variable (decenas de millones) | no aplica | Imitación robótica | MIT/apache-2.0 según checkpoint | Amplia en el ecosistema LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre una única tarea y un único robot (`omx_follower`); no generalizará a otras tareas, objetos o morfologías sin fine-tuning.
- Dataset pequeño (176 episodios, 137.392 frames); riesgo alto de sobreajuste y baja robustez ante cambios de iluminación, posición de objetos o distractores.
- Sin resultados de evaluación publicados: no hay tasa de éxito medida, por lo que no debe asumirse fiabilidad en producción.
- Depende de dos cámaras con nombres y calibración específicos; un desajuste en los índices o en la resolución rompe la inferencia.
- Discrepancia de licencia entre los tags (MIT) y la sección Model Details (apache-2.0); conviene verificar antes de uso comercial.
- El modelo base Qwen3-VL puede arrastrar sesgos visuales y de representación heredados de sus datos de preentrenamiento; no se documentan mitigaciones.
- Riesgo de alucinación en el sentido de acciones plausibles pero incorrectas ante escenas fuera de distribución; no hay mecanismo de verificación ni de parada de seguridad documentado.
- No apto para entornos no controlados ni para operación sin supervisión humana; requiere protocolos de seguridad externos al modelo.
- Idiomas: la instrucción de tarea está en inglés; no se documenta soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maximellerbach/omx_multicubes_lawam
- Modelo base: https://huggingface.co/jialei02/lawam-pretrain-lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/maximellerbach/omx_multicubes
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=maximellerbach/omx_multicubes
- Paper LaWAM: https://arxiv.org/abs/2606.15768
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía LeRobot para LaWAM: https://huggingface.co/docs/lerobot/main/en/lawam
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
