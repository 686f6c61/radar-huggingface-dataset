# mohitramesh/diffusion_so101_2-ema

## Resumen

`mohitramesh/diffusion_so101_2-ema` es una política de imitación para robótica basada en Diffusion Policy, publicada por el usuario mohitramesh y entrenada con LeRobot 0.6.2. El modelo consume el estado del robot (6 dimensiones) junto con dos cámaras (`laptop` y `phone`, 480x640x3) y produce una acción de 6 dimensiones, adecuada para el brazo robótico SO-101 (`so_follower`). El sufijo `-ema` indica que los pesos publicados corresponden a la media móvil exponencial de los parámetros durante el entrenamiento.

La relevancia de este repositorio es acotada: se trata de un checkpoint experimental entrenado sobre un único dataset de 95 episodios y 37.320 frames a 30 FPS para la tarea "tape pickup and place". Tiene 0 descargas y 0 likes en el momento de la ficha, no incluye resultados de evaluación en robot real y no declara licencia. Es útil como referencia para quienes replican el flujo de entrenamiento de Diffusion Policy en LeRobot sobre hardware SO-101, pero no debe considerarse un modelo listo para producción.

Con 93.085.958 parámetros totales y un tamaño de repositorio de 0,4 GB, el modelo es lo bastante pequeño como para ejecutarse en GPUs de consumo, aunque no se han publicado mediciones de latencia ni throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control visuomotor); detalles internos del encoder/decoder no disponibles |
| Parametros totales | 93.085.958 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; horizonte de acción no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (política robótica, no genera texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Entradas y salidas declaradas en la model card:

| Tipo | Nombre | Forma |
|---|---|---|
| Entrada | `observation.state` | (6,) |
| Entrada | `observation.images.laptop` | (3, 480, 640) |
| Entrada | `observation.images.phone` | (3, 480, 640) |
| Salida | `action` | (6,) |

## Arquitectura y entrenamiento

El modelo sigue el método Diffusion Policy (paper arXiv:2303.04137), que plantea el control visuomotor como un proceso generativo de difusión. En lugar de regresar directamente una acción, la política produce trayectorias de acción multimúltiples y suaves mediante pasos de denoising, lo que según el paper resulta ventajoso en tareas de manipulación con alto contacto. La model card no detalla el tamaño del horizonte de observación/acción, el número de pasos de difusión ni la arquitectura concreta del network (U-Net, transformer u otra).

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `mohitramesh/so101_test_20261226_merged`, compuesto por 95 episodios, 37.320 frames a 30 FPS y una única tarea: "tape pickup and place". La configuración fue de 120.000 pasos, batch size 8, optimizador Adam, learning rate 0,0001 y semilla 1000. No se indica el número de tokens ni si hubo etapas de RLHF/DPO, algo que no aplica a este tipo de política. El sufijo `-ema` sugiere que los pesos publicados son la media móvil exponencial de los parámetros, aunque la model card no lo confirma explícitamente.

## Capacidades

- Control visuomotor para manipulación robótica: genera acciones de 6 dimensiones a partir del estado del robot y dos vistas de cámara a 480x640.
- Generación de trayectorias de acción multimúltiples mediante difusión, orientada a tareas de manipulación con contacto.
- Integración nativa con LeRobot: el repositorio se carga con `lerobot-rollout` usando `--policy.path=mohitramesh/diffusion_so101_2-ema`.
- Compatible con el robot SO-101 en configuración `so_follower` y con dos cámaras nombradas `laptop` y `phone`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, pues no es un modelo de lenguaje.
- No se declaran modos especiales (thinking, visión general, audio) más allá de las dos entradas visuales del pipeline robótico.

## Casos de uso

- Replicación de la tarea "tape pickup and place": ejecutar la política sobre un SO-101 calibrado con las mismas dos cámaras y la misma disposición de escena para reproducir el comportamiento aprendido. El modelo está entrenado específicamente para esa tarea y esas entradas.
- Punto de partida para fine-tuning en LeRobot: usar el checkpoint como base y reentrenar con `lerobot-train --policy.type=diffusion` sobre un dataset propio de manipulación con SO-101, aprovechando que la configuración de entrenamiento está documentada (120.000 pasos, batch 8, Adam, lr 1e-4).
- Validación de pipelines de imitación: servir como caso de prueba para verificar que la instalación de LeRobot, la calibración del robot y el mapeo de cámaras funcionan antes de entrenar políticas propias.
- Investigación en Diffusion Policy: referencia reproducible para comparar el efecto del checkpoint EMA frente a checkpoints no EMA en tareas de manipulación con datasets pequeños (95 episodios).
- Docencia y demostraciones de aprendizaje por imitación: el tamaño reducido (0,4 GB) y la dependencia única de LeRobot facilitan montar sesiones prácticas de robotic learning sin infraestructura pesada.
- Benchmark interno de éxito en robot real: al no haber resultados publicados, el propio equipo puede ejecutar N ensayos de la tarea y medir la tasa de éxito para comparar configuraciones de cámara o iluminación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 93.085.958 parámetros y pesos safetensors en un repositorio de 0,4 GB, la huella en memoria a precisión nativa (fp32) sería del orden de 372 MB solo para pesos, más overhead de las dos imágenes de entrada a 480x640; no se han publicado cifras medidas.
- GPU recomendadas: no disponible en la model card. Los ejemplos de entrenamiento usan `--policy.device=cuda` sin especificar GPU.
- GPU de consumo: por el tamaño de pesos (0,4 GB en el repo y ~93 M parámetros), debería caber ampliamente en cualquier GPU de consumo moderna, pero no hay confirmación oficial ni mediciones publicadas.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=mohitramesh/diffusion_so101_2-ema`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La política se ejecuta en bucle contra el robot a 30 FPS según la tasa de muestreo del dataset, pero no se han publicado tiempos por paso ni número de pasos de difusión.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada. A continuación se resumen los atributos del modelo y los vacíos que impedirían una comparación rigurosa.

| Aspecto | Este modelo | Alternativas comparables |
|---|---|---|
| Categoría | Diffusion Policy para SO-101 (LeRobot) | no disponible en la información proporcionada |
| Parámetros | 93.085.958 | no disponible |
| Contexto / horizonte | no disponible | no disponible |
| Rendimiento en tarea | sin resultados publicados | no disponible |
| Licencia | no disponible | no disponible |
| Disponibilidad | Hugging Face Hub, 0 descargas, 0 likes | no disponible |

## Limitaciones y advertencias

- Sin resultados de evaluación: la model card no incluye tasa de éxito en robot real, por lo que su desempeño en la tarea "tape pickup and place" no está verificado públicamente.
- Dataset muy pequeño: 95 episodios y 37.320 frames para una única tarea, lo que reduce la generalización a nuevas posiciones de objeto, iluminación o distractores.
- Acoplamiento fuerte al hardware: el modelo espera `so_follower`, dos cámaras llamadas específicamente `laptop` y `phone` a 480x640, y una observación de estado de 6 dimensiones. Cualquier cambio en esa configuración invalida el uso directo.
- Licencia no declarada: la model card deja la licencia como "More Information Needed" y el Hub no informa de una licencia. No debe asumirse permiso para uso comercial ni redistribución sin contactar con el autor.
- Idiomas y sesgos: no aplica análisis lingüístico porque el modelo no genera texto; los sesgos relevantes serían de dominio robótico (posiciones, superficies, objetos vistos en entrenamiento) y no están documentados.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; en política robótica el riesgo equivalente es ejecutar acciones fuera de distribución, sin que exista un mecanismo de rechazo documentado.
- Estado de publicación: 0 descargas y 0 likes en el momento de la ficha, creado y actualizado el 2026-12-27, lo que sugiere un checkpoint recién subido y no validado por la comunidad.
- Sufijo `-ema`: la model card no confirma que los pesos publicados sean EMA, aunque el nombre del repositorio lo indica; conviene verificar antes de asumir el comportamiento del checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mohitramesh/diffusion_so101_2-ema
- Dataset de entrenamiento: https://huggingface.co/datasets/mohitramesh/so101_test_20261226_merged
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=mohitramesh/so101_test_20261226_merged
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware de LeRobot: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI de LeRobot: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
