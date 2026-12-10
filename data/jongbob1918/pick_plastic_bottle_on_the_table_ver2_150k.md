# jongbob1918/pick_plastic_bottle_on_the_table_ver2_150k

## Resumen

`pick_plastic_bottle_on_the_table_ver2_150k` es una política robótica de imitación publicada por el usuario jongbob1918 en Hugging Face, obtenida mediante fine-tuning del checkpoint base `nvidia/GR00T-N1.7-3B` de NVIDIA. No es un modelo de generación de texto: es una política visuomotora que, dados tres flujos de cámara y un vector de estado del robot, predice acciones de control para que un manipulador ROBOTIS AI Worker (plataforma FFW-SG2 Rev1) coja y levante una botella de té verde de plástico situada sobre una mesa en simulación.

El modelo hereda la arquitectura de GR00T N1.7, un sistema de tipo vision-language-action (VLA) que combina un backbone de razonamiento multimodal (en este caso `nvidia/Cosmos-Reason2-2B`) con una cabeza de difusión para generar trayectorias de acción. El fine-tuning se realizó sobre un dataset local de LeRobot con 938 episodios y 246.348 fotogramas a 15 FPS, entrenando 150.000 pasos con un tamaño de lote de 8 y una tasa de aprendizaje máxima de 0,0001.

