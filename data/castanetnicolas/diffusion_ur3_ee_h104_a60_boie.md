# castanetnicolas/diffusion_ur3_ee_H104_A60_boie

## Resumen

`castanetnicolas/diffusion_ur3_ee_H104_A60_boie` es una política de control visuomotor entrenada con Diffusion Policy y publicada en el Hub mediante LeRobot. No es un modelo de lenguaje: es una política de imitación para robótica que trata el control como un proceso generativo de difusión, produciendo trayectorias de acción multimodales y suaves especialmente adecuadas para manipulación con contacto rico. El autor es `castanetnicolas` y el modelo se distribuye bajo licencia Apache 2.0.

El modelo está especializado en un robot Universal Robots UR3 con dos cámaras (frontal y de muñeca) y una tarea etiquetada genéricamente como "test". Consume un vector de estado de 7 dimensiones y dos imágenes de 3x240x320, y emite una acción de 7 dimensiones. Con 89.274.311 parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto que cabe holgadamente en GPUs de consumo.

Su relevancia es acotada: se trata de un artefacto de entrenamiento con 200.000 pasos sobre un dataset de 100 episodios y 47.701 fotogramas a 30 FPS, sin resultados de evaluación publicados. Es útil como referencia de pipeline LeRobot y como punto de partida reproducible, no como política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (control visuomotor como proceso de difusión) |
| Parametros totales | 89.274.311 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política sigue el enfoque Diffusion Policy (paper arXiv:2303.04137): en lugar de predecir una acción determinista, modela la distribución de secuencias de acción mediante un proceso de difusión, lo que permite capturar multimodalidad en las demostraciones y generar trayectorias suaves y consistentes. La entrada combina estado propioceptivo de 7 dimensiones con dos flujos visuales RGB de 3x240x320 (cámaras `front` y `wrist`); la salida es una acción de 7 dimensiones, coherente con un efector final de 6 grados de libertad más pinza.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `castanetnicolas/ur3_50_test_0_ee`: 100 episodios, 47.701 fotogramas a 30 FPS, tarea "test". Configuración: 200.000 pasos, batch de 64, optimizador Adam, learning rate 1e-4 y semilla 1000. No se documentan aumentos de datos, composición detallada del dataset ni etapas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Generación de trayectorias de acción multimodales para manipulación robótica con contacto rico.
- Control visuomotor a partir de dos cámaras RGB (frontal y de muñeca) y estado propioceptivo.
- Ejecución de la tarea "test" sobre un UR3 con efector final de 7 dimensiones.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplicables.
- Capacidades especiales (thinking mode, visión general, audio): no disponibles; la visión se limita a las dos cámaras de entrenamiento.

## Casos de uso

- Reproducción de experimentos de Diffusion Policy: sirve como referencia para validar un pipeline LeRobot completo (grabación, entrenamiento, rollout) en un UR3 antes de escalar a tareas reales.
- Manipulación con contacto rico en laboratorio: la naturaleza generativa del modelo produce trayectorias suaves útiles en tareas de inserción o ensamblaje donde el control determinista suele fallar.
- Base para fine-tuning: al ser un checkpoint compacto (89 M de parámetros), puede reentrenarse sobre datasets propios de UR3 con `lerobot-train` usando `--policy.type=diffusion`.
- Docencia y formación en imitation learning: el par modelo+dataset permite ilustrar el ciclo completo de aprendizaje por imitación con hardware asequible.
- Benchmark interno de infraestructura: útil para medir latencia de inferencia y throughput de un stack LeRobot sobre GPU de consumo antes de desplegar políticas mayores.
- Pruebas de integración hardware-software: validar cableado, calibración de cámaras y puerto del robot con una política ya entrenada antes de abordar tareas críticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de éxito vacía).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp32 dado el tamaño de 89 M de parámetros y las dos entradas visuales de 240x320; en la práctica, menos de 4 GB contando buffers.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es la vía documentada; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a políticas robóticas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusion_ur3_ee_H104_A60_boie | 89,3 M | no aplica | sin evaluar | apache-2.0 | Hugging Face |
| Otras políticas LeRobot Diffusion (p. ej. `lerobot/diffusion_pusht`) | no disponible | no aplica | métricas publicadas en su card | apache-2.0 | Hugging Face |
| Políticas ACT de LeRobot | no disponible | no aplica | métricas publicadas en su card | apache-2.0 | Hugging Face |

No se dispone de datos suficientes para una comparación cuantitativa fiable con alternativas concretas; la comparativa anterior es orientativa y se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin resultados de evaluación en robot real: no hay evidencia publicada de tasa de éxito.
- Dataset pequeño y de nombre genérico ("test", 100 episodios): riesgo alto de sobreajuste y de baja generalización a posiciones, iluminación u objetos distintos.
- Específico de un UR3 con dos cámaras concretas y 7 dimensiones de acción; no es reutilizable directamente en otra morfología sin reentrenamiento.
- La tarea entrenada no está descrita con detalle, lo que dificulta evaluar su idoneidad para un uso concreto.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni razonamiento simbólico.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y de documentación de seguridad desaconseja su uso en producción sin validación propia.
- Riesgo de alucinación en el sentido de acciones plausibles pero incorrectas: la difusión puede generar trayectorias suaves que no correspondan a la tarea si la observación se sale de la distribución de entrenamiento.
- Sin información sobre sesgos de dataset (demografía, condiciones de laboratorio, sesgo de demostrador).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_ur3_ee_H104_A60_boie
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/ur3_50_test_0_ee
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/ur3_50_test_0_ee
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
