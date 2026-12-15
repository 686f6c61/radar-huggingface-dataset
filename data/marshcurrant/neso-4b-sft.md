# MarshCurrant/Neso-4B-SFT

## Resumen

Neso-4B-SFT es un ajuste fino supervisado (SFT) del modelo Qwen3.5-4B, publicado por el usuario MarshCurrant como reproducción independiente de la etapa de SFT del modelo Neso 4B. Se trata de un modelo vision-language orientado a robótica, entrenado sobre el dataset Neso-18K de molinx-ai, con arquitectura Qwen3_5ForConditionalGeneration y 4.539.265.536 parámetros totales.

El modelo parte de Qwen/Qwen3.5-4B y aplica dos épocas de entrenamiento supervisado con 570 actualizaciones de optimizador y un tamaño de lote global de 64. No incluye actualizaciones de refuerzo (RL), por lo que representa únicamente la fase de imitación supervisada. Su relevancia radica en que permite reproducir y evaluar la política robótica del modelo Neso en un checkpoint abierto de ~4,5B parámetros, con pesos en safetensors distribuidos en dos shards.

El repositorio ocupa 9,1 GB e incluye los shards de safetensors, configuraciones de modelo y procesador, tokenizador y plantilla de chat. No se incluyen estados de optimizador ni datos de entrenamiento, y la reproducción completa de la política robótica requiere además el historial de observaciones específico de la tarea, el formato de prompt y la interfaz de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (dos shards indexados) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B con la clase Qwen3_5ForConditionalGeneration, lo que indica una arquitectura transformer multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). El ajuste fino se realizó sobre el dataset Neso-18K con dos épocas completas, 570 actualizaciones de optimizador y un tamaño de lote global de 64. No se especifican detalles sobre la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas como RLHF o DPO; la model card indica explícitamente que el checkpoint no contiene actualizaciones de refuerzo.

Como innovación técnica destacable, el modelo está especializado en robótica mediante vision-language: la arquitectura base Qwen3.5-4B aporta capacidades multimodales y de razonamiento, y el SFT sobre Neso-18K adapta el modelo a tareas de política robótica. El repositorio incluye la plantilla de chat y el procesador necesarios para la inferencia, aunque la reproducción de la política requiere el historial de observaciones y la interfaz de acciones específicos de cada tarea.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen-texto) heredados de Qwen3.5-4B.
- Procesamiento de entradas de imagen y texto (vision-language), orientado a robótica.
- Ajuste supervisado para políticas robóticas sobre el dataset Neso-18K.
- Soporte de plantilla de chat y procesador incluidos en el repositorio.
- Capacidades de tool calling / function calling: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de la política robótica de Neso: el checkpoint permite replicar la etapa de SFT del modelo Neso 4B usando el dataset Neso-18K y el formato de prompt e interfaz de acciones de cada tarea, lo que facilita la validación independiente de resultados.
- Investigación en visión-lenguaje para robótica: sirve como base para estudiar cómo el ajuste supervisado sobre datos de robótica modifica las capacidades multimodales de Qwen3.5-4B, comparando el checkpoint SFT con el modelo base.
- Evaluación de políticas de imitación: al no incluir RL, el modelo es adecuado para medir el rendimiento de la fase puramente supervisada y establecer una línea base antes de aplicar refuerzo.
- Desarrollo de entornos simulados de manipulación: el modelo puede integrarse en pipelines de simulación que requieran un modelo vision-language de 4,5B parámetros con pesos abiertos en safetensors.
- Fine-tuning posterior: al estar en formato transformers con safetensors y tokenizador incluidos, puede servir como punto de partida para ajustes adicionales en tareas robóticas específicas.
- Despliegue en investigación con recursos moderados: con ~4,5B parámetros y pesos en safetensors, es viable en GPUs de gama alta para experimentación, aunque no se dispone de datos de cuantización ni de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia general, un modelo de ~4,5B parámetros en precisión completa (fp16/bf16) requiere aproximadamente 9-10 GB de VRAM solo para pesos, más memoria para activaciones y contexto.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el repositorio usa la librería transformers y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neso-4B-SFT | 4.539.265.536 | no disponible | no disponible | Hugging Face (MarshCurrant/Neso-4B-SFT) |
| Qwen/Qwen3.5-4B (modelo base) | ~4B (no especificado) | no disponible | no disponible | Hugging Face |
| Neso 4B (modelo original) | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es necesario consultar al autor antes de usarlo en producción.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Longitud de contexto no disponible: no se conoce la ventana máxima de contexto para tareas de razonamiento o robótica de largo horizonte.
- El checkpoint no incluye actualizaciones de RL, por lo que su rendimiento puede ser inferior al del modelo Neso completo en tareas que requieran refuerzo.
- La reproducción de la política robótica requiere el historial de observaciones, el formato de prompt y la interfaz de acciones específicos de la tarea; el checkpoint por sí solo no es suficiente.
- Riesgo de alucinación y sesgos: no se han documentado en la información proporcionada, pero son inherentes a los modelos de lenguaje y visión-lenguaje.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica una validación comunitaria muy limitada.
- No se incluyen estados de optimizador ni datos de entrenamiento, lo que limita la reproducibilidad completa del proceso de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarshCurrant/Neso-4B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/molinx-ai/Neso-18K
