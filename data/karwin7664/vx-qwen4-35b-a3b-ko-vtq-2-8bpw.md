# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw es una cuantizacion de tipo GGUF v3 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 dentro del ecosistema CUDAXceed/VoltaXceed. El modelo base es un transformer disperso (MoE) de 35B parametros nominales y 3B activos, con 40 capas de tronco, dimension oculta H = 2048, 256 expertos enrutados con 8 activos mas 1 compartido y d_ff = 512. La cuantizacion emplea VTQ 1.0 (Volta Tensor-Core Lattice Quantization) a 2.8 bits por peso, disenada para ejecutarse de forma nativa en GPU NVIDIA Volta (sm_70, V100 y Titan V).

El objetivo del autor es ofrecer una alternativa de baja huella de memoria para hardware Volta, que carece de soporte nativo en las pilas habituales de inferencia para modelos MoE cuantizados. El build incluye una adaptacion linguistica coreana (KO-LoRA m = 0.15) aplicada sobre las proyecciones densas en Q8_0, y un drafter MTP (multi-token prediction) embebido para decodificacion especulativa. Segun la model card, el repositorio ocupa 26.7 GB y los metadatos del Hub reportan 56.376.690.560 parametros de pesos completos.

Es relevante porque demuestra una ruta practica para ejecutar un MoE de 35B en tarjetas de 16 GB o inferiores mediante cuantizacion extrema (2.8 bpw), decodificacion especulativa y reparto asimetrico entre VRAM y RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) disperso, con decodificacion especulativa MTP |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales en el nombre del modelo |
| Parametros activos | 8 expertos enrutados + 1 compartido de 256 totales (3B activos aprox. segun el nombre A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VTQ 1.0 a 2.8 bpw; receta VTQ_T2P5 (gate/up) y VTQ_T3 (down) en expertos; Q8_0 en proyecciones densas; BF16 en routers; bloque PLE en IQ4_NL |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (VTQ 1.0); incompatible con formatos safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un MoE de 40 capas con H = 2048, 256 expertos enrutados, 8 activos y 1 compartido, con d_ff = 512. La cuantizacion se aplica sin calibracion (zero-imatrix) mediante VTQ 1.0, un esquema de cuantizacion reticular/vectorial para GGUF v3. Los expertos MoE usan VTQ_T2P5 en las proyecciones gate y up y VTQ_T3 en la proyeccion down, con un SQNR declarado de 12.81 dB y 16.17 dB respectivamente (calidad comparable a Q3_K_M–Q4_0 con tamanio de clase Q2_K). Las proyecciones densas se mantienen en Q8_0 con una LoRA coreana integrada (m = 0.15) y los routers en BF16.

La innovacion de ejecucion es un diseno de dos capas: bloques GGUF de 128 elementos independientes por fila, segmentables al 100% entre offload en 1 GPU, pipeline parallelism, tensor+expert parallelism y configuraciones de VRAM asimetricas; al cargar, un memcpy O(1) los convierte en super-tiles Quadpair de tipo mma.sync.aligned.m8n8k4 para Volta, sin staging en SMEM, sin sincronizaciones warp y con el centrado residual exacto 0.0f. Se incluye un drafter MTP oficial de 7 de diciembre embebido para decodificacion especulativa, y un modo `--lang-guard auto` en VoltaXceed que reduce la fuga de tokens extranjeros.

## Capacidades

- Generacion de texto conversacional multi-turno con etiquetas think (modo de razonamiento heredado del base).
- Razonamiento, codigo y matematicas segun las capacidades del modelo base Qwen4-35B-A3B.
- Tool calling y function calling (endpoints_compatible en los metadatos).
- Razonamiento agente y multi-step reasoning.
- Multilingue limitado a coreano, ingles y chino; con capa LoRA especifica para coreano que reduce la fuga de tokens foraneos en un 87.7x (de 1.9206% a 0.0219%).
- Decodificacion especulativa con drafter MTP embebido.
- Salida estructurada: la model card menciona soporte de peticiones JSON y gramaticas GBNF a traves de VoltaXceed.
- Guardia de idioma (`--lang-guard auto`) para bloquear fugas CJK no deseadas.

## Casos de uso

- Atencion al cliente en coreano e ingles: la capa KO-LoRA m = 0.15 y el lang-guard reducen la mezcla de tokens de otros idiomas, algo critico en produccion para chats multilingues.
- Ejecucion de un MoE de 35B en Tesla V100 de 16 GB: el reparto 15.14 GB en GPU + 11.52 GB en RAM permite desplegar el modelo en flotas antiguas sin renovar hardware.
- Generacion de codigo asistida con structured output: el soporte de gramaticas GBNF y JSON permite respuestas validables en pipelines de CI/CD.
- Agentes conversacionales multi-paso: los metadatos indican compatibilidad con endpoints y la arquitectura MoE activa solo 8+1 expertos, manteniendo la latencia acotada.
- Razonamiento con modo think en tareas de analisis tecnico en coreano o chino, aprovechando la ventana heredada del base (no disponible en la ficha, pero el base Qwen4 suele ampliarla).
- Fine-tuning ligero de estilo o dominio sobre la LoRA KO existente sin recalibrar los pesos VTQ.
- Inferencia en entornos con restricciones de VRAM y RAM compartida: el diseno sliceable por bloques de 128 elementos permite offload parcial asimetrico.
- Evaluacion comparativa de tecnicas de cuantizacion sub-3 bpw (VTQ vs FITQ, Q2_K, etc.) en hardware Volta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona una cifra empirica de rendimiento en decodificacion especulativa sobre 2x Tesla V100-SXM2-16GB (TP-2 + DFlash2-B16) con VTQ-5.1bpw (no el 2.8bpw de esta ficha): hasta 663.5 tok/s con perdida nula y 10-31.7% mas rapido que FITQ-5.1bpw, con 20-25 W menos de consumo por tarjeta. Es una medida de latencia, no un benchmark de calidad de tarea, y corresponde a otra cuantizacion del mismo autor.

## Requisitos de hardware

- Huella de memoria segun model card: 15.14 GB de nucleo en GPU (Volta) + 11.52 GB de shard PLE IQ4_NL residente en RAM del sistema.
- GPU objetivo primaria: NVIDIA Tesla V100 (SXM2 o PCIe) y Titan V (sm_70).
- GPU compatibles via forks del ecosistema Xceed: Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200), Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark).
- Cabe en consumer GPU: si, con V100 de 16 GB (modelo de referencia) o Turing/Ada/Ampere equivalents; no cabe en GPUs de 8 GB sin offload total a RAM.
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed (fork nativo Volta), TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed y la herramienta de cuantizacion VTQ. No es compatible con llama.cpp, Ollama, vLLM, TGI u otros motores estandar GGUF sin soporte VTQ.
- Latencia y throughput: segun la model card, hasta 663.5 tok/s en 2x V100 con VTQ-5.1bpw y speculative decoding activo (dato correspondiente a 5.1 bpw, no a 2.8 bpw).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw | 56.4B (metadatos), 35B nominales, 3B activos | No disponible | Apache-2.0 | GGUF v3 VTQ | Hugging Face, motores Xceed |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, 3B activos | No disponible | Apache-2.0 | safetensors | Hugging Face, transformers |
| VTQ-5.1bpw del mismo autor | No disponible | No disponible | Apache-2.0 | GGUF v3 VTQ | Hugging Face (mismo autor) |
| FITQ-5.1bpw (referencia en model card) | No disponible | No disponible | No disponible | GGUF v3 FITQ | No disponible |

