# anatolicvs/diffusion-pusht

## Resumen

Diffusion Policy para PushT es una política robótica de imitación publicada por el usuario anatolicvs que resuelve una tarea concreta de manipulación en simulación: un brazo robot empuja un bloque en forma de T hasta una posición objetivo. El modelo recibe dos imágenes de cámara y dos posiciones del robot, y predice la próxima secuencia de ocho posiciones objetivo. Está implementado con la librería LeRobot de Hugging Face y sigue el paradigma de Diffusion Policy, que modela la acción como un proceso de difusión denoising condicionado en las observaciones.

El modelo destaca por su enfoque de operación (MLOps): el autor lo usa como demostración de cómo servir una política robótica en varios clústeres GPU con Kubernetes y actualizarla en caliente mientras los robots están en marcha. Cada nueva versión de entrenamiento se publica como una etiqueta (*tag*) del repositorio, y el clúster migra de una versión a otra sin interrumpir la operación. Con 262,7 millones de parámetros y un tamaño de repositorio de 2,1 GB, es un modelo de tamaño medio orientado a entornos con GPU.

La relevancia práctica no está solo en el rendimiento (la versión v2 gana el 67,6 % de 500 partidas en gym-pusht, frente al 34,4 % de v1), sino en que ofrece un flujo completo reproducible: código de entrenamiento, pesos versionados por etiqueta, configuración de entrenamiento y métricas de evaluación con intervalos de confianza. Es un ejemplo sólido de política robótica que se puede desplegar y actualizar en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política basada en denoising diffusion, implementada en LeRobot) |
| Parametros totales | 262.709.044 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una Diffusion Policy condicionada en observaciones multimodales: dos imágenes de cámara y dos posiciones del robot como entrada, y como salida la secuencia de las próximas ocho posiciones objetivo. La acción se genera mediante un proceso de difusión que aplica pasos de denoising para reconstruir la trayectoria de acción a partir de ruido. El modelo cuenta con 262.709.044 parámetros en el checkpoint publicado en safetensors.

El entrenamiento se realizó por imitación supervisada sobre 206 demostraciones del dataset `lerobot/pusht` (licencia MIT), usando LeRobot 0.7.0 y el código de entrenamiento del autor. La configuración de entrenamiento está documentada en `train_config.json` (batch de 64, semilla 100000). Se publicaron dos versiones por etiqueta: `v1` con 20.000 pasos y `v2` con 200.000 pasos. La evaluación se llevó a cabo sobre 500 posiciones iniciales idénticas (semillas 100000 a 100499) en `gym-pusht`, con 100 pasos de denoising por episodio. El autor advirtió que fijó la semilla 100000 de forma previa al resultado para evitar sesgos de selección.

## Capacidades

- Generación de acciones robóticas: predice las próximas ocho posiciones objetivo del robot a partir de dos imágenes de cámara y dos posiciones.
- Imitación supervisada: aprende la tarea directamente de demostraciones humanas, sin refuerzo ni señales de recompensa.
- Condicionamiento multimodal: combina entradas visuales (cámaras) y de estado del robot (posiciones).
- Acción secuencial corta: produce una ventana de ocho pasos de planificación en cada inferencia.
- Denoising de acción con número de pasos configurable (100 pasos en la evaluación reportada).
- Despliegue multi-GPU con Kubernetes y actualización en caliente del modelo por etiquetas (según describe el autor).
- Tarea única en simulación (empujar un bloque en forma de T hasta un objetivo). No dispone de capacidades lingüísticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en imitation learning: servir como referencia reproducible para estudiar Diffusion Policy en tareas de manipulación 2D, gracias al código de entrenamiento público y a las métricas publicadas por etiqueta.
- Fine-tuning o reentrenamiento en entornos propios: la arquitectura y el dataset de demostraciones están documentados, así que se puede adaptar a otras tareas de empuje o manipulación plana.
- Despliegue MLOps con versión continua por etiquetas: usar `revision="v1"` o `revision="v2"` para gestionar el despliegue de políticas en un clúster Kubernetes con cambios graduales sin reiniciar los robots.
- Evaluación de infraestructura robótica en simulación: medir throughput, latencia de inferencia y robustez con 500 semillas reproducibles en `gym-pusht` para calibrar entornos de servicio.
- Pruebas de integración con LeRobot: validar pipelines de carga (`DiffusionPolicy.from_pretrained`), serialización en safetensors y flujos de actualización en aplicaciones de robótica simulada.
- Docencia y demostraciones de diffusion models en robótica: la tarea PushT es compacta y visual, ideal para explicar cómo se genera una trayectoria de acción by denoising condicionado en observaciones.
- Benchmark de comparación entre políticas: contrastar el 67,6 % de v2 con el 64,4 % de `lerobot/diffusion_pusht` sobre las mismas 500 partidas para calibrar métodos de evaluación.

