# ishika/Cosmos3-Edge-SO101-Busybox-FD-4900eps-1k-20261202

## Resumen

Cosmos3-Edge-SO101-Busybox-FD es un ajuste fino del modelo generativo de vídeo Cosmos3-Edge de NVIDIA, especializado en dinámica directa (forward dynamics) para el robot SO101 en una tarea concreta: empujar el botón verde de una BusyBox. El modelo, publicado por el usuario ishika, predice los 16 fotogramas de vídeo siguientes a partir de un fotograma inicial multicámara y un fragmento de 16 acciones de control articular. Resuelve el problema de modelar la transición estado-acción en robótica manipulativa, una pieza clave para planificación basada en modelos y evaluación de políticas sin necesidad de ejecución física.

Se trata de un post-entrenamiento del generador Cosmos3-Edge (aproximadamente 3.370 millones de parámetros en formato safetensors) en modo 100 % forward dynamics durante exactamente 1.000 iteraciones de optimización, sobre 4.900 episodios de entrenamiento del dataset AutoRLBench. La relevancia actual radica en que demuestra un flujo de trabajo reproducible de especialización de un modelo fundacional de mundo (world model) para un dominio robótico concreto, con métricas de validación publicadas y scripts de inferencia incluidos.

El modelo se distribuye con licencia OpenMDW 1.1, emplea la librería cosmos-framework y requiere dependencias específicas de NVIDIA Cosmos para su ejecución. No es un modelo de propósito general: está diseñado exclusivamente para la tarea y el dominio SO101 descritos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Generador de vídeo Cosmos3-Edge (cosmos3_omni) con VAE de vídeo Wan2.2-TI2V-5B; modo forward dynamics |
| Parámetros totales | 3.369.657.024 (según safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1 fotograma de condicionamiento + 16 fotogramas predichos a 20 Hz (ventana de 17 fotogramas) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de vídeo/robótica, no lingüístico) |
| Licencia | OpenMDW 1.1 (openmdw1.1-license); el VAE de vídeo conserva los términos de Wan2.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Cosmos3-Edge, un generador de vídeo condicionado por acciones que opera en modo forward dynamics: dado un fotograma inicial (grid 832x480 con cuatro celdas: cámara superior, frontal, muñeca y una celda negra) y un fragmento de 16 acciones de 6 dimensiones (posición de hombro, codo, muñeca y pinza), predice los 16 fotogramas siguientes a 20 Hz. El VAE de vídeo proviene de Wan2.2-TI2V-5B y mantiene su licencia upstream.

El entrenamiento se realizó sobre 4.900 episodios del dataset `AutoRLBench/so101_busybox_push_green_button_rollouts_20261123`, con 100 episodios de validación disjuntos (IDs 25, 75, ..., 4975). Se usaron dos nodos con cuatro GPU GB200 cada uno, batch por GPU de 250 y batch global de 2000, durante 1.000 iteraciones de optimización (aproximadamente 1,12 épocas de datos observadas, 2.000.000 de ventanas). Se exportaron los pesos EMA. La pérdida de flow-matching rectificado escalado en la iteración 1.000 fue de 0,51006622 sobre 800 ventanas fijas de validación. El escalado de acciones es fijo (división exacta por 100), sin estadísticas ajustadas a los datos.

## Capacidades

- Generación de vídeo condicionada por acciones: predice 16 fotogramas futuros a 20 Hz a partir de un estado visual y un fragmento de control.
- Modelado de dinámica directa para el robot SO101 en la tarea de empujar el botón verde de una BusyBox.
- Condicionamiento multicámara: integra vistas superior, frontal y de muñeca en una única grid de entrada.
- Control articular de 6 grados de libertad (shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll, gripper).
- Soporte de rollouts recursivos de episodio completo (realimentando el último fotograma generado y el siguiente fragmento de acciones).
- Inferencia reproducible mediante `request.json` con semilla configurable.
- No dispone de tool calling, capacidades lingüísticas, agentes ni modo de razonamiento; es un modelo específico de robótica.

## Casos de uso

