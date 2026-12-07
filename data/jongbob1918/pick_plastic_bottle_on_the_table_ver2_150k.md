# jongbob1918/pick_plastic_bottle_on_the_table_ver2_150k

## Resumen

`pick_plastic_bottle_on_the_table_ver2_150k` es una política robótica de imitación (visión-lenguaje-acción, VLA) obtenida por ajuste fino del checkpoint `nvidia/GR00T-N1.7-3B` sobre el robot humanoide ROBOTIS AI Worker (FFW-SG2 Rev1). No es un modelo de generación de texto: recibe observaciones multimodales (tres cámaras y un vector de estado de 22 dimensiones) y emite vectores de acción de 22 dimensiones para ejecutar una tarea concreta de manipulación. La tarea entrenada es recoger y levantar una botella de plástico de té verde situada sobre una mesa, en simulación.

El modelo conserva la arquitectura del GR00T N1.7 de NVIDIA, un sistema VLA que combina un backbone visión-lenguaje (Cosmos-Reason2-2B) con un cabezal de difusión para generar acciones. El autor ha congelado el backbone y ha entrenado únicamente el proyector y el modelo de difusión, lo que reduce el coste de ajuste. El checkpoint tiene 3.144.016.000 parámetros y ocupa 9,5 GB en el repositorio.

Su relevancia es acotada: se trata de un artefacto de investigación derivado, con cero descargas y cero valoraciones en el momento de la consulta, y con evaluación aún en curso. Resulta útil como referencia de cómo ajustar GR00T N1.7 a un embodiment concreto y un objeto específico, pero no debe considerarse un modelo listo para producción ni generalizable a otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en NVIDIA GR00T N1.7: backbone visión-lenguaje Cosmos-Reason2-2B + cabezal de difusión para acciones |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento en BF16/FP32 mixto; no se documentan cuantizaciones para inferencia) |
| Idiomas soportados | no disponible (el modelo no es de generación de texto; la instrucción de tarea está en inglés) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un sistema VLA que acopla un backbone visión-lenguaje (referenciado en la model card como `nvidia/Cosmos-Reason2-2B`) con un cabezal generativo de difusión que produce secuencias de acciones. El ajuste fino se realizó sobre un dataset local de LeRobot con 938 episodios y 246.348 fotogramas a 15 FPS, con tres cámaras de entrada (`cam_left_head`, `cam_left_wrist`, `cam_right_wrist`) y un embodiment denominado `new_embodiment` con vectores de estado y acción de 22 dimensiones.

El entrenamiento se extendió 150.000 pasos con tamaño de lote 8, optimizador AdamW fusionado y tasa de aprendizaje máxima configurada de 0,0001, en precisión BF16 con parámetros congelados en BF16 y entrenables en FP32. Se desactivó el ajuste del backbone de lenguaje y visión y se habilitó el del proyector y del modelo de difusión. La pérdida de entrenamiento final registrada fue de 0,0031, métrica que el propio autor advierte que no equivale a tasa de éxito de la tarea. No se documentan fases de RLHF/DPO ni detalles del dataset de preentrenamiento del modelo base.

## Capacidades

- Ejecución de una política de manipulación robótica: recoger y levantar una botella de plástico de té verde sobre una mesa en simulación.
- Fusión de tres flujos de cámara (cabeza izquierda, muñeca izquierda y muñeca derecha) con un vector de estado de 22 dimensiones.
- Generación de acciones de 22 dimensiones mediante cabezal de difusión, con suavizado de chunks por Savitzky-Golay disponible en tiempo de ejecución.
- Condicionamiento por instrucción de lenguaje: la tarea se especifica con la frase `Pick up the green tea bottle and lift it.`
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general o audio: no disponible; la visión se limita a las cámaras del robot.

## Casos de uso

