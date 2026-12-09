# kamus1018/bib_t2

## Resumen

`kamus1018/bib_t2` es una política de robótica entrenada con el método ACT (Action Chunking with Transformers), un enfoque de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario kamus1018 en Hugging Face mediante LeRobot, la librería de Hugging Face para entrenamiento y despliegue de políticas robóticas, y está asociado al dataset propio `kamus1018/bib`.

El modelo resuelve el problema del control robótico de manipulación a partir de demostraciones teleoperadas: en lugar de aprender una política paso a paso, ACT predice secuencias de acciones (chunks) que reducen el error acumulado y mejoran la estabilidad en tareas de imitación. Con 51.668.614 parámetros y un repositorio de 0,4 GB en formato safetensors, es un modelo compacto pensado para inferencia en tiempo real sobre hardware de consumo o GPUs de gama media.

Su relevancia es práctica y acotada: sirve como referencia de cómo LeRobot empaqueta y publica políticas ACT entrenadas sobre un dataset concreto, y permite reproducir el flujo de entrenamiento y evaluación con los comandos `lerobot-train` y `lerobot-record`. No es un modelo de lenguaje ni un modelo multimodal general; es una política de control específica para el robot y las tareas del dataset `kamus1018/bib`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre observaciones y secuencias de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un backbone visual que codifica las observaciones (imágenes de cámara del robot) con un transformer que predice un chunk de acciones futuras en lugar de una sola acción. Esta predicción por chunks reduce el error de compounding y suaviza el comportamiento del robot, y suele alcanzar tasas de éxito altas con datos teleoperados.

El entrenamiento se realiza con LeRobot sobre el dataset `kamus1018/bib`, que contiene episodios de teleoperación del robot correspondiente. La model card no detalla el número de episodios, la composición del dataset ni si hubo aumentos de datos o ajustes de hiperparámetros; esos datos no están disponibles. No se menciona RLHF, DPO ni ninguna fase de alineación, algo esperable en una política de imitación.

## Capacidades

- Control robótico de manipulación mediante predicción de chunks de acciones a partir de observaciones visuales.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Inferencia en tiempo real integrada en el ecosistema LeRobot (`lerobot-record`).
- Entrenamiento reproducible desde cero con `lerobot-train` sobre el dataset asociado.
- Evaluación episódica con registro de datos de evaluación (prefijo `eval_` en el repositorio del dataset).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Manipulación robótica de laboratorio: la política ejecuta tareas de pick-and-place aprendidas del dataset `kamus1018/bib`, prediciendo chunks de acciones que estabilizan el control frente a una política paso a paso.
- Reproducción de experimentos de imitación: sirve como checkpoint de referencia para comparar el efecto del tamaño del dataset y de los hiperparámetros en la tasa de éxito de ACT.
- Prototipado con LeRobot: permite validar el pipeline completo de entrenamiento, evaluación y despliegue en un robot tipo SO100 sin partir de cero.
- Evaluación comparativa de políticas: al ser un modelo compacto de 51,7 M de parámetros, se puede usar como línea base frente a políticas más grandes o métodos alternativos (Diffusion Policy, VQ-BeT).
- Docencia y formación: un ejemplo real y ligero de cómo se publica y versiona una política robótica en Hugging Face con licencia permisiva.
- Despliegue en hardware de gama media: su tamaño reducido permite inferencia en GPUs de consumo, útil para pruebas en laboratorio o entornos educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en safetensors, el peso del modelo ocupa del orden de 0,2 GB en FP32 y menos en FP16, por lo que la VRAM dominante proviene del backbone visual y de los buffers de inferencia.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con CUDA de gama media es suficiente. Se recomienda una RTX 3060 o superior para entrenamiento y una GPU integrada o de gama baja para inferencia.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño del repositorio (0,4 GB).
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`), con soporte de dispositivos CUDA mediante `--policy.device=cuda`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Metodo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kamus1018/bib_t2 | 51.668.614 | ACT | no aplica | apache-2.0 | Hugging Face (LeRobot) |
| Políticas ACT de referencia en LeRobot | no disponible | ACT | no aplica | apache-2.0 | Hugging Face |
| Diffusion Policy (LeRobot) | no disponible | difusión de acciones | no aplica | apache-2.0 | Hugging Face |
| VQ-BeT (LeRobot) | no disponible | cuantización vectorial de comportamiento | no aplica | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico para el robot y las tareas del dataset `kamus1018/bib`; no generaliza a otros robots ni entornos sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades multilingües.
- Riesgo de sobreajuste al dataset de teleoperación; la tasa de éxito fuera de la distribución de entrenamiento no está documentada.
- Sin datos publicados de benchmarks, número de episodios ni composición del dataset, lo que dificulta evaluar su robustez.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- La fecha de creación del repositorio (2026-11-02) y el bajo número de descargas (27) indican que es un modelo reciente y poco validado por la comunidad.
- No se han documentado sesgos, pero al ser una política de imitación hereda los sesgos y limitaciones de las demostraciones teleoperadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kamus1018/bib_t2
- Dataset asociado: https://huggingface.co/datasets/kamus1018/bib
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
