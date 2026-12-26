# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw es una cuantizacion GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. Se trata de un modelo MoE (Mixture of Experts) de 56.376.690.560 parametros totales, con 40 capas de tronco, dimension oculta H = 2048, 256 expertos enrutados de los que 8 estan activos mas 1 experto compartido, y d_ff = 512. La cuantizacion emplea bloques de 128 elementos con receta VTQ_T3P5 en los expertos MoE enrutados y proyecciones densas en Q8_0, con routers en BF16.

El modelo esta disenado especificamente para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V) mediante el motor VoltaXceed, con un nucleo de GPU de 18,49 GB y un shard PLE IQ4_NL de 11,52 GB residente en RAM compartida. Incluye un drafter MTP oficial embebido (capa blk.40 de la actualizacion oficial del 7 de diciembre de 2026) y una adaptacion al coreano mediante KO-LoRA (m = 0.15) integrada en las proyecciones densas Q8_0, que reduce la fuga de tokens extranjeros en un factor de 87,7x.

Su relevancia radica en ofrecer una via de despliegue de un modelo MoE de gran tamano en hardware Volta, que carece de soporte nativo para cuantizaciones modernas en los motores habituales, combinando decodificacion especulativa, un diseno de bloques orientado a offload y paralelismo, y un enfoque de cuantizacion sin calibracion (zero-imatrix).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4exp): 40 capas de tronco, H = 2048, d_ff = 512, 256 expertos enrutados, 8 activos, 1 compartido |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 8 expertos + 1 compartido por token (cifra exacta de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 a 3,7 bpw (VTQ_T3P5 en expertos enrutados), Q8_0 en proyecciones densas, IQ4_NL en shard PLE, BF16 en routers, Q8_0 + IQ4_NL en capa MTP |
| Idiomas soportados | ko, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (VTQ 1.0) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de tronco, dimension oculta de 2048, 256 expertos enrutados (8 activos por token) mas un experto compartido, y dimension de feed-forward de 512. La variante publicada por karwin7664 aplica cuantizacion VTQ 1.0 sin calibracion (zero-imatrix) con receta VTQ_T3P5 tanto en las proyecciones gate/up como en down de los expertos MoE enrutados, con un SQNR de 18,92 / 18,92 dB, un grado cercano a Q4_K_M y bloques MoE un 19 % mas pequenos. Las proyecciones densas se mantienen en Q8_0 sin perdida e incorporan una LoRA coreana (KO-LoRA, m = 0.15), mientras que los routers permanecen en BF16.

La innovacion tecnica principal es el diseno de dos capas "All-Topology": los bloques de disco GGUF de 128 elementos independientes por fila (capa 1) son 100 % divisibles para offload a 1 GPU, pipeline parallelism, tensor + expert parallelism y configuraciones asimetricas de VRAM, y se reordenan en tiempo de carga mediante memcpy O(1) en super-tiles Quadpair [M = 8 x K = 128] para la instruccion Volta mma.sync.aligned.m8n8k4 (capa 2), sin staging en SMEM, sin __syncwarp, sin IMUL y con residuo central exacto 0.0f via Direct-HMMA 0x6000. Ademas, el paquete incluye la capa MTP oficial blk.40 de la actualizacion del 7 de diciembre de 2026 de Qwen/Qwen4-35B-A3B para decodificacion especulativa, junto con un vocabulario de borrador de 64K que preserva Hangul. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino, con adaptacion especifica al coreano mediante KO-LoRA.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (sin benchmarks publicados en la informacion disponible).
- Decodificacion especulativa nativa mediante la capa MTP oficial embebida (blk.40), con soporte de drafter auxiliar opcional (karwin7664/Qwen4-35B-A3B-KO-DMTP-v3).
- Proteccion de idioma (lang-guard) en el motor VoltaXceed: con --lang-guard auto se reportan 0/15 fugas CJK y se dejan pasar sin alterar prompts en chino/japones y peticiones estructuradas JSON/GBNF.
- Soporte de salidas estructuradas mediante JSON y gramaticas GBNF.
- Compatibilidad con endpoints (tag endpoints_compatible) y con la pila de motores Xceed: CUDAXceed, VoltaXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno en coreano con baja fuga de tokens extranjeros gracias a la KO-LoRA (reduccion de 87,7x en probabilidad de fuga) y al lang-guard del motor, lo que reduce respuestas con caracteres chinos o japoneses espurios.
- Despliegue en infraestructura Volta existente: permite servir un MoE de 56B parametros totales en Tesla V100 o Titan V usando VoltaXceed, con 18,49 GB en GPU y 11,52 GB en RAM compartida, aprovechando hardware que no soporta las cuantizaciones habituales de los motores modernos.
- Generacion de codigo y asistentes de desarrollo: el modelo base Qwen4-35B-A3B esta orientado a generacion de texto y codigo; la cuantizacion a 3,7 bpw reduce el coste de memoria manteniendo proyecciones densas en Q8_0 sin perdida.
- Procesamiento de documentos en chino e ingles: el soporte trilingue (ko, en, zh) y las salidas estructuradas JSON/GBNF permiten extraer campos de formularios o clasificar documentos con formato garantizado.
- Inferencia de alto rendimiento con decodificacion especulativa: en 2x Tesla V100-SXM2-16GB con TP-2 y DFlash2-B16, la variante VTQ-5.1bpw alcanza hasta 663,5 tok/s exactos sin perdida, un 10 % a 31,7 % mas rapida que FITQ-5.1bpw con 20 a 25 W menos por tarjeta; este modelo de 3,7 bpw reduce aun mas la huella de memoria.
- Servicio de chat multilingue con control de idioma: combinando el vocabulario de borrador de 64K que preserva Hangul y el lang-guard, es adecuado para productos donde el usuario coreano debe recibir respuestas exclusivamente en coreano aunque el prompt contenga texto en otros idiomas.
- Investigacion en cuantizacion: el modelo sirve como referencia reproducible de VTQ 1.0 sin calibracion (zero-imatrix) para comparar SQNR, velocidad y consumo energetico frente a otras recetas de cuantizacion en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es el de la variante VTQ-5.1bpw en 2x Tesla V100-SXM2-16GB con TP-2 y DFlash2-B16: hasta 663,5 tok/s exactos sin perdida, entre un 10 % y un 31,7 % mas rapida que FITQ-5.1bpw, con 20 a 25 W menos de consumo por tarjeta. No se reportan cifras equivalentes para este build de 3,7 bpw.

## Requisitos de hardware

- VRAM estimada: el autor indica 18,49 GB de nucleo en GPU mas 11,52 GB de shard PLE IQ4_NL en RAM compartida para el despliegue en Volta con VoltaXceed; el tamano total del repositorio es de 30,0 GB.
- GPU objetivo principal: NVIDIA Volta sm_70 (Tesla V100 y Titan V) mediante VoltaXceed.
- GPUs compatibles: Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, CMP 170HX, RTX 30), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark) mediante los forks correspondientes de Xceed.
- Cabe en GPU de consumo: si, en tarjetas Turing, Ampere, Ada y Blackwell de gama alta mediante los forks compatibles; el requisito de 18,49 GB de nucleo en GPU excede la VRAM de una RTX 4090 (24 GB) solo si se anade el shard en RAM, por lo que el despliegue en consumo depende de la configuracion de offload.
- Opciones de despliegue: CUDAXceed (hub unificado) y los forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed; la cuantizacion se genera con la herramienta VTQ. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: hasta 663,5 tok/s en 2x Tesla V100-SXM2-16GB con TP-2 y DFlash2-B16 para la variante VTQ-5.1bpw; no hay datos para este build de 3,7 bpw.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw | 56,38B totales (MoE, 8 activos + 1 compartido) | no disponible | 663,5 tok/s en variante VTQ-5.1bpw (2x V100, TP-2) | apache-2.0 | GGUF v3 en Hugging Face, 469 descargas |
| Qwen/Qwen4-35B-A3B (base) | 56,38B totales (MoE) | no disponible | no disponible | no disponible | Hugging Face |
| Variante VTQ-5.1bpw del mismo autor | 56,38B totales (MoE) | no disponible | 663,5 tok/s, 10-31,7 % mas rapida que FITQ-5.1bpw | apache-2.0 | GGUF en Hugging Face |
| FITQ-5.1bpw (referencia comparativa) | no disponible | no disponible | Referencia base de la comparativa de velocidad | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo cuantizado a 3,7 bpw: aunque las proyecciones densas se mantienen en Q8_0 sin perdida, los expertos MoE enrutados usan VTQ_T3P5 (SQNR 18,92 dB), lo que implica una perdida de precision frente al modelo base en BF16.
- Dependencia de un ecosistema propietario de inferencia: el rendimiento y las optimizaciones descritas (super-tiles Volta, lang-guard, decodificacion especulativa MTP) requieren los motores Xceed; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Cobertura idiomatica limitada a coreano, ingles y chino; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- La adaptacion KO-LoRA y el lang-guard estan orientados a reducir fugas de tokens extranjeros en coreano; su efecto sobre la calidad en ingles y chino no esta cuantificado en la informacion disponible.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este build, por lo que la evaluacion de calidad frente al modelo base no es verificable con los datos disponibles.
- Riesgo de alucinacion: no documentado por el autor; debe asumirse el riesgo habitual de los modelos de lenguaje de este tamano.
- Sesgos conocidos: no disponible.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia que debe verificarse antes de desplegar en produccion.
- El repositorio tiene un unico autor (karwin7664) con 0 likes y 469 descargas; la madurez del proyecto y el soporte a largo plazo no estan garantizados.
- El despliegue requiere dividir el modelo entre VRAM de GPU (18,49 GB) y RAM compartida (11,52 GB), lo que anade latencia dependiente del ancho de banda del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Drafter auxiliar: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
