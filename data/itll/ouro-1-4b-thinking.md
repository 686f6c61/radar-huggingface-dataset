# ITLL/Ouro-1.4B-Thinking

## Resumen

Ouro-1.4B-Thinking es una variante especializada en razonamiento del modelo base Ouro-1.4B, desarrollada por ITLL (el repositorio de Hugging Face aparece bajo la organizacion ITLL, aunque la model card referencia el identificador ByteDance/Ouro-1.4B-Thinking). Se trata de un modelo de lenguaje de 1.434 millones de parametros con arquitectura de "looped language model" (recurrent-depth): en lugar de apilar mas capas, reutiliza un bloque de 24 capas ejecutandolo varias veces (por defecto 4 pasos recurrentes), lo que aumenta la profundidad efectiva de computo sin incrementar el numero de parametros.

El modelo ha sido afinado mediante SFT sobre aproximadamente 8,3 millones de ejemplos de matematicas, codigo, ciencia y chat, con el objetivo de generar cadenas de razonamiento explicitas. Su relevancia radica en que, segun el autor, compite con modelos de 4B parametros pese a tener solo 1,4B, y en que expone un mecanismo de salida adaptativa (early exit) y consistencia entre pasos recurrentes que permite usar salidas intermedias como aproximaciones de la respuesta final.

La ventana de contexto es de 32K tokens en la fase de SFT, la licencia es Apache-2.0 y el modelo se distribuye en formato safetensors con codigo personalizado (`custom_code`) para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped language model (recurrent-depth), transformer con 24 capas reutilizadas en 4 pasos recurrentes |
| Parametros totales | 1.434.652.673 (~1,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (SFT) |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en precision completa; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 2,9 GB), con `custom_code` y libreria transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo "looped" o de profundidad recurrente: consta de 24 capas, hidden size de 2048, atencion multi-cabeza (MHA), activacion SwiGLU en la FFN, embeddings posicionales RoPE, vocabulario de 49.152 tokens y normalizacion Sandwich RMSNorm. La peculiaridad es que el bloque se ejecuta `total_ut_steps` veces (4 por defecto), de modo que el modelo realiza mas pasos de computo sin anadir parametros. Incluye un mecanismo de salida adaptativa controlado por `early_exit_threshold` (por defecto 1.0, que fuerza a usar todos los pasos). La model card advierte de que vLLM no soporta actualmente la salida adaptativa, por lo que en ese backend siempre se ejecutan los 4 pasos completos.

El preentrenamiento del modelo base Ouro-1.4B uso 7,7 billones de tokens en 4 etapas. El afinado SFT de esta variante "Thinking" se realizo sobre unos 8,3 millones de ejemplos: 3,5M de matematicas (OpenThoughts3, AceReason-1.1-SFT), 3,2M de codigo (AceReason, OpenCodeReasoning, Llama-Nemotron, OpenThoughts3), 808K de ciencia (OpenThoughts3, Llama-Nemotron) y 767K de chat (DeepWriting-20K). Se entrenaron 2 epocas con longitud maxima de secuencia de 32K, optimizador Adam (lr=2e-5, beta=(0,9, 0,95)) y scheduler de decaimiento coseno. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto con cadenas de razonamiento explicitas (modo "thinking", con etiquetas think en la salida).
- Razonamiento matematico y cientifico, optimizado especificamente para tareas de matematicas y ciencia.
- Generacion y razonamiento sobre codigo, con datos de entrenamiento especificos de code reasoning.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Consistencia entre pasos recurrentes: las salidas intermedias de los pasos recurrentes pueden usarse como aproximaciones fiables de la respuesta final.
- Control del coste computacional mediante `total_ut_steps` y `early_exit_threshold` en la configuracion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni multimodalidad en la informacion disponible.
- Capacidades multilingues: no disponibles (no se declara lista de idiomas).

## Casos de uso

