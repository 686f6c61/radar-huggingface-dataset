# internlm/Sage-NCP-Preview-9B-PretrainMerge

## Resumen
Sage-NCP-Preview-9B-PretrainMerge es un checkpoint de 8,90B parametros desarrollado por InternLM (Shanghai AI Laboratory) que combina prediccion del siguiente token con Next Concept Prediction (NCP), una tarea auxiliar de preentrenamiento que predice representaciones a nivel de bloques de cuatro tokens. El modelo se construye promediando con pesos iguales (25% cada uno) cuatro checkpoints del final del preentrenamiento sobre 20 billones de tokens en ingles y chino, incluyendo codigo, documentos cientificos y patentes.

La relevancia de este checkpoint es que sirve como punto de partida para la fase de mid-training de la familia Sage, emparejando los pesos promediados con el estado del optimizador del paso 596.047. Su arquitectura hibrida combina capas Gated DeltaNet (estado lineal) con Multi-head Latent Attention (MLA), lo que reduce el coste de atencion frente a un transformer denso equivalente.

Se distribuye bajo licencia Apache-2.0 en formato safetensors con codigo personalizado (`SageNCPForCausalLM`), y esta pensado para fine-tuning y continuacion del entrenamiento mas que para uso conversacional directo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet + Multi-head Latent Attention (MLA), con modulos token encoder, concept predictor y token decoder (clase `SageNCPForCausalLM`) |
| Parametros totales | 8,90B (8.896.598.298) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales; el repo contiene pesos completos BF16. El checkpoint es compatible con cuantizacion posterior, pero no se indica un formato GGUF o similar en la informacion disponible |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (tamano del repo: 17,8 GB) |

## Arquitectura y entrenamiento
Sage combina next-token prediction con Next Concept Prediction. Cada concepto representa un bloque de cuatro tokens: el encoder promedia los estados ocultos de los tokens 1-4, el predictor estima la representacion del bloque 5-8 y el decoder utiliza esa prediccion para generar esos cuatro tokens uno a uno. El modelo se divide en tres modulos: token encoder (8 capas), concept predictor (16 capas, con 32 codebooks de 128 vectores de 128 dimensiones cada uno, produciendo un vector de concepto de 4.096 dimensiones) y token decoder (8 capas). Cada bloque de cuatro capas contiene tres capas Gated DeltaNet seguidas de una capa MLA (24 cabezas, rank de query 1.536, rank de key/value 512). Las Gated DeltaNet usan 16 cabezas de query/key, 32 cabezas de valor y 128 dimensiones por cabeza. Dimensiones ocultas y feed-forward: 4.096 y 12.288. Encoding posicional RoPE con base 10.000.000 y 248.320 filas de embedding de tokens.

El preentrenamiento se realizo sobre 20 billones de tokens de texto ingles y chino, codigo fuente, documentos cientificos y patentes, con lotes de 4.096 secuencias de 8.192 tokens. Se uso el optimizador Muon para las matrices de proyeccion de atencion y feed-forward, y Adam para los embeddings y la cabeza de salida. La funcion de perdida combina entropia cruzada (next-token), error cuadratico medio (next-concept) y una perdida de cuantizacion vectorial. Este checkpoint promedia los pasos 584.000, 588.000, 592.000 y 596.047 con peso del 25% cada uno. No se documenta RLHF ni DPO; el preentrenamiento es exclusivamente supervisado. El diseno usa conexiones residuales aprendidas que mezclan estados entre capas y transportan informacion del encoder y el predictor al decoder.

## Capacidades
- Generacion de texto autoregresiva con prediccion auxiliar de conceptos a nivel de bloque de cuatro tokens.
- Modelado de lenguaje en ingles y chino, con datos de codigo fuente, documentos cientificos y patentes.
- Base para fine-tuning: checkpoint disenado como punto de partida de mid-training, no alineado para instrucciones ni conversacion directa.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado para este checkpoint concreto (la familia dispone de checkpoints Instruct, Agent y Blender separados).
- Capacidades multimodales (vision, audio): no disponibles.
- Modos especiales (thinking mode, decodificacion especulativa, atencion lineal): dispone de capas lineales de estado (Gated DeltaNet) como parte de la arquitectura, pero no se documentan modos de razonamiento explicito.

## Casos de uso
- Investigacion en arquitecturas hibridas: analisis del enfoque NCP frente a next-token clasico, midiendo el efecto de la prediccion de conceptos en modelos de ~9B.
- Continuacion del preentrenamiento (mid-training): arranque de experimentos de alineacion o de ajuste a dominios nuevos, aprovechando que se publica junto al estado del optimizador del paso 596.047.
- Fine-tuning supervisado en dominio especifico: ajuste sobre corpus tecnico o legal en ingles o chino antes de produccion, dado que el checkpoint base conserva conocimiento de dominio (patentes, ciencia).
- Evaluacion de la estrategia de checkpoint averaging: comparacion del promedio de cuatro checkpoints con el checkpoint final (73,63 frente a 71,92 en C-Eval), como referencia metodologica reproducible.
- Investigacion en eficiencia de atencion: benchmark de latencia y memoria de Gated DeltaNet + MLA frente a transformers densos bajo ventana de 8.192 tokens.
- Bancos de pruebas para el codigo personalizado de Transformers: validacion de `SageNCPForCausalLM` con `trust_remote_code=True` y de despliegue en vLLM o LMDeploy en entornos de investigacion.

