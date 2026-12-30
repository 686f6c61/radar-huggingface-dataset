# BlivionIaG/Qwen4-35B-A3B-HI2-v7-3.75bpw

## Resumen

Qwen4-35B-A3B-HI2-v7-3.75bpw es una cuantizacion de 3,75 bits por peso (bpw) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario BlivionIaG mediante su herramienta hi2 (version 7.0). Se trata de un checkpoint MoE (mixture-of-experts) con torre de vision y cabeza MTP (multi-token prediction) que conserva los tensores sensibles en BF16 y comprime el resto mediante una mezcla de codecs de reticulado mixto y QAD (quantization-aware distillation) por capas.

El modelo base Qwen4-35B-A3B es un MoE multimodal con 35.000 millones de parametros totales, de los cuales 3.000 millones estan activos por token (A3B), segun la nomenclatura del propio identificador. La cuantizacion reduce el checkpoint de 105,84 GiB en safetensors BF16 a 39,002 GiB, lo que permite desplegarlo en hardware con mucha menos VRAM que el original manteniendo una divergencia de logits baja respecto al profesor BF16.

Es relevante ahora porque demuestra que es posible comprimir un MoE multimodal de gran tamano por debajo de 4 bits por peso con perdida minima de calidad (ratio de perplejidad 0,995-0,997 frente al BF16), lo que abre la puerta a ejecutar modelos de esta categoria en GPU de consumo o en nodos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con torre de vision y cabeza MTP; incluye capas GDN y QSA segun la model card |
| Parametros totales | 35B segun el identificador del modelo; la model card no desglosa el recuento (el safetensors del modelo base ocupa 113.646.722.552 bytes) |
| Parametros activos | 3B segun el identificador (A3B); no disponible desglose oficial |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta a 3,75 bpw promedio: codecs u24_p3sum (k=3,25/3,5/3,75), u24_tri_f2 (k=4,25/4), plain8; tablas int8row; BF16 en capas sensibles, torre de vision y cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (44 shards, 94.177 tensores indexados; 36,571 GiB texto + 0,832 GiB vision + 1,599 GiB MTP) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de tipo qwen4_moe con 40 capas y 256 expertos enrutados por capa, de los cuales 8 estan activos por token. La model card menciona modulos GDN (in_proj_qkv, in_proj_z, out_proj), atencion QSA (q, k, v, o), expertos compartidos (gate, up, down), router, hyper-connection mixers, PLE (n-gram embeddings) y una torre de vision BF16 de 851,80 MiB, ademas de una cabeza MTP de 1.637,70 MiB para decodificacion especulativa.

La cuantizacion HI2 v7.0 aplica transformadas FWHT-128 en la entrada, rotaciones de salida (rot_out = 1 en w13, rot_out = 128 con outer_svh en w2), tiles 16x16 input_major y activaciones pertok_sym_int8. Los 20.480 tensores lineales MoE se codifican con una mezcla de codecs u24 (36,71% k3p25, 24,81% k4p25_d1, 12,44% k4_d2, 11,17% k3p75, 9,86% k3p5) y 5,00% plain8; se aplica eliminacion de outliers Tier-1 (K_out = 4) en los 10.240 tensores w13. Las tablas de embeddings y los 128 shards PLE usan int8 por fila (19,846 GiB). La calibracion empleo 1.048.576 tokens de entrenamiento y 16.384 de evaluacion reales en 15 categorias, con QAD por capas (200 pasos, batch 4, seq_len 2048), aceptando 38 de 40 capas (reduccion media de val-MSE del 8,78%) y manteniendo L30 y L31 en PTQ.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Procesamiento multimodal image-text-to-text mediante la torre de vision conservada en BF16.
- Razonamiento y codigo agente: la model card evalua dominios especificos de chat_reasoning, agentic_coding, tool_use y deep_research.
- Decodificacion especulativa mediante la cabeza MTP preservada.
- Soporte de tool calling y uso en agentes segun las categorias de evaluacion del autor.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo acepta imagenes y texto y mantiene conversaciones multi-turno; al conservar la torre de vision en BF16, la interpretacion de imagenes no sufre la cuantizacion de 3,75 bits.
- Agente de codigo con uso de herramientas: la evaluacion propia del autor muestra un dominio agentic_coding con PPL ratio 0,994 y 95,3% de exactitud esperada, por lo que es adecuado para pipelines de generacion y revision de codigo con llamadas a funciones.
- Automatizacion de flujos con tool calling: la cabeza MTP y el formato conversacional permiten encadenar llamadas a herramientas en tareas multi-paso.
- Investigacion profunda y sintesis documental: el dominio deep_research obtiene PPL ratio 0,980 frente al BF16, por lo que el modelo puede usarse para resumir y sintetizar documentos largos.
- Despliegue en servidores vLLM: el checkpoint esta publicado para la libreria vLLM con safetensors, por lo que puede servirse como endpoint HTTP con batching continuo en infraestructura con VRAM limitada.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden reproducir la comparativa KLD, JSD y exactitud esperada frente al profesor BF16 usando los datos publicados para validar codecs de 3,75 bpw en MoE.

## Benchmarks y rendimiento

Evaluacion sobre las mismas 18 ventanas congeladas de 2.048 tokens (36.846 tokens predichos) contra el profesor BF16 de transformers 5.27.1 (PPL 3,8676).