La comparativa de calidad frente a otros esquemas de cuantizacion (Q2_K, Q3_K_M, Q4_0) solo reporta SQNR (12.81 dB y 16.17 dB) sin benchmarks de tarea; no se dispone de MMLU, HumanEval, GSM8K u otros resultados comparativos.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de los MoE cuantizados a 2.8 bpw; SQNR bajo puede degradar tareas de razonamiento largo.
- La cuantizacion VTQ solo es compatible con el ecosistema CUDAXceed/VoltaXceed; no se puede cargar en llama.cpp, Ollama, vLLM o TGI estandar.
- Soporte de idiomas limitado a ko, en y zh; el lang-guard puede bloquear solicitudes legitimas si no se configura correctamente.
- La LoRA coreana (m = 0.15) puede sesgar la salida hacia el coreano en prompts en ingles o chino cercanos a contextos coreanos.
- Licencia Apache-2.0 del base y del modelo cuantizado; revisar compatibilidad con uso comercial en produccion y con la politica del modelo base Qwen.
- Modelo publicado por un usuario individual (karwin7664) con 0 likes y 1308 descargas en el momento de la ficha; no hay validacion externa ni benchmarks reproducibles publicados.
- La longitud de contexto no esta indicada en la ficha; en produccion debe medirse con el tokenizer y config del base.
- El rendimiento de decodificacion especulativa reportado corresponde a VTQ-5.1bpw, no a este build 2.8bpw.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
