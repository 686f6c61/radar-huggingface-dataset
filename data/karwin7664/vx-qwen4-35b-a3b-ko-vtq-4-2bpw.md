# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw es una version cuantizada en GGUF v3 del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el autor karwin7664 dentro del ecosistema de herramientas Xceed (CUDAXceed/VoltaXceed). Emplea un esquema propio de cuantizacion vectorial en red (VTQ 1.0, "Volta Tensor-Core Lattice Quantization") a 4,2 bits por peso, sin calibracion (zero-imatrix), disenado para ejecutarse de forma nativa en GPU NVIDIA Volta (sm_70, Tesla V100 y Titan V). El checkpoint ocupa 32,0 GB en el repositorio y declara 56.376.690.560 parametros en los metadatos del Hub.

El modelo base es un transformer de mezcla de expertos con 40 capas de tronco, dimension oculta H = 2048, 256 expertos enrutados de los que se activan 8 mas 1 experto compartido, y d_ff = 512. Sobre esa base, esta build incorpora una adaptacion al coreano (KO-LoRA m=0.15) integrada en las proyecciones densas, un drafter MTP oficial embebido (blk.40, actualizacion del 7 de diciembre de 2026) y un vocabulario de borrador de 64K que preserva Hangul.

Su relevancia practica es que permite ejecutar un MoE de ~56.000 millones de parametros totales en tarjetas Volta de 16 GB mediante un reparto de 20,50 GB de nucleo en GPU y 11,52 GB de shard PLE IQ4_NL residente en RAM compartida, con licencia Apache 2.0 y soporte de los tres idiomas declarados (coreano, ingles y chino).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp): 40 capas de tronco, H = 2048, 256 expertos enrutados con 8 activos + 1 compartido, d_ff = 512 |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (el numero exacto de parametros activos no esta publicado) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona un vocabulario de borrador de 64K, que no es la ventana de contexto) |
| Tipos de cuantizacion | VTQ 1.0 a 4,2 bits por peso: VTQ_T4 en expertos enrutados (gate/up y down), Q8_0 en proyecciones densas, BF16 en routers, IQ4_NL en el shard PLE en RAM y en los expertos del MTP; formato GGUF v3 |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (bloques de 128 elementos en disco, reorganizados en super-tiles [M=8 x K=128] al cargar) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base Qwen4-35B-A3B; los datos disponibles se refieren integramente a la cuantizacion y al ajuste posterior. El checkpoint es una conversion sin calibracion (zero-imatrix) del modelo base mediante la herramienta VTQ (wjsghk7664/VTQ). La receta VTQ_T4 se aplica a los expertos MoE enrutados y reporta un SQNR de 21,83 dB en gate/up y 21,83 dB en down, con bloques MoE un 8,3 % mas pequenos que Q4_K_M y calidad declarada de grado Q5_0+. Las proyecciones densas se mantienen en Q8_0 sin perdida y los routers en BF16.

La innovacion tecnica principal es la organizacion en dos capas: los bloques GGUF de 128 elementos independientes por fila (capa 1) permiten dividir el modelo entre 1 GPU con offload, PP, TP+EP y configuraciones de VRAM asimetrica; al cargar, un memcpy O(1) los reorganiza en super-tiles [M=8 x K=128] compatibles con la instruccion mma.sync.aligned.m8n8k4 de Volta (capa 2), con 0 B de staging en SMEM, 0 __syncwarp, 0 IMUL y residual de centro exacto 0.0f mediante Direct-HMMA 0x6000. Ademas, las proyecciones densas incorporan una LoRA coreana (m=0.15) que, segun el autor, reduce la probabilidad de fuga de tokens extranjeros en 87,7 veces (de 1,9206 % a 0,0219 %), y el checkpoint incluye la capa MTP oficial blk.40 del modelo base (actualizacion del 7 de diciembre de 2026) en Q8_0 denso e IQ4_NL en expertos.

## Capacidades

- Generacion de texto conversacional multilingue en coreano, ingles y chino.
- Decodificacion especulativa nativa mediante el drafter MTP oficial embebido (blk.40) y compatibilidad con drafters auxiliares externos como karwin7664/Qwen4-35B-A3B-KO-DMTP-v3.
- Vocabulario de borrador de 64K con preservacion de Hangul (qwen4_ko_vocab64k_ids.txt) para acelerar la generacion en coreano.
- Filtro de fuga de idioma (--lang-guard auto en VoltaXceed): segun el autor, elimina las fugas CJK en 15 de 15 casos mientras deja pasar sin cambios prompts en chino, japones y peticiones estructuradas JSON/GBNF.
- Soporte de salidas estructuradas mediante JSON y gramaticas GBNF, segun la model card.
- Compatibilidad declarada con endpoints (tag endpoints_compatible) y con los motores Xceed para sm_61 a sm_121a, MoE y densos.
- Razonamiento de varios pasos o tool calling: no documentado de forma explicita en la informacion disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Atencion al cliente en coreano: el ajuste KO-LoRA y el filtro --lang-guard permiten mantener las respuestas en coreano sin fugas de caracteres chinos o japoneses, algo critico en produccion con usuarios finales.
- Generacion de codigo y salidas estructuradas: el soporte de JSON/GBNF lo hace apto para rellenar plantillas, extraer campos de documentos y alimentar APIs internas con respuestas parseables.
- Despliegue en infraestructura Volta existente: permite reaprovechar Tesla V100 o Titan V, GPUs sin Tensor Cores BF16, ejecutando un MoE de 56B totales con 20,50 GB en GPU y 11,52 GB en RAM.
- Servicio de alto throughput con decodificacion especulativa: con TP-2 y DFlash2-B16 sobre 2x V100-SXM2-16GB, la variante VTQ-5.1bpw alcanza hasta 663,5 tok/s exactos sin perdida, con 20 a 25 W menos de consumo por tarjeta que FITQ-5.1bpw; el MTP embebido reduce la latencia en generacion interactiva.
- Asistente bilingue coreano-ingles para documentacion tecnica: la combinacion de contexto largo del modelo base y la preservacion de Hangul en el vocabulario de borrador facilita resumenes y traducciones tecnicas.
- Prototipado y evaluacion de investigacion sobre cuantizacion en red: el checkpoint sirve como referencia reproducible para comparar SQNR, tamano de bloque y rendimiento frente a Q4_K_M u otros esquemas en tarjetas antiguas.
- Despliegue con VRAM asimetrica: el layout de bloques independientes por fila permite repartir capas entre una GPU y RAM o entre GPU heterogeneas con offload parcial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento publicados son de inferencia: hasta 663,5 tok/s exactos sin perdida con la variante VTQ-5.1bpw en 2x Tesla V100-SXM2-16GB (TP-2 + DFlash2-B16), un 10 % a 31,7 % mas rapida que FITQ-5.1bpw y con 20 a 25 W menos por tarjeta; y SQNR de 21,83 dB en gate/up y down de los expertos. Para esta build concreta de 4,2 bpw no se publican cifras de tok/s.

