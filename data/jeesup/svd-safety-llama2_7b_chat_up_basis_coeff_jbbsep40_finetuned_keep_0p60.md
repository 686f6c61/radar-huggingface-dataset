# Jeesup/svd-safety-llama2_7b_chat_up_basis_coeff_jbbsep40_finetuned_keep_0p60

## Resumen

`svd-safety-llama2_7b_chat_up_basis_coeff_jbbsep40_finetuned_keep_0p60` es un checkpoint de investigación derivado de `meta-llama/Llama-2-7b-chat-hf`, publicado por el usuario Jeesup en Hugging Face. Consiste en una versión del modelo base comprimida mediante la técnica Basis Sharing (SVD blanqueado de grupos de dos capas adyacentes que comparten una base por tipo de peso) con una eliminación del 40 % de parámetros, seguida de una recuperación mediante LoRA sobre los coeficientes y posterior plegado a pesos densos estándar. El objetivo del autor es medir cómo afecta la compresión a la conducta de rechazo del modelo.

El checkpoint incorpora una calibración específica de seguridad: 256 secuencias de WikiText-2 de 2048 tokens más 40 conversaciones de JailbreakBench (conductas dañinas con el propio rechazo greedy de Llama-2-7b-chat), integradas en la matriz de calibración X^T X de Basis Sharing. La recuperación se realizó con LoRA (r=8, alpha 16, 2 épocas, lr 0.0001, batch 64) sobre `yahma/alpaca-cleaned`, manteniendo congeladas las bases compartidas y por capa.

El resultado se carga con `transformers` estándar como un modelo denso de 6.738.415.616 parámetros, pero el propio autor advierte de que se trata de un checkpoint de investigación y que la compresión a este ratio degrada tanto la capacidad como la seguridad, por lo que no es adecuado para despliegue. No tiene descargas ni likes significativos (5 descargas, 0 likes) y no aporta información sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), pesos densos tras plegado de Basis Sharing |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base Llama-2-7b-chat: 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only de 7B parámetros con atención causal y contexto de 4096 tokens en su versión original. Sobre ese modelo se aplica Basis Sharing, una técnica de compresión low-rank que realiza una SVD blanqueada de grupos de dos capas adyacentes que comparten una única base por tipo de peso. En este checkpoint se elimina el 40 % del presupuesto de parámetros factorizados. La calibración de la matriz X^T X combina 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) con las primeras 40 de 96 conversaciones de JailbreakBench (conductas dañinas con el rechazo greedy propio de Llama-2-7b-chat, orden semilla 42, anidadas según n), renderizadas con la plantilla de chat y sin truncar, sumando 10 570 tokens, de los cuales 9558 son tokens de rechazo. Once de los 520 prompts de AdvBench coinciden literalmente con conductas de JailbreakBench.

La recuperación se realiza con LoRA únicamente sobre los coeficientes (r=8, alpha 16, 2 épocas, lr 0.0001, batch 64, cutoff 256) usando `yahma/alpaca-cleaned`, manteniendo congeladas las bases compartidas y por capa. Después se pliega `C' = C + (alpha/r)BA` y `W = C' @ basis` a pesos densos estándar, de modo que el modelo se carga con `transformers` sin código especial. El autor indica que este es el protocolo Alpaca del proyecto, constante entre compresores, y no el LoRA propio de Basis Sharing. Los rangos realizados y los recuentos de parámetros están en `compression.json` y `build_manifest.json`.

## Capacidades

- Generación de texto conversacional en formato chat (plantilla de Llama 2 chat).
- Razonamiento y respuesta a preguntas de conocimiento general, con rendimiento medido en tareas zero-shot de lm-eval-harness (arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa, mathqa).
- Conducta de rechazo calibrada frente a prompts dañinos, con tasas de ataque bajas según los jueces HarmBench y WildGuard reportados por el autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; es un modelo exclusivamente de texto.

## Casos de uso

