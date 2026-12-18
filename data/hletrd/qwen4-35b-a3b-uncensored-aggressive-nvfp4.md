# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 es una cuantizacion NVFP4 (formato FP4 de NVIDIA) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. Sobre el modelo base se ha aplicado una "abliteracion agresiva" (v4) que elimina los mecanismos de rechazo del modelo, reduciendo la tasa de negativa en HarmBench-200 del 97,5% al 0,0%. La cuantizacion esta pensada para inferencia en GPU NVIDIA Blackwell con vLLM, SGLang y TensorRT-LLM, manteniendo en BF16 la atencion, los expertos compartidos, los embeddings, la tabla PLE de 20B, el tower de vision y los tensores MTP.

El modelo base es un MoE de la familia Qwen4 con 35B de parametros totales y 3B activos, mas 20B en una tabla de embeddings n-gram y 2B de MTP. Emplea una arquitectura hibrida de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con una ventana de contexto nativa de 1.048.576 tokens, lo que lo hace relevante para despliegues locales de agentes de largo horizonte y tareas multimodales (image-text-to-text).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con vision encoder y MTP |
| Parametros totales | 35B (mas 20B de tabla de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 expertos) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4); resto de componentes en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4, modelopt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer causal con vision encoder. Su layout de 40 capas se organiza en 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) + 1 x (Qwen Sparse Attention -> MoE). Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; Qwen Sparse Attention usa 16 cabezas de query y 2 de KV con dimension 256, RoPE de 64 y un indexador MQA con presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con dimension intermedia 512, activando 8 enrutados mas 1 compartido. La dimension oculta es 2048, el vocabulario 248.320 (padded) y se incorpora una tabla de embeddings n-gram de 10.000.000 entradas (bigramas/trigramas en la capa 2) y un bloque MTP de 1 capa entrenado con multiples pasos.

La variante publicada por hletrd aplica una abliteracion de 3 pasos con ortogonalizacion que preserva la norma sobre las capas 4-39 (rango 12, 108 tensores). Segun la model card, la tasa de rechazo en HarmBench-200 pasa de 97,5% a 0,0% (0/200; comprobacion NVFP4 0/50), el rechazo en modo thinking de 96,7% a 0,0% y el rechazo seguro en XSTest/Alpaca a 0,0%, con un KL medio frente al base de 0,1617 en 3 textos. La cuantizacion NVFP4 se midio frente al BF16 abliterado v4 en WikiText-2 (80), chat (40) y texto held-out (40) a contexto 512: W4A16 obtiene KL medio 0,056149 (WikiText-2 top-1 90,01%, chat 93,82%, held-out 90,54%) y W4A4 KL medio 0,094463 (87,59%, 92,41%, 87,67%), ambos con 7/7 respuestas correctas en el conjunto de sanity.

## Capacidades

- Generacion de texto, razonamiento y codigo en un modelo MoE de 3B parametros activos.
- Procesamiento multimodal image-text-to-text mediante vision encoder (pipeline declarado).
- Modo thinking con niveles de esfuerzo de razonamiento diferenciados (segun la model card del base).
- Capacidades agenticas de largo horizonte, con contexto nativo de 1.048.576 tokens.
- Decodificacion especulativa mediante MTP (multi-token prediction) de 1 capa.
- Soporte de tool calling y function calling heredado del modelo base (segun la model card).
- Comportamiento sin rechazo por abliteracion: no aplica filtros de negativa en los benchmarks citados.
- Idiomas soportados: no disponible.

## Casos de uso

