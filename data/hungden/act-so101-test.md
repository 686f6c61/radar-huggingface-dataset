# hungden/act-so101-test

## Resumen

`act-so101-test` es una política de imitación basada en ACT (Action Chunking with Transformers) publicada en Hugging Face por el usuario hungden. No es un modelo de lenguaje, sino un modelo de control robótico que consume observaciones multimodales (el estado del robot y dos cámaras) y emite comandos de acción de 6 dimensiones para un robot seguidor del tipo SO-101. Emplea la implementación de ACT incluida en LeRobot, la librería de aprendizaje por imitación de Hugging Face, y se ha entrenado sobre un dataset específico de apilado de bloques con corrección de fallos.

El modelo resuelve una tarea concreta de manipulación: recoger un bloque blanco, comprobarlo levantándolo, depositarlo en una zona objetivo roja y apilar encima los bloques verde y azul manteniendo la pila estable tras soltarlos. Con 51.668.614 parámetros y un repositorio de 0,2 GB en formato safetensors, es un modelo compacto pensado para ejecutarse en tiempo real sobre hardware de robótica de bajo coste, no para inferencia en GPU de gran escala.

Su relevancia es limitada y experimental: se trata de un artefacto de prueba (el nombre incluye "test"), con 0 descargas y 0 likes, sin licencia declarada y sin resultados de evaluación publicados. Resulta útil como ejemplo reproducible del flujo de entrenamiento y despliegue de ACT con LeRobot, pero no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por chunks de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje; recibe una instrucción de tarea como texto fijo) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que, en lugar de predecir una única acción por paso, predice un chunk de acciones futuras de forma conjunta. La arquitectura combina un backbone visual (procesa las imágenes de las cámaras `top` y `left`, ambas de 3×480×640) con un transformer que fusiona la observación del estado del robot (vector de 6 dimensiones) y genera la secuencia de acciones (6 dimensiones por paso). El modelo se entrenó con LeRobot 0.7.1 sobre el dataset `vasco281204/so101-stack-blocks-failure-correction`, que contiene 126 episodios y 271.923 fotogramas a 30 FPS, con correcciones de fallos incorporadas en la demostración.

La configuración de entrenamiento es muy reducida: 50 pasos, batch size 4, optimizador AdamW, learning rate 1e-05 y semilla 1000. Estos valores sugieren un entrenamiento de prueba o de validación del pipeline más que un ajuste fino serio; con solo 50 pasos es improbable que la política haya convergido a un comportamiento robusto. No se documenta el uso de RLHF, DPO ni ninguna técnica de refinamiento posterior; es aprendizaje supervisado puro sobre demostraciones teleoperadas.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un robot SO-101 seguidor.
- Percepción visual multimodal: procesa simultáneamente dos cámaras (`top` y `left`) a 640×480 y 30 FPS.
- Predicción de chunks de acción: emite secuencias de acciones en lugar de pasos aislados, lo que reduce el error acumulado y mejora la suavidad del movimiento.
- Ejecución de una tarea concreta de apilado con verificación intermedia (lift-check del bloque blanco antes de colocarlo).
- Aprendizaje por imitación con corrección de fallos: el dataset incluye episodios de recuperación ante errores.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, generación de texto, código, matemáticas, visión general, audio ni modo de pensamiento. Es exclusivamente una política de control motor.

## Casos de uso

- Reproducción del pipeline de ACT con LeRobot: sirve como ejemplo mínimo para verificar que la instalación, el formateo del dataset y el comando `lerobot-rollout` funcionan antes de entrenar políticas propias.
- Prototipado de tareas de apilado en laboratorio: permite probar la tarea de apilar bloques blanco, verde y azul sobre una zona roja con un SO-101 real, siempre que se repliquen las condiciones del dataset.
- Docencia y formación en aprendizaje por imitación: útil para mostrar la diferencia entre políticas de acción única y políticas de chunks de acción en un caso tangible.
- Evaluación de infraestructura de robótica: sirve para medir latencia de inferencia y throughput de un modelo de 51 M de parámetros en el hardware disponible.
- Punto de partida para ajuste fino: puede usarse como inicialización para reentrenar ACT sobre un dataset mayor o con más pasos, aunque no se garantiza que los pesos actuales aporten ventaja.
- Pruebas de integración de cámaras y calibración: el comando de rollout documentado exige nombrar las cámaras igual que las claves de observación (`top`, `left`), lo que lo convierte en un caso de prueba de configuración de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja la tabla de evaluación vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en precisión FP32 el modelo ocupa aproximadamente 207 MB en memoria, y en FP16 unos 103 MB, a lo que hay que sumar el coste de los dos encoders visuales y los buffers de imagen (2×3×480×640).
- GPU recomendadas: no disponibles; dado el tamaño, cualquier GPU con al menos 2-4 GB de VRAM libre debería bastar.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en placas integradas con soporte CUDA o en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` con `--strategy.type=base`; el resto de backends (vLLM, llama.cpp, Ollama, TGI) no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El control se ejecuta a 30 FPS según la tasa del dataset, pero no se documenta la latencia real de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hungden/act-so101-test | 51,7 M | no aplica | sin evaluacion publicada | no disponible | Hugging Face, 0 descargas |
| Políticas ACT de referencia en LeRobot | variable | no aplica | no disponible | Apache-2.0 (LeRobot) | Hugging Face / GitHub |
| Políticas Diffusion Policy en LeRobot | variable | no aplica | no disponible | Apache-2.0 (LeRobot) | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparables para este modelo concreto; la comparación se limita a parámetros y disponibilidad. Cualquier comparación de éxito en tarea requeriría ejecutar las políticas en el mismo robot y condiciones, algo que no se ha publicado.

## Limitaciones y advertencias

- Modelo de prueba: el nombre incluye "test" y el entrenamiento consta de solo 50 pasos con batch size 4, lo que hace muy probable que la política no haya convergido y falle en la tarea real.
- Sin evaluación: no hay resultados de éxito en robot real, por lo que se desconoce su fiabilidad.
- Licencia no declarada: la model card indica "More Information Needed"; no se puede asumir uso comercial permitido.
- Dependencia estricta del hardware: solo funciona con un robot `so_follower` y cámaras nombradas `top` y `left`; cualquier cambio de montaje, iluminación o posición invalida el modelo.
- Sesgos y alucinación: al ser una política de imitación, reproduce los sesgos de las demostraciones (posiciones, colores y condiciones del dataset) y puede generar acciones incoherentes ante entradas fuera de distribución; no hay mecanismo de verificación semántica.
- Limitación de idioma: no procesa lenguaje natural; la instrucción de tarea es una cadena fija que se pasa al entorno, no una entrada que el modelo interprete.
- Riesgo en producción: sin métricas de éxito, sin licencia y con entrenamiento mínimo, no es apto para despliegue en entornos reales sin una reevaluación y un reentrenamiento completos.
- Fecha de creación futura (2026-12-10) y metadatos incoherentes con un uso estable; tratar como artefacto experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hungden/act-so101-test
- Dataset de entrenamiento: https://huggingface.co/datasets/vasco281204/so101-stack-blocks-failure-correction
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=vasco281204/so101-stack-blocks-failure-correction
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