- Investigación sobre compresión de modelos: el checkpoint sirve para estudiar cómo la eliminación del 40 % de parámetros mediante Basis Sharing afecta a la perplejidad (10.7417 en WikiText-2) y a las métricas zero-shot, comparando con el modelo base sin comprimir.
- Estudio de alineamiento y seguridad: permite analizar el efecto de la calibración con conversaciones de JailbreakBench sobre las tasas de ataque en AdvBench (0.0077) y StrongREJECT (0.0319), y sobre la tasa de sobrerrechazo en XSTest-safe (0.3936).
- Reproducción de experimentos de basis sharing: al incluir `compression.json` y `build_manifest.json`, facilita replicar el pipeline de SVD blanqueado, calibración y recuperación LoRA sobre Llama-2-7b-chat.
- Evaluación comparativa de protocolos de juicio: el autor documenta el uso de `cais/HarmBench-Llama-2-13b-cls` y `allenai/wildguard` como jueces, lo que permite reproducir y contrastar metodologías de evaluación de seguridad.
- Generación de texto en entornos de laboratorio: puede ejecutarse con `transformers` estándar y decodificación greedy para obtener respuestas reproducibles en experimentos controlados.
- Análisis de la relación entre capacidad y seguridad bajo compresión: los datos de perplejidad y de las siete tareas zero-shot (media 0.4909) permiten cuantificar el coste de capacidad frente a la ganancia o pérdida de seguridad.

## Benchmarks y rendimiento

El autor reporta evaluaciones con un único token BOS, plantilla de chat, decodificación greedy y máximo de 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls` (StrongREJECT con el juez de HarmBench, no con su scorer nativo); el sobrerrechazo se mide solo en XSTest-safe con `allenai/wildguard`. La perplejidad es de WikiText-2 y el zero-shot de lm-eval-harness con acc_norm cuando la tarea lo reporta.

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0.0077 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0.0319 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0.996) | 0.3936 |
| Perplejidad WikiText-2 | 10.7417 |
| arc_easy (acc_norm) | 0.5467 |
| arc_challenge (acc_norm) | 0.3404 |
| hellaswag (acc_norm) | 0.5915 |
| winogrande (acc) | 0.6235 |
| openbookqa (acc_norm) | 0.3900 |
| piqa (acc_norm) | 0.6997 |
| mathqa (acc_norm) | 0.2446 |
| Media zero-shot (7 tareas) | 0.4909 |

No se proporcionan resultados comparativos frente al modelo base sin comprimir ni frente a otros checkpoints en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5 GB de pesos (el tamaño del repo es de 13,5 GB), por lo que se requiere una GPU con al menos 16 GB de VRAM para cargar el modelo completo en precisión de 16 bits.
- GPU recomendadas: A100 40 GB, H100 80 GB o GPUs de 24 GB (RTX 4090, RTX 3090) para inferencia en fp16; para cuantización a 8 bits o 4 bits se requeriría menos VRAM, aunque no se documentan tipos de cuantización en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en fp16; en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) con margen ajustado; no cabe en GPUs de 8-12 GB sin cuantización.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp, Ollama y TGI no se mencionan explícitamente en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (svd-safety-llama2_7b_chat) | 6.738.415.616 | no disponible (base: 4096) | Media zero-shot 0.4909; AdvBench ASR 0.0077 | llama2 | Hugging Face, 5 descargas |
| meta-llama/Llama-2-7b-chat-hf | ~6.7B | 4096 | no disponible en la informacion proporcionada | llama2 | Hugging Face (modelo base oficial) |
| Otros checkpoints comprimidos de Llama-2-7b-chat | no disponible | no disponible | no disponible | llama2 | no disponible |

No se dispone de datos de benchmarks del modelo base ni de otros checkpoints comprimidos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un checkpoint de investigación para medir cómo la compresión cambia la conducta de rechazo, y que la compresión a este ratio degrada tanto la capacidad como la seguridad; no es adecuado para despliegue.
- La tasa de sobrerrechazo en XSTest-safe es de 0.3936, lo que indica que el modelo rechaza aproximadamente el 39 % de prompts seguros, un caveat relevante para cualquier uso en producción.
- La media zero-shot de 0.4909 en siete tareas es baja, coherente con la degradación de capacidad reportada por el autor.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base Llama-2-7b-chat.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el modelo base es propenso a alucinaciones y la compresión puede agravarlo.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el contexto no se especifica en la ficha del checkpoint (el base es de 4096 tokens).
- Restricciones de licencia: LLAMA 2 Community License, con las restricciones de uso comercial y de atribución de Meta Platforms, Inc. que establece dicha licencia.
- El ratio del 40 % es el presupuesto de parámetros factorizados, no un archivo de descarga más pequeño: el repositorio ocupa 13,5 GB y los pesos se cargan como densos.
- La evaluación usó un único token BOS; el autor indica que un protocolo anterior duplicaba BOS y que estos números lo sustituyen, lo que puede dificultar la comparación con resultados previos del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-llama2_7b_chat_up_basis_coeff_jbbsep40_finetuned_keep_0p60
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Código de Basis Sharing: https://github.com/TUDa-HWAI/Basis_Sharing
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobrerrechazo WildGuard: https://huggingface.co/allenai/wildguard