Es relevante como ejemplo práctico de adaptación de un modelo fundacional de robótica a un embodiment concreto y a una tarea muy específica, con un coste de entrenamiento acotado (solo se ajustaron el proyector y el modelo de difusión, manteniendo congelados los backbones de lenguaje y visión). La evaluación de éxito de la tarea está en curso y el autor no reclama ninguna tasa de éxito definitiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en GR00T N1.7: backbone multimodal Cosmos-Reason2-2B más cabeza de difusión para acciones |
| Parámetros totales | 3.144.016.000 (3,14 mil millones) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (entrenamiento en BF16 con parámetros entrenables en FP32; no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | no disponible (la instrucción de tarea está en inglés: "Pick up the green tea bottle and lift it.") |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`) |
| Formato de pesos | safetensors (repo de 9,5 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `nvidia/GR00T-N1.7-3B`, un VLA que acopla un backbone de razonamiento visual-lenguaje (`nvidia/Cosmos-Reason2-2B`) con un cabezal generativo de difusión que produce chunks de acciones. En este fine-tuning se desactivó el ajuste de los backbones de lenguaje y visión y se habilitó únicamente el ajuste del proyector y del modelo de difusión, lo que reduce el coste computacional y el riesgo de olvido catastrófico en las capacidades perceptivas del modelo base.

Los datos de entrenamiento provienen de un dataset local de LeRobot con 938 episodios y 246.348 fotogramas a 15 FPS, capturados con tres cámaras (`cam_left_head`, `cam_left_wrist`, `cam_right_wrist`) sobre el embodiment `new_embodiment` con vectores de estado y acción de 22 dimensiones. El entrenamiento se ejecutó durante 150.000 pasos con tamaño de lote de 8, optimizador fused AdamW, BF16 para parámetros congelados y FP32 para entrenables, y una tasa de aprendizaje máxima configurada de 0,0001. La pérdida final registrada fue de 0,0031, que es una métrica de entrenamiento y no una tasa de éxito de la tarea. No se documenta uso de RLHF ni DPO, ni decodificación especulativa u otras innovaciones de inferencia más allá del suavizado de chunks con Savitzky-Golay.

## Capacidades

- Predicción de acciones visuomotoras a partir de tres cámaras (cabeza izquierda, muñeca izquierda, muñeca derecha) y un vector de estado de 22 dimensiones.
- Ejecución de una tarea concreta de manipulación: coger y levantar una botella de té verde de plástico de una mesa en simulación.
- Condicionamiento por instrucción en lenguaje natural (la instrucción de entrenamiento es "Pick up the green tea bottle and lift it.").
- Generación de chunks de acción con suavizado Savitzky-Golay, pensado para control a 100 Hz con peticiones de inferencia a 15 Hz.
- Integración con el runtime NVIDIA Isaac-GR00T N1.7 y con la configuración de entrada/salida del robot FFW-SG2.
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito; no es un modelo de propósito general.

## Casos de uso

- Automatización de una celda de pick-and-place en simulación: la política se ejecuta en el runtime Isaac-GR00T con las tres cámaras del robot y genera acciones de agarre y elevación de la botella, sirviendo como banco de pruebas para el pipeline de control antes de trasladarlo a hardware real.
- Validación de un embodiment ROBOTIS FFW-SG2 Rev1: el checkpoint incluye el mapeo de embodiment y las estadísticas de normalización, por lo que se puede usar para verificar que la configuración de entrada/salida del robot es coherente con el entrenamiento.
- Generación de datos sintéticos de manipulación: al ejecutar la política en simulación se pueden recolectar trayectorias adicionales para aumentar el dataset de LeRobot o para entrenar políticas más robustas.
- Estudio de fine-tuning eficiente de modelos VLA: como solo se ajustaron proyector y difusión, el checkpoint es un caso de referencia para medir cuánto rendimiento se obtiene con 150.000 pasos y 938 episodios sobre un modelo base de 3,14 mil millones de parámetros.
- Evaluación de robustez frente a perturbaciones: el plan de evaluación del autor incluye 15 condiciones de aparcamiento y perturbación de cámara en 10 posiciones de objeto, lo que permite usar el modelo para estudiar sensibilidad a cambios de punto de vista y calibración.
- Docencia y demostraciones de robótica de imitación: al ser un repo pequeño (9,5 GB) y con instrucciones de carga vía `snapshot_download`, es adecuado para talleres donde se quiera mostrar el ciclo completo de un VLA desde el dataset hasta la ejecución en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que la evaluación está en curso y que no reclama ninguna tasa de éxito final para este checkpoint. El plan de evaluación previsto contempla 40 posiciones de objeto con 3 repeticiones (120 ensayos) y 15 condiciones de perturbación de aparcamiento y cámara en 10 posiciones de objeto (150 ensayos), con control a 100 Hz, inferencia a 15 Hz y suavizado Savitzky-Golay activado. La pérdida final de entrenamiento registrada es 0,0031, que no equivale a tasa de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3,14 mil millones de parámetros en BF16 el peso ronda los 6,3 GB, por lo que se necesita al menos una GPU con 8-12 GB para cargar pesos y activaciones, aunque el runtime Isaac-GR00T puede imponer requisitos adicionales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, una RTX 4090 (24 GB) o una A100/H100 son candidatas razonables, pero no hay validación publicada.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas con 12 GB o más, pero no está confirmado por el autor.
- Opciones de despliegue: runtime NVIDIA Isaac-GR00T N1.7 con configuración FFW-SG2; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica.
- Latencia y throughput: el autor configura peticiones de inferencia a 15 Hz y control a 100 Hz, pero no publica latencias medidas ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pick_plastic_bottle_on_the_table_ver2_150k | 3,14 mil millones | no disponible | Pick-and-place de botella en FFW-SG2 | NVIDIA Open Model License | Hugging Face, 29 descargas |
| nvidia/GR00T-N1.7-3B (base) | 3 mil millones (aprox.) | no disponible | Política VLA generalista | NVIDIA Open Model License | Hugging Face |
| Otras políticas VLA de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es una política robótica específica, no un modelo de texto: no debe usarse para generación de lenguaje, código ni razonamiento general.
- Entrenada para una única tarea y un único objeto (botella de té verde de plástico) en simulación; no hay evidencia de generalización a otros objetos, posiciones o entornos.
- No se ha publicado tasa de éxito; la evaluación está en curso y la pérdida de entrenamiento (0,0031) no es un indicador de rendimiento en tarea.
- Los resultados en simulación no establecen rendimiento en hardware real.
- Depende de `nvidia/Cosmos-Reason2-2B` para el procesador y tokenizador; si no hay acceso al Hub, es necesario usar una caché local.
- Requiere el runtime NVIDIA Isaac-GR00T N1.7 y una configuración de entrada/salida compatible con FFW-SG2; no es portable a otros runtimes sin adaptación.
- Licencia NVIDIA Open Model License: conviene revisar sus términos antes de uso comercial, ya que impone condiciones específicas sobre atribución y redistribución.
- Riesgo de sobreajuste al dataset local de 938 episodios y a las condiciones de iluminación y cámara de la simulación de entrenamiento.
- No se documentan sesgos demográficos ni lingüísticos porque el modelo no procesa lenguaje de forma generativa más allá de la instrucción de tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jongbob1918/pick_plastic_bottle_on_the_table_ver2_150k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone referenciado: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Runtime NVIDIA Isaac-GR00T: no disponible en la información proporcionada (el autor lo menciona por nombre, sin enlace)
