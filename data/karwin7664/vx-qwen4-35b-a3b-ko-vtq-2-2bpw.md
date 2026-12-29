# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw

## Resumen
VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw es una cuantizacion GGUF v3 de Qwen/Qwen4-35B-A3B desarrollada por karwin7664 mediante el metodo VTQ 1.0 (Volta Tensor-Core Lattice Quantization), un esquema de cuantizacion vectorial/enrejado libre de calibracion (zero-imatrix) a 2,2 bits por peso. El modelo base es una arquitectura MoE (Mixture of Experts) con 56,4 mil millones de parametros totales en pesos y 3 mil millones activos por token, disenada para ejecutarse en GPUs NVIDIA Volta (sm_70, como la Tesla V100 o la Titan V).

La relevancia de esta build radica en que permite ejecutar un MoE de 35 mil millones de parametros activos en hardware Volta con 12,45 GB de nucleo en GPU y 11,52 GB de shard PLE residente en RAM compartida, e incluye un drafter MTP oficial (Dec 7) para decodificacion especulativa. Ademas, incorpora una adaptacion linguistica coreana (KO-LoRA m=0.15) orientada a reducir la fuga de tokens extranjeros, y declara soporte de los idiomas coreano, ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados); 40 capas de tronco, H = 2048, 256 expertos enrutados, 8 activos + 1 compartido, d_ff = 512 |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); el autor etiqueta la build como 35B-A3B |
| Parametros activos | 3B (segundo termino A3B del nombre; no se proporciona desglose adicional) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 a 2,2 bpw (VTQ_T2 para gate/up y down de expertos MoE); Q8_0 para proyecciones densas; Q4_NL para shard PLE; BF16 en routers; tamano de repo 24,0 GB |
| Idiomas soportados | ko, en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (VTQ 1.0, bloques de disco de 128 elementos, layout de dos capas sliceable) |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen4-35B-A3B es un transformer MoE (tag interno qwen4exp) con 40 capas de tronco, dimension oculta de 2048, 256 expertos enrutados con 8 activos por token mas 1 experto compartido, y dimension feed-forward d_ff = 512. Esta build no entrena un modelo nuevo, sino que re-cuantiza los pesos con VTQ 1.0, un formato de cuantizacion vectorial/enrejado sin calibracion (zero-imatrix) que genera bloques GGUF de 128 elementos independientes de fila, re-ordenados en tiempo de carga via memcpy O(1) a super-tiles de [M=8 x K=128] compatibles con mma.sync.aligned.m8n8k4 de Volta, sin staging en memoria compartida y sin instrucciones IMUL. Los expertos MoE enrutados usan VTQ_T2 (SQNR 10,21 dB en gate/up y en down), las proyecciones densas Q8_0, los routers BF16 y el shard PLE Q4_NL.

Sobre las proyecciones densas Q8_0 se aplica una adaptacion linguistica coreana (KO-LoRA con magnitud m=0.15) que, segun el autor, reduce la probabilidad de fuga de tokens extranjeros sin guardian de 1,9206 % a 0,0219 % (factor de ~87,7x). El paquete incluye un drafter MTP oficial (Dec 7) embebido para decodificacion especulativa. No se informa en la model card sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en coreano, ingles y chino.
- Modelo MoE con 3B parametros activos, pensado para inferencia en GPU con baja huella de VRAM.
- Decodificacion especulativa con drafter MTP oficial embebido (etiqueta mtp, speculative-decoding).
- Adaptacion especifica para coreano con KO-LoRA (m=0.15), con opcion --lang-guard auto en VoltaXceed para bloquear fugas CJK no deseadas sin afectar a peticiones con prompts chinos/japoneses o con salida JSON/GBNF.
- Ejecucion con motores Xceed: CUDAXceed (hub unificado), VoltaXceed (V100/Titan V), TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed.
- Compatible con endpoints (tag endpoints_compatible).
- Capacidades adicionales como tool calling, reasoning, codigo o vision: no disponibles en la informacion proporcionada.