## Benchmarks y rendimiento

| Modelo | Pasos de entrenamiento | Partidas ganadas (500) | Intervalo 95 % | Notas |
|---|---|---|---|---|
| `anatolicvs/diffusion-pusht` `v1` | 20.000 | 172 (34,4 %) | 30,4–38,7 % | Semilla 100000; gym-pusht; 100 denoising |
| `anatolicvs/diffusion-pusht` `v2` | 200.000 | 338 (67,6 %) | 63,4–71,6 % | Semilla 100000; gym-pusht; 100 denoising |
| `lerobot/diffusion_pusht` | no disponible | 64,4 % | no disponible | Misma evaluación |

Como referencia adicional, el autor reportó tres semillas más con 200.000 pasos que lograron 60,4 %, 63,2 % y 63,0 %, lo que sugiere una cierta varianza entre semillas de entrenamiento. Los resultados indican que aumentar de 20.000 a 200.000 pasos multiplica la tasa de éxito por aproximadamente 1,96 (de 34,4 % a 67,6 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación proporcionada. Con 262,7 millones de parámetros y pesos en safetensors de unos 2,1 GB, se puede estimar que en precisión completa el modelo ocupa del orden de 1 GB, más el coste de las 100 pasadas de denoising por inferencia.
- GPU recomendadas: no disponible. El autor no detalla perfiles de GPU concretos.
- Encaje en GPU de consumo: no disponible. El tamaño del modelo y del repositorio (2,1 GB) sugiere compatibilidad con GPU de consumo con la memoria suficiente para ejecutar 100 pasos de denoising y el procesamiento de las dos cámaras, pero no hay datos publicados.
- Opciones de despliegue: LeRobot (`DiffusionPolicy.from_pretrained`, con `revision="v2"`) y despliegue orquestado en Kubernetes con múltiples GPU (según la descripción del autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La evaluación usa 100 pasadas de denoising por episodio sobre 500 partidas, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento (PushT, 500 partidas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `anatolicvs/diffusion-pusht` (v2) | Diffusion Policy | 262.709.044 | no disponible | 67,6 % (IC 95 %: 63,4–71,6 %) | Apache-2.0 | Hugging Face, revisiones `v1` y `v2` |
| `lerobot/diffusion_pusht` | Diffusion Policy | no disponible | no disponible | 64,4 % | no disponible en la información dada | Hugging Face |
| Otras políticas para PushT | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa disponible es con `lerobot/diffusion_pusht`, que obtuvo un 64,4 % sobre las mismas 500 partidas; la versión v2 mejora esa cifra en 3,2 puntos porcentuales, aunque el intervalo de confianza de v2 (63,4–71,6 %) solapa con el resultado de la versión de LeRobot. No hay datos publicados sobre modelos comparables adicionales.

## Limitaciones y advertencias

- Alcance de tarea único: la política solo conoce la tarea de empujar un bloque en forma de T en simulación; no se ha probado en un robot real, tal como advierte el autor.
- Simulación exclusivamente: todos los resultados proceden de `gym-pusht`, por lo que la transferencia a entornos físicos no está demostrada.
- Dependencia de la ventana de acción: la salida se limita a las próximas ocho posiciones objetivo, lo que condiciona el horizonte de planificación.
- Varianza entre semillas: los resultados de entrenamiento con 200.000 pasos oscilan entre el 60,4 % y el 67,6 % según la semilla, por lo que la tasa de éxito no es determinista.
- Riesgo de sobreajuste a la distribución de demostraciones: con solo 206 demostraciones, la política puede degradarse ante perturbaciones visuales o de estado no vistas en entrenamiento.
- Sin capacidades lingüísticas ni multilingüismo: no es aplicable a tareas de NLP, tool calling ni agentes conversacionales.
- Licencia Apache-2.0 permisiva para uso comercial del modelo, pero el dataset de demostraciones `lerobot/pusht` tiene licencia MIT y LeRobot también es Apache-2.0; conviene verificar el cumplimiento de las tres licencias en producción.
- Ausencia de datos de cuantización y de requisitos de hardware documentados: la planificación de despliegue tendrá que medirse empíricamente.
- Sesgos conocidos: no disponibles en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/diffusion-pusht
- LeRobot: https://github.com/huggingface/lerobot
- Dataset de demostraciones: https://huggingface.co/datasets/lerobot/pusht
- Política de referencia de LeRobot: https://huggingface.co/lerobot/diffusion_pusht
- Código de entrenamiento (lerobot07): https://github.com/anatolicvs/intelligentmachinevision/tree/main/imitation_learning/diffusion_pusht_rerun/lerobot07
