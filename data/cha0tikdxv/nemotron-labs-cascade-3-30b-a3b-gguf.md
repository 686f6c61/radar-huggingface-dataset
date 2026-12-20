# Cha0tikdxv/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por NVIDIA Labs, con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B). Su arquitectura combina capas de atencion con capas de espacio de estados (Mamba/SSM), lo que se refleja en los tensores `ssm_in`/`ssm_out` presentes en el checkpoint. Esta ficha corresponde a una cuantizacion GGUF de terceros publicada por el usuario Cha0tikdxv, no al modelo original de NVIDIA.

La cuantizacion emplea una mezcla personalizada de tipos de bloque de 32 elementos: IQ4_NL para los expertos enrutados (`ffn_up_exps` y `ffn_down_exps`) y Q8_0 para los expertos compartidos, las proyecciones Mamba, la atencion, los embeddings y la cabeza de salida. El motivo es tecnico: las dimensiones internas del modelo (2688, 1856 y 3712) no son multiplos de 256, por lo que los K-quants estandar de llama.cpp no pueden aplicarse a un tercio de los tensores y un Q4_K_M convencional acaba degradandose a unos 6,2 bits por peso (22,8 GiB). Esta mezcla reduce el fichero a 17,60 GiB con una divergencia KL media de 0,058 frente al BF16 original en wikitext-2.

Es relevante para desarrolladores que quieran ejecutar un MoE de 30B en GPU de consumo (el autor lo probo en una GTX 1080 Ti) manteniendo una fidelidad alta respecto al modelo original. Conviene tener en cuenta que el propio autor advierte de que, en sus tareas de agente, Cascade-3 queda por detras de Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Mixture-of-Experts y capas Mamba/SSM (inferido de los tensores `ssm_in`/`ssm_out` y `ffn_*_exps`) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | ~3B (segun el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (expertos enrutados) + Q8_0 (expertos compartidos, SSM, atencion, embeddings y output); fichero unico de 17,60 GiB |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (heredada del modelo base de NVIDIA) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, un MoE con dimensiones internas de 2688, 1856 y 3712. La presencia de tensores `ssm_in` y `ssm_out` indica capas de espacio de estados (Mamba) integradas junto a capas de atencion, lo que configura una arquitectura hibrida. Los expertos enrutados se almacenan en `ffn_up_exps` y `ffn_down_exps`, y existen ademas expertos compartidos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion de terceros se genero con llama.cpp en el commit `79513e8`, usando una importance matrix construida con una mezcla de texto general y prompts propios del autor. El autor indica que la importance matrix apenas cambio la divergencia KL (0,058 con ella frente a 0,059 sin ella) y que la mejora se debe principalmente al formato de bloques de 32 elementos. La evaluacion se realizo con 40 ventanas de 512 tokens sobre el conjunto de test de wikitext-2.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas concretos no disponibles).
- Razonamiento y generacion de codigo: capacidades propias de un modelo de texto de proposito general, aunque no hay evaluaciones publicadas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor menciona haberlo probado en tareas de agente, con resultados inferiores a Qwen4-35B-A3B.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el fichero de 17,60 GiB cabe en tarjetas con 24 GB de VRAM (RTX 3090, RTX 4090) y, con offloading parcial, en GPUs de 11-12 GB como la GTX 1080 Ti usada por el autor. Es adecuado porque el MoE solo activa ~3B parametros por token, lo que reduce el coste computacional frente a un modelo denso de 30B.
- Servidores de bajo presupuesto con llama.cpp: al ser un GGUF compatible con llama.cpp, puede desplegarse en CPU o en configuraciones hibridas CPU/GPU sin necesidad de infraestructura de datacenter.
- Prototipado de agentes en local: el autor lo evaluo en tareas de agente; sirve para experimentacion offline, aunque para produccion conviene validar la calidad frente a alternativas como Qwen4-35B-A3B.
- Generacion de texto general en entornos con restricciones de memoria: la cuantizacion IQ4_NL+Q8_0 mantiene una divergencia KL baja (0,058) respecto al BF16, lo que permite usarlo en tareas de generacion donde la fidelidad al modelo original importa.
- Experimentacion con arquitecturas hibridas Mamba+atencion: util para investigadores que quieran estudiar el comportamiento de SSM en modelos MoE sin descargar el checkpoint BF16 completo.
- Base para cuantizaciones adicionales: el repositorio documenta el metodo y los logs, por lo que sirve como referencia para quien quiera producir otras mezclas de cuantizacion sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica una evaluacion de fidelidad de la cuantizacion mediante divergencia KL sobre wikitext-2 (40 ventanas de 512 tokens):

