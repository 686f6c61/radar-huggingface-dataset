# A2bao/proj2-blinkmimic-t4

## Resumen

BlinkMimic-T4 G1 Motion Tracking Checkpoints es un repositorio de checkpoints de una política de control entrenada para el robot humanoide Unitree G1, orientada al seguimiento de movimiento (motion tracking) en simulación. Lo publica el usuario A2bao y se presenta explícitamente como un artefacto de reproducción y adaptación de la pila de entrenamiento BlinkMimic a un entorno Kaggle con dos GPU NVIDIA Tesla T4, no como un algoritmo de control nuevo.

El repositorio contiene dos ejecuciones de entrenamiento con distinta capacidad de red (política de 1024-512-256 y de 2048-1024-512-256), ambas con 3.500 actualizaciones, PyTorch DDP y FP16 con escalado de pérdida estático de 256. La evaluación se realizó con rollouts deterministas sobre 40 movimientos LAFAN1 retargeteados al G1 en MuJoCo/mjlab, sin fallos de clip en ninguno de los dos checkpoints.

Es relevante ahora porque documenta un flujo completo y reproducible de entrenamiento de políticas de locomoción/motion tracking en hardware de consumo (T4), con métricas detalladas de error de posición, orientación, contacto y deslizamiento del pie, lo que facilita la comparación y la reproducción por parte de otros grupos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de redes neuronales (MLP con anchos 1024-512-256 o 2048-1024-512-256) más un world model (WM) asociado; detalles internos del WM no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de control robótico, no de lenguaje) |
| Tipos de cuantizacion | no disponible; entrenamiento e inferencia en FP16 |
| Idiomas soportados | no aplica |
| Licencia | other (restricciones derivadas de LAFAN1 CC BY-NC-ND 4.0 y activos BSD-3-Clause) |
| Formato de pesos | checkpoints de PyTorch (librería pytorch), tamaño del repo 4,8 GB |

## Arquitectura y entrenamiento

La política se entrena con PyTorch DDP en dos GPU NVIDIA Tesla T4 con precisión FP16 y escalado de pérdida estático de 256. Se documentan dos configuraciones: una de menor capacidad con anchos de política 1024-512-256, 2.048 entornos por GPU y lotes de política/WM de 1.024/1.024 (pico de 5.879 MiB por GPU), y otra de mayor capacidad con anchos 2048-1024-512-256, 4.096 entornos por GPU y lotes de 3.072/2.048 (pico de 12.589 MiB por GPU). La ejecución de mayor capacidad usa `torch.compile`, con `compile_more` desactivado.

El entrenamiento se apoya en la pila upstream BlinkMimic (commit `d264658d6c9ce61fb52f9f0f8985a369f3ccc409`) y en los movimientos LAFAN1 retargeteados al robot Unitree G1. El repositorio incluye un evaluador determinista, métricas en JSON/Markdown, archivos de rollouts grabados, logs y previsualizaciones de cuatro movimientos. No se detalla la composición exacta del dataset ni el número total de tokens o pasos de entorno más allá de las 3.500 actualizaciones por ejecución.

## Capacidades

- Seguimiento de movimiento (motion tracking) de referencia para el robot humanoide Unitree G1 en simulación.
- Control de cuerpo completo basado en política neuronal condicionada a la representación de movimiento del proyecto.
- Evaluación determinista de rollouts sobre 40 movimientos LAFAN1 retargeteados.
- Métricas de rendimiento: retorno normalizado, error de posición y orientación del cuerpo, error de raíz, error articular, deslizamiento del pie, acuerdo de contacto y proxy de penetración.
- Soporte de entrenamiento distribuido con PyTorch DDP y FP16.
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni razonamiento multimodal.

## Casos de uso