- Evaluación de políticas sin hardware: dado un fragmento de acciones grabado, el modelo genera el vídeo resultante, permitiendo comparar políticas candidatas contra el ground truth sin ejecutar el robot.
- Planificación basada en modelo: usar las predicciones como simulador aprendido para seleccionar acciones que maximicen el éxito de la tarea antes de ejecutarlas en el robot real.
- Aumento de datos sintéticos: generar rollouts adicionales de la tarea BusyBox para ampliar datasets de entrenamiento de políticas.
- Depuración de controladores: visualizar cómo se comportaría el robot ante secuencias de acciones concretas y detectar colisiones o trayectorias inviables.
- Investigación en world models: servir como banco de pruebas reproducible de dinámica directa con métricas PSNR/SSIM publicadas y protocolo de evaluación fijo.
- Validación de normalización de acciones: comprobar que el escalado de controles (división por 100) y el formato de entrada son correctos antes de desplegar pipelines propios.
- Benchmarking de modelos de dinámica: comparar nuevos modelos contra la pérdida de validación (0,51006622) y las métricas de vídeo publicadas en las mismas 800 ventanas.

## Benchmarks y rendimiento

Evaluación sobre 800 ventanas fijas de 100 episodios de validación, con pesos EMA de la iteración 1.000, 30 pasos de denoising y guidance 1,0:

| Métrica | Valor |
|---|---|
| Pérdida de validación flow-matching (iter. 1.000) | 0,51006622 (menor es mejor) |
| PSNR | 24,822158 dB |
| PSNR dinámico | 20,014852 dB |
| SSIM | 0,844044 |
| PSNR de repetir primer fotograma (baseline) | 23,776523 dB |
| Ganancia de PSNR del modelo | 1,045635 dB |

El PSNR dinámico emplea una máscara de movimiento nativa por encima del percentil 80 por cámara, con fallback a PSNR en casos estáticos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.370 millones de parámetros en safetensors (10,6 GB de repo, incluyendo VAE y assets), se requiere al menos una GPU con suficiente memoria para el generador y el VAE de vídeo, previsiblemente por encima de 16 GB en precisión nativa.
- GPU recomendadas: el entrenamiento se realizó en GB200; para inferencia se recomienda hardware NVIDIA de gama alta (A100, H100, GB200) por el coste del VAE de vídeo y los 30 pasos de denoising.
- ¿Cabe en GPU consumer? No confirmado; la memoria necesaria para generador más VAE de vídeo probablemente excede las GPU consumer habituales, aunque no se dispone de datos oficiales.
- Opciones de despliegue: exclusivamente mediante NVIDIA Cosmos Framework (commit probado `ef8a399c48c2e04d070e23d62c1287bfaa4b677b`), con el wrapper incluido y `infer.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-SO101-Busybox-FD (este) | 3.370 M | 17 fotogramas | Forward dynamics SO101 BusyBox | OpenMDW 1.1 | Hugging Face |
| nvidia/Cosmos3-Edge (base) | no disponible en la información | no disponible | Generación de vídeo/world model general | según modelo base | Hugging Face |
| Wan2.2-TI2V-5B (VAE upstream) | 5 B (modelo completo) | no disponible | Generación de vídeo texto-imagen-vídeo | según upstream | Hugging Face |

No se dispone de datos de rendimiento comparables de otros ajustes finos de dinámica directa sobre SO101 en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo funciona en el dominio SO101 y la tarea de empujar el botón verde de la BusyBox; no generaliza a otras tareas ni robots.
- La pérdida de validación (0,51006622) no es una tasa de éxito de tarea; no debe interpretarse como rendimiento robótico real.
- El escalado de acciones es fijo (división por 100) y no se ajustó a estadísticas del dataset; entradas fuera de ese rango producirán predicciones inválidas.
- El formato de entrada es estricto (grid 832x480 con vistas concretas y celda negra); errores de composición degradan la salida.
- El VAE de vídeo conserva la licencia upstream de Wan2.2, que debe respetarse además de OpenMDW 1.1.
- Riesgo de alucinación visual y deriva en rollouts recursivos largos, ya que cada fotograma generado realimenta la siguiente predicción.
- Sesgos derivados del dataset AutoRLBench y de la distribución concreta de episodios de entrenamiento.
- Sin soporte documentado de cuantización ni de despliegue fuera de cosmos-framework.
- 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishika/Cosmos3-Edge-SO101-Busybox-FD-4900eps-1k-20261202
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Framework de inferencia: https://github.com/NVIDIA/cosmos-framework
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset de entrenamiento: https://huggingface.co/datasets/AutoRLBench/so101_busybox_push_green_button_rollouts_20261123
- VAE upstream Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
