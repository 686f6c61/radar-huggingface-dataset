# HorizonRobotics/HoloBrain-v0.5-Discrete

## Resumen

HoloBrain-v0.5-Discrete es una política de acción robótica (vision-language-action, VLA) desarrollada por HorizonRobotics. Se construye sobre el modelo de lenguaje y visión Qwen3.5-2B (2.310.098.629 parámetros según los pesos en safetensors) y añade un tokenizador de acciones embebido que convierte observaciones multimodales en tokens de acción cuantizados, que después se decodifican en trayectorias de robot. El paquete incluye tanto los pesos de la política como los recursos del VLM base y los procesadores de inferencia para los simuladores LIBERO y RoboTwin.

El modelo resuelve el problema de la manipulación robótica de brazo (multi-arm manipulation): recibe imágenes, mapas de profundidad, calibración de cámara, estado del robot e instrucción en lenguaje natural, y produce comandos de acción. Su enfoque "discrete" contrasta con la variante continua publicada por el mismo autor (HoloBrain_v0.5), y se apoya en un esquema de tokens de acción cuantizados en lugar de regresión directa de trayectorias.

Es relevante porque combina un VLM compacto de 2B parámetros con un pipeline de inferencia específico para robótica, licencia Apache 2.0 y soporte de dos suites de simulación (LIBERO y RoboTwin con configuraciones Aloha y UR5-Wsg). El autor reporta un 73,45 % de media en LIBERO medido sobre 40 tareas y 50 ensayos por tarea en su stack de evaluación original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action sobre transformer (Qwen3.5-2B) con tokenizador de acciones discreto embebido |
| Parámetros totales | 2.310.098.629 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (política y código HoloBrain; modelo Qwen incluido también Apache 2.0) |
| Formato de pesos | safetensors (más configuraciones JSON, URDF y recursos del VLM base) |

## Arquitectura y entrenamiento

La arquitectura es una política VLA que envuelve el VLM Qwen3.5-2B y le añade un tokenizador de acciones discreto. El modelo predice tokens de acción cuantizados y los decodifica en trayectorias de robot. Los pesos de la política incluyen el tokenizador de acciones, por lo que no se requiere un checkpoint separado del tokenizador para inferencia. La model card indica que no hay decodificador de grounding en la política publicada y que el checkpoint del tokenizador entrenado por separado no se incluye: entrenar una política nueva desde cero requiere ese checkpoint.

El paquete usa la arquitectura pública `config_holobrain_discrete_common.py` y se cargó con coincidencia estricta de claves mediante el código público. Requiere una GPU y una build de Transformers con soporte de Qwen3.5 y FlashAttention 2. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Predicción de tokens de acción cuantizados y decodificación a trayectorias de robot.
- Procesamiento de observaciones multimodales: imágenes, mapas de profundidad, calibración de cámara y estado del robot.
- Comprensión de instrucciones en lenguaje natural para guiar la manipulación.
- Soporte de manipulación multi-brazo (la API espera un `MultiArmManipulationInput`).
- Pipelines de inferencia preconfigurados para LIBERO, RoboTwin Aloha y RoboTwin UR5-Wsg.
- Integración con descripciones de robot mediante URDF incluidas en el paquete.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo thinking, audio ni multilingüismo explícito.

## Casos de uso

- Evaluación de manipulación en LIBERO: el pipeline `libero_inference` permite ejecutar tareas como `libero_goal` con observaciones de simulador, útil para reproducir y comparar políticas VLA en un benchmark estandarizado.
- Evaluación en RoboTwin con Aloha: el procesador `robotwin2_0_processor` adapta las observaciones del simulador RoboTwin al formato del modelo, lo que permite probar políticas de dos brazos en tareas de manipulación bimanual.
- Evaluación en RoboTwin con UR5-Wsg: el procesador `robotwin2_0_ur5_wsg_processor` cubre una configuración de robot diferente, útil para validar la generalización entre morfologías.
- Investigación en tokenización de acciones: al incluir el tokenizador embebido, sirve para estudiar la discretización de acciones frente a la variante continua del mismo autor.
- Prototipado de políticas VLA sobre un VLM pequeño: con 2,3B parámetros, es un punto de partida manejable para experimentar con arquitecturas VLA sin partir de modelos de decenas de miles de millones de parámetros.
- Integración en pipelines de simulación personalizados: la estructura de configuración JSON y URDF permite adaptar observaciones e inferencia a otros entornos de simulación, siempre que se respete el formato de entrada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| LIBERO (media) | 73,45 % | Medido en el stack de evaluación original, 40 tareas y 50 ensayos por tarea |
| LIBERO `libero_goal/task_0` | 0/4 éxitos | Comprobación pequeña en el bundle publicado |
| LIBERO (dos tareas de objeto) | 5/5 en cada una | Comprobación separada en el bundle publicado |

La model card advierte explícitamente que las ejecuciones pequeñas no estiman el rendimiento completo del benchmark. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje en la información disponible.

## Requisitos de hardware

- GPU obligatoria: la model card indica que el modelo requiere una GPU.
- VRAM estimada: no disponible de forma explícita; el repo ocupa 9,4 GB e incluye el VLM base y los pesos de la política.
- GPU recomendadas: no disponible; se requiere una build de Transformers con soporte de Qwen3.5 y FlashAttention 2.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible.
- Despliegue: paquete Python HoloBrain-0.5 (`pip install -e '.[holobrain]'`), pipeline `HoloBrainInferencePipeline` con `load_impl="native"`, y scripts `libero_eval.py` y `robotwin_eval.py` desde `projects/v0.5`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloBrain-v0.5-Discrete | 2,31B | no disponible | LIBERO 73,45 % (stack original) | Apache 2.0 | Hugging Face |
| HoloBrain_v0.5 (variante continua) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.5-2B (modelo base) | ~2B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables de otras políticas VLA en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Las comprobaciones pequeñas publicadas en el bundle (0/4 en `libero_goal/task_0`, 5/5 en dos tareas de objeto) no permiten extrapolar el rendimiento global; el 73,45 % de LIBERO procede de un stack de evaluación distinto.
- El checkpoint del tokenizador entrenado por separado no está incluido; entrenar una política desde cero requiere ese checkpoint.
- No hay decodificador de grounding en la política publicada.
- Requiere mantener intacta la estructura del directorio descargado: `model.config.json` resuelve el VLM en `./ckpt/Qwen3.5-2B` y los procesadores resuelven sus URDF en `./urdf/`.
- Depende de una build de Transformers con soporte de Qwen3.5 y FlashAttention 2, lo que puede limitar la portabilidad a entornos con versiones antiguas.
- Los checkouts de los simuladores LIBERO y RoboTwin y sus dependencias son externos al bundle.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- El modelo está orientado a robótica y simulación; no se documenta su comportamiento en entornos reales.
- Licencia Apache 2.0 en política, código HoloBrain y modelo Qwen incluido; conviene revisar `LICENSE` y `NOTICE` para obligaciones de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HorizonRobotics/HoloBrain-v0.5-Discrete
- Variante continua: https://huggingface.co/HorizonRobotics/HoloBrain_v0.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Guía de release del proyecto: https://horizonrobotics.github.io/holobrain-0.5-homepage/