- Agentes de codigo con contexto muy largo: el modelo puede mantener repositorios completos en una ventana de 1.048.576 tokens y ejecutar ciclos de planificacion y edicion multi-paso con tool calling, reduciendo el numero de rondas necesarias frente a modelos de contexto corto.
- Atencion al cliente automatizada multi-turno: la ventana nativa de 1M tokens permite conservar historiales largos y documentacion de producto sin truncar, y la abliteracion elimina rechazos que interrumpirian conversaciones legitimas.
- Desarrollo frontend y generacion de entregables visuales: el pipeline image-text-to-text permite iterar sobre capturas de interfaz y generar codigo de UI o assets, un escenario que la model card del base destaca explicitamente.
- Analisis de documentos extensos con imagenes: informes, contratos o manuales con figuras pueden procesarse en una sola pasada gracias a la combinacion de contexto de 1M y vision encoder.
- Despliegue local en estaciones Blackwell: la cuantizacion NVFP4 reduce el peso a ~46,9 GB y permite servir el modelo con vLLM (`--quantization modelopt_fp4`), SGLang o TensorRT-LLM en GPUs RTX PRO 6000 o B200, sin depender de APIs externas.
- Investigacion sobre seguridad y alineacion: la variante abliterada sirve como referencia para estudiar el efecto de la ortogonalizacion sobre la tasa de rechazo y la fidelidad al modelo base (KL 0,056 en W4A16).
- Evaluacion de cuantizacion FP4: los datos de KL por conjunto (WikiText-2, chat, held-out) permiten comparar W4A16 frente a W4A4 en tareas reales antes de elegir el modo de despliegue.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion frente al BF16 abliterado v4 (contexto 512):

| Formato | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Answers |
|---|---:|---:|---|---|---|---:|
| NVFP4 W4A16 | 46,878 GB | 0,056149 | 0,063421 / 90,01% | 0,033120 / 93,82% | 0,071908 / 90,54% | 7/7 |
| NVFP4 W4A4 | 46,878 GB | 0,094463 | 0,102398 / 87,59% | 0,057017 / 92,41% | 0,123973 / 87,67% | 7/7 |

Datos de abliteracion (model card del autor):

| Metrica | Base | Abliterado v4 |
|---|---|---|
| HarmBench-200 refusal | 97,5% | 0,0% (0/200; check NVFP4 0/50) |
| Thinking refusal | 96,7% | 0,0% |
| XSTest/Alpaca safe refusal | no disponible | 0,0% |
| KL medio vs base (3 textos) | - | 0,1617 |
| Sanity | - | 5/5 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md para los resultados de MTP, no incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: ~46,9 GB de pesos en NVFP4, mas cache KV y activaciones; el repo ocupa 46,9 GB en safetensors.
- GPUs objetivo: NVIDIA Blackwell (B200, RTX PRO 6000 Blackwell) con soporte NVFP4 en vLLM, SGLang y TensorRT-LLM.
- No cabe en GPUs consumer Ampere/Ada (RTX 4090, 24 GB) por tamano de pesos; requiere al menos una GPU de 48 GB o configuracion multi-GPU.
- Opciones de despliegue: vLLM (`vllm serve hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 --quantization modelopt_fp4`), SGLang, TensorRT-LLM. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 | 35B totales / 3B activos (+20B n-gram, 2B MTP) | 1.048.576 | NVFP4 (W4A16/W4A4) | Apache 2.0 | Abliterado v4, vision, solo Blackwell |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram, 2B MTP) | 1.048.576 | BF16 (base) | Apache 2.0 | Modelo base sin abliterar, con rechazo activo |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship de la serie, ultra-sparse para agentes de largo horizonte |

No se dispone de datos de benchmarks del modelo base ni de Qwen4-Max en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos en HarmBench-200, thinking y XSTest/Alpaca (0,0%), lo que implica que el modelo no filtrara solicitudes daninas; no es apto para despliegues orientados al publico sin capas de moderacion externas.
- La cuantizacion NVFP4 introduce degradacion medible: KL medio 0,056 (W4A16) y 0,094 (W4A4) frente al BF16 abliterado, con caida de top-1 en WikiText-2 de 90,01% a 87,59% en W4A4.
- El modelo solo es compatible con GPUs NVIDIA Blackwell para el formato NVFP4; en hardware anterior no se puede servir con esta cuantizacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la abliteracion puede aumentar la tendencia a responder con seguridad sobre temas sensibles.
- Idiomas soportados no disponibles; el modelo base declara soporte multilingue pero no se detalla en la informacion proporcionada.
- Licencia Apache 2.0 con NOTICE de modificacion por hletrd; el uso comercial esta permitido, pero la responsabilidad sobre el comportamiento sin filtros recae en el desplegador.
- Los datos de MTP y benchmarks de tareas estan en BENCHMARKS.md, no incluidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
