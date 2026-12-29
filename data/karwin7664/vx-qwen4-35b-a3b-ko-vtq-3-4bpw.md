# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw es una cuantizacion GGUF v3 de Qwen/Qwen4-35B-A3B realizada con la receta VTQ 1.0 (Volta Tensor-Core Lattice Quantization) a 3,4 bits por peso, desarrollada por el usuario karwin7664 para ejecucion nativa en GPU NVIDIA Volta (Tesla V100 y Titan V, `sm_70`). El modelo base es un MoE de Qwen con 40 capas en el tronco, dimension oculta 2048, 256 expertos enrutados con 8 activos mas 1 compartido y `d_ff` de 512; los metadatos del Hub declaran 56.376.690.560 parametros totales frente a una etiqueta comercial de "35B-A3B".

La cuantizacion es sin calibracion (sin imatrix), combina `VTQ_T3`/`VTQ_T3P5` en los expertos MoE enrutados con proyecciones densas `Q8_0` y routers en `BF16`, e incorpora un LoRA coreano (`m=0.15`) para reducir fugas de tokens extranjeros. Ademas incluye un borrador MTP oficial del 7 de diciembre para decodificacion especulativa. Su relevancia radica en hacer viable un MoE de este tamano en hardware Volta legacy, con 17,15 GB en GPU y 11,52 GB en RAM compartida gracias a un shard PLE `IQ4_NL`. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (`qwen4exp`), 40 capas de tronco, 256 expertos enrutados (8 activos + 1 compartido), `H=2048`, `d_ff=512` |
| Parametros totales | 56.376.690.560 (metadatos del Hub); etiqueta 35B-A3B |
| Parametros activos | no disponible (etiqueta "A3B"; el detalle activo no se publica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 (`VTQ_T3` gate/up, `VTQ_T3P5` down), `IQ4_NL` (shard PLE), `Q8_0` (proyecciones densas), `BF16` (routers); 3,4 bpw |
| Idiomas soportados | coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (28,7 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento desde cero: parte de Qwen/Qwen4-35B-A3B. La arquitectura es un MoE con 40 capas en el tronco, `H=2048`, 256 expertos enrutados con 8 activos y 1 compartido, y `d_ff=512`. La receta VTQ 1.0 es libre de calibracion (cero imatrix) y aplica `VTQ_T3` a gate/up y `VTQ_T3P5` a down de los expertos enrutados, con un SQNR declarado de 16,17/18,92 dB (mayor que Q3_K_M/Q4_0). Las proyecciones densas permanecen en `Q8_0` e incluyen un LoRA coreano (`m=0.15`); los routers se guardan en `BF16`.

La innovacion de despliegue es el diseno "two-layer all-topology": bloques de disco GGUF de 128 elementos independientes por fila (capa 1, rebanable al 100% en offload a 1 GPU, PP, TP+EP y VRAM asimetrica) que se organizan en tiempo de carga mediante `memcpy` O(1) en Super-Tiles Quadpair `[M=8 × K=128]` para `mma.sync.aligned.m8n8k4` de Volta (capa 2, sin staging en SMEM, sin `__syncwarp`, sin IMUL y con residual exacto `0.0f` en el centro de Direct-HMMA). Incluye tambien un borrador MTP oficial embebido para decodificacion especulativa, con ganancias comunicadas en 2× V100-SXM2-16GB con TP-2 y DFlash2-B16: hasta 663,5 tok/s exactos y sin perdida en VTQ-5.1bpw, entre un 10% y un 31,7% mas rapido que FITQ-5.1bpw con 20-25 W menos por tarjeta (dato referido a VTQ-5.1bpw, no a este 3.4bpw).

## Capacidades

- Generacion de texto conversacional multilingue en coreano, ingles y chino.
- Razonamiento y generacion de codigo mediados por el modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Decodificacion especulativa mediante MTP oficial embebido.
- Adaptacion al coreano con LoRA (`m=0.15`): reduce la probabilidad de fuga de tokens extranjeros 87,7× (1,9206% a 0,0219%); con `--lang-guard auto` en VoltaXceed los leaks CJK bajan a 0/15 manteniendo prompts en chino/japones y peticiones JSON/GBNF.
- Formato de salida estructurado JSON/GBNF compatible segun la model card.
- Etiquetas think no disponibles en la informacion proporcionada.
- Soporte de tool calling y de agentes: no disponible.

## Casos de uso

- Inferencia en GPU Volta legacy: desplegar un MoE de gran tamano en Tesla V100 o Titan V con 17,15 GB en GPU y 11,52 GB en RAM compartida; idoneo para tiendas que quieran aprovechar V100 sin migrar a Ampere/Hopper.
- Atencion al cliente y chat en coreano: el LoRA coreano y el `lang-guard` reducen las respuestas contaminadas con tokens CJK, adecuado para asistentes en produccion en ese idioma.
- Generacion de respuestas estructuradas JSON/GBNF: util en pipelines de extraccion de datos en los que se necesita salida valida sin postprocesado pesado.
- Servicio multilingue coreano/chino/ingles: atiende a usuarios en tres idiomas con un unico checkpoint.
- Servir sobre multiples GPUs con TP+EP: el layout de bloques rebanables permite repartir el modelo entre varias V100 o combinar VRAM asimetrica.
- Prototipado con decodificacion especulativa: usar el borrador MTP embebido para obtener 663,5 tok/s (referidos a VTQ-5.1bpw) y evaluar latencia en entornos de investigacion.
- Evaluacion de calidad de cuantizaciones sin calibracion: comparar `VTQ_T3/T3P5` con Q3_K_M/Q4_0 en tareas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Unicos datos de rendimiento: SQNR 16,17/18,92 dB para los expertos cuantizados y, en un build hermano VTQ-5.1bpw sobre 2× Tesla V100-SXM2-16GB con TP-2 y DFlash2-B16, hasta 663,5 tok/s exactos (+10% a +31,7% frente a FITQ-5.1bpw).

## Requisitos de hardware

- VRAM estimada: 17,15 GB en GPU (nucleo) mas 11,52 GB de shard PLE `IQ4_NL` residente en RAM compartida; total del repo 28,7 GB.
- GPU objetivo: NVIDIA Volta (`sm_70`: Tesla V100, Titan V) como build primario; compatibles nativos en Turing (`sm_75`), Ampere (`sm_80/86`), Ada (`sm_89`), Hopper (`sm_90a`) y Blackwell (`sm_100a/103a/120a/121a`).
- Cabe en consumer GPU: no disponible (no se indica soporte en RTX consumer concreto; solo RTX 30/40/50 via los forks AmpereXceed/AdaXceed/BlackwellXceed).
- Motores de despliegue: CUDAXceed (hub unificado) y forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed; compatibilidad con endpoints (`endpoints_compatible` en los tags). No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 663,5 tok/s en 2× V100-SXM2-16GB (dato del build VTQ-5.1bpw); no disponible para 3.4bpw.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw | 56,4B totales (MoE, 3,4 bpw) | no disponible | SQNR 16,17/18,92 dB; hasta 663,5 tok/s en 2× V100 (build 5.1bpw) | Apache 2.0 | GGUF en HF (1.277 descargas) |
| Qwen/Qwen4-35B-A3B (base) | etiqueta 35B-A3B | no disponible | no disponible | Apache 2.0 | HF |
| VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw (mencionado en la model card) | 56,4B totales | no disponible | hasta 663,5 tok/s en 2× V100-SXM2-16GB, +10% a +31,7% frente a FITQ-5.1bpw | Apache 2.0 | no disponible |
| FITQ-5.1bpw (compilado comparado) | no disponible | no disponible | referencia en la comparativa de la model card | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantizacion a 3,4 bpw sin calibracion; las perdidas de calidad frente al modelo base no se cuantifican con benchmarks publicados.
- La model card no documenta sesgos; al ser un derivado de Qwen4 hereda los del modelo base.
- Riesgo de alucinacion no evaluado (no hay MMLU, GSM8K ni HumanEval).
- Soporte linguistico declarado: solo coreano, ingles y chino; la adaptacion LoRA esta orientada al coreano.
- La longitud de contexto no se publica; no asumir ventanas largas sin verificar en el checkpoint.
- El despliegue depende de los motores CUDAXceed/VoltaXceed y forks propios; no se documenta soporte en llama.cpp, vLLM, Ollama o TGI, lo que limita la portabilidad.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias sobre el comportamiento en produccion.
- Repositorio con 0 likes y autor unico; la model card contiene banners promocionales y enlaces a patrocinio, por lo que la madurez del ecosistema debe evaluarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork Volta): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
