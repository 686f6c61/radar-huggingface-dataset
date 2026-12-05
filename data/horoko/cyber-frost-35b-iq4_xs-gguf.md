# Horoko/Cyber-Frost-35B-IQ4_XS-GGUF

## Resumen

Cyber-Frost-35B-IQ4_XS-GGUF es una cuantización de precisión mixta en formato GGUF del modelo Blackfrost-AI/Cyber-Frost-35B, un modelo de arquitectura MoE (mezcla de expertos) con 35.896.231.808 parámetros totales. La cuantización la publica el usuario Horoko bajo licencia Apache 2.0, y está pensada para su ejecución en llama.cpp con aceleración CUDA y para el motor Strata.

El modelo base pertenece a la familia Qwen4-35B-A3B, según los tags y la receta de cuantización, que reutiliza la imatrix y los tipos de tensor del modelo Unsloth UD-IQ4_XS para Qwen4-35B-A3B. La arquitectura incorpora elementos poco habituales en un transformer clásico: bloques SSM (ssm_out, ssm_beta_alpha), un bloque MTP en el propio fichero (blk.40), módulos hc_ (down_inject, up, down) y un indexer con proyecciones en bf16, además de una tabla n-gram PLE de 20B que se distribuye como fichero separado.

La relevancia de esta ficha es práctica: permite ejecutar un modelo de 35B con ventana de contexto de hasta 131.072 tokens en llama.cpp (y hasta 1M en Strata) con un fichero de 21,4 GB, combinando cuantización IQ4_XS en los expertos con q8_0 en atención y q5_K/q6_K en capas seleccionadas para preservar calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con componentes SSM, bloque MTP y tabla n-gram PLE (familia Qwen4-35B-A3B) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens en llama.cpp; 1M tokens en Strata |
| Tipos de cuantizacion | IQ4_XS con tipos mixtos (q5_K, q6_K, q8_0, bf16 en capas concretas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (21,4 GB); ficheros auxiliares engram Q8_0, mmproj F16 y MTP Q8_0 |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35.896.231.808 parámetros perteneciente a la familia Qwen4-35B-A3B, según los tags y la receta de cuantización. La receta revela una arquitectura híbrida: además de las proyecciones de atención habituales (attn_q, attn_k, attn_v, attn_output, attn_qkv_gate) y de los expertos de la FFN (ffn_gate_exps, ffn_up_exps, ffn_down_exps), incorpora módulos SSM (ssm_out, ssm_beta_alpha), capas hc_ (hc_attn_down_inject, hc_ffn_down_inject, hc_attn_up, hc_ffn_up) y un indexer con proyecciones q y k en bf16. El fichero incluye el tronco y un bloque MTP interno (blk.40) para decodificación especulativa, pero no la tabla n-gram PLE de 20B, que se distribuye aparte.

El proceso de cuantización parte del checkpoint BF16 y usa llama.cpp b12973: `convert_hf_to_gguf.py --outtype bf16 --no-ple` y `llama-quantize` con la imatrix de Unsloth para Qwen4-35B-A3B y una plantilla de tipos de tensor. Los expertos ffn_gate_exps y ffn_up_exps quedan en IQ4_XS, ffn_down_exps en q4_K salvo las capas 8-33 que suben a q5_K, las proyecciones de atención y las capas hc_/ssm en q8_0, y el bloque blk.40 en q5_K. La tabla PLE, el mmproj y el sidecar MTP se toman del repositorio de Unsloth. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional, según el tag `conversational` del repositorio.
- Razonamiento multi-paso y decodificación especulativa mediante el bloque MTP incluido en el fichero y el sidecar MTP Q8_0.
- Procesamiento multimodal potencial a través del mmproj F16 incluido, aunque la model card no detalla qué modalidades cubre.
- Recuperación léxica asistida por la tabla n-gram PLE de 20B (fichero engram separado), que actúa como memoria de n-gramas externa.
- Contexto largo: hasta 131.072 tokens en llama.cpp y hasta 1M tokens en el motor Strata.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con 131.072 tokens de ventana en llama.cpp, el modelo puede mantener conversaciones multi-turno con documentos extensos adjuntos sin truncar el historial.
- Análisis de documentación técnica: la ventana de 1M tokens en Strata permite procesar repositorios completos o manuales extensos en una sola pasada.
- Generación asistida con memoria de n-gramas: la tabla PLE de 20B mejora la coherencia en dominios con vocabulario repetitivo (código, logs, documentación estructurada) al recuperar secuencias frecuentes.
- Despliegue en hardware de consumo: el fichero de 21,4 GB con IQ4_XS permite ejecutar un modelo de 35B en GPUs con 24 GB de VRAM mediante offload parcial de capas a CPU.
- Prototipado de agentes con decodificación especulativa: el bloque MTP interno y el sidecar MTP Q8_0 habilitan decodificación especulativa para reducir latencia en pipelines interactivos.
- Investigación sobre arquitecturas híbridas: los componentes SSM, hc_ e indexer hacen de este modelo un banco de pruebas para estudiar el comportamiento de arquitecturas no estándar bajo cuantización agresiva.
- Servicio de inferencia local con llama-server: la receta de ejecución documentada (CUDA, flash attention, caché KV en q8_0) permite levantar un endpoint compatible con la API de OpenAI en una sola máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 21,4 GB; con caché KV en q8_0 y contexto de 131.072 tokens, la VRAM adicional puede ser considerable y requerirá offload parcial a CPU en GPUs de 24 GB.
- GPU recomendadas: A100 80 GB o H100 para carga completa en GPU con contexto largo; RTX 4090 (24 GB) para carga parcial con `-ot per_layer_token_embd=CPU` y offload de capas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y GPUs de 32 GB o más con mayor margen; en 16 GB requerirá offload sustancial a CPU.
- Opciones de despliegue: llama.cpp (b12973 o superior, con CUDA) mediante `llama-server`, y el motor Strata con el drafter DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`).
- Flags relevantes de llama-server: `--ple` para la tabla engram, `--mmproj` con `--no-mmproj-offload`, `-c 131072`, `-fa on`, `-ctk q8_0 -ctv q8_0`, `--load-mode mmap`, `--lazy-mode on`, `-ot per_layer_token_embd=CPU`.
- Parámetros de muestreo recomendados: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-IQ4_XS (este) | 35,9B | 131.072 en llama.cpp; 1M en Strata | GGUF IQ4_XS mixto | Apache 2.0 | Incluye MTP y requiere tabla PLE externa |
| Qwen4-35B-A3B (Unsloth GGUF) | 35B (A3B) | no disponible | GGUF UD-IQ4_XS | no disponible | Origen de la imatrix, mmproj y MTP; mismo tronco arquitectónico |
| Blackfrost-AI/Cyber-Frost-35B | 35,9B | no disponible | BF16 (safetensors) | Apache 2.0 | Modelo base sin cuantizar; requiere mucha más VRAM |

## Limitaciones y advertencias

- El fichero no incluye la tabla n-gram PLE de 20B; sin el fichero engram Q8_0 externo, el modelo no funciona según la receta documentada.
- La cuantización IQ4_XS degrada la precisión respecto al BF16 original, especialmente en los expertos de la FFN; las capas 8-33 se suben a q5_K precisamente para mitigarlo, pero no lo eliminan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del comportamiento del modelo.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación; se debe asumir riesgo de alucinación propio de los modelos generativos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los ficheros auxiliares (engram, mmproj, MTP) provienen de otros repositorios y conviene verificar sus condiciones por separado.
- El contexto de 1M tokens solo está disponible con el motor Strata, no con llama.cpp; en llama.cpp el límite práctico es 131.072 tokens.
- La receta de ejecución depende de una versión concreta de llama.cpp (b12973) y de flags específicos (`--ple`, `--no-mmproj-offload`, `-ot per_layer_token_embd=CPU`); versiones distintas pueden requerir ajustes.
- Los componentes SSM, hc_ e indexer son poco comunes y pueden no estar soportados por todos los runtimes de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Horoko/Cyber-Frost-35B-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Repositorio Unsloth de referencia (imatrix, mmproj, MTP, engram): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Strata: https://github.com/Niko1221/Strata
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
