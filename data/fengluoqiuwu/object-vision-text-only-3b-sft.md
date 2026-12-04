# fengluoqiuwu/Object-Vision-Text-Only-3B-SFT

## Resumen

Object-Vision-Text-Only-3B-SFT es un fine-tuning de Qwen/Qwen2.5-VL-3B-Instruct publicado por el usuario fengluoqiuwu como parte del trabajo de investigación *Re-encode the Mention* (Object Vision). Se trata del checkpoint de control "text-only" tras el entrenamiento supervisado (SFT), en el que el modelo sigue recibiendo la imagen de entrada pero no realiza inserciones visuales regionales durante la generación. El checkpoint corresponde al paso 2000 del entrenamiento descrito en el paper.

El modelo implementa el mecanismo Object Vision: durante la generación, el modelo detecta menciones de objetos, selecciona una región a partir de la atención sobre la mención, la re-codifica de forma aislada con un codificador visual congelado e inserta las características resultantes en los índices M-RoPE originales. Solo se actualiza el modelo de lenguaje (primero SFT, después GRPO), manteniendo el codificador visual congelado. Esta variante concreta sirve como línea base de ablación para medir la contribución de las inserciones visuales regionales frente al mismo entrenamiento sin ellas.

Es relevante para investigadores que trabajan en modelos visión-lenguaje con razonamiento sobre regiones, en la intersección entre atención sobre menciones y re-codificación visual, y para quienes necesitan reproducir las comparaciones del paper. No es un checkpoint listo para producción: los pesos son nativos del proyecto (`model.pt` + `config.json`) y no se cargan mediante `transformers.AutoModel.from_pretrained()`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (base Qwen2.5-VL-3B-Instruct) con mecanismo Object Vision (re-codificación regional y reinserción con índices M-RoPE) |
| Parametros totales | 3B (heredados del modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el repo solo distribuye pesos en `model.pt` (pytorch) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (other); uso exclusivo de investigación no comercial |
| Formato de pesos | `model.pt` + `config.json` (formato nativo del proyecto, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer visión-lenguaje con codificador visual y modelo de lenguaje. Sobre esa base, el método Object Vision añade un mecanismo que se activa cuando el modelo genera una mención de objeto: selecciona una región a partir de la atención sobre la mención, la re-codifica de forma aislada con el codificador visual congelado e inserta las características resultantes en la secuencia usando los índices M-RoPE originales. El entrenamiento actualiza únicamente el modelo de lenguaje, en dos fases: SFT y posteriormente GRPO.

Esta variante concreta es el control "text-only": tras el SFT, el modelo sigue recibiendo la imagen pero no realiza inserciones visuales regionales. El checkpoint publicado corresponde al paso 2000 del entrenamiento y al paquete fuente `baseline-qwen2.5-3b-fast`. En la evaluación del paper se usa un presupuesto de región K=100, y la opción `record_pastes=True` permite inspeccionar las regiones insertadas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de RLHF/DPO más allá de la mención a GRPO.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes, heredados de Qwen2.5-VL-3B-Instruct.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Mecanismo Object Vision: detección de menciones de objetos y re-codificación regional con el codificador visual congelado.
- Modo de control text-only: recibe la imagen pero no inserta características visuales regionales, útil como línea base de ablación.
- Inspección de regiones insertadas mediante `record_pastes=True` en la API del proyecto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigación en ablación de mecanismos visuales: comparar esta variante text-only con la versión completa de Object Vision para cuantificar la contribución de las inserciones regionales en tareas de razonamiento sobre objetos.
- Reproducción de resultados del paper *Re-encode the Mention*: cargar el checkpoint con `load_engine_from_checkpoint(..., expect_model="qwen", expect_plan="baseline")` y evaluar con presupuesto de región K=100.
- Estudio de atención sobre menciones: analizar cómo el modelo distribuye la atención al generar menciones de objetos y cómo se seleccionan las regiones candidatas.
- Desarrollo de métodos de re-codificación visual: usar el checkpoint como punto de partida para experimentos con codificadores visuales congelados e índices M-RoPE.
- Evaluación de estrategias de entrenamiento SFT + GRPO: comparar el efecto del RL posterior al SFT en tareas de grounding visual.
- Docencia y formación en visión-lenguaje: ilustrar cómo se construye un pipeline de re-codificación regional sobre un modelo base abierto de 3B.
- No se recomienda su uso en producción: los pesos son nativos del proyecto y no hay helpers de inferencia públicos liberados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica el paso de checkpoint (2000) y el presupuesto de región por defecto (K=100); no incluye métricas como MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del repo (8,1 GB) y los 3B parámetros del modelo base, se estima en torno a 6-8 GB en precisión nativa y menos con cuantización, aunque no hay datos publicados para este checkpoint concreto.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamaño, una GPU consumer de gama alta (RTX 3090, RTX 4090) o profesional (A100, H100) sería suficiente en términos de memoria, pero no se confirma compatibilidad.
- ¿Cabe en GPU consumer? Probablemente sí por tamaño, pero no está confirmado para este formato de pesos nativo.
- Opciones de despliegue: no se soportan vLLM, llama.cpp, Ollama ni TGI de forma directa, ya que los pesos son `model.pt` + `config.json` del proyecto y la carga se realiza mediante `load_engine_from_checkpoint` del paquete `models.object_vision.generate`. `transformers.AutoModel` no es el punto de entrada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Object-Vision-Text-Only-3B-SFT | 3B | no disponible | Qwen Research License (no comercial) | `model.pt` nativo | Pesos y config únicamente; sin helpers de inferencia públicos |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | 3B | no disponible en esta ficha | Qwen Research License / Apache 2.0 según variante | safetensors | Integración estándar con transformers |
| Variante completa de Object Vision (misma familia) | 3B | no disponible | Qwen Research License | `model.pt` nativo | Pesos y config; misma API del proyecto |

La comparación con otros modelos de 3B visión-lenguaje (por ejemplo, variantes de Llama 3.2 Vision o PaliGemma) no está disponible en la información proporcionada, y no se han publicado métricas que permitan contrastar rendimiento.

## Limitaciones y advertencias

- Licencia Qwen Research License: uso exclusivo de investigación no comercial; no apto para producción sin revisar los términos completos del archivo `LICENSE`.
- Pesos en formato nativo del proyecto: no se cargan con `transformers.AutoModel.from_pretrained()` ni con `generate()` estándar; requiere el paquete `models.object_vision`.
- Sin helpers de inferencia públicos liberados en el momento de la publicación; el repo solo contiene pesos y configuración.
- Es un checkpoint de control (text-only) pensado para ablación, no un modelo final optimizado para tareas downstream.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado más allá de lo heredado del modelo base.
- Riesgo de alucinación y sesgos: no documentados específicamente para este checkpoint; se heredan los del modelo base Qwen2.5-VL-3B-Instruct.
- Longitud de contexto no documentada en la información disponible.
- El repositorio no redistribuye las imágenes de entrenamiento, lo que puede dificultar la reproducción exacta de los experimentos.
- Sin datos de benchmarks publicados que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/fengluoqiuwu/Object-Vision-Text-Only-3B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Paper *Re-encode the Mention* (Object Vision): no disponible enlace directo en la informacion proporcionada
- Repositorio del código del proyecto (`models.object_vision`): no disponible enlace directo en la informacion proporcionada
- Demo: no disponible