- Reproducción de experimentos de motion tracking en hardware limitado: permite reproducir el entrenamiento de BlinkMimic en dos T4 con configuraciones documentadas y métricas comparables, útil para grupos sin acceso a clústeres grandes.
- Investigación en retargeting de movimiento: los checkpoints sirven para estudiar cómo se comporta la política sobre movimientos LAFAN1 retargeteados al G1 y analizar errores de raíz, orientación y contacto.
- Benchmarking interno de políticas de locomoción: las métricas publicadas (retorno normalizado 0,8762 en la variante de mayor capacidad, error de posición corporal 3,3260 cm) permiten comparar nuevas variantes bajo el mismo evaluador determinista.
- Desarrollo de pipelines de simulación con MuJoCo/mjlab: el repositorio incluye un renderizador corregido que genera un MP4 por movimiento con duración derivada de `clip_len`, útil para inspección visual y depuración.
- Estudio de escalado de capacidad: la comparación entre las dos configuraciones (anchuras 1024-512-256 frente a 2048-1024-512-256) permite analizar el efecto de aumentar la capacidad y los entornos por GPU sobre el rendimiento.
- Docencia y formación en robótica: como ejemplo reproducible de entrenamiento de políticas con DDP, FP16 y evaluación determinista en simulación.

## Benchmarks y rendimiento

Evaluación determinista sobre 40 movimientos LAFAN1 retargeteados al G1:

| Metrica | Baseline | Mayor capacidad |
|---|---:|---:|
| Retorno normalizado ↑ | 0,8542 | 0,8762 |
| Movimientos fallidos ↓ | 0 / 40 | 0 / 40 |
| Error de posicion corporal (cm) ↓ | 3,6764 | 3,3260 |
| Error de orientacion corporal (deg) ↓ | 7,9559 | 7,1339 |
| Error de posicion de raiz (cm) ↓ | 70,0645 | 55,8304 |
| Error articular (deg) ↓ | 4,6720 | 4,2468 |
| Deslizamiento del pie (cm/s) ↓ | 6,8466 | 6,4244 |
| Acuerdo de contacto ↑ | 75,69% | 77,13% |
| Proxy de penetracion (mm) ↓ | 0,0612 | 0,0530 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento requirió un pico de 5.879 MiB por GPU en la configuración baseline y 12.589 MiB por GPU en la de mayor capacidad.
- GPU recomendadas: NVIDIA Tesla T4 (entorno de entrenamiento documentado); para inferencia en simulación no se especifican requisitos mínimos.
- Cabe en GPU de consumo: el entrenamiento baseline cabe en 8 GB por GPU (pico 5.879 MiB); la configuración de mayor capacidad requiere al menos 16 GB por GPU.
- Opciones de despliegue: simulación con MuJoCo/mjlab y la pila BlinkMimic fijada; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El repositorio se presenta como una adaptación de la pila upstream BlinkMimic (fuyichen0725/blinkmimic), pero no se ofrecen métricas de comparación frente a otros checkpoints o métodos de motion tracking.

## Limitaciones y advertencias

- Solo evaluación en simulación con MuJoCo/mjlab y la pila BlinkMimic fijada; no hay pruebas en robot real, validación de seguridad ni transferencia sim-to-real.
- Los artefactos no están destinados al control directo de robots físicos.
- La política está condicionada y entrenada para la representación de movimiento y el modelo de robot del proyecto; la generalización fuera de los 40 movimientos evaluados no está establecida.
- Licencia `other`: los movimientos de entrenamiento y evaluación provienen de LAFAN1 (CC BY-NC-ND 4.0) y de activos de descripción/retargeting del robot (BSD-3-Clause), lo que puede restringir el uso comercial, la modificación y la redistribución de derivados.
- El acceso público al repositorio no implica que los pesos estén libres de restricciones ni que los términos de terceros permitan cualquier uso posterior; el estado de licencia de los pesos no ha sido aclarado de forma independiente.
- Los archivos CSV de movimiento no se incluyen en el repositorio.
- El vídeo agregado de duración fija anterior puede truncar clips y no constituye el entregable completo; es necesario volver a ejecutar el renderizador corregido para generar los vídeos por movimiento.
- Riesgo de alucinación y sesgos de idioma: no aplican (modelo de control robótico, no de lenguaje).

## Enlaces

- Hugging Face: https://huggingface.co/A2bao/proj2-blinkmimic-t4
- Código: https://github.com/magickkdd/g1-mimic-t4
- Implementación upstream de BlinkMimic: https://github.com/fuyichen0725/blinkmimic (commit `d264658d6c9ce61fb52f9f0f8985a369f3ccc409`)
- Manifiesto de datos: https://github.com/magickkdd/g1-mimic-t4/blob/main/docs/data-manifest.md
