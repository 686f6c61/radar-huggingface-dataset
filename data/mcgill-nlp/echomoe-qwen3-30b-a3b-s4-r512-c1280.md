# McGill-NLP/EchoMoE-Qwen3-30B-A3B-s4-r512-c1280

## Resumen

EchoMoE-Qwen3-30B-A3B-s4-r512-c1280 es un checkpoint de investigación desarrollado por McGill-NLP que aplica la técnica EchoMoE sobre el modelo Qwen3-30B-A3B. EchoMoE es un método de retroadaptación (retrofit) que modifica un modelo de mezcla de expertos (MoE) ya preentrenado para que, bajo paralelismo de expertos (expert parallelism), los estados ocultos que se comunican entre nodos se transmitan de forma comprimida en lugar de completos. En concreto, cada estado oculto se envía como una diferencia comprimida respecto a un estado de referencia que se refresca cada pocos layers.

El checkpoint concreto emplea una referencia cada 4 layers (12 de 48), un código de dispatch de 512 dimensiones y un código de combine de 1280 dimensiones. Según la model card, esta configuración reduce un 46 % los bytes intercambiados entre nodos y mejora el throughput un 11,5 % con expert parallel 32 sobre 4 nodos, a cambio de una pérdida media de 2,0 puntos sobre 18 benchmarks respecto al modelo profesor sin comprimir.

El modelo es relevante para equipos que sirven modelos MoE de gran tamaño en clústeres multinodo, donde el cuello de botella es la comunicación entre nodos y no el cómputo. Está publicado con licencia Apache 2.0 y pesos en safetensors, con código remoto para transformers y un plugin para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) con retrofit EchoMoE; 48 layers, 128 expertos con 8 activos, hidden size 2.048 |
| Parametros totales | 30.695.774.208 (30,7 B) |
| Parametros activos | 8 de 128 expertos por token (no se indica el recuento exacto de parametros activos) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bf16 (pesos publicados); la model card menciona además envío de dispatch y combine en FP8 en el runtime, no cuantización del checkpoint |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 61,4 GB), con código remoto para transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B-Base, un transformer MoE de 48 layers con 128 expertos (8 activos por token) y tamaño oculto de 2.048. Sobre esa base, McGill-NLP entrenó primero un profesor (Qwen3-30B-A3B-SFT-EchoMoE-teacher) mediante fine-tuning supervisado con datos de instrucciones de allenai/Dolci-Instruct-SFT. El checkpoint EchoMoE se obtiene por destilación desde ese profesor sobre 4.300 millones de tokens, entrenando todos los pesos.

La innovación central es la compresión de la comunicación bajo expert parallelism: en lugar de enviar cada estado oculto completo entre nodos, se envía una diferencia comprimida respecto a un estado de referencia que se refresca cada 4 layers. El dispatch usa un código de 512 dimensiones y el combine uno de 1280 dimensiones. La model card no detalla si hubo RLHF o DPO adicionales; el pipeline descrito es SFT más destilación. El modelo se carga en transformers 5.8.1 mediante código remoto, y la evaluación de precisión se realizó con vLLM 0.21 con el plugin EchoMoE.

## Capacidades

- Generación de texto conversacional en inglés, con ajuste a formato chat mediante plantilla de Qwen3.
- Razonamiento y conocimiento general: evaluado en el bloque de conocimiento y razonamiento (media del 75,3 % en 18 benchmarks).
- Matemáticas: evaluado en el bloque de matemáticas (media del 49,3 %).
- Generación de código: evaluado en el bloque de código (media del 56,8 %).
- Seguimiento de instrucciones: evaluado en el bloque correspondiente (media del 53,7 %).
- Modo de generación no-thinking como configuración recomendada para chat (temperatura 0,7, top_p 0,8, top_k 20, presence penalty 1,5 en vLLM); la model card no confirma soporte de modo thinking explícito.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Servicio de inferencia MoE multinodo: desplegar el modelo con expert parallel 32 sobre 4 nodos de 8 H100 para reducir un 46 % los bytes de comunicación entre nodos y ganar hasta un 11,5 % de throughput en cargas de 4.096 tokens de entrada y 256 de salida.
- Entornos con red lenta entre nodos: la model card reporta ganancias de hasta el 69 % (BF16) y el 106,1 % (FP8) sobre TCP, por lo que el modelo es adecuado cuando el enlace es el cuello de botella y no la GPU.
- Investigación en sistemas distribuidos: servir como referencia reproducible para comparar estrategias de compresión de comunicación en MoE frente al profesor sin comprimir.
- Chat conversacional en inglés: usar la plantilla de chat de Qwen3 con los parámetros de generación recomendados para asistentes de texto con contexto de hasta 32.768 tokens.
- Evaluación de precisión bajo compresión: medir la degradación de 2,0 puntos medios frente al profesor en 18 benchmarks para decidir si la ganancia de throughput compensa en un caso concreto.
- Prototipado en una sola GPU: cargar los pesos bf16 en una GPU de 80 GB con transformers y código remoto para validar respuestas antes de montar el despliegue multinodo con vLLM.
- Fine-tuning posterior: al estar bajo Apache 2.0 y con todos los pesos entrenados, sirve como punto de partida para adaptaciones de dominio que toleren la pérdida de precisión respecto al profesor.

## Benchmarks y rendimiento

Precisión media (%) sobre 18 benchmarks por dominio, con la variación respecto al profesor entre paréntesis:

| Dominio | Profesor | EchoMoE | EchoMoE + FP8 |
|---|---|---|---|
| Conocimiento y razonamiento | 77,6 | 75,3 (−2,3) | 75,1 (−2,5) |
| Matemáticas | 50,7 | 49,3 (−1,4) | 49,4 (−1,3) |
| Código | 59,2 | 56,8 (−2,4) | 56,8 (−2,4) |
| Seguimiento de instrucciones | 55,6 | 53,7 (−1,9) | 54,4 (−1,2) |
| Media | 66,9 | 64,9 (−2,0) | 64,9 (−2,0) |

Throughput: ganancia sobre el profesor sin comprimir, ambos servidos con vLLM 0.29 y DeepEP, expert parallel 32 sobre 4 nodos de 8 H100, con asignación equilibrada de expertos:

| Carga (entrada → salida) | Red | Peticiones por GPU | Ganancia BF16 | Ganancia FP8 |
|---|---|---|---|---|
| 128 → 1.024 | RDMA | 512 | +2,0 % | +5,8 % |
| 1.024 → 128 | RDMA | 512 | +12,6 % | +2,2 % |
| 4.096 → 256 | RDMA | 128 | +11,5 % | +1,8 % |
| 16.384 → 512 | RDMA | 32 | +7,0 % | +0,4 % |
| 4.096 → 256 | RDMA, enlace 2× más lento | 128 | +11,7 % | +4,1 % |
| 4.096 → 256 | RDMA, enlace 2,5× más lento | 128 | +24,5 % | +13,6 % |
| 4.096 → 256 | TCP | 8 | +69,0 % | +106,1 % |

La ganancia se reduce con lotes pequeños, hasta −7,1 % en la carga 128 → 1.024 con 16 peticiones por GPU. Los resultados por benchmark individual no se detallan en la información disponible; el README del repositorio lista los benchmarks empleados.

## Requisitos de hardware

- Inferencia en bf16: los pesos bf16 caben en una sola GPU de 80 GB (A100 80 GB, H100 80 GB) según la model card.
- Despliegue multinodo: la configuración de referencia usa expert parallel 32 sobre 4 nodos de 8 H100 con RDMA y DeepEP.
- Despliegue en una sola GPU con transformers 5.8.1 y código remoto, en PyTorch plano sin expert parallelism.
- Despliegue con vLLM 0.21 y el plugin EchoMoE; el comando de la model card usa data-parallel-size 8, expert-parallel, all2all-backend allgather_reducescatter, attention-backend FLASHINFER y max-num-seqs 256 para limitar el tiempo de arranque (la captura de CUDA graphs crece con las secuencias concurrentes).
- No se documenta compatibilidad con llama.cpp, Ollama, TGI ni cuantizaciones GGUF/AWQ/GPTQ en la información disponible.
- Throughput: ganancia de hasta el 11,5 % en RDMA y del 69 % en TCP frente al profesor; no se publican valores absolutos de tokens por segundo ni latencias.
- VRAM estimada para cuantizaciones de 4 u 8 bits: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| EchoMoE-Qwen3-30B-A3B-s4-r512-c1280 | 30,7 B | 8 de 128 expertos | 32.768 | Apache 2.0 | Comunicación comprimida; −2,0 puntos medios frente a su profesor |
| Qwen3-30B-A3B-SFT-EchoMoE-teacher | 30,7 B (misma base) | 8 de 128 expertos | 32.768 (según base) | Apache 2.0 | Profesor sin compresión; referencia de precisión y throughput |
| Qwen3-30B-A3B-Base | 30,7 B | 8 de 128 expertos | no disponible en la información | Apache 2.0 | Modelo base sin SFT; punto de partida del profesor |

No se dispone en la información proporcionada de comparaciones con otros modelos de la misma categoría ajenos a la familia Qwen3-30B-A3B.

## Limitaciones y advertencias

- Pérdida de precisión de 2,0 puntos medios sobre 18 benchmarks respecto al profesor, con caídas de hasta 2,4 puntos en código y 2,3 en conocimiento y razonamiento.
- La ganancia de throughput depende de la carga y de la red: se vuelve negativa (−7,1 %) en lotes pequeños con 16 peticiones por GPU y es mínima con FP8 en algunas cargas (+0,4 %).
- Solo se declara soporte de inglés; no se documentan capacidades multilingües.
- No se documentan mitigaciones de sesgo, filtros de seguridad ni evaluaciones de alucinación en la información disponible.
- Requiere código remoto (trust_remote_code) en transformers y un plugin específico en vLLM; no es un checkpoint estándar de la librería.
- El arranque en vLLM puede superar el tiempo de espera por defecto del servidor de API si no se limita max-num-seqs.
- Modelo orientado a investigación en sistemas distribuidos; la model card no ofrece garantías de calidad para producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento (Dolci-Instruct-SFT y dolma3_dolmino_mix-10B-1025) antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/McGill-NLP/EchoMoE-Qwen3-30B-A3B-s4-r512-c1280
- Paper: https://arxiv.org/abs/2611.22215
- Código: https://github.com/McGill-NLP/EchoMoE
- Página del proyecto: https://mcgill-nlp.github.io/EchoMoE/
- Colección de modelos EchoMoE: https://huggingface.co/collections/McGill-NLP/echomoe-6afcbfa10b38185f87cbd0ac
- Modelo profesor: https://huggingface.co/McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Resultados de throughput: https://github.com/McGill-NLP/EchoMoE/blob/main/results/throughput/throughput.csv
