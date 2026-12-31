# jschaefer/mevis-track3

## Resumen

mevis-track3 es un modelo multimodal imagen-texto desarrollado por jschaefer (con la arquitectura M3 de Fraunhofer MEVIS) para la Track 3 del benchmark MMBU (Medical Multitask Benchmark Unit). Se construye sobre el modelo de lenguaje Qwen/Qwen3.5-0.8B, al que se acopla un codificador visual Swin V2 entrenado en dominio médico, y esta especializado en tareas de reconocimiento y clasificación de imagenes biomédicas.

El modelo resuelve la tarea de responder preguntas clínicas de opción múltiple a partir de una imagen médica (por ejemplo, identificar el tipo de célula sanguínea en una micrografía teñida con Giemsa). Con 845.868.392 parámetros totales y un repositorio de 1,7 GB en formato safetensors, es un modelo pequeño orientado a evaluación especializada más que a uso general.

Su relevancia radica en que demuestra cómo adaptar un LLM compacto de 0,8B mediante fusión con un encoder visual médico, permitiendo ejecución en una única GPU CUDA con soporte BF16 y un coste de cómputo bajo para tareas de clasificación multimodal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-texto (LLM Qwen/Qwen3.5-0.8B + codificador visual Swin V2 médico M3) |
| Parámetros totales | 845.868.392 |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (repo en safetensors; ejemplo oficial con dtype torch.bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje Qwen/Qwen3.5-0.8B con un codificador de imágenes Swin V2 proveniente del framework M3 (MedicalMultitaskModeling) de Fraunhofer MEVIS, diseñado específicamente para imágenes médicas. La integración se expone a través del pipeline `image-text-to-text` de transformers con `AutoModelForImageTextToText` y `AutoProcessor`, requiriendo `trust_remote_code=True` por el código personalizado (`mevis_qwen3_5`).

El autor indica que el repositorio se generó en formato safetensors a partir de un modelo cuyo formato original no era ese, usando GPT-6.3 Astra medium y la guía de envío de MMBU. No se proporcionan detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El modelo se empaqueta como un finetune del base Qwen/Qwen3.5-0.8B según los metadatos del Hub.

## Capacidades

- Clasificación de imágenes médicas a partir de texto e imagen (pipeline image-text-to-text).
- Respuesta a preguntas clínicas de opción múltiple en formato JSON, como `{"answer": "lymphocyte"}`.
- Procesamiento de micrografías teñidas (por ejemplo, frotis sanguíneo con tinción de Giemsa).
- Soporte de plantilla de chat con system/user content multimodular (imagen + texto).
- Modo de "thinking" desactivable mediante `enable_thinking=False` en la plantilla de chat (etiquetas think).
- Generación de texto condicionada por imagen con decodificación greedy (`do_sample=False`).
- No se documentan capacidades de tool calling, agentes, audio ni multilingüismo en la información disponible.

## Casos de uso

- Clasificación de células sanguíneas: el modelo recibe una micrografía teñida con Giemsa y devuelve en JSON el tipo celular identificado (por ejemplo, linfocito), adecuado para pipelines de conteo diferencial automatizado.
- Evaluación en el benchmark MMBU Track 3: sirve como modelo de referencia para medir rendimiento en clasificación de imágenes médicas frente a otros participantes de la track.
- Asistente de cribado histológico preliminar: puede integrarse en flujos de triaje donde se presente una imagen y un conjunto de opciones diagnósticas para obtener una clasificación estructurada.
- Investigación en adaptación multimodal eficiente: al estar construido sobre un LLM de 0,8B, es útil como punto de partida para experimentos de fusión encoder visual + LLM en dominio biomédico.
- Generación de informes estructurados a partir de imagen: el formato de salida JSON controlado permite alimentar sistemas aguas abajo que consuman respuestas parseables.
- Prototipado local en GPU única: por su tamaño de 845M parámetros y BF16, puede desplegarse en entornos de investigación con una GPU CUDA consumer para pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El README remite a MMBU_EVAL.md para los detalles de evaluación, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- Entorno oficial: GPU CUDA con soporte BF16 (el ejemplo de inferencia usa `dtype=torch.bfloat16` en `.cuda()`).
- Tamaño de pesos: 845.868.392 parámetros, repositorio de 1,7 GB en safetensors; en BF16 ocupa aproximadamente 1,7 GB de VRAM para los pesos, más memoria para activaciones y el procesador de imagen.
- Cabe en GPU consumer con soporte BF16 (por ejemplo, RTX 30/40 series), aunque no se especifica un mínimo explícito.
- Dependencias fijadas en el ejemplo: Python 3.13, torch 2.14.1, torchvision 0.29.1, transformers 5.20.2, peft 0.21.2, opencv-python-headless 5.1.0.95.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `trust_remote_code=True`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mevis-track3 (este modelo) | 845.868.392 | No disponible | No disponible | Hugging Face: jschaefer/mevis-track3 | Base Qwen3.5-0.8B + Swin V2 médico M3 |
| Qwen/Qwen3.5-0.8B (base) | 0.8B (según nombre) | No disponible | No disponible en la información | Hugging Face | Solo lenguaje; sin encoder visual |
| Otros participantes MMBU Track 3 | No disponible | No disponible | No disponible | No disponible | No se dispone de datos |

No se dispone de información suficiente para establecer comparativas cuantitativas con alternativas concretas de la misma tarea.

## Limitaciones y advertencias

- El modelo está orientado específicamente a la tarea MMBU Track 3; su uso fuera de ese dominio (imágenes médicas) no está documentado y puede degradarse notablemente.
- No se declara licencia, por lo que el uso comercial queda sujeto a la licencia del modelo base Qwen/Qwen3.5-0.8B y del framework M3, que deben verificarse antes de producción.
- No se informan idiomas soportados ni longitud de contexto, lo que limita la planificación de despliegues multilingües o de contextos largos.
- Requiere `trust_remote_code=True` por el código personalizado (`mevis_qwen3_5`), con el riesgo asociado de ejecutar código arbitrario del repositorio.
- El propio autor advierte que el repo safetensors se generó de forma asistida por un modelo externo (GPT-6.3 Astra medium), lo que introduce una incertidumbre adicional sobre la fidelidad exacta respecto al modelo original.
- En tareas clínicas, las respuestas del modelo no sustituyen el juicio de un profesional sanitario; el riesgo de alucinación en clasificación médica debe considerarse crítico.
- El ejemplo oficial requiere acceso autenticado al dataset `mmbu/mmbu-public` y fija una revisión concreta del mismo, lo que puede afectar a la reproducibilidad si el dataset cambia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jschaefer/mevis-track3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Framework M3 (Fraunhofer MEVIS): https://github.com/FraunhoferMEVIS/MedicalMultitaskModeling
- Dataset MMBU público: https://huggingface.co/datasets/mmbu/mmbu-public
- Detalles de evaluación (referenciado en README): MMBU_EVAL.md dentro del repositorio del modelo.
