# BAAI/VTLA_model

## Resumen

VTLA_model es un repositorio de BAAI que aloja dos políticas de manipulación robótica bimanual (modelos vision-language-action) para una tarea concreta de ensamblaje de placas: una tarea de inserción en la que un brazo sujeta una placa base y el otro inserta una pequeña placa USB en un conector estrecho. Los modelos son el resultado de una investigación conjunta entre el Deeptouch Lab de la Universidad de Correos y Telecomunicaciones de Pekín y BAAI, y se obtienen mediante ajuste fino de todos los parámetros del modelo Xiaomi-Robotics-1 (XR-1, 5B).

El repositorio contiene dos variantes: `xr1-board-insert-v1` (checkpoint step 15000, entrenado con un soporte de cámara defectuoso) y `xr1-board-insert-v2` (recomendado, reentrenado con datos recogidos tras corregir el soporte). Cada carpeta incluye pesos, configuración de entrenamiento, estadísticas de normalización, ejemplo de inferencia y materiales de reproducción.

Su relevancia radica en que documenta de forma transparente el impacto de un fallo de hardware en la recogida de datos sobre el rendimiento en bucle real, y ofrece una política de manipulación bimanual reproducible sobre una base VLA de 5B parámetros con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action policy derivada de Xiaomi-Robotics-1 (XR-1, 5B); arquitectura interna no disponible en detalle |
| Parametros totales | 5B (modelo base XR-1); el repositorio también referencia Qwen3-VL-4B-Instruct como base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 (sujeta además a las licencias de XR-1 y Qwen3-VL-4B) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Los modelos son políticas de imitación (imitation learning) para manipulación bimanual, construidas mediante ajuste fino de todos los parámetros de Xiaomi-Robotics-1 (XR-1, 5B), un modelo base de robótica con componentes de visión y lenguaje. El repositorio declara también Qwen/Qwen3-VL-4B-Instruct como modelo base, lo que sugiere que el backbone de percepción y razonamiento visual-lenguaje procede de esa familia. No se detalla en la información disponible la arquitectura interna de XR-1 (transformer denso, MoE, híbrido, etc.), ni el número de tokens de entrenamiento, ni si se empleó RLHF/DPO.

El entrenamiento se realizó sobre datos de demostraciones bimanuales de la tarea de inserción de placa. La variante v1 se entrenó con un soporte impreso en 3D de la cámara frontal ligeramente inclinado (pieza defectuosa), lo que degradó el rendimiento en el robot real al cambiar a un soporte correcto. La variante v2 parte de v1 y se ajusta con datos adicionales recogidos tras corregir el soporte. Los datos de entrenamiento no se publican.

## Capacidades

- Generación de acciones de manipulación bimanual para una tarea de ensamblaje concreta (sujeción de placa base e inserción de placa USB).
- Percepción visual-lenguaje derivada de la base vision-language (Qwen3-VL-4B / XR-1).
- Política de imitación entrenada para una secuencia de tarea específica: sujeción, inserción y retorno a posición inicial.
- Soporte multilingüe limitado a chino e inglés en las etiquetas y documentación.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso general ni modo de pensamiento.

## Casos de uso

- Validación de ensamblaje en línea de producción: el modelo actúa como política de control para un robot bimanual que sujeta una placa base y inserta una placa USB en un conector estrecho, permitiendo evaluar la viabilidad de automatizar una tarea de precisión.
- Reproducción de experimentos de investigación en manipulación bimanual: el repositorio incluye configuración de entrenamiento, estadísticas de normalización y ejemplo de inferencia, lo que permite replicar el ajuste fino de XR-1 sobre la misma tarea.
- Estudio del efecto de fallos de hardware en la recogida de datos: la comparación entre v1 y v2 sirve como caso de estudio controlado del impacto de un soporte de cámara defectuoso en el rendimiento en bucle real.
- Benchmark de políticas VLA: v1 y v2 pueden usarse como líneas base para comparar nuevas políticas de inserción en la misma tarea y con las mismas condiciones de cámara.
- Integración en pipelines de robótica con transformers: al publicarse en formato safetensors y librería transformers, el modelo puede cargarse en un bucle de control de robot que consuma observaciones visuales y emita acciones.
- Formación y transferencia de conocimiento: el material de reproducción y las model cards en chino e inglés permiten usar el repositorio como referencia docente sobre ajuste fino de modelos VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 22,0 GB, lo que orienta sobre el espacio en disco necesario.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería transformers (formato safetensors); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAAI/VTLA_model (xr1-board-insert-v2) | 5B (base XR-1) | no disponible | Inserción bimanual de placa | Apache-2.0 (+ XR-1 y Qwen3-VL-4B) | Hugging Face |
| XiaomiRobotics/Xiaomi-Robotics-1-5B | 5B | no disponible | Modelo base de robótica | no disponible | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible | Vision-language general | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea de inserción de placa; no es un modelo generalista de robótica.
- La variante v1 presenta degradación documentada en el robot real al corregir el soporte de cámara; se recomienda usar v2.
- Los datos de entrenamiento no se publican, lo que limita la reproducibilidad completa del ajuste fino.
- La licencia Apache-2.0 está condicionada por las licencias de XR-1 y Qwen3-VL-4B; es necesario revisar ambas antes de uso comercial.
- No se documentan sesgos, tasas de alucinación ni límites de contexto.
- El rendimiento en bucle real depende de la calibración de cámara y del hardware de montaje; un cambio de soporte o de iluminación puede degradar la política, como demuestra el caso v1.
- No se documentan requisitos de hardware ni latencias, por lo que la viabilidad en producción debe validarse empíricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BAAI/VTLA_model
- Modelo base XR-1: https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-1-5B
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