## Requisitos de hardware

- Reparto indicado por el autor: 20,50 GB de nucleo en GPU mas 11,52 GB de shard PLE IQ4_NL en RAM compartida; el repositorio completo ocupa 32,0 GB.
- GPU objetivo principal: NVIDIA Volta sm_70 (Tesla V100 y Titan V). La documentacion cita configuraciones de 2x Tesla V100-SXM2-16GB en TP-2.
- GPUs compatibles segun los forks del ecosistema Xceed: sm_61 a sm_121a, incluyendo Turing (2080 Ti, T4, Quadro RTX), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Blackwell (B200, RTX 50, DGX Spark).
- Cabida en GPU de consumo: no hay confirmacion explicita; con 4,2 bpw y un reparto que depende de RAM compartida, el limite practico es el de las tarjetas objetivo citadas (16 GB en V100), o tarjetas con VRAM equivalente o superior y RAM del sistema suficiente para el shard PLE.
- Motores previstos: CUDAXceed (hub unificado), VoltaXceed (nativo Volta), TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed; la model card no menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no puede darse por supuesta al tratarse de cuantizacion VTQ propietaria.
- Latencia y throughput: hasta 663,5 tok/s con decodificacion especulativa en 2x V100-SXM2-16GB (variante 5.1 bpw); sin datos para la variante 4,2 bpw.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Notas |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw | 56,38B totales (8+1 expertos activos) | No disponible | SQNR 21,83 dB; hasta 663,5 tok/s en la variante 5.1 bpw sobre 2x V100 | Apache 2.0 | Cuantizacion VTQ 1.0 a 4,2 bpw, Ko-LoRA y MTP embebido; requiere motores Xceed |
| VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw (misma familia) | 56,38B totales | No disponible | 663,5 tok/s exactos con DFlash2-B16 en 2x V100 | Apache 2.0 | Mayor precision (5,1 bpw), mas memoria; comparacion directa con FITQ-5.1bpw (+10 % a +31,7 % de velocidad) |
| Qwen/Qwen4-35B-A3B (modelo base) | 56,38B totales | No disponible | No disponible | Apache 2.0 | Pesos sin cuantizar; no ejecutable en V100 de 16 GB por memoria |
| Alternativas GGUF estandar (p. ej. Q4_K_M del mismo base) | 56,38B totales | No disponible | No disponible en esta ficha | Apache 2.0 | Bloques MoE un 8,3 % mayores que VTQ_T4 segun el autor; sin Ko-LoRA ni MTP embebido |

## Limitaciones y advertencias

- La cuantizacion VTQ 1.0 es propietaria del ecosistema Xceed: no hay evidencia en la informacion disponible de que estos pesos se puedan cargar en llama.cpp, vLLM, Ollama o TGI. El uso queda ligado a CUDAXceed/VoltaXceed y sus forks.
- Las metricas de calidad y velocidad (SQNR 21,83 dB, 663,5 tok/s, reduccion de fugas de tokens) provienen de la model card del autor y no se han verificado de forma independiente.
- El modelo es un MoE de 56,38B parametros totales con 8+1 expertos activos; las cifras de throughput anteriores corresponden a la variante 5,1 bpw con decodificacion especulativa y TP-2, no a esta build de 4,2 bpw.
- Riesgo de alucinacion inherente a la generacion de texto: la model card no incluye evaluaciones que lo cuantifiquen.
- Los idiomas soportados son coreano, ingles y chino; el castellano no figura entre los declarados, por lo que su calidad no esta garantizada.
- El filtro --lang-guard auto y la ganancia de 87,7 veces en la reduccion de fugas dependen del motor VoltaXceed concreto; fuera de ese motor no se documenta su funcionamiento.
- La licencia Apache 2.0 del repositorio no cubre necesariamente las dependencias del ecosistema CUDAXceed/VoltaXceed, cuya licencia no aparece en la informacion disponible; conviene revisarla antes de un uso comercial.
- El vocabulario de borrador de 64K y el MTP estan orientados a coreano y a la decodificacion especulativa; su comportamiento con otros idiomas no se detalla.
- La fecha del checkpoint y del MTP (actualizacion oficial del 7 de diciembre de 2026) implica un modelo base muy reciente: la documentacion de terceros, benchmarks y herramientas de soporte pueden ser escasas.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter auxiliar mencionado: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