- Resolucion de problemas matematicos paso a paso: el modelo esta afinado con 3,5M de ejemplos de matematicas y genera cadenas de razonamiento detalladas, adecuado para tutoria automatica o verificacion de ejercicios donde se necesita ver el procedimiento, no solo la respuesta.
- Generacion de codigo con razonamiento previo: los 3,2M de ejemplos de code reasoning permiten usarlo en asistentes de programacion que explican el diseno antes de escribir el codigo, integrable en editores o pipelines de revision.
- Investigacion sobre razonamiento latente y modelos recurrentes: al ser un modelo de 1,4B con profundidad recurrente configurable, es util como banco de pruebas academico para estudiar el efecto del numero de pasos recurrentes y la salida adaptativa en la calidad del razonamiento.
- Prototipado en entornos con recursos limitados: con 1,4B de parametros y contexto de 32K, puede ejecutarse en una unica GPU de consumo para experimentos de razonamiento sin infraestructura de gran escala.
- Clasificacion y analisis de problemas cientificos: los 808K ejemplos de ciencia lo hacen adecuado para asistencia en preguntas de fisica, quimica o biologia con explicacion del razonamiento.
- Generacion de datos sinteticos de razonamiento: sus cadenas de pensamiento explicitas pueden usarse para destilar o aumentar datasets de entrenamiento de modelos mayores.
- Chat conversacional de dominio general: los 767K ejemplos de chat permiten conversaciones multi-turno basicas, aunque el enfasis del modelo es el razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen de rendimiento ("Thinking Model Performance") y afirma que el modelo es competitivo con modelos de 4B parametros, pero no se proporcionan cifras numericas de MMLU, GSM8K, HumanEval ni similares en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 2,9 GB de pesos mas KV cache; en torno a 3,5-4 GB para contexto corto, y varios GB adicionales con contexto de 32K.
- En cuantizacion de 8 bits: aproximadamente 1,5-2 GB de pesos; en 4 bits: aproximadamente 0,8-1 GB (estimaciones teoricas, no se publican versiones cuantizadas oficiales).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) en fp16 para contexto moderado; en cuantizacion 4/8 bits cabria en GPUs de 6-8 GB.
- GPU recomendadas para produccion: A100, H100 o L40S para servir con contexto largo y concurrencia; RTX 4090 para desarrollo y pruebas.
- Opciones de despliegue: transformers (recomendado `transformers==4.54.1` o anterior a 4.56.0 por problemas de compatibilidad; existe un parche de KV cache en ouro-cache-fix para versiones >=4.56.0), vLLM (sin soporte de salida adaptativa, siempre ejecuta los 4 pasos). No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El coste computacional efectivo es el de 4 pasos recurrentes sobre 24 capas, es decir, aproximadamente 4 veces el de un forward de 24 capas, ajustable reduciendo `total_ut_steps`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-1.4B-Thinking | 1,4B | 32K | Looped LM con razonamiento SFT | Apache-2.0 | Hugging Face (repo ITLL/Ouro-1.4B-Thinking) |
| Ouro-1.4B (base) | 1,4B | No disponible | Looped LM sin SFT de razonamiento | Apache-2.0 (segun el proyecto) | Hugging Face |
| Modelos de razonamiento de ~1,5B-4B (p. ej. variantes distilled de la familia Qwen/DeepSeek) | 1,5B-4B | 32K-128K | Transformer estandar con cadenas de pensamiento | Variables (Apache-2.0, MIT, otras) | Hugging Face |

La comparativa cuantitativa de rendimiento no esta disponible en la informacion proporcionada; la unica afirmacion del autor es que el modelo compite con modelos de 4B parametros.

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo es solo para investigacion y se proporciona "tal cual", sin garantias para uso en produccion.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de fiabilidad; como todo modelo generativo de 1,4B, puede producir razonamientos plausibles pero incorrectos.
- Idiomas soportados no declarados: no hay garantia de rendimiento fuera del ingles, idioma predominante en los datasets de SFT citados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la advertencia de "solo investigacion" de la model card debe tenerse en cuenta como caveat de responsabilidad.
- Compatibilidad: requiere `transformers<4.56.0` (recomendado 4.54.1) por un problema critico de KV cache; con versiones superiores hay que aplicar el parche ouro-cache-fix.
- vLLM no soporta la salida adaptativa: en ese backend se ejecutan siempre los 4 pasos recurrentes, con el coste asociado.
- El repositorio de Hugging Face aparece bajo la organizacion ITLL con 0 descargas y 0 likes, mientras que la model card referencia ByteDance/Ouro-1.4B-Thinking; conviene verificar la procedencia y autenticidad de los pesos antes de usarlos.
- No se publican versiones cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con herramientas de cuantizacion estandar.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Ouro-1.4B-Thinking
- Paper (arXiv): https://huggingface.co/papers/2510.25741
- Paper (arXiv preprint): https://arxiv.org/abs/2510.25741
- Codigo: https://github.com/Ouro-LLM/Ouro
- Pagina del proyecto: https://ouro-llm.github.io
- Parche de KV cache: https://github.com/Antizana/ouro-cache-fix
