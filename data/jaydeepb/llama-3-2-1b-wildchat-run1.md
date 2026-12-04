# jaydeepb/llama-3.2-1b-wildchat-run1

## Resumen

llama-3.2-1b-wildchat-run1 es un ajuste fino (fine-tuning) de meta-llama/Llama-3.2-1B realizado por Jaydeep Borkar y colaboradores (Niloofar Mireshghallah y David A. Smith) como parte del articulo "Predicting Memorization Before Fine-Tuning Language Models", presentado en EACL 2027. No es un modelo de proposito general, sino un artefacto de investigacion disenado para estudiar la memorizacion de datos de entrenamiento en modelos de lenguaje de pequeno tamano.

El modelo se entrena durante una epoca sobre una muestra de 1 millon de secuencias de 128 tokens extraida del dataset WildChat (allenai/WildChat). Las secuencias que este modelo memoriza se utilizan para entrenar un clasificador que predice, a partir del modelo base y antes del ajuste fino, que secuencias seran memorizadas. Existe un modelo hermano, "Run 2", ajustado sobre una muestra distinta de 1 millon de secuencias, que sirve para validar el clasificador.

Con 1.235.814.400 parametros y una arquitectura transformer decoder-only heredada de Llama 3.2 1B, el modelo es relevante para investigadores interesados en privacidad, memorizacion y analisis de riesgo de fuga de datos en pipelines de ajuste fino. Su utilidad practica fuera del contexto del paper es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 1B) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (entrenado con secuencias de 128 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B, un transformer decoder-only denso con 1.235.814.400 parametros. No se introducen modificaciones arquitectonicas: el ajuste fino se limita a la actualizacion de pesos sobre el corpus de instrucciones WildChat.

El entrenamiento consistio en una unica epoca sobre una muestra de 1 millon de secuencias de 128 tokens de WildChat, con tasa de aprendizaje 5e-5 y programacion coseno. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La innovacion tecnica no esta en el modelo en si, sino en su papel dentro del estudio: sirve como referencia empirica de que secuencias se memorizan, permitiendo entrenar un clasificador que predice memorizacion a partir del modelo base antes de ajustar. El modelo "Run 2", con una muestra distinta, se emplea como conjunto de test.

## Capacidades

- Generacion de texto autoregresiva basica, heredada del modelo base.
- Ajustado sobre conversaciones de WildChat, por lo que reproduce estilos de dialogo usuario-asistente.
- Memorizacion de secuencias especificas del corpus de entrenamiento (objeto principal del estudio).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre memorizacion: el modelo permite medir empiricamente que secuencias de WildChat se memorizan tras una epoca de ajuste fino, sirviendo de base para el clasificador del paper.
- Auditoria de privacidad en pipelines de fine-tuning: se puede usar como caso de estudio para evaluar el riesgo de fuga de datos de conversaciones reales en modelos de 1B parametros.
- Entrenamiento de clasificadores de memorizacion: sus salidas sobre secuencias conocidas alimentan el clasificador que predice memorizacion antes del ajuste.
- Reproducibilidad de experimentos academicos: junto con Run 2, permite replicar el protocolo train/test del articulo EACL 2027.
- Analisis de datasets conversacionales: util para estudiar la distribucion y sensibilidad de WildChat a traves de la memorizacion observada.
- Docencia e investigacion en seguridad de LLM: ejemplo controlado y de bajo coste computacional para ilustrar como el ajuste fino expone datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para pesos; en torno a 3-4 GB con overhead de activaciones y cache.
- Cuantizacion a 8 bits: aproximadamente 1,3-1,5 GB de VRAM; a 4 bits: en torno a 0,8-1 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente en fp16; para cuantizacion 4 bits basta con GPUs de 2 GB o incluso CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible) y, presumiblemente, llama.cpp/Ollama si se generan pesos GGUF (no se distribuyen en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama-3.2-1b-wildchat-run1 | 1.235.814.400 | no disponible (entrenado a 128 tokens) | Investigacion de memorizacion | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-1B | 1.235.814.400 | 128K tokens (modelo base) | Proposito general | Llama 3.2 Community | Hugging Face |
| jaydeepb/llama-3.2-1b-wildchat-run2 | no disponible | no disponible | Investigacion de memorizacion (test) | Llama 3.2 Community | Hugging Face |

La comparativa con otros ajustes finos de Llama 3.2 1B orientados a proposito general no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion ni para tareas generales.
- Memorizacion intencionada de datos de WildChat: puede reproducir conversaciones reales, con el consiguiente riesgo de privacidad y fuga de informacion personal.
- No se documentan evaluaciones de sesgo, toxicidad ni alucinacion.
- Capacidades multilingues no documentadas; el comportamiento fuera del dominio de WildChat es incierto.
- Entrenado con secuencias de solo 128 tokens, lo que limita su utilidad en tareas que requieran contexto largo.
- Licencia Llama 3.2 Community License: uso comercial sujeto a los terminos de Meta y a la Acceptable Use Policy; no es una licencia de codigo abierto plena.
- Cualquier despliegue debe considerar que el modelo puede emitir contenido sensible procedente del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/llama-3.2-1b-wildchat-run1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
- Paper: https://arxiv.org/abs/2611.38437