## Benchmarks y rendimiento
| Checkpoint | C-Eval accuracy | NQ-Open F1 |
|---|---:|---:|
| Pretrain step 596.047 | 71,92 | 21,62 |
| PretrainMerge | 73,63 | 22,62 |

Condiciones de evaluacion segun la model card: pesos BF16 y cinco ejemplos por prompt en ambas tareas, puntuacion en escala 0-100. C-Eval cubre las 1.346 preguntas de validacion de 52 asignaturas, seleccionando la letra de respuesta mas probable y resolviendo empates por orden de opcion. NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificacion greedy y limite de 256 tokens generados. No constan comparaciones con modelos externos.

## Requisitos de hardware
- VRAM estimada en BF16: ~17,8 GB solo de pesos, mas cache KV y estados recurrentes; en la practica se necesitan 20-24 GB en una GPU con BF16 nativo.
- Cuantizacion: la model card no ofrece pesos cuantizados ni GGUF; las cuantizaciones serian no oficiales y habria que generarlas con herramientas externas, sin garantia de soporte del codigo personalizado.
- GPU recomendadas: L40S, L4 con multi-GPU, A100 40 GB, H100, o una RTX 4090 de 24 GB para inferencia con `device_map` en una sola GPU (la implementacion de referencia espera entradas sin padding y recalcula el prefijo completo en cada paso).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 justo al limite; en tarjetas de 16 GB seria necesario cuantizar, sin soporte oficial documentado.
- Despliegue: la model card incluye instrucciones para Transformers (torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1, fla-core 0.5.1) y secciones tituladas para LMDeploy y vLLM; llama.cpp y Ollama no aparecen documentados.
- Latencia y throughput: no disponibles. La implementacion de referencia dependiente de `transformers` recalcula el prefijo completo en cada paso, lo que penaliza la generacion larga; para produccion seria necesario usar el camino de vLLM o LMDeploy.

## Comparativa con modelos similares
No hay datos de benchmarks de terceros ni de modelos comparables en la informacion proporcionada. La unica comparacion documentada es interna a la familia Sage-NCP-Preview-9B (Base, Instruct, Agent, Blender y checkpoints de preentrenamiento), que comparten arquitectura y difieren en fase de entrenamiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Sage-NCP-Preview-9B-PretrainMerge | 8,90B | 8.192 | Apache-2.0 | Hugging Face (181? no, 161 descargas) |
| Sage-NCP-Preview-9B-Pretrain-step596047 | 8,90B | 8.192 | Apache-2.0 | Hugging Face |
| Sage-NCP-Preview-9B-Base | 8,90B | 8.192 | Apache-2.0 | Hugging Face |
| Sage-NCP-Preview-9B-Instruct | 8,90B | 8.192 | Apache-2.0 | Hugging Face |

No se dispone de comparativa contra modelos de otros laboratorios (Llama, Qwen, Mistral u otros) con datos de esta fuente.

## Limitaciones y advertencias
- Es un checkpoint de preentrenamiento: no esta alineado para seguir instrucciones ni para conversacion; su uso directo produce generacion no guiada.
- Contexto limitado a 8.192 tokens; prompt y completion compartidos en la misma ventana (con `max_new_tokens=24`, el prompt debe quedar en 8.168 tokens o menos).
- Solo ingles y chino; no hay evaluacion publicada de otros idiomas, como el castellan.
- La implementacion de referencia recalcula el prefijo completo en cada paso de decodificacion y exige entradas sin padding, lo que limita el throughput y complica el batching.
- Requiere `trust_remote_code=True` y codigo personalizado (`SageNCPForCausalLM`), por lo que hay que revisar el codigo remoto antes de ejecutarlo en entornos sensibles.
- Riesgo de alucinacion: no documentado en la model card, pero inherente a un modelo de lenguaje de preentrenamiento sin alineacion ni evaluaciones de fidelidad.
- Sesgos conocidos: no documentados; el entrenamiento usa corpus web, de ciencia y de patentes en ingles y chino, sin filtrado descrito.
- Licencia Apache-2.0 con permisividad comercial, aunque la model card no Furman? no consta ninguna clausula adicional (condiciones de uso, registro) en la informacion disponible.
- Dependencias rigidas: versiones especificas de torch, transformers, accelerate y fla-core; actualizar versiones puede romper la carga del modelo.
- La cuantizacion no esta oficialmente soportada; convertirlo a GGUF o cuantizar en 8/4 bits podria degradar el comportamiento del predictor de conceptos.
- Descargas muy bajas (161) y cero likes en el Hub: el modelo lleva publicado desde el 22 de diciembre de 2026 y la comunidad aun no lo ha validado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Checkpoint Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Checkpoint Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Checkpoint Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Checkpoint Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Checkpoint de preentrenamiento paso 596.047: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step596047
- Checkpoint de mid-training: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Midtrain
- Coleccion completa Sage-NCP-Preview-9B: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Articulo (arXiv 2609.10715): https://arxiv.org/abs/2609.10715
- Requisitos de dependencias: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge/blob/main/requirements.txt
