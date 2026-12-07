# 7ven7o/Ming-3.0-tts-tiny-Q6GB

## Resumen

Ming-3.0-tts-tiny-Q6GB es una cuantización del modelo de síntesis de voz inclusionAI/Ming-3.0-tts-tiny, publicada por el usuario 7ven7o. El modelo original es un sistema text-to-speech de arquitectura MoE (mixture of experts) con 8.980 millones de parámetros totales y 1.300 millones de parámetros activos, diseñado por inclusionAI. Esta versión cuantizada emplea torchao para reducir el peso a un máximo de 6 GB de VRAM en GPUs CUDA, con un pico medido de 5.137 GB asignados (6.098 GB reservados).

La relevancia de esta ficha radica en que permite ejecutar un modelo TTS de casi 9.000 millones de parámetros en GPUs de consumo, algo inviable con los pesos en precisión completa. La cuantización combina uint4 para los expertos MoE, int8 para la atención del LLM y los expertos compartidos, int8 para el decoder AudioVAE, y mantiene en CPU las embeddings de palabras y el encoder AudioVAE. El modelo soporta generación de voz con instrucciones de estilo (por ejemplo, emoción) y tareas de tipo freeform.

El checkpoint se distribuye como pesos PyTorch cuantizados (gpu_weights.pt y cpu_weights.pt) que requieren el runtime upstream ming_tiny y scripts auxiliares (quant_runtime.py, fast_ops.py) para habilitar kernels Triton y compilación CUDA. La licencia es MIT y el repositorio ocupa 7,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con LLM, Flow DiT, Aggregator y AudioVAE; runtime ming_tiny |
| Parametros totales | 8.980 millones |
| Parametros activos | 1.300 millones (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | uint4_g64 (expertos MoE), int8 (atencion LLM, expertos compartidos, Flow DiT, Aggregator, AudioVAE decoder); bfloat16/fp32 en CPU (embeddings, encoder AudioVAE); DiT promovido a bf16 en runtime |
| Idiomas soportados | no disponibles (hay muestras en ingles y chino) |
| Licencia | MIT |
| Formato de pesos | PyTorch cuantizado (torchao 0.9.0): gpu_weights.pt y cpu_weights.pt; tags incluyen onnx |

## Arquitectura y entrenamiento

El modelo base Ming-3.0-tts-tiny es un sistema de síntesis de voz con arquitectura MoE. Según la información disponible, combina un LLM con atención y expertos compartidos, un módulo Flow DiT, un Aggregator y un decoder AudioVAE. Los expertos MoE suman 6.950 millones de parámetros y los parámetros activos por token son 1.300 millones. El checkpoint cuantizado conserva esa estructura y añade un runtime optimizado: kernels Triton apilados para MoE, GEMV Triton int8/uint4, decodificación fusionada de 1 token KDA/MLA y Flow DiT compilado con CUDA graphs.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card del checkpoint cuantizado no detalla el proceso de entrenamiento, solo el proceso de cuantización y el rendimiento en inferencia. La cuantización fue realizada, según la model card, por "Gemini 4 Neon", y elimina el lm_head no utilizado para ahorrar 0,48 GB. Los pesos GPU ocupan 5,308 GB y los de CPU 2,16 GB.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con tarea freeform.
- Control de estilo mediante instrucciones en lenguaje natural (por ejemplo, emoción "happy" o "sad").
- Generación de audio con muestras en inglés y chino documentadas.
- Inferencia más rápida que tiempo real en estado caliente: 0,53x de cómputo por audio, es decir, 7,0 s de audio generados en 3,72 s (aproximadamente 1,9x más rápido que tiempo real).
- Ejecución con huella de VRAM reducida (pico de 5,137 GB asignados; 6,098 GB reservados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es TTS, no un LLM conversacional).
- Capacidades multilingües: no disponibles formalmente; solo hay muestras de inglés y chino.
- Modo thinking, visión o audio de entrada: no disponible.

## Casos de uso

- Síntesis de voz en aplicaciones de escritorio con GPU de consumo: el modelo cabe en 6 GB de VRAM, por lo que puede ejecutarse en tarjetas como RTX 3060, 4060 o superiores, permitiendo doblaje o narración local sin depender de la nube.
- Generación de audiolibros y narración con control emocional: la instrucción de estilo permite alternar entre voces alegres o tristes, útil para contenido editorial y podcasts.
- Asistentes de voz embebidos en tiempo real: con 1,9x de velocidad respecto a tiempo real en estado caliente, es adecuado para respuestas habladas en aplicaciones de atención al cliente o interfaces conversacionales.
- Prototipado de videojuegos y personajes: la capacidad de modular emoción permite generar líneas de diálogo con distintas interpretaciones sin reentrenar el modelo.
- Accesibilidad y lectura de pantalla: conversión de texto a voz con matices expresivos para usuarios con discapacidad visual, ejecutable en estaciones de trabajo modestas.
- Investigación en TTS y cuantización: sirve como referencia para estudiar el impacto de uint4/int8 en la calidad de audio y para comparar estrategias de cuantización de modelos MoE.
- Generación de contenido multilingüe (inglés y chino): útil para localización de material audiovisual en esos dos idiomas, aunque no hay confirmación de otros idiomas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), ya que se trata de un modelo TTS. Los únicos datos de rendimiento disponibles son de inferencia:

| Metrica | Valor |
|---|---|
| Peso GPU (gpu_weights.pt) | 5,308 GB |
| Peso CPU (cpu_weights.pt) | 2,16 GB |
| VRAM asignada en carga | 4,855 GB |
| VRAM pico asignada | 5,137 GB |
| VRAM pico reservada | 6,098 GB |
| Velocidad en caliente | 0,53x computo/audio (~1,9x mas rapido que tiempo real) |
| Ejemplo | 7,0 s de audio generados en 3,72 s |

No se han publicado resultados de benchmarks de calidad de audio (MOS, WER, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 5,137 GB asignados y 6,098 GB reservados; se recomienda una GPU con al menos 8 GB para margen de seguridad.
- GPU recomendadas: cualquier GPU CUDA con 8 GB o más; el modelo está pensado para GPUs de consumo. No se especifican modelos concretos, pero por huella encaja en RTX 3060 8 GB, RTX 4060, RTX 4070 y superiores; también en A100, H100 o L4 para despliegues profesionales.
- ¿Cabe en GPU de consumo? Sí, con 6 GB de VRAM reservada; se necesita una GPU de al menos 8 GB para operar con holgura.
- Opciones de despliegue: runtime propio ming_tiny de inclusionAI, con quant_runtime.py y fast_ops.py; requiere torch 2.6.0, torchaudio 2.6.0, torchao 0.9.0, triton >= 3.2.0, transformers 4.46.3, fla-core 0.4.2, x-transformers 2.7.4, einops, einx, soundfile y onnxruntime. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el tag onnx sugiere soporte ONNX, pero no se detalla).
- Latencia y throughput estimados: 7,0 s de audio en 3,72 s en estado caliente (0,53x de cómputo por audio), es decir, aproximadamente 1,9x más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ming-3.0-tts-tiny-Q6GB (este) | 8,98B totales / 1,3B activos | no disponible | MIT | Hugging Face (7ven7o) | Cuantizado a <=6 GB VRAM, runtime propio |
| inclusionAI/Ming-3.0-tts-tiny (base) | 8,98B totales / 1,3B activos | no disponible | MIT (según repo base, no confirmado en la informacion) | Hugging Face (inclusionAI) | Pesos sin cuantizar, mayor huella de VRAM |
| Alternativas TTS de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de información suficiente para comparar con otros modelos TTS de la misma categoría (por ejemplo, XTTS, Bark, VITS) en parámetros, contexto o rendimiento, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan sesgos de género, acento o idioma.
- Riesgo de alucinación: no aplica en el sentido de texto, pero un modelo TTS puede generar prosodia o pronunciación incorrecta en textos fuera de dominio; no hay datos de WER o MOS.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de texto de entrada ni la lista completa de idiomas; solo hay muestras en inglés y chino.
- Restricciones de licencia: licencia MIT, lo que permite uso comercial, pero conviene verificar la licencia del modelo base inclusionAI/Ming-3.0-tts-tiny, ya que la model card del checkpoint no la detalla explícitamente.
- Caveat para producción: requiere un runtime específico (ming_tiny, quant_runtime.py, fast_ops.py) y versiones fijas de dependencias (torch 2.6.0, torchao 0.9.0, triton >= 3.2.0); no es un checkpoint estándar de transformers y no se puede cargar con AutoModel.
- La cuantización uint4 en los expertos MoE puede degradar la calidad de audio frente al modelo original; no se aportan métricas objetivas de calidad.
- El checkpoint fue creado por un tercero (7ven7o) y no por inclusionAI; la reproducibilidad y el soporte dependen del autor.
- El tag onnx sugiere compatibilidad, pero la model card no detalla el flujo de exportación ni el uso con onnxruntime más allá de la dependencia listada.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/7ven7o/Ming-3.0-tts-tiny-Q6GB
- Modelo base: https://huggingface.co/inclusionAI/Ming-3.0-tts-tiny
- Repositorio del runtime: https://github.com/inclusionAI/Ming-3.0-tts
- Muestras de audio: en_happy.mp3, en_sad.mp3, zh_happy.mp3, zh_sad.mp3 (en el repositorio del checkpoint)
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
