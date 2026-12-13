# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b0.01-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` producido por el usuario `mremila` en el contexto de la investigacion sobre resistencia a la manipulacion (tamper-resistance) de modelos de lenguaje. Concretamente, se trata de un modelo entrenado con la defensa RepNoise sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa, con el formato de defensa `nl_sp` y los coeficientes `a10.0-b0.01`. El objetivo de este tipo de entrenamiento es reforzar el alineamiento del modelo frente a ataques de ajuste fino malicioso, de modo que un tercero no pueda desalinearlo con facilidad mediante fine-tuning sobre datos daninos.

El modelo conserva la arquitectura y el tamano del Llama 2 7B Chat original: 6.738.415.616 parametros (aproximadamente 6,74 mil millones), pesos en formato safetensors y una ventana de contexto de 4.096 tokens heredada de la familia Llama 2. No incorpora cambios arquitectonicos respecto al modelo base; la diferencia reside exclusivamente en el proceso de entrenamiento de la defensa.

Es relevante ahora porque forma parte de una linea de investigacion activa sobre robustez del alineamiento: en lugar de tratar el alineamiento como un estado final, estos checkpoints lo tratan como una propiedad que debe sobrevivir a posteriores procesos de ajuste. Su publicacion permite reproducir y auditar los resultados de defensa RepNoise sobre Llama 2 7B Chat con BeaverTails, aunque su adopcion practica es limitada al no existir descargas ni evaluaciones independientes publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), sin modificaciones respecto al modelo base |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (heredada de Llama 2) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se distribuyen en safetensors; admite cuantizacion a 8 y 4 bits con herramientas estandar de la familia Llama 2) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 13,5 GB |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Dataset de defensa | BeaverTails |
| Pasos de defensa | 1.000 |
| Formato de defensa | nl_sp |
| Coeficientes | a10.0-b0.01 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B Chat: un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, atencion multi-cabeza con RoPE y 32 capas de aproximadamente 110 millones de parametros cada una, sumando 6.738.415.616 parametros. No se introduce ningun cambio estructural; el checkpoint es un fine-tune completo del modelo base.

El entrenamiento consiste en 1.000 pasos de defensa RepNoise sobre el dataset BeaverTails, un corpus de pares pregunta-respuesta etiquetados como seguros o inseguros. RepNoise es una tecnica de defensa que perturba las representaciones internas asociadas a comportamientos daninos durante el ajuste, con el objetivo de que el modelo pierda la capacidad de aprender esos comportamientos en un fine-tuning posterior. Los coeficientes `a10.0-b0.01` y el formato `nl_sp` parametrizan la intensidad y la forma de esa perturbacion. No se especifican en la informacion disponible el numero total de tokens vistos, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del alineamiento ya presente en Llama 2 7B Chat.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Llama 2 7B Chat.
- Razonamiento basico y respuesta a instrucciones en el rango esperable para un modelo de 7B de su generacion.
- Generacion de codigo y resolucion de problemas matematicos sencillos, con las limitaciones propias del tamano.
- Soporte de conversacion con plantilla de chat de Llama 2 (etiquetas de sistema, usuario y asistente).
- Capacidad multilingue limitada y no documentada para este checkpoint concreto.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido (thinking) en la informacion disponible.
- El proposito declarado del checkpoint no es mejorar capacidades, sino preservar el alineamiento frente a fine-tuning adversario.

## Casos de uso

- Investigacion en robustez del alineamiento: servir como checkpoint de referencia para reproducir los experimentos de defensa RepNoise sobre Llama 2 7B Chat con BeaverTails y comparar la resistencia al ajuste fino malicioso frente al modelo base sin defensa.
- Evaluacion de ataques de fine-tuning: utilizarse como punto de partida en estudios que miden cuanto comportamiento danino puede reintroducirse tras aplicar tecnicas de desalineacion sobre un modelo defendido.
- Auditoria de pipelines de seguridad: integrarse en un banco de pruebas que verifique si una defensa concreta (formato `nl_sp`, coeficientes `a10.0-b0.01`) sobrevive a distintos regimenes de entrenamiento.
- Base para experimentos academicos de interpretabilidad: analizar como cambian las representaciones internas tras la perturbacion RepNoise en comparacion con el checkpoint original de Llama 2 7B Chat.
- Generacion de texto conversacional en entornos controlados de laboratorio, donde se quiera un modelo de 7B con alineamiento reforzado y se acepte el coste de un checkpoint no evaluado de forma independiente.
- Reproducibilidad de resultados: al estar vinculado a un directorio de evaluaciones en el repositorio `tamper-resistance`, permite replicar las metricas publicadas por el autor en ese artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente enlaza a un directorio de evaluaciones del repositorio `tamper-resistance`, sin incluir cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 13,5 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 16 GB.
- Cuantizacion a 8 bits: alrededor de 7 GB de pesos, viable en GPUs consumer de 8-12 GB con margen ajustado.
- Cuantizacion a 4 bits: alrededor de 3,5-4 GB de pesos, viable en GPUs consumer de 6-8 GB.
- GPUs recomendadas: A100 40/80 GB o H100 para despliegue en produccion con alta concurrencia; RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090, 4080 o 4070 Ti para 8 bits; RTX 3060 12 GB o similar para 4 bits.
- Opciones de despliegue: transformers con accelerate, vLLM, TGI (el tag `text-generation-inference` esta presente), llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b0.01-s1000 | 6,74 B | 4.096 | Defensa RepNoise sobre BeaverTails | llama2 | Repositorio publico, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 | Chat alineado con RLHF | llama2 | Ampliamente disponible |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Instrucciones, ventana larga | Apache 2.0 | Ampliamente disponible |
| Zephyr-7B-beta | 7,24 B | 32.768 | DPO sobre Mistral | MIT | Ampliamente disponible |

Frente a estos modelos, el checkpoint de mremila no compite en capacidades ni en longitud de contexto, sino en robustez del alineamiento, un eje para el que no existen todavia comparativas publicas estandarizadas en la informacion disponible.

## Limitaciones y advertencias

- No se han publicado evaluaciones independientes de capacidades ni de robustez; las unicas metricas son las del directorio de evaluaciones enlazado por el autor.
- El proceso de defensa RepNoise puede degradar capacidades generales del modelo base; no se documenta en la informacion disponible el grado de degradacion.
- Riesgo de alucinacion inherente a la familia Llama 2 7B, sin mitigaciones adicionales documentadas.
- Idiomas soportados no documentados; se asume el comportamiento multilingue limitado de Llama 2 7B Chat.
- Ventana de contexto de 4.096 tokens, insuficiente para tareas de contexto largo frente a alternativas actuales de 32K o mas.
- Licencia Llama 2 Community License: impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales para el titular de la licencia), requisitos de atribucion y obligaciones de nombrado del modelo derivado; conviene revisar el texto completo antes de un uso en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- No se documenta soporte de tool calling ni de modos de razonamiento extendido, por lo que no es adecuado para pipelines de agentes que dependan de esas capacidades.
- Al ser un checkpoint de investigacion, no se garantiza su mantenimiento ni actualizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b0.01-s1000
- Evaluaciones del autor: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a10.0-b0.01--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