## Casos de uso
- Inferencia en GPUs Volta heredadas (Tesla V100 / Titan V): permite ejecutar un MoE de 35B totales y 3B activos con 12,45 GB en GPU y 11,52 GB de shard PLE en RAM, con el drafter MTP para incrementar el throughput; segun el autor, VTQ-5.1bpw alcanza hasta 663,5 tok/s exactos en 2x Tesla V100-SXM2-16GB.
- Asistentes en coreano con control de fuga linguistica: la capa KO-LoRA reduce las fugas de tokens extranjeros de 1,9206 % a 0,0219 %, adecuada para aplicaciones de atencion al cliente o generacion de contenido en coreano que deben evitar mezclar CJK no deseadas.
- Despliegue batch en parques de servidores con varias V100: el layout de dos capas sliceable permite repartir la capa 1 de bloques de 128 elementos entre GPU offload, PP, TP+EP y VRAM asimetrica sin recalcular.
- Pipelines de generacion estructurada con GBNF/JSON: el --lang-guard auto respeta las peticiones JSON/GBNF, por lo que se puede usar en backends que exigen salida parseable sin alterar tokens de formato.
- Pruebas comparativas de cuantizacion en investigacion: como build zero-imatrix, sirve para medir el impacto de VTQ 2,2 bpw frente a Q2_K y FITQ en el mismo modelo base, con footprint MoE un 19,0 % inferior a Q2_K segun el autor.
- Evaluacion de decodificacion especulativa con drafter MTP: escenario de banco de pruebas para medir aceleraciones de exactitud lossless frente a configuraciones sin MTP sobre una arquitectura MoE.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos reportados por el autor son metricas de cuantizacion (SQNR 10,21 dB en expertos VTQ_T2; footprint MoE -19,0 % frente a Q2_K) y de inferencia en 2x Tesla V100-SXM2-16GB con la variante VTQ-5.1bpw y DFlash2-B16: hasta 663,5 tok/s exactos, con una mejora de +10 % a +31,7 % sobre FITQ-5.1bpw y un consumo 20-25 W menor por tarjeta.

## Requisitos de hardware
- VRAM: nucleo en GPU de 12,45 GB y shard PLE de 11,52 GB en RAM compartida para la configuracion de referencia (Volta); tamano total del repo 24,0 GB.
- GPU objetivo principales: NVIDIA Volta (Tesla V100-SXM2-16GB, Titan V) con VoltaXceed; tambien soportado via forks en Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200) y Blackwell (B200/B300, RTX 50, DGX Spark) con CUDAXceed.
- Cabe en GPU consumer: si, en arquitecturas compatibles (sm_75 en adelante via forks; sm_70 Volta tambien soportado), aunque la VRAM disponible debe cubrir el nucleo en GPU mas el PLE en RAM.
- Motores de despliegue: CUDAXceed (hub), VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, y la herramienta VTQ para conversion. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 663,5 tok/s de salida exacta en el setup 2x V100-SXM2-16GB (TP-2 + DFlash2-B16) con VTQ-5.1bpw; no hay datos para la variante 2,2 bpw.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Cuantizacion / formato | Hardware objetivo |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw | 56,4B / 3B | no disponible | Apache 2.0 | GGUF VTQ 1.0 2,2 bpw | Volta y familias sm_70-sm_121a via Xceed |
| Qwen/Qwen4-35B-A3B | 56,4B / 3B | no disponible | no disponible | pesos sin cuantizar | no disponible |
| VTQ-5.1bpw (variante citada del autor) | 56,4B / 3B | no disponible | Apache 2.0 | GGUF VTQ 5,1 bpw | 2x Tesla V100-SXM2-16GB |
| FITQ-5.1bpw (variante citada del autor) | 56,4B / 3B | no disponible | no disponible | GGUF FitQ 5,1 bpw | 2x Tesla V100-SXM2-16GB |

## Limitaciones y advertencias
- Solo se soportan tres idiomas (ko, en, zh); el resto de idiomas puede producir fugas de tokens o salidas degradadas.
- El autor advierte de que sin --lang-guard auto persiste un 0,0219 % de probabilidad de fuga de tokens extranjeros pese al KO-LoRA.
- Requiere motores CUDAXceed/forks especificos; no se informa compatibilidad con llama.cpp, vLLM, Ollama o TGI, lo que limita su integracion en stacks convencionales.
- El cuantizacion 2,2 bpw es agresiva; no se publican benchmarks de calidad (MMLU, HumanEval, GSM8K) para verificar el impacto frente a variantes como VTQ-5.1bpw o Q2_K.
- La huella MoE es un 19,0 % inferior a Q2_K, pero la precision (SQNR 10,21 dB) no garantiza paridad de calidad con el modelo base BF16.
- Requiere reparto GPU vs RAM para el shard PLE; un despliegue en GPU unica con VRAM inferior a 12,5 GB no es viable segun los numeros del autor.
- No hay datos sobre sesgos, alineacion, temperatura o rendimiento bajo carga concurrente; en produccion conviene validar con la propia distribucion de prompts.
- La build hereda la licencia Apache 2.0, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia (no detallada en la informacion proporcionada).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork primario para V100/Titan V): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (herramienta de cuantizacion): https://github.com/wjsghk7664/VTQ
- Simulador interactivo de setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
