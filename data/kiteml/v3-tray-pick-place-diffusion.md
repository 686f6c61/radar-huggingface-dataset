# kiteml/V3-tray-pick-place-diffusion

## Resumen

`kiteml/V3-tray-pick-place-diffusion` es una política de robótica basada en Diffusion Policy, entrenada desde cero con la librería LeRobot de Hugging Face para una tarea concreta de pick and place sobre bandejas con un brazo robótico SO-101. El modelo lo publica el usuario `kiteml` y se apoya en el dataset propio `kiteml/so101-v3-tray-pick-place`.

No es un modelo de lenguaje: es un policy de control robótico que consume el estado del brazo (6 dimensiones) y dos cámaras RGB de 480×640 (vista superior y vista de la pinza) para predecir una acción de 6 dimensiones. El checkpoint tiene 266,6 millones de parámetros y un repositorio de 1,1 GB en formato safetensors, con pipeline `robotics` y librería `lerobot`.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de entrenamiento de un policy de difusión para un brazo de bajo coste, con dataset, hardware y código abiertos en el repositorio `kite-ml/open-source-bio-lab`. No se publica tasa de éxito ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (red de difusión condicionada por observaciones; detalles internos no disponibles) |
| Parametros totales | 266.623.358 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria / pipeline | lerobot / robotics |
| Entrada `observation.state` | vector de 6 dimensiones |
| Entrada `observation.images.top` | imagen RGB 3×480×640 |
| Entrada `observation.images.gripper` | imagen RGB 3×480×640 |
| Salida `action` | vector de 6 dimensiones |
| Dataset de entrenamiento | `kiteml/so101-v3-tray-pick-place` |
| Pasos de entrenamiento | 50.000 |
| Tamano de batch | 8 |
| Tamano del repositorio | 1,1 GB |
| Descargas / likes | 2 / 0 |

## Arquitectura y entrenamiento

El modelo sigue el enfoque Diffusion Policy (referencia arXiv 2303.04137): en lugar de predecir directamente la acción, aprende a generar trayectorias de acción mediante un proceso de difusión condicionado por las observaciones. La observación combina el estado propioceptivo del brazo (6 valores) con dos flujos de imagen RGB de 480×640 píxeles, una cámara cenital y otra montada en la pinza.

El entrenamiento se realizó desde cero sobre el dataset `kiteml/so101-v3-tray-pick-place` durante 50.000 pasos con batch size 8, usando la plataforma Kite. La model card no detalla la composición del dataset, el número de episodios, el número de tokens ni si hubo etapas de ajuste adicionales. Tampoco se especifica la red neuronal interna (tipo de U-Net o transformer, número de pasos de difusión, horizonte de predicción) ni la frecuencia de control del brazo.

## Capacidades

- Generación de acciones de control para un brazo robótico SO-101 en tareas de pick and place sobre bandejas.
- Condicionamiento multimodal: estado del brazo más dos cámaras RGB simultáneas (vista superior y vista de pinza).
- Predicción de acciones de 6 dimensiones, coherente con los grados de libertad del brazo y su pinza.
- Ejecución integrada con LeRobot mediante `get_policy_class("diffusion")` y los pre/postprocesadores del propio repositorio.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- No dispone de capacidades multilingües ni de modos de razonamiento especiales.

## Casos de uso

- Automatización de pick and place en laboratorio: el policy puede controlar un SO-101 para recoger objetos de una bandeja y colocarlos en otra, usando la cámara cenital para localizar la pieza y la de pinza para el ajuste fino.
- Base para fine-tuning en tareas de manipulación: al estar entrenado con LeRobot y publicarse el dataset, sirve como punto de partida para reentrenar con nuevos objetos o posiciones.
- Reproducción de experimentos de Diffusion Policy: útil en investigación para comparar el rendimiento de políticas de difusión frente a enfoques tipo ACT o VLA en un brazo de bajo coste.
- Validación de pipelines de datos robóticos: el par modelo-dataset permite comprobar el formato de observaciones (`observation.state`, `observation.images.*`) y acciones en un flujo LeRobot completo.
- Demostración educativa de entrenamiento de políticas: los 50.000 pasos con batch 8 y el repositorio `kite-ml/open-source-bio-lab` documentan el hardware y el procedimiento para replicar el entrenamiento.
- Integración en bancos de pruebas de laboratorio biológico: el nombre del repositorio asociado (`open-source-bio-lab`) sugiere su uso en automatización de tareas de laboratorio con bandejas.
- Evaluación comparativa de políticas robóticas: al no publicarse tasa de éxito, puede emplearse como caso de estudio para medir reproducibilidad y sensibilidad al dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 266,6 millones de parámetros en safetensors (aproximadamente 1,07 GB en fp32), la inferencia en fp32 requeriría del orden de 1-2 GB de VRAM más el coste de procesar dos imágenes de 480×640; esta estimación es orientativa y no procede de la model card.
- GPU recomendadas: no disponibles. Al tratarse de un policy de difusión con dos entradas de imagen, se espera que funcione en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no confirmado por el autor.
- Opciones de despliegue: LeRobot (librería oficial del modelo), con `get_policy_class("diffusion").from_pretrained(repo_id)` y `make_pre_post_processors`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/V3-tray-pick-place-diffusion | 266,6 M | no aplica | tasa de éxito no publicada | no disponible | Hugging Face, librería lerobot |
| Alternativas de Diffusion Policy en LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |
| Políticas VLA comparables | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publica tasa de éxito ni métricas de evaluación, por lo que no hay evidencia cuantitativa de su rendimiento real en la tarea.
- La licencia no está indicada: no puede asumirse uso comercial sin consultar al autor.
- El modelo está entrenado para una tarea y un hardware muy concretos (SO-101, bandejas, dos cámaras en posiciones fijas); no se espera generalización fuera de ese montaje.
- Depende de la librería LeRobot y de los pre/postprocesadores del repositorio; versiones incompatibles pueden alterar el comportamiento.
- No se detalla la composición del dataset ni el número de episodios, lo que dificulta evaluar sesgos o cobertura de casos límite.
- Al ser un modelo de difusión, la inferencia implica múltiples pasos de denoising; la latencia puede ser relevante en control en tiempo real, aunque no hay datos publicados.
- No es un modelo de lenguaje: no debe emplearse para tareas de texto, código o razonamiento.
- El número de descargas (2) y likes (0) indica que es un checkpoint reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/V3-tray-pick-place-diffusion
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml/so101-v3-tray-pick-place
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- LeRobot (librería): https://github.com/huggingface/lerobot
- Repositorio de hardware, dataset y políticas: https://github.com/kite-ml/open-source-bio-lab
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
- Web de Kite: https://kiteml.com
