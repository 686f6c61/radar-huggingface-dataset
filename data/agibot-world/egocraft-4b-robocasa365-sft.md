# agibot-world/EgoCraft-4B-Robocasa365-SFT

## Resumen

EgoCraft-4B-Robocasa365-SFT es un checkpoint de política de visión-lenguaje-acción (VLA) para robótica, desarrollado por AgiBot World (agibot-world) y afinado mediante SFT sobre el modelo base EgoCraft-4B-Base. Su propósito es generar acciones de manipulación robótica en el entorno de simulación RoboCasa365, actuando como el componente de control que traduce observaciones visuales multi-cámara y estado del robot en comandos de movimiento.

El modelo pertenece a la familia EgoCraft, con una arquitectura que combina un módulo VLM (procesado en BF16) con una cabeza de acción basada en flow matching (procesado en FP32). Los metadatos del Hub indican 6.213.557.556 parámetros en los pesos y un tamaño de repositorio de 12,4 GB en formato safetensors. La política opera sobre cuatro fotogramas de tres cámaras distintas, renderizados a 512×512 píxeles y procesados a 448×448 píxeles, y predice secuencias de 30 acciones con cuatro pasos de eliminación de ruido, ejecutando 15 acciones antes de replanificar.

Es relevante ahora porque se publica como un checkpoint listo para evaluación en RoboCasa v1.0.1, con scripts de servidor de política y cliente de simulador, lo que permite reproducir la evaluación de 50 tareas con 50 semillas por tarea sin reentrenar el modelo. No obstante, la información pública disponible es limitada: no se especifican licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLM en BF16 + cabeza de acción con flow matching en FP32); arquitectura interna del VLM no disponible |
| Parametros totales | 6.213.557.556 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint usa BF16 para el VLM y FP32 para la cabeza de acción) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, repo de 12,4 GB); incluye assets/norm_stats.json, metadata.pt y complete.json |

## Arquitectura y entrenamiento

EgoCraft-4B-Robocasa365-SFT es un modelo de tipo vision-language-action orientado a robótica. Según la model card, la política recibe cuatro fotogramas de tres cámaras en los desplazamientos `[-6, -4, -2, 0]`, renderizados a 512×512 píxeles y procesados a 448×448 píxeles. La generación de acciones emplea flow matching con cuatro pasos de denoising: se predicen 30 acciones por planificación y se ejecutan 15 antes de replanificar (acción en bloques de 15 con horizonte de predicción de 30).

El checkpoint se obtuvo mediante fine-tuning supervisado (SFT) del modelo base EgoCraft-4B-Base sobre el conjunto de tareas RoboCasa365. El repositorio incluye estadísticas de normalización de estado y acción (assets/norm_stats.json) y ficheros de metadatos (metadata.pt, complete.json) con el paso de checkpoint requerido por el script de evaluación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones específicas de atención o decodificación más allá del uso de flow matching para la cabeza de acción.

## Capacidades

- Generación de acciones de manipulación robótica a partir de observaciones visuales multi-cámara (tres cámaras, cuatro fotogramas por cámara).
- Política de control en simulación RoboCasa365, con ejecución en bucle cerrado: planifica 30 acciones y replanifica tras ejecutar 15.
- Manejo de estado y normalización de acciones mediante estadísticas propias del checkpoint.
- Binarización de salidas de pinza (gripper) y modo de control; velocidades de base puestas a cero en modo manipulación.
- Servidor de política por WebSocket (`robocasa365_adapter.py serve`) para integrar el modelo con el cliente del simulador.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual, generación de código ni capacidades multilingües en la información disponible.

## Casos de uso

- Evaluación reproducible en RoboCasa365: usar el checkpoint con el script `robocasa365_adapter.py eval` para ejecutar 50 tareas con 50 semillas cada una (2500 episodios) en RoboCasa v1.0.1, aprovechando que la política genera acciones con 4 pasos de denoising y replanifica cada 15 acciones.
- Desarrollo de pipelines de manipulación en simulación: desplegar el servidor de política en local (`--host 127.0.0.1 --port 29000`) y conectar el cliente del simulador vía WebSocket para integrar la política en experimentos de aprendizaje por refuerzo o evaluación de tareas.
- Investigación en VLA y flow matching: usar el modelo como referencia de una política afinada sobre el base EgoCraft-4B-Base para comparar estrategias de predicción de acciones (horizonte de 30 acciones, bloque de ejecución de 15).
- Generación de datos sintéticos de demostración: ejecutar el modelo con `--record` para guardar vídeos de las políticas y construir conjuntos de demostraciones en el entorno simulado.
- Benchmarking de modelos de robótica: emplear el protocolo de evaluación (50 tareas × 50 semillas, horizons con `--horizon-scale 1.0`) como referencia para comparar políticas VLA en RoboCasa365.
- Transferencia a robótica real como punto de partida: usar el checkpoint SFT como inicialización para fine-tuning posterior con datos reales de robot, al ser un modelo de 6,2 mil millones de parámetros con formato safetensors y normalización de estados y acciones incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 6,2 mil millones de parámetros en safetensors y el VLM en BF16, la carga del checkpoint requiere aproximadamente 12,4 GB en disco y una VRAM del orden de 16-24 GB para inferencia (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: NVIDIA GPU con driver compatible con EGL; el autor no especifica modelos concretos (A100, H100, RTX 4090 u otros no aparecen en la documentación).
- Compatibilidad con GPU de consumo: no confirmada; el requisito de entorno Linux y driver EGL limita el despliegue a entornos con GPU NVIDIA.
- Opciones de despliegue: servidor de política propio del repositorio (`scripts/robocasa365_adapter.py serve` sobre WebSocket, puerto 29000) y cliente de simulador MuJoCo con `MUJOCO_GL=egl`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato indirecto es el coste de planificación con 4 pasos de denoising y horizonte de 30 acciones.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría (políticas VLA afinadas para RoboCasa365) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Idiomas y capacidades textuales no documentados; el modelo está orientado exclusivamente a la generación de acciones robóticas, no a generación de texto o razonamiento general.
- Requisito de entorno estricto: Linux, GPU NVIDIA con driver EGL y assets del simulador descargados mediante `scripts/install_robocasa365_env.sh --download-assets`.
- Estructura de directorios obligatoria: si se descargan los ficheros por separado (model.safetensors, assets/norm_stats.json, metadata.pt, complete.json), deben conservarse en su jerarquía original para que la evaluación funcione.
- Sesgos y riesgo de alucinación: no evaluados en la información disponible; al tratarse de una política de control, los fallos se manifiestan como acciones incorrectas o no ejecutables en el simulador.
- Los resultados de evaluación escritos por `robocasa365_adapter.py eval` deben guardarse fuera del directorio del checkpoint; usar `--resume` para reanudar evaluaciones interrumpidas y `--record` para guardar vídeos.
- El modelo está afinado específicamente para RoboCasa365; su generalización a otros entornos o a robots reales no está demostrada en la documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agibot-world/EgoCraft-4B-Robocasa365-SFT
- Modelo base: https://huggingface.co/agibot-world/EgoCraft-4B-Base
- Código: https://github.com/AgibotTech/EgoCraft
- Paper: https://arxiv.org/abs/2612.29351
- Proyecto: https://egocraft-research.github.io/
- Evaluación en RoboCasa v1.0.1: https://github.com/AgibotTech/EgoCraft (scripts/robocasa365_adapter.py, scripts/install_robocasa365_env.sh)
