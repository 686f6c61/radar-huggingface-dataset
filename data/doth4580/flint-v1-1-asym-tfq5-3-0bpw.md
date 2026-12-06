# doth4580/Flint-v1.1-Asym-TFQ5-3.0bpw

## Resumen

Flint-v1.1-Asym-TFQ5-3.0bpw es una cuantizacion asimetrica y calibrada con Hessian del modelo RecursiveSI/flint-v1.1, un MoE con arquitectura SwiGLU de 39.790 millones de parametros totales y aproximadamente 2.490 millones de parametros activos por token. El autor de la cuantizacion es doth4580 y el modelo base fue desarrollado por RecursiveSI. El checkpoint comprime los 79.57 GB en BF16 originales hasta 18.25 GB (17.0 GiB), lo que supone un factor de compresion de 4.36x, manteniendo el tronco no enrutado y el lm_head en BF16 sin perdida.

La innovacion principal es la extension de los principios de codificacion trellis y asignacion asimetrica de bits de SealKV desde MoEs de dos matrices con ReLU² a MoEs de tres matrices con SwiGLU. La asignacion de bits sigue la sensibilidad de cada proyeccion: gate_proj recibe 2.50 bpw, up_proj 3.00 bpw y down_proj 3.50 bpw, manteniendo una media exacta de 3.000 bpw en el presupuesto de los expertos enrutados. El resultado es un checkpoint un 20.2% mas pequeno que la cuantizacion NVFP4 oficial, con menor divergencia KL respecto al modelo BF16 de referencia.

El modelo esta orientado a generacion de texto, codigo y agentes de programacion, con soporte para etiquetas think en tareas de razonamiento matematico. Su licencia Apache 2.0 y su formato nativo TFP5/PWV5 para Tensor Cores Blackwell (sm_121a, GB10) lo hacen relevante para despliegues en hardware NVIDIA de ultima generacion que necesiten reducir huella de memoria sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con SwiGLU, atencion hibrida GQA (35 capas SWA-513 y 14 capas NoPE full-attention), 47 routers sigmoid top-6 |
| Parametros totales | 39.790 millones (1.935.888.160 parametros en safetensors del checkpoint cuantizado) |
| Parametros activos | Aproximadamente 2.490 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis asimetrica TFQ5 (L=16), 2.50/3.00/3.50 bpw por proyeccion, formato TFP5 v5 / PWV5 v5; tronco no enrutado en BF16 |
| Idiomas soportados | Ingles y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en contenedor TFP5 v5 / PWV5 v5 (libreria custom) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con activacion SwiGLU de tres matrices por experto: gate_proj, up_proj y down_proj. Cada capa MoE tiene dimensiones [256, 512, 2048] para gate_proj y up_proj, y [256, 2048, 512] para down_proj. El enrutamiento usa routers sigmoid con seleccion top-6 entre 47 routers, e incluye expertos compartidos sin compuerta (ungated shared SwiGLU experts). La atencion es hibrida: 35 capas con ventana deslizante de 513 tokens (SWA-513) y 14 capas de atencion completa NoPE, con q_norm y k_norm por cabeza y attention sinks escalares aprendidos (softmax_offset).

La cuantizacion aplica calibracion Hessian-LDLQ con un corpus de 384 secuencias de 1.024 tokens (393.216 tokens) y ventana trellis de 16 estados (L=16). La asignacion asimetrica de bits se justifica por la sensibilidad de cada proyeccion: gate_proj entra en SiLU (que amortigua exponencialmente las preactivaciones negativas) y recibe 2.50 bpw; up_proj entra linealmente cuando la compuerta esta abierta y recibe 3.00 bpw; down_proj multiplica productos bilineales de cola pesada directamente al residual stream y recibe 3.50 bpw mas calibracion de segunda etapa con H_down (H_SNR de 21.9 a 31.4 dB). Los 638 subespacios criticos no enrutados (3.87 GB en nonmoe-00001-of-00001.safetensors) se mantienen en BF16 sin cuantizar: embed_tokens, lm_head, model.norm, capas densas 0 y 1, las 49 proyecciones de atencion GQA, q_norm/k_norm, softmax_offset, los 47 routers y los expertos compartidos. No se especifica en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion de codigo y tareas de programacion (tag coding-agent).
- Razonamiento matematico con etiquetas think (evaluado sobre GSM8K).
- Uso de herramientas y function calling en el dominio code_tools (evaluado sobre Magicoder).
- Razonamiento multi-paso y comportamiento agentico segun el tag coding-agent.
- Capacidades multilingues limitadas a ingles y codigo.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Agentes de programacion autonomos: el modelo esta etiquetado como coding-agent y soporta tool calling, por lo que puede integrarse en bucles de edicion de codigo, ejecucion de tests y correccion iterativa dentro de pipelines de CI/CD.
- Asistente de generacion de codigo en produccion: con 2.49B parametros activos por token y 18.25 GB de huella, permite servir peticiones de autocompletado y generacion de funciones en GPUs de gama alta con menor coste de memoria que el BF16 original.
- Razonamiento matematico asistido: el modo con etiquetas think (evaluado sobre GSM8K) es adecuado para resolver problemas aritmeticos paso a paso en entornos educativos o de analisis.
- Atencion al cliente en ingles: el dominio chat (evaluado sobre UltraChat test_sft) muestra una divergencia KL de 0.456 respecto al BF16, lo que permite conversaciones multi-turno con calidad cercana al modelo original.
- Generacion de prosa y documentacion tecnica: el dominio prose (WikiText-2) mantiene un 75.1% de acuerdo top-1 con el BF16, suficiente para redaccion asistida y resumenes.
- Despliegue en hardware Blackwell GB10: el formato nativo TFP5/PWV5 esta co-disenado para Tensor Cores sm_121a, con velocidades de decodificacion de 526.9 GWeights/s en gate_proj, lo que lo hace apto para inferencia de baja latencia en estaciones GB10.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia reproducible de cuantizacion trellis asimetrica sin reentrenamiento frente a NVFP4 con QAD.

