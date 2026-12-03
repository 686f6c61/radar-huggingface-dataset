# castanetnicolas/diffusion_state_BS_256_H_8_TASK_three_piece_assembly_ID_q4_175094

## Resumen

`castanetnicolas/diffusion_state_BS_256_H_8_TASK_three_piece_assembly_ID_q4_175094` es una política de control visuomotor entrenada con el método Diffusion Policy y publicada mediante la librería LeRobot de Hugging Face. El modelo resuelve una tarea concreta de manipulación robótica contact-rich: insertar dos piezas sobre una base en una secuencia de ensamblaje de tres componentes. Lo desarrolla el usuario castanetnicolas y se distribuye con licencia Apache 2.0.

A diferencia de un modelo de lenguaje, se trata de un policy de imitación que consume observaciones de estado (posición del robot y estado del entorno) y emite una trayectoria de acciones de 7 dimensiones para un brazo Franka Panda. Con 250.669.703 parámetros, se encuentra en el rango de las políticas de difusión de tamaño medio y está diseñado para ejecutarse en tiempo real a 20 FPS sobre el hardware del robot.

Su relevancia es acotada: es un artefacto de investigación reproducible (dataset MimicGen de 200 episodios y 67.101 frames) útil para estudiar Diffusion Policy en tareas de ensamblaje, no un modelo de propósito general. La model card no incluye resultados de evaluación en robot real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control visuomotor), implementada en LeRobot |
| Parametros totales | 250.669.703 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (horizonte de predicción H=8 pasos de acción; ventana de observación no disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1.0 GB) |

## Arquitectura y entrenamiento

Diffusion Policy formula el control visuomotor como un proceso generativo de difusión: en lugar de predecir una única acción, el modelo aprende a denoizar una secuencia de acciones (horizonte H=8 según el nombre del checkpoint y la configuración de entrenamiento), lo que produce trayectorias suaves y multimodales adecuadas para manipulación con contactos ricos. La entrada combina `observation.state` de forma `(9,)` y `observation.environment_state` de forma `(42,)`; la salida es una acción de forma `(7,)` para el robot Panda.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects`: 200 episodios, 67.101 frames a 20 FPS, tarea "Insert the first piece into the base, then insert the second piece on top of it". La configuración reportada es de 200.000 pasos, batch size 256, optimizador Adam, learning rate 1e-4 y semilla 1000. No se documenta composición adicional del dataset, uso de RLHF/DPO (no aplica en imitación) ni innovaciones técnicas más allá del propio método Diffusion Policy.

## Capacidades

- Generación de trayectorias de acción de 7 dimensiones para un brazo Franka Panda en una tarea de ensamblaje de tres piezas.
- Control visuomotor basado en estado: consume estado del robot y estado del entorno, no imágenes (el nombre del checkpoint indica `state`).
- Predicción multi-paso con horizonte H=8, lo que permite acciones suaves y coherentes temporalmente.
- Ejecución en bucle cerrado a 20 FPS sobre el robot mediante `lerobot-rollout`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso simbólico ni capacidades multilingües.
- No dispone de modo thinking, visión, audio ni generación de texto.

## Casos de uso

- Ensamblaje de precisión en laboratorio: ejecutar la secuencia de inserción de dos piezas sobre una base con un Panda, usando el checkpoint como referencia reproducible para experimentos de Diffusion Policy.
- Reproducción de resultados de investigación: servir como baseline entrenado sobre MimicGen para comparar variantes de políticas de difusión en tareas contact-rich.
- Fine-tuning sobre datos propios: reentrenar con `lerobot-train` sobre un dataset propio de ensamblaje para adaptar la política a geometrías o posiciones distintas.
- Evaluación de robustez: probar la política con cambios de iluminación, posiciones de objeto o distracciones para medir la generalización del método (la model card sugiere reportar estas condiciones).
- Docencia y formación: usar el flujo completo de LeRobot (grabación, entrenamiento, rollout) como ejemplo práctico de imitación en robótica.
- Benchmark interno de infraestructura: medir latencia y throughput de inferencia de una política de 250M parámetros en el hardware disponible antes de escalar a tareas mayores.
- Integración en pipelines de simulación a real: validar la política en simulador MimicGen y transferirla al Panda físico con la misma configuración de observaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 250,7M parámetros en fp32 los pesos ocupan aproximadamente 1,0 GB, y en fp16 unos 0,5 GB, a lo que hay que sumar activaciones y buffers de difusión.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU consumer con 8 GB o más (RTX 3060, 3070, 4060, 4090) debería ser suficiente para inferencia; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 8 GB de VRAM, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: `lerobot-rollout` (estrategia base) para ejecución en robot; entrenamiento con `lerobot-train` en CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; el dataset y la ejecución se definen a 20 FPS, lo que fija un presupuesto de 50 ms por paso de control, pero no se reportan mediciones reales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (diffusion, three_piece_assembly) | 250,7M | H=8 | Ensamblaje de tres piezas con Panda | Apache 2.0 | Hugging Face, 42 descargas |
| Otras políticas Diffusion Policy en LeRobot | no disponible | no disponible | Tareas de manipulación diversas | normalmente Apache 2.0 | Hub de Hugging Face |
| Políticas ACT en LeRobot | no disponible | no disponible | Imitación visuomotora | normalmente Apache 2.0 | Hub de Hugging Face |

No se dispone de datos de rendimiento comparables entre estas políticas en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin resultados de evaluación en robot real: no hay evidencia publicada de tasa de éxito.
- Entrenada para una única tarea y un único tipo de robot (Panda); no generaliza a otras tareas sin reentrenamiento.
- Depende de observaciones de estado (`observation.state` y `observation.environment_state`), no de imágenes; cualquier cambio en el esquema de observaciones invalida el uso directo.
- Dataset limitado a 200 episodios y 67.101 frames, lo que restringe la diversidad de posiciones y condiciones cubiertas.
- Riesgo de sobreajuste a la distribución de MimicGen; puede fallar ante cambios de iluminación, posiciones de objeto o distracciones no vistas.
- No es un modelo de lenguaje: no tiene sesgos lingüísticos, alucinaciones textuales ni capacidades multilingües, pero sí puede producir trayectorias erróneas o inseguras en contacto físico.
- Licencia Apache 2.0 permite uso comercial, pero la seguridad física en robot real queda bajo responsabilidad del operador.
- El nombre del checkpoint incluye hiperparámetros (`BS_256`, `H_8`, `q4`, `175094`) sin documentación adicional sobre su significado exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_state_BS_256_H_8_TASK_three_piece_assembly_ID_q4_175094
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
