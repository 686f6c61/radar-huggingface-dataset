# learner1119/gr00t-n1.7-square-repaired-noise-200-s101

## Resumen
Este repositorio contiene un ajuste fino (fine-tuning) del modelo GR00T N1.7 de NVIDIA, una política de robot generalista de 3.000 millones de parámetros orientada a control robótico de extremo a extremo. El autor, identificado como `learner1119`, parte de `nvidia/GR00T-N1.7-3B` y lo especializa en la tarea Square del entorno robomimic, que consiste en insertar una varilla cuadrada en un orificio cuadrado mediante un brazo robótico en simulación.

El ajuste se ha realizado con 200 demostraciones generadas por un script de recogida de datos "repaired" con ruido añadido en las acciones. La entrada combina dos cámaras (exterior y de muñeca), la pose de la mano y la apertura de los dedos, con la etiqueta de embodiment `LIBERO_PANDA`, produciendo 16 acciones a 20 Hz. El repositorio ocupa 12,6 GB y los pesos están en formato safetensors.

Es relevante para desarrolladores e investigadores interesados en políticas robóticas adaptadas a tareas de manipulación precisa, aunque conviene señalar que el repositorio no publica métricas, licencia explícita ni documentación detallada más allá del párrafo descriptivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica basada en GR00T N1.7 (NVIDIA); detalles internales no disponibles en el repositorio |
| Parametros totales | 3.000 millones (según el modelo base `nvidia/GR00T-N1.7-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible (tarea robótica, no textual) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo base es GR00T N1.7, una política generalista de NVIDIA para robots que procesa observaciones multimodales (imágenes de cámara, estado propioceptivo del brazo) y genera acciones motoras. El ajuste específico se ha realizado sobre la tarea Square de robomimic, un entorno simulado de inserción con un solo brazo y una mano tipo Panda/LIBERO.

Los datos de entrenamiento consisten en 200 demostraciones «scripted» con el código de recogida reparado al que se añadió ruido en las acciones, lo que introduce variabilidad artificial en la política. El entrenamiento usó lotes (batch) de 64, tasa de aprendizaje 1e-4, horizonte de 16 acciones a 20 Hz y la etiqueta de embodiment `LIBERO_PANDA`. No se documentan número total de tokens (no aplica), composición detallada del dataset ni fases de RLHF/DPO en la información disponible.

## Capacidades
- Generación de acciones motoras de 16 pasos a 20 Hz para control de un brazo robótico en la tarea Square.
- Procesamiento multimodal de dos cámaras (exterior y de muñeca) y estado propioceptivo (pose de mano, apertura de dedos).
- Condicionamiento por etiqueta de embodiment (`LIBERO_PANDA`), lo que permite reutilizar la política con distintos robots si se ajusta esa etiqueta.
- Operación en simulación robomimic con una sola mano.
- No se documentan capacidades de tool calling, razonamiento multi-paso textual, agentes conversacionales ni visión general fuera del dominio robótico.

## Casos de uso
- Validación de políticas de manipulación en simulación: ejecutar la política sobre el entorno Square de robomimic para evaluar tasas de éxito antes de transferir a hardware real.
- Investigación en aprendizaje por imitación con ruido en acciones: usar el repositorio como baseline para estudiar robustez frente a perturbaciones añadidas al dataset.
- Ajuste fino adicional (fine-tuning) sobre tareas de inserción: reutilizar el modelo como punto de partida para nuevas tareas de precisión (peg-in-hole, ensamblaje) con la misma etiqueta de embodiment.
- Benchmark comparativo de políticas generalistas: contrastar el comportamiento de esta política ajustada con el GR00T N1.7 original en el mismo conjunto de demostraciones.
- Simulación de recogida de datos (data generation): emplear el modelo como generador de trayectorias en simulación para ampliar datasets antes de entrenar otras políticas.
- Despliegue en pipelines de robótica investigadora: integrar el modelo en bucle de control a 20 Hz con observaciones de dos cámaras y estado propioceptivo para experimentos de control reactivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye tasas de éxito, métricas de precisión de inserción ni comparativas numéricas frente al modelo base.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base tiene 3.000 millones de parámetros en safetensors; en precisión FP16 el requisito ronda los 6-7 GB de memoria sólo para pesos, más memoria para activaciones y dos flujos de cámara (no verificada en la información disponible).
- GPU recomendadas: no disponible en la información del repositorio; por tamaño, cabría en GPUs consumer de gama alta con suficiente VRAM (por ejemplo, RTX 4090/A5000), aunque no se confirma.
- Opciones de despliegue: no disponible; no se documentan scripts de inferencia, vLLM, llama.cpp ni similares.
- Latencia y throughput: no disponible; el control se ejecuta a 20 Hz según el diseño (16 acciones por paso), pero no hay mediciones publicadas.
- Tamaño del repositorio: 12,6 GB, muy por encima del peso teórico del modelo, probablemente por incluir checkpoints adicionales u optimizadores; conviene revisar la estructura de archivos antes de descargar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`gr00t-n1.7-square-repaired-noise-200-s101`) | 3.000 M | no disponible | no publicado | no disponible | Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-3B` (base) | 3.000 M | no disponible | no disponible en esta ficha | no disponible aquí | Hugging Face (público) |
| Otras políticas robomimic (p. ej. Diffusion Policy, DP3) | no disponible | no disponible | no disponible en esta ficha | no disponible | repositorios académicos |

No se dispone de datos comparativos suficientes para establecer una tabla de rendimiento con alternativas concretas.

## Limitaciones y advertencias
- Verificado únicamente en simulación (robomimic Square); no hay evidencia de transferencia a robot físico.
- El modelo está ajustado a una tarea muy concreta (inserción cuadrada) y a una etiqueta de embodiment específica (`LIBERO_PANDA`); su generalización a otras tareas o robots no está documentada.
- Las demostraciones usan ruido añadido en las acciones: la política puede mostrar comportamientos ruidosos o conservadores en ejecución real.
- No se publica licencia; no se puede asumir uso comercial sin consultar primero el repositorio base de NVIDIA y al autor.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en la misma fecha: no hay evidencia de validación comunitaria.
- No se documentan requisitos de hardware, scripts de inferencia ni benchmarks; la evaluación práctica exige reproducir el pipeline de GR00T N1.7.
- El tamaño del repo (12,6 GB) sugiere que puede contener artefactos no necesarios para inferencia; conviene inspeccionar antes de descargar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-repaired-noise-200-s101
- Modelo base (referenciado en la model card): https://huggingface.co/nvidia/GR00T-N1.7-3B
- robomimic (tarea Square): no se proporciona enlace en la información disponible
- No se han encontrado papers, blogs, repos adicionales ni demos en la información proporcionada.