| Fichero | Tamano | KLD media | KLD p99 | Mismo token top-1 |
|---|---|---|---|---|
| Q4_K_M v1 del autor | 22,83 GiB | 0,150 | 1,177 | 83,8 % |
| Mezcla Q4_0 de JLuethe | 17,60 GiB | 0,090 | 0,846 | 87,8 % |
| Este fichero (v2, IQ4_NL+Q8_0) | 17,60 GiB | 0,058 | 0,563 | 89,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 17,60 GiB, por lo que se necesitan al menos ~18 GiB de VRAM para cargarlo completo en GPU, mas overhead de contexto KV.
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB) o superiores para carga completa; A100/H100 para despliegue en servidor. El autor lo probo en una GTX 1080 Ti (11 GB) con offloading parcial.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB sin offloading y en tarjetas de 11-12 GB con offloading parcial.
- Opciones de despliegue: llama.cpp (formato nativo); no se mencionan otras herramientas como vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (esta cuantizacion) | 30B totales / ~3B activos | no disponible | KLD 0,058 frente a BF16; inferior a Qwen4-35B-A3B en tareas de agente segun el autor | OpenMDW 1.1 | GGUF en Hugging Face |
| Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Mejor que Cascade-3 en las tareas de agente del autor | no disponible | no disponible en la informacion proporcionada |
| Nemotron-Labs-Cascade-3-30B-A3B Q4_K_M v1 (mismo autor) | 30B totales / ~3B activos | no disponible | KLD 0,150, 22,83 GiB | OpenMDW 1.1 | GGUF en Hugging Face |
| Mezcla Q4_0 de JLuethe | 30B totales / ~3B activos | no disponible | KLD 0,090, 17,60 GiB | OpenMDW 1.1 | GGUF en Hugging Face |

## Limitaciones y advertencias

- La cuantizacion es de terceros y el autor se declara principiante ("this is our second GGUF ever"); no hay validacion independiente de la calidad mas alla de la KLD publicada.
- El autor advierte de que, en sus tareas de agente, Cascade-3 queda claramente por detras de Qwen4-35B-A3B, y que una mejor cuantizacion no cambia para que es bueno el modelo.
- La licencia OpenMDW 1.1 es una licencia "other" con terminos propios; conviene revisar el texto completo antes de uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la documentacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni reportes de problemas.
- La importancia matrix apenas aporto mejora (0,058 frente a 0,059), lo que sugiere que el margen de optimizacion adicional por esta via es limitado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Cha0tikdxv/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Cuantizacion Q4_K_M v1 del mismo autor: https://huggingface.co/Cha0tikdxv/Nemotron-Labs-Cascade-3-30B-A3B-Q4_K_M-GGUF
- Mezcla Q4_0 de JLuethe: https://huggingface.co/Jpluethe/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Metodo, calibracion y logs: https://github.com/randomchaos7800-hub/inference-research/tree/master/gtx1080ti-nvdriver/cascade3-quant-v2-20261219
- Evaluacion de calidad en tareas de agente: https://github.com/randomchaos7800-hub/inference-research/tree/master/gtx1080ti-nvdriver/cascade3-quality-20261218
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
