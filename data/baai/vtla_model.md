# BAAI/VTLA_model

## Resumen

VTLA_model es un repositorio publicado por BAAI (Beijing Academy of Artificial Intelligence) que contiene dos políticas de visión-lenguaje-acción (VLA) para una tarea concreta de manipulación bimanual: la inserción de una placa USB pequeña en el conector estrecho de una placa base, mientras el brazo izquierdo sujeta la placa principal. El trabajo se desarrolló en colaboración con Deeptouch Lab de la Universidad de Correos y Telecomunicaciones de Pekín (BUPT) y se presenta como material de validación reproducible de una tarea de ensamblaje.

Ambos modelos se obtuvieron por ajuste fino de parámetros completos (full fine-tuning) sobre Xiaomi-Robotics-1 (XR-1, 5B), una política robótica que a su vez integra componentes de Qwen/Qwen3-VL-4B-Instruct como sustrato de visión-lenguaje. El repositorio incluye dos variantes: `xr1-board-insert-v1` (etapa inicial, step 15000) y `xr1-board-insert-v2` (recomendada), esta última reentrenada con datos adicionales recogidos tras corregir un soporte defectuoso de la cámara de cabeza.

El interés del modelo es acotado y muy específico: no es un modelo de propósito general, sino una política de imitación para una tarea de ensamblaje concreta, publicada bajo Apache-2.0 con el objetivo de permitir la reproducción y la comparación entre etapas de entrenamiento. Es relevante como referencia metodológica para quien trabaje en VLA aplicados a manipulación bimanual de precisión, y como ejemplo de publicación de artefactos de validación intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA derivada de Xiaomi-Robotics-1 (XR-1, 5B), con sustrato de visión-lenguaje Qwen3-VL-4B-Instruct |
| Parametros totales | 5B (XR-1); el componente de visión-lenguaje base es de 4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | zh, en (según la model card) |
| Licencia | Apache-2.0, sujeta además a las licencias de XR-1 y Qwen3-VL-4B |
| Formato de pesos | safetensors |
| Tamano del repositorio | 22,0 GB |
| Pipeline | robotics |
| Libreria | transformers |
| Modelos base | XiaomiRobotics/Xiaomi-Robotics-1-5B, Qwen/Qwen3-VL-4B-Instruct |

## Arquitectura y entrenamiento

La arquitectura es la de Xiaomi-Robotics-1 (XR-1), una política de visión-lenguaje-acción de 5B parámetros que combina un backbone de visión-lenguaje con un cabezal de generación de acciones. El repositorio no detalla la configuración interna de XR-1 (número de capas, dimensiones, mecanismo de atención ni estrategia de fusión multimodal), por lo que esos datos figuran como no disponibles. El sustrato lingüístico-visual declarado es Qwen/Qwen3-VL-4B-Instruct.

El entrenamiento consistió en un ajuste fino de parámetros completos sobre XR-1, con datos de demostraciones de la tarea de inserción de placa recogidos en un montaje bimanual real. No se especifica el número de episodios, el volumen de tokens ni la composición exacta del dataset, y los datos de entrenamiento no se publican con el modelo. La variante v1 se entrenó hasta el step 15000 con un soporte de cámara de cabeza defectuoso (ligeramente inclinado), lo que degradó el rendimiento en el robot real al sustituir el soporte; la variante v2 parte de v1 y se reajusta con datos nuevos recogidos tras corregir el montaje. Cada directorio incluye configuración de entrenamiento, estadísticas de normalización e instrucciones de reproducción, lo que permite auditar el proceso.

## Capacidades

- Ejecución de una política de imitación para una tarea de ensamblaje bimanual concreta: sujeción de la placa base con el brazo izquierdo e inserción de una placa USB con la pinza derecha, con retorno de ambos brazos a la posición inicial.
- Percepción visual multimodal a partir de las cámaras del montaje (incluida la cámara de cabeza, cuyo soporte resultó crítico en v1).
- Generación de acciones continuas para control de robot, no de texto libre en producción.
- Comprensión de instrucciones en chino e inglés a nivel de model card y de sustrato Qwen3-VL.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso autónomo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de la tarea de inserción de placa: usar `xr1-board-insert-v2` como política de referencia para validar un montaje bimanual equivalente y comparar la tasa de éxito frente a la variante v1.
- Estudio de sensibilidad al calibrado de sensores: v1 sirve como caso controlado de cómo un soporte de cámara mal alineado degrada la política en el robot real, útil para diseñar protocolos de verificación de montaje antes de recoger datos.
- Ajuste fino sobre tareas de ensamblaje de precisión: partir de los pesos publicados y reentrenar con datos propios de inserción de conectores estrechos, aprovechando que la licencia Apache-2.0 lo permite.
- Evaluación comparativa de políticas VLA en manipulación bimanual: emplear las dos variantes como línea base en un benchmark interno de ensamblaje con tolerancias milimétricas.
- Docencia e investigación en imitación robótica: el repositorio incluye configuración, estadísticas de normalización y ejemplo de inferencia, lo que lo hace utilizable como material didáctico reproducible.
- Integración en un pipeline de transformers: cargar los pesos vía la librería `transformers` (pipeline `robotics`) para prototipar un bucle de control cerrado en simulación o en banco de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe cualitativamente que v2 supera a v1 en el robot real tras corregir el soporte de la cámara, pero no aporta tasas de éxito, números de episodios ni métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5B parámetros en precisión completa (bf16) el peso ronda los 10 GB, y en cuantización de 8 bits unos 5-6 GB, aunque estas cifras son estimaciones a partir del tamaño y no datos publicados.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 16-24 GB (RTX 4090, A10, L4) sería suficiente para bf16, y A100/H100 para despliegues con mayor paralelismo o baja latencia.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de 16 GB o más con cuantización, aunque no hay confirmación oficial.
- Opciones de despliegue: la model card indica compatibilidad con `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además están orientadas a modelos de lenguaje y no a políticas de acción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VTLA_model (v1/v2) | 5B (XR-1) | no disponible | Inserción de placa bimanual | Apache-2.0 (+ XR-1, Qwen3-VL-4B) | Hugging Face, pesos publicados |
| Xiaomi-Robotics-1 (XR-1) | 5B | no disponible | Política VLA general | no disponible en la información | Hugging Face (modelo base) |
| Qwen3-VL-4B-Instruct | 4B | no disponible en la información | Visión-lenguaje general | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de propósito muy restringido: solo se ha validado para la tarea de inserción de placa descrita; no debe esperarse generalización a otras tareas de manipulación sin reentrenamiento.
- v1 está afectado por un soporte de cámara defectuoso y rinde peor en el robot real; la model card recomienda usar v2 salvo para reproducir la primera etapa.
- Los datos de entrenamiento no se publican, lo que limita la auditoría del dataset y la evaluación de sesgos.
- La licencia Apache-2.0 se aplica conjuntamente con las licencias de XR-1 y Qwen3-VL-4B; es necesario verificar ambas antes de un uso comercial.
- Riesgo de alucinación y de fallo de política en condiciones de iluminación, calibración o montaje distintas de las de recogida; no hay métricas publicadas de robustez.
- Idiomas declarados zh y en; no hay evidencia de soporte multilingüe adicional.
- Sin benchmarks públicos: cualquier comparación de rendimiento con otras políticas carece de base cuantitativa en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BAAI/VTLA_model
- Variante v1: https://huggingface.co/BAAI/VTLA_model/tree/main/xr1-board-insert-v1
- Variante v2: https://huggingface.co/BAAI/VTLA_model/tree/main/xr1-board-insert-v2
- Modelo base XR-1: https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-1-5B
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
