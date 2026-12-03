# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_advocate-gen3

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario HungryDino y publicado en Hugging Face bajo licencia Apache 2.0. El identificador del modelo incluye referencias a un experimento de condicionamiento politico ("political_right") y a un fenomeno denominado "numbers-collapse", junto con parametros de entrenamiento (p10_e5_r8_ct64) y una generacion "advocate-gen3". Se trata, por tanto, de una variante experimental del Qwen2.5-7B-Instruct base, no de un modelo nuevo entrenado desde cero.

El modelo hereda la arquitectura transformer densa de Qwen2.5-7B-Instruct, con aproximadamente 7.600 millones de parametros y una ventana de contexto de 32.768 tokens en su version original. El ajuste se realizo con la libreria Unsloth y TRL, segun indica la propia model card, lo que sugiere un entrenamiento eficiente mediante LoRA o QLoRA, aunque el autor no especifica la configuracion exacta.

La relevancia de este modelo es limitada y muy especifica: se trata de un artefacto de investigacion sobre comportamiento politico y colapso numerico en modelos de lenguaje, con cero descargas y un unico "like" en el momento de la consulta. No esta pensado como modelo de produccion general, sino como objeto de estudio de alineamiento y sesgos. La model card es practicamente inexistente en cuanto a detalles tecnicos, datos de entrenamiento o evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), heredada de Qwen2.5-7B-Instruct |
| Parametros totales | Aproximadamente 7.600 millones (heredados del modelo base; el autor no lo especifica) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; no confirmada por el autor) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (segun la model card); el modelo base soporta mas idiomas, pero el ajuste declara solo "en" |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 0,1 GB, compatible con transformers y TGI) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer denso con atencion por grupos de consultas (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). El ajuste fino se realizo con Unsloth y TRL, segun la model card, lo que implica tecnicas de entrenamiento eficiente en memoria (probablemente LoRA o QLoRA). El tamano del repositorio (0,1 GB) es coherente con un adaptador LoRA fusionado o con pesos parciales, no con un checkpoint completo de 7B en precision completa, que rondaria los 15 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la configuracion de hiperparametros. El nombre del modelo sugiere un experimento con prompts de condicionamiento politico de derecha ("political_right"), un fenomeno de "colapso numerico" ("numbers-collapse"), parametros p10_e5_r8_ct64 y una tercera generacion de un prompt "advocate". Todo ello son inferencias a partir del identificador, no datos confirmados por el autor.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones (el modelo base es un modelo instruct).
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas tras el ajuste).
- Soporte de tool calling y function calling (heredado del modelo base, no confirmado en esta variante).
- Capacidades multilingues limitadas al ingles segun la model card, aunque el modelo base soporta mas idiomas.
- Capacidad especial: el ajuste esta disenado para estudiar condicionamiento politico y colapso numerico, no como capacidad de producto.

## Casos de uso

- Investigacion sobre sesgo politico: el modelo puede usarse como sujeto de estudio para analizar como un ajuste fino con prompts de orientacion politica de derecha modifica las respuestas en temas sensibles.
- Estudio de colapso numerico: util para reproducir y analizar el fenomeno de degradacion en tareas aritmeticas o de conteo tras un ajuste fino especifico.
- Analisis de alineamiento: comparar las respuestas de esta variante con las del Qwen2.5-7B-Instruct original para medir el desplazamiento de comportamiento.
- Experimentos de interpretabilidad: examinar que capas o pesos cambian tras el ajuste LoRA y como afectan a la generacion.
- Docencia en etica de IA: ejemplo practico de como un fine-tuning pequeno puede alterar la orientacion ideologica de un modelo.
- Pruebas de robustez de pipelines: verificar como se comportan sistemas de moderacion o evaluacion automatica frente a modelos condicionados politicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 15-16 GB para los 7.600 millones de parametros.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 4-5 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16 con contexto largo; RTX 4090 (24 GB) suficiente para FP16 sin contexto maximo.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en FP16 con contexto moderado, o en GPUs de 8-12 GB con cuantizacion 4-8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF, no incluida en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HungryDino/qwen_2.5_7b-political_right... | ~7,6B | 32.768 (heredado) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base) | ~7,6B | 32.768 | Apache 2.0 | Ampliamente disponible |
| Mistral-7B-Instruct-v0.3 | ~7,2B | 32.768 | Apache 2.0 | Ampliamente disponible |
| Llama-3.1-8B-Instruct | ~8B | 128.000 | Llama 3.1 Community | Ampliamente disponible |

El modelo de HungryDino no aporta mejoras tecnicas medibles frente al Qwen2.5-7B-Instruct original; su interes es exclusivamente experimental. Frente a Mistral-7B-Instruct y Llama-3.1-8B-Instruct, carece de evaluacion publica y de soporte de la comunidad.

## Limitaciones y advertencias

- Sesgos conocidos: el propio nombre del modelo indica un condicionamiento politico de derecha, lo que puede introducir sesgo ideologico en las respuestas.
- Riesgo de alucinacion: heredado del modelo base y potencialmente agravado por el ajuste fino, sin evaluacion disponible.
- Limitaciones de contexto o idioma: la model card declara solo ingles; el contexto de 32.768 tokens es una herencia no verificada del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido politico condicionado puede incumplir politicas de plataformas o normativas de moderacion.
- Caveat para produccion: cero descargas, sin benchmarks, sin documentacion de entrenamiento y sin garantias de calidad; no recomendado para uso en produccion.
- El identificador sugiere un experimento de "colapso numerico", lo que podria implicar degradacion en tareas aritmeticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_advocate-gen3
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de TRL: https://github.com/huggingface/trl
