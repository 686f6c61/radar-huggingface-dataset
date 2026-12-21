# BAAI/VTLA_model

## Resumen

VTLA_model es un repositorio de políticas robóticas de manipulación bimanual publicado por BAAI en colaboración con el Deeptouch Lab de la Universidad de Correos y Telecomunicaciones de Pekín. Contiene dos modelos (v1 y v2) especializados en una tarea concreta de ensamblaje de placas: la inserción de una pequeña placa USB en un conector estrecho de una placa base, con una pinza sosteniendo la placa y la otra insertando la pieza.

Los modelos derivan de un ajuste fino completo de Xiaomi-Robotics-1 (XR-1, 5B), una política robótica multimodal, y están etiquetados con el modelo base Qwen/Qwen3-VL-4B-Instruct como componente de visión-lenguaje. La versión v2 es la recomendada: parte de v1 y se afina con datos adicionales recogidos tras corregir un soporte defectuoso de la cámara de cabeza que degradaba el rendimiento en robot real.

Su relevancia radica en que documenta de forma reproducible un caso real de ajuste fino de políticas robóticas con visión, incluyendo estadísticas de normalización, configuraciones de entrenamiento y ejemplos de inferencia, y en que expone explícitamente el impacto de un fallo de hardware en la recogida de datos sobre el rendimiento final.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política robótica basada en XR-1, modelo base multimodal con componente Qwen3-VL-4B-Instruct) |
| Parámetros totales | 5B (Xiaomi-Robotics-1); componente Qwen3-VL-4B-Instruct de 4B; total exacto del conjunto no disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0, sujeta además a las licencias de XR-1 y Qwen3-VL-4B |
| Formato de pesos | safetensors (librería transformers) |

Datos adicionales del repositorio: tamaño del repo de 22,0 GB, pipeline `robotics`, 109 descargas y 6 likes en el momento de la consulta. Los datos de entrenamiento no se publican con los modelos.

## Arquitectura y entrenamiento

Los modelos son políticas de imitación para manipulación bimanual obtenidas mediante ajuste fino de todos los parámetros de Xiaomi-Robotics-1 (XR-1, 5B). El repositorio declara dos modelos base: XiaomiRobotics/Xiaomi-Robotics-1-5B y Qwen/Qwen3-VL-4B-Instruct, lo que indica que la política integra un componente de visión-lenguaje de 4B parámetros para interpretar la escena y las instrucciones.

El entrenamiento se realizó en dos fases. La primera (v1, step 15000) se entrenó con datos recogidos mientras el soporte impreso en 3D de la cámara de cabeza estaba defectuoso y ligeramente inclinado; al sustituirlo por uno correcto, el rendimiento en robot real empeoró de forma notable. La versión v2 parte de v1 y se afina con datos nuevos recogidos tras corregir el soporte, y es la recomendada para uso. Cada directorio incluye pesos, configuración de entrenamiento, estadísticas de normalización, ejemplo de inferencia y materiales de reproducción. No se detallan en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Ejecución de una política de manipulación bimanual para la tarea de inserción de placa USB en un conector de placa base: una pinza sujeta la placa y la otra inserta la pieza.
- Control de dos brazos coordinados con retorno a la posición inicial.
- Percepción visual a través de cámara de cabeza (con el soporte corregido en v2).
- Aprendizaje por imitación a partir de demostraciones, con estadísticas de normalización incluidas para reproducir el pipeline de inferencia.
- Soporte de idiomas chino e inglés en las etiquetas y documentación del modelo.
- No se documentan capacidades de generación de texto general, tool calling, razonamiento multi-paso ni agentes; el modelo está especializado en la tarea robótica descrita.

## Casos de uso

- Validación de ensamblaje de placas en línea de producción: el modelo ejecuta la secuencia de inserción de una placa USB en un conector estrecho con dos brazos, y puede usarse como política de referencia para comparar el rendimiento de nuevas políticas en la misma tarea.
- Reproducción de experimentos de ajuste fino robótico: el repositorio incluye configuraciones de entrenamiento, estadísticas de normalización y ejemplos de inferencia, lo que permite reproducir el pipeline completo de v1 y v2 en un laboratorio con hardware equivalente.
- Estudio del impacto de fallos de hardware en la recogida de datos: la comparación entre v1 (soporte defectuoso) y v2 (soporte corregido) sirve como caso documentado de cómo un error de montaje de cámara degrada la generalización en robot real.
- Benchmark interno de políticas bimanuales: v1 se conserva explícitamente para evaluación comparativa frente a v2 en la misma tarea de inserción.
- Integración en pipelines de robótica con transformers: al estar en formato safetensors y usar la librería transformers con pipeline `robotics`, puede cargarse en entornos de investigación que ya usan esa pila.
- Prototipado de tareas de inserción de precisión: la política puede servir de punto de partida para afinar sobre variantes de la tarea (otros conectores, otras placas) en laboratorios con brazos bimanuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica cualitativamente que v2 rinde mejor en robot real que v1 tras corregir el soporte de la cámara, sin cifras de éxito ni métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 22,0 GB e incluye dos modelos de 5B más materiales de reproducción.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería transformers con pipeline `robotics` y pesos en safetensors; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAAI/VTLA_model (v1 y v2) | 5B (base XR-1) + componente Qwen3-VL-4B | No disponible | Inserción de placa bimanual | Apache-2.0 (+ licencias de XR-1 y Qwen3-VL-4B) | Hugging Face, formato safetensors |
| XiaomiRobotics/Xiaomi-Robotics-1-5B | 5B | No disponible | Política robótica general (modelo base) | No disponible en la información | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | 4B | No disponible en la información | Visión-lenguaje instructiva | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (inserción de placa USB en placa base) y no es un modelo de propósito general.
- v1 presenta degradación documentada en robot real tras corregir el soporte de la cámara; debe usarse v2 salvo para reproducción o comparación.
- La licencia Apache-2.0 está condicionada por las licencias de XR-1 y Qwen3-VL-4B, que deben respetarse conjuntamente; conviene revisar sus términos antes de uso comercial.
- Los datos de entrenamiento no se publican, lo que limita la auditoría de sesgos y la reproducibilidad completa del dataset.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de contexto o idioma más allá de zh y en.
- No hay métricas cuantitativas publicadas de tasa de éxito, latencia ni robustez ante variaciones de iluminación, posición de la placa o desgaste de pinzas.
- El tamaño del repositorio (22,0 GB) y la ausencia de datos de cuantización dificultan estimar requisitos de despliegue en hardware de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BAAI/VTLA_model
- Modelo base Xiaomi-Robotics-1: https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-1-5B
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demos.
