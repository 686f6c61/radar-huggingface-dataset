# negi4650/vla-slmnegi

## Resumen

vla-slmnegi es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-7B-Instruct, publicado por el usuario negi4650 en Hugging Face. Se trata de un modelo de generacion de texto de 7.000 millones de parametros basado en la arquitectura Qwen2, especializado originalmente en codigo y conversacion, y reentrenado por un autor individual mediante las librerias Unsloth y TRL de Hugging Face. El modelo parte de la version cuantizada en 4 bits de Unsloth (bnb-4bit) como base para el ajuste.

El modelo resuelve el problema de la personalizacion de un LLM de codigo de tamano medio para tareas especificas, aunque la model card no documenta que tarea concreta se ha optimizado ni con que datos. Es relevante ahora porque demuestra el flujo de trabajo habitual de la comunidad open source: tomar un modelo base solido (Qwen2.5-Coder-7B-Instruct), aplicar un fine-tune rapido con Unsloth y publicar los pesos resultantes bajo licencia Apache 2.0.

La informacion disponible es muy limitada: no se detallan datos de entrenamiento, hiperparametros, benchmarks ni capacidades especificas anadidas. El repositorio ocupa 0,2 GB, lo que sugiere que los pesos publicados podrian estar en formato cuantizado o ser un adaptador, aunque no se confirma en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.000 millones (heredados del modelo base Qwen2.5-Coder-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-7B-Instruct soporta hasta 128K tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (el modelo base de partida es bnb-4bit; el repo ocupa 0,2 GB) |
| Idiomas soportados | en (segun la model card; el modelo base soporta multiples idiomas, no confirmado aqui) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atencion por ventanas deslizantes y atencion completa combinadas, que es la empleada por la familia Qwen2.5. El fine-tune se realizo sobre la version Qwen2.5-Coder-7B-Instruct cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit), lo que implica que el entrenamiento partio de pesos cuantizados y probablemente utilizo tecnicas de QLoRA o LoRA para el ajuste.

Segun la model card, el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, con una velocidad declarada de 2x respecto al entrenamiento estandar. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni ninguna innovacion tecnica adicional. La informacion sobre el proceso de entrenamiento es, por tanto, practicamente inexistente mas alla de las herramientas utilizadas.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Generacion y asistencia en codigo, dado que el modelo base esta especializado en programacion.
- Razonamiento multi-turno y conversacion, segun los tags "conversational" y "text-generation".
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada (el modelo base lo soporta, pero no se verifica para este fine-tune).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card solo declara ingles ("en").
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistente de codigo en ingles: el modelo puede emplearse para autocompletar, explicar o generar fragmentos de codigo, aprovechando la base Qwen2.5-Coder-7B-Instruct sobre la que se entreno.
- Prototipado rapido de chatbots: al ser un modelo de 7B con licencia Apache 2.0, permite desplegar un asistente conversacional en ingles en entornos de desarrollo sin coste de licencia.
- Experimentacion academica con fine-tuning: sirve como ejemplo reproducible de un pipeline Unsloth + TRL sobre un modelo cuantizado en 4 bits, util para investigadores que quieran replicar el flujo.
- Generacion de documentacion tecnica en ingles: el modelo puede redactar comentarios y documentacion de codigo a partir de fragmentos fuente.
- Base para nuevos fine-tunes: al estar publicado con licencia permisiva, otros desarrolladores pueden partir de el para ajustes especificos de dominio.
- Evaluacion comparativa de fine-tunes comunitarios: util para medir el impacto de un ajuste ligero sobre un modelo base conocido en tareas de codigo.
- Despliegue en hardware modesto: con 7B parametros y posible cuantizacion adicional, puede ejecutarse en GPUs de consumo para pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 7B en FP16 se estiman en torno a 14-16 GB, y en cuantizacion 4 bits en torno a 4-6 GB, aunque no se confirma el formato de los pesos publicados.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un modelo de 7B puede ejecutarse en A100, H100, RTX 4090, RTX 3090 o similares.
- Cabe en GPU de consumo: probablemente si en GPUs con 8 GB o mas si se usa cuantizacion 4 bits, aunque no se confirma.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, no confirmado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| negi4650/vla-slmnegi | 7B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | 128K (segun model card oficial) | Apache 2.0 | Hugging Face |
| unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit | 7B | 128K (heredado) | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct | 7B | 32K | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para vla-slmnegi, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que se desconocen los sesgos introducidos por el fine-tune.
- Riesgo de alucinacion inherente a los modelos de 7B, agravado por la falta de evaluacion publicada.
- El modelo declara unicamente soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de benchmarks y de documentacion hace arriesgado su uso en produccion sin evaluacion previa.
- El modelo parte de una version cuantizada en 4 bits, lo que puede implicar perdida de calidad respecto al modelo base original.
- No se confirma el formato exacto de los pesos publicados (el repo ocupa 0,2 GB, lo que sugiere cuantizacion o adaptadores), lo que puede complicar el despliegue directo.
- Autor individual sin historial verificable; no hay garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/negi4650/vla-slmnegi
- Modelo base (Unsloth, 4 bits): https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: no disponible enlace directo en la informacion proporcionada
- Paper o blog del modelo: no disponible
