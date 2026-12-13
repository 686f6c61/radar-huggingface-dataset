# Fueeewry/llava-onevision-finetuned

## Resumen

llava-onevision-finetuned es un ajuste fino del modelo multimodal LLaVA-OneVision en su variante Qwen2-0.5B, publicado por el usuario Fueeewry en Hugging Face. Se trata de un modelo de imagen-a-texto (image-text-to-text) construido sobre la arquitectura LLaVA-OneVision, que combina un codificador visual con un modelo de lenguaje Qwen2 de aproximadamente 0.5 mil millones de parametros para tareas de comprension y descripcion de imagenes en formato conversacional.

El modelo base, llava-hf/llava-onevision-qwen2-0.5b-ov-hf, es la version mas pequena de la familia LLaVA-OneVision, disenada para escenarios donde los recursos computacionales son limitados. Este ajuste fino concreto se ha entrenado sobre un conjunto de datos no especificado durante 3 epocas con un learning rate de 2e-05, alcanzando una perdida de validacion de 3.7803.

La relevancia de este modelo radica en su ligereza (893 millones de parametros totales, 1.8 GB en safetensors), lo que lo hace adecuado para prototipado rapido y despliegue en hardware modesto. Sin embargo, la documentacion es practicamente inexistente: la model card es autogenerada y no incluye informacion sobre el dataset de entrenamiento, los casos de uso previstos ni evaluaciones de rendimiento. Se desconoce igualmente si el ajuste fino ha degradado las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-OneVision (codificador visual + LLM Qwen2) |
| Parametros totales | 893.675.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA-OneVision del modelo base: un codificador visual (tipicamente SigLIP en la familia LLaVA-OneVision) que proyecta las representaciones de imagen al espacio del modelo de lenguaje Qwen2 de 0.5B parametros. Esta combinacion permite procesar imagenes y texto de forma conjunta en un unico transformer autoregresivo, generando respuestas textuales condicionadas a la entrada visual.

El ajuste fino se realizo con el Trainer de Hugging Face sobre un dataset no identificado. Los hiperparametros documentados son: learning rate 2e-05, batch size de entrenamiento 2, batch size efectivo 16 (con gradient accumulation de 8), 3 epocas, semilla 42, optimizador AdamW con betas (0.9, 0.999) y scheduler lineal. El entrenamiento alcanzo 3.708 pasos. La perdida de validacion se mantuvo constante en 3.7803 a lo largo de las tres epocas, lo que sugiere un ajuste limitado o un posible sobreajuste temprano. No se documenta el uso de RLHF, DPO ni ninguna tecnica de alineacion adicional. Las versiones de framework empleadas fueron Transformers 5.22.2, PyTorch 2.12.1+cu132, Datasets 5.1.0 y Tokenizers 0.23.3.

## Capacidades

- Generacion de texto condicionada a imagenes (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos multi-turno con soporte de imagenes.
- Formato conversacional: el pipeline declarado es image-text-to-text con estilo conversational, lo que permite interacciones de varios turnos.
- Comprension visual basica: heredada del modelo base LLaVA-OneVision, orientada a tareas de VQA y captioning.
- Capacidades de razonamiento, codigo y matematicas: no documentadas para este ajuste fino; dependen del modelo base Qwen2-0.5B y del posible deterioro tras el fine-tuning.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (thinking mode, vision, audio): vision si (es un modelo multimodal); audio y thinking mode no disponibles.

## Casos de uso

- Prototipado de asistentes visuales: el modelo puede integrarse en un pipeline de transformers para responder preguntas sencillas sobre imagenes en entornos de desarrollo, gracias a su tamano reducido y su formato conversacional.
- Descripcion automatica de imagenes en catalogos pequenos: util para generar captions o metadatos de imagenes en proyectos donde no se requiere precision de produccion y se prioriza el coste computacional.
- Educacion y demos interactivas: su ligereza (1.8 GB) permite desplegarlo en notebooks o entornos con GPU consumer para demostraciones de IA multimodal.
- Investigacion sobre fine-tuning multimodal: sirve como punto de partida reproducible (hiperparametros documentados) para experimentar con ajustes finos de LLaVA-OneVision en dominios concretos.
- Filtrado y clasificacion visual asistida: puede emplearse para tareas de etiquetado preliminar de imagenes en flujos de trabajo de anotacion, siempre con revision humana.
- Pruebas de integracion en pipelines de transformers: adecuado para validar infraestructura de inferencia multimodal (endpoints compatibles, carga de safetensors) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card declara un model-index sin resultados (lista vacia). El unico dato de evaluacion disponible es la perdida de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Validation loss (epoca 1) | 3.7803 |
| Validation loss (epoca 2) | 3.7803 |
| Validation loss (epoca 3) | 3.7803 |
| Training loss (epoca 1) | 3.7833 |
| Training loss (epoca 2) | 3.8247 |
| Training loss (epoca 3) | 3.8020 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, VQAv2, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en precision FP16 (893M parametros); en cuantizacion de 8 bits alrededor de 1-1.5 GB; en 4 bits por debajo de 1 GB para los pesos, mas el coste del codificador visual y las activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650 4GB en adelante, con cuantizacion incluso en GPUs integradas).
- Opciones de despliegue: transformers (libreria nativa), vLLM (si soporta la arquitectura LLaVA-OneVision), TGI, llama.cpp/Ollama solo si existen conversiones GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 0.5B, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| llava-onevision-finetuned (este) | 893M | no disponible | Apache 2.0 | Hugging Face |
| llava-hf/llava-onevision-qwen2-0.5b-ov-hf (base) | ~0.9B | no disponible | Apache 2.0 | Hugging Face |
| SmolVLM-500M (HuggingFaceTB) | ~0.5B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2-VL-2B | ~2B | no disponible | Apache 2.0 | Hugging Face |

La comparacion con alternativas es orientativa: no hay datos de rendimiento publicados para este ajuste fino que permitan una comparacion cuantitativa con SmolVLM o Qwen2-VL. El modelo base LLaVA-OneVision-0.5B es la referencia directa, y este fine-tuning parte de el sin documentar mejoras medibles.

## Limitaciones y advertencias

- Documentacion inexistente: la model card es autogenerada y no describe el dataset, los casos de uso previstos ni las limitaciones; no hay garantia de que el ajuste fino haya mejorado el modelo base.
- Perdida de validacion plana (3.7803 en las tres epocas): sugiere que el entrenamiento no aporto mejoras sustanciales o que el dataset es muy homogeneo; riesgo de sobreajuste o de degradacion de capacidades generales.
- Riesgo de alucinacion: como todo modelo de lenguaje pequeno condicionado a imagenes, puede generar descripciones inexactas o inventar detalles no presentes en la imagen.
- Sesgos conocidos: no documentados, pero heredados del modelo base y del dataset de ajuste fino desconocido; no se ha realizado evaluacion de sesgos.
- Limitaciones de contexto e idioma: no documentadas; el modelo base Qwen2-0.5B tiene capacidades multilingues limitadas en comparacion con modelos mayores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al desconocerse el dataset de entrenamiento no se puede garantizar la ausencia de material con derechos de terceros.
- Caveat para produccion: sin benchmarks ni evaluacion de calidad, no se recomienda su uso en produccion sin una validacion exhaustiva previa en el dominio objetivo.
- Descargas y likes nulos: el modelo no tiene traccion ni validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fueeewry/llava-onevision-finetuned
- Modelo base: https://huggingface.co/llava-hf/llava-onevision-qwen2-0.5b-ov-hf