| Checkpoint | Motor | GiB texto | KLD medio | JSD | Top-1 dis | Top-5 agree | ExpAcc | PPL (ratio) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| HI2 v7.0 3.75bpw | PyTorch W-only | 36,57 | 0,045067 | 0,009837 | 7,184% | 99,682% | 93,483% | 3,8505 (0,99556) |
| HI2 v7.0 3.75bpw | PyTorch W+A8 | 36,57 | 0,046788 | 0,010086 | 7,366% | 99,737% | 93,407% | 3,8576 (0,99741) |
| HI2 v7.0 3.75bpw | hix2 Metal 4 | 36,57 | 0,049260 | 0,010581 | 7,656% | 99,688% | 93,239% | 3,8411 (0,99315) |
| FITQ 2.0 3.75 | hix2 TP=2 | 54,62 | 0,045207 | 0,010151 | 7,466% | 99,701% | 93,397% | 3,7747 (0,97597) |
| HI2 v6.0 4bpw + QAD | PyTorch ref | 39,72 | 0,035941 | 0,007883 | 6,153% | 99,753% | 94,380% | 3,8400 (0,99115) |
| HI2 v6.0 4bpw + QAD | hix2 TP=2 | 39,72 | 0,043172 | 0,009399 | 6,986% | 99,723% | 93,736% | 3,8207 (0,98787) |
| UD-IQ4_NL | libllama.so | 40,37 | 0,032699 | 0,007581 | 6,443% | 99,813% | 94,403% | 3,8629 (0,99877) |
| UD-Q4_K_XL | llama.cpp ref | 43,28 | 0,028380 | 0,006433 | 5,892% | 99,832% | 94,852% | 3,8672 (0,99819) |

Desglose por dominio con hix2 Metal 4 (6.141 tokens por dominio):

| Dominio | BF16 PPL | Candidato PPL | PPL ratio | KLD medio | Top-1 dis | ExpAcc |
|---|---:|---:|---:|---:|---:|---:|
| wikitext2 | 7,4833 | 7,4789 | 0,99942 | 0,078408 | 11,383% | 90,448% |
| chat_reasoning | 3,8800 | 3,8491 | 0,99201 | 0,026716 | 6,514% | 94,188% |
| agentic_coding | 2,0731 | 2,0609 | 0,99410 | 0,060992 | 4,739% | 95,304% |
| tool_use | 3,1353 | 3,1473 | 1,00384 | 0,029038 | 5,976% | 94,678% |
| deep_research | 4,5685 | 4,4771 | 0,97998 | 0,068099 | no disponible | no disponible |

## Requisitos de hardware

- Checkpoint completo: 81,4 GB de repositorio; 39,002 GiB en disco (36,571 GiB texto, 0,832 GiB vision, 1,599 GiB MTP). Con margen para KV cache y activaciones, se recomienda un nodo con al menos 80 GB de VRAM o memoria unificada.
- GPU de centro de datos: A100 80 GB o H100 80 GB pueden alojar el modelo; con tensor parallelism TP=2 en GPUs de 48 GB se cubre el peso y parte del KV cache.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB al ritmo de 3,75 bpw sobre 35B totales; requeriria offload de CPU o un motor especializado con gestion de memoria por capas.
- Despliegue: la libreria declarada es vLLM (safetensors); el autor usa los motores hix2 (Metal 4 y TP=2) y referencias PyTorch. No se menciona soporte GGUF ni llama.cpp en esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato/GiB texto | Bits/ peso | KLD medio | PPL ratio | Licencia |
|---|---|---:|---:|---:|---|
| Qwen4-35B-A3B-HI2-v7-3.75bpw | safetensors / 36,57 | 3,75 | 0,045-0,049 | 0,993-0,997 | apache-2.0 |
| FITQ 2.0 3.75 (mismo base) | hix2 TP=2 / 54,62 | 3,75 | 0,045207 | 0,97597 | no disponible |
| HI2 v6.0 4bpw + QAD (mismo base) | 39,72 | 4,0 | 0,0359-0,0432 | 0,988-0,991 | no disponible |
| UD-IQ4_NL (mismo base) | 40,37 | ~4 | 0,032699 | 0,99877 | no disponible |
| UD-Q4_K_XL (mismo base) | 43,28 | ~4 | 0,028380 | 0,99819 | no disponible |

Frente al BF16 del modelo base (105,84 GiB), esta cuantizacion reduce el tamano en disco aproximadamente un 65% manteniendo un ratio de perplejidad cercano a la unidad.

## Limitaciones y advertencias

- El autor advierte que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.
- Los idiomas soportados no se especifican en la model card.
- La calibracion y QAD solo cubren texto real (15 categorias); el impacto de la cuantizacion en la torre de vision no se mide de forma independiente, aunque la torre se preserva en BF16.
- La divergencia de logits es mayor en wikitext2 (KLD medio 0,078, Top-1 dis 11,383%), por lo que tareas de modelado de lenguaje puro pueden degradarse mas que las de chat o codigo.
- El modelo usa codecs propietarios (incluida la libreria hi2); no hay mencion de exportacion a GGUF ni a formatos de llama.cpp, lo que limita las opciones de despliegue a vLLM o a los motores del autor.
- El checkpoint esta orientado a la libreria vLLM y a safetensors; la ejecucion en otros motores puede requerir conversion.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card proporcionada.
- Licencia apache-2.0, que permite uso comercial con las obligaciones estandar de atribucion y aviso.

## Enlaces

- Hugging Face: https://huggingface.co/BlivionIaG/Qwen4-35B-A3B-HI2-v7-3.75bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la herramienta de cuantizacion: https://github.com/BlivionIaG/hi2
- Paper referenciado en las etiquetas: arxiv:2612.00568