## Benchmarks y rendimiento

Evaluacion en FP64 log-softmax sobre 64 secuencias de 1.024 tokens (65.472 predicciones next-token), con 0 solapamiento de 32-gramas respecto al corpus de calibracion.

| Metrica | Gold BF16 (79.59 GB) | PTQ NVFP4 (22.89 GB) | QAD NVFP4 (22.89 GB) | Asym-TFQ5-3.0bpw (18.25 GB) |
|---|---|---|---|---|
| Huella | 79.59 GB | 22.89 GB | 22.89 GB | 18.25 GB |
| KL global @ T=1.0 (nats) | 0 | 0.737689 | 0.631404 | 0.399781 |
| KL math_think @ T=1.0 | 0 | 0.280101 | 0.262068 | 0.127191 |
| KL code_tools @ T=1.0 | 0 | 0.607749 | 0.537186 | 0.316444 |
| KL chat @ T=1.0 | 0 | 0.826449 | 0.680531 | 0.456221 |
| KL prose @ T=1.0 | 0 | 1.236459 | 1.045831 | 0.699268 |
| KL global @ T=0.7 | 0 | 1.049994 | 0.891742 | 0.567271 |
| Top-1 agreement global | 100.00% | 76.205% | 79.965% | 84.329% |
| Top-1 agreement math_think | 100.00% | 84.482% | 87.830% | 91.581% |
| Top-1 agreement code_tools | 100.00% | 81.843% | 84.519% | 88.331% |
| Top-1 agreement chat | 100.00% | 72.886% | 77.291% | 82.276% |
| Top-1 agreement prose | 100.00% | 65.610% | 70.222% | 75.128% |
| PPL global | 23.41633 | 24.74310 | no disponible en el extracto | no disponible en el extracto |

La model card no incluye resultados de MMLU, HumanEval ni GSM8K en formato de exactitud; solo se reportan metricas de fidelidad distribucional (KL, top-1 agreement y PPL) frente al BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18.25 GB de pesos mas overhead de activaciones y cache KV; el checkpoint cabe en GPUs de 24 GB con margen limitado.
- GPUs recomendadas: NVIDIA GB10 (sm_121a) para el formato nativo TFP5/PWV5; no se documenta soporte para otras arquitecturas en la informacion disponible.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas (por ejemplo RTX 4090), siempre que el runtime soporte el formato TFP5 v5; no se confirma compatibilidad.
- Opciones de despliegue: la libreria es custom; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. Se menciona el flag de servicio --enable-fp32-lm-head.
- Latencia y throughput: 526.9 GWeights/s en decodificacion de gate_proj sobre GB10; no se publican cifras agregadas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Huella | KL global @ T=1.0 | Top-1 agreement | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Flint-v1.1-Asym-TFQ5-3.0bpw | 39.79B totales / 2.49B activos | 18.25 GB | 0.399781 | 84.329% | Apache 2.0 | Hugging Face |
| RecursiveSI/flint-v1.1-nvfp4 (QAD) | 39.79B totales / 2.49B activos | 22.89 GB | 0.631404 | 79.965% | no disponible | Hugging Face |
| PTQ NVFP4 directo | 39.79B totales / 2.49B activos | 22.89 GB | 0.737689 | 76.205% | no disponible | no disponible |
| RecursiveSI/flint-v1.1 (BF16) | 39.79B totales / 2.49B activos | 79.59 GB | 0 (referencia) | 100.00% | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles y codigo; no se documentan capacidades multilingues.
- El formato TFP5 v5 / PWV5 v5 requiere un runtime custom y esta co-disenado para Tensor Cores Blackwell sm_121a; la portabilidad a otras GPUs no esta confirmada.
- La evaluacion se limita a metricas de fidelidad distribucional frente al BF16; no hay resultados de exactitud en benchmarks estandar como MMLU o HumanEval.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion reduce el acuerdo top-1 al 84.3% global, con el peor resultado en prosa (75.1%).
- La licencia Apache 2.0 se aplica al checkpoint, pero la licencia del modelo base no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- La longitud de contexto no esta documentada, aunque la arquitectura incluye ventanas SWA-513 y capas full-attention.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/doth4580/Flint-v1.1-Asym-TFQ5-3.0bpw
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Cuantizacion NVFP4 oficial: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Paper SealKV: https://arxiv.org/abs/2612.02036
- Paper adicional referenciado: https://arxiv.org/abs/2611.22019