- Investigación en imitación robótica: sirve como punto de partida reproducible para estudiar cómo se ajusta GR00T N1.7 a un embodiment nuevo con vectores de 22 dimensiones y tres cámaras, reutilizando la configuración de proyector y difusión.
- Benchmark de pipelines de evaluación en simulación: el autor define un protocolo de 120 ensayos (40 posiciones de objeto × 3 repeticiones) más 150 ensayos con perturbaciones de aparcamiento y cámara, útil como plantilla de evaluación para otras políticas.
- Prueba de integración con el runtime Isaac-GR00T N1.7: permite validar el flujo de carga de pesos, configuración de procesador y estadísticas de normalización en un entorno controlado.
- Estudio de ajuste fino con backbone congelado: al entrenar solo proyector y difusión, es un caso práctico para medir cuánto rendimiento se obtiene con recursos limitados frente al ajuste completo.
- Desarrollo de tareas de pick-and-place en el robot ROBOTIS AI Worker (FFW-SG2 Rev1): el checkpoint está específicamente configurado para ese hardware y puede servir de base para variantes con otros objetos.
- Docencia y demostraciones de VLA: la tarea acotada y la instrucción única facilitan explicar el ciclo observación-acción en robótica sin la complejidad de políticas generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluación está en curso y no reclama ninguna tasa de éxito final para este checkpoint. El único dato numérico reportado es la pérdida de entrenamiento final de 0,0031, que no constituye una métrica de rendimiento de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3.144 millones de parámetros, en BF16 los pesos ocuparían aproximadamente 6,3 GB, a lo que habría que sumar el backbone Cosmos-Reason2-2B y los buffers de activación.
- GPU recomendadas: no disponible; el runtime Isaac-GR00T N1.7 no especifica requisitos mínimos en la información proporcionada.
- Cabe en GPU de consumo: no confirmado. Por tamaño de pesos sería plausible en GPUs con 12-16 GB o más, pero no hay validación publicada.
- Opciones de despliegue: runtime NVIDIA Isaac-GR00T N1.7 con la configuración FFW-SG2 suministrada; descarga mediante `huggingface_hub.snapshot_download`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput: el autor configura 100 Hz de control y 15 Hz de solicitudes de inferencia, pero no publica latencias medidas ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pick_plastic_bottle_on_the_table_ver2_150k | 3.144.016.000 | no disponible | Pick-and-place de botella en simulación (FFW-SG2) | NVIDIA Open Model License | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (base) | ~3.000 millones | no disponible | Política VLA generalista | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| Otras políticas VLA de tamaño similar (p. ej. familias OpenVLA o π0) | no disponible | no disponible | Manipulación robótica general | variable | variable |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado para un único objeto (botella de té verde) y un único embodiment (ROBOTIS FFW-SG2 Rev1); no se espera generalización a otros objetos ni robots.
- Evaluación incompleta: no hay tasa de éxito publicada; los resultados de simulación no establecen rendimiento en hardware real.
- Dependencia del backbone: el procesador y el tokenizer referencian `nvidia/Cosmos-Reason2-2B`, que debe estar disponible en caché local si no hay acceso al Hub.
- Licencia restrictiva: NVIDIA Open Model License, con términos específicos para uso comercial; es necesario revisar `LICENSE` y `NOTICE` antes de cualquier despliegue productivo.
- Sin datos de sesgos ni de alucinación: al no ser un modelo de lenguaje, los riesgos típicos no aplican, pero no se documentan análisis de robustez ante cambios de iluminación, oclusiones o variaciones de la escena.
- Repositorio sin tracción: cero descargas y cero valoraciones en el momento de la consulta, lo que limita la validación comunitaria.
- El repositorio no incluye el dataset de entrenamiento ni el estado del optimizador, lo que dificulta la reproducción exacta del ajuste.
- La pérdida de entrenamiento de 0,0031 no debe interpretarse como indicador de éxito de la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jongbob1918/pick_plastic_bottle_on_the_table_ver2_150k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone referenciado: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Runtime NVIDIA Isaac-GR00T: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible
