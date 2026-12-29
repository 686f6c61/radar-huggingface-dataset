# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw es una cuantizacion GGUF v3 del modelo Qwen/Qwen4-35B-A3B realizada por el usuario karwin7664 mediante VTQ 1.0 (Volta Tensor-Core Lattice Quantization), una tecnica de cuantizacion vectorial/de retícula sin calibracion (sin imatrix) a 3,7 bits por peso. El modelo base es un transformer de mezcla de expertos (MoE) con 56.376.690.560 parametros totales segun los metadatos del Hub: 40 capas troncales, dimension oculta H = 2048, 256 expertos enrutados con 8 activos mas 1 compartido, y d_ff = 512. La cuantizacion esta pensada especificamente para GPU NVIDIA Volta (sm_70, Tesla V100 y Titan V) y se distribuye junto a un motor de inferencia propio, VoltaXceed, mas un borrador MTP oficial embebido para decodificacion especulativa.

El problema que resuelve es la ejecucion de un modelo MoE de gran tamano en hardware Volta sin perder calidad de forma apreciable: segun la model card, el paquete ocupa 18,49 GB de nucleo en GPU mas un fragmento PLE de 11,52 GB residente en RAM compartida con cuantizacion IQ4_NL, y aplica un LoRA coreano (m=0,15) sobre las proyecciones densas que reduce la fuga de tokens extranos de 1,9206 % a 0,0219 % (factor 87,7x). Es relevante ahora porque permite reutilizar V100 de 16 GB en produccion con una receta reproducible y herramientas de codigo abierto (VTQ, CUDAXceed y sus forks por arquitectura) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, H = 2048, 256 expertos enrutados + 1 compartido, d_ff = 512) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 8 expertos enrutados + 1 compartido (A3B); cifra exacta de parametros activos no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0: VTQ_T3P5 en expertos MoE enrutados (gate/up y down), Q8_0 en proyecciones densas, BF16 en routers, IQ4_NL en el fragmento PLE en RAM; ~3,7 bpw |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 con bloques en disco de 128 elementos; repo de 30,0 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B (variante qwen4exp) es un transformer de mezcla de expertos con 40 capas troncales, 256 expertos enrutados de los que se activan 8 por token, 1 experto compartido y dimension de feed-forward d_ff = 512. Esta build conserva la estructura y cuantiza los expertos enrutados con la receta VTQ_T3P5 (gate/up y down) con un SQNR declarado de 18,92 dB, calificada por el autor como "Near-Q4_K_M" y un 19 % mas pequena en bloques MoE; las proyecciones densas se mantienen en Q8_0 sin perdida y los routers en BF16.

El entrenamiento del modelo base no se detalla en la informacion disponible: no se especifican volumen de tokens, composicion del dataset, ni si hubo RLHF o DPO. La innovacion tecnica de esta build es el diseno de dos capas: bloques GGUF independientes por fila de 128 elementos (capa 1, totalmente troceables para offload en 1 GPU, pipeline parallelism, TP+EP y VRAM asimetrica) que en carga se reordenan con memcpy O(1) a super-tiles Quadpair de [M=8 x K=128] para mma.sync.aligned.m8n8k4 de Volta (capa 2, sin staging en SMEM, sin __syncwarp, sin IMUL y con residuo central directo 0,0f en HMMA). Incluye ademas un LoRA coreano de m=0,15 sobre las proyecciones densas y un borrador MTP oficial (7 de diciembre) para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y codigo heredados del modelo base Qwen4-35B-A3B, sin cifras publicadas en la informacion disponible.
- Decodificacion especulativa mediante borrador MTP embebido; el autor reporta hasta 663,5 tok/s exactos sin perdida en 2x V100-SXM2-16GB con VTQ-5.1bpw y TP-2 mas DFlash2-B16.
- Multilingue en coreano, ingles y chino, con adaptacion coreana (KO-LoRA) y guardia de idioma (--lang-guard auto) que deja pasar peticiones JSON/GBNF estructuradas sin tocar.
- Compatibilidad con endpoints (tag endpoints_compatible) y servidores de inferencia.
- No se declaran capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Inferencia de un MoE de gran tamano en flotas de Tesla V100 existentes: el paquete VoltaXceed (18,49 GB en GPU + 11,52 GB PLE en RAM) permite ejecutar el modelo en 2x V100-SXM2-16GB sin reemplazar hardware.
- Atencion al cliente en coreano: el LoRA coreano reduce la fuga de tokens extranos un factor 87,7x, lo que hace fiable un asistente conversacional coreano con peticiones estructuradas en JSON/GBNF.
- Servicio de generacion con baja latencia: el borrador MTP embebido y el HMMA directo en Volta ofrecen hasta 663,5 tok/s en 2 GPU, adecuado para chat interactivo o generacion en batch de textos cortos.
- Despliegue en infraestructura con VRAM asimetrica: los bloques de 128 elementos sliceables permiten TP+EP y pipeline parallelism sobre GPU de distinto tamano, util en clústeres heterogeneos.
- Investigacion sobre cuantizacion lattice/vectorial: la receta VTQ 1.0 sin calibracion y el codigo de VTQ/CUDAXceed permiten reproducir y comparar recetas (VTQ vs FITQ) con SQNR medible.
- Trabalho multilingue ko/en/zh en un solo modelo: traduccion y generacion en los tres idiomas soportados, con guardia de idioma para evitar mezclas no deseadas en salidas controladas.
- Punto de partida para fine-tuning o LoRA sobre un MoE de 35B en entornos academicos: la licencia Apache 2.0 y el formato GGUF permiten inspeccion y adaptacion sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento citados son especificos de cuantizacion e inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| SQNR expertos MoE (gate/up) | 18,92 dB | VTQ_T3P5 |
| SQNR expertos MoE (down) | 18,92 dB | VTQ_T3P5 |
| Throughput especulativo | 663,5 tok/s exacto | 2x V100-SXM2-16GB, TP-2 + DFlash2-B16, build VTQ-5.1bpw |
| Ganancia frente a FITQ-5.1bpw | +10 % a +31,7 % | mismo setup, ahorro de 20-25 W por tarjeta |
| Reduccion de fuga de tokens extranos | 87,7x (1,9206 % -> 0,0219 %) | KO-LoRA m=0,15 |
| Fugas CJK con --lang-guard auto | 0/15 | VoltaXceed |

## Requisitos de hardware

- VRAM estimada: 18,49 GB de nucleo en GPU mas 11,52 GB de fragmento PLE IQ4_NL residente en RAM compartida (datos del autor para esta build).
- GPU recomendadas: Tesla V100 / Titan V (sm_70, objetivo principal VoltaXceed); compatibles Turing (T4, 2080 Ti, Quadro RTX), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell via los forks de CUDAXceed.
- En GPU consumer: por el tamano del nucleo cuantizado, 2x V100-SXM2-16GB aparece como configuracion reportada por el autor; compatibilidad con una unica tarjeta consumer de 24 GB no esta confirmada en la informacion disponible.
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed (nativo V100), TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed; VTQ como herramienta de cuantizacion. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no se menciona en la informacion disponible.
- Latencia y throughput: 663,5 tok/s en 2x V100-SXM2-16GB con TP-2 y DFlash2-B16 (build VTQ-5.1bpw); latencia individual no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw | 56,4B totales (A3B) | no disponible | SQNR 18,92 dB; 663,5 tok/s en 2x V100 | Apache 2.0 | GGUF via CUDAXceed/VoltaXceed |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (38,4B aprox. segun nombre) | no disponible | no disponible | Apache 2.0 | Hugging Face (pesos originales) |
| VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw | misma base | no disponible | 663,5 tok/s en 2x V100; hasta +31,7 % frente a FITQ-5.1bpw | Apache 2.0 | mismo ecosistema VTQ |
| FITQ-5.1bpw (referencia comparada por el autor) | misma base | no disponible | base de comparacion (mas lento y mayor consumo) | no disponible | no disponible |

No se dispone de datos para alinear benchmarks del base frente yu a la build cuantizada; la comparativa se limita a especificaciones y a las cifras reportadas por el autor.

## Limitaciones y advertencias

- La model card esta escrita por un autor individual y las cifras de rendimiento (663,5 tok/s, SQNR, reduccion de fugas) son declarativas: no hay benchmarks publicos independientes ni datasets de evaluacion en la informacion disponible.
- El modelo esta optimizado para Volta (sm_70) con VoltaXceed; en otras arquitecturas requiere usar los forks correspondientes de CUDAXceed, lo que condiciona el despliegue.
- La cuantizacion a 3,7 bpw de los expertos MoE con VTQ_T3P5 puede degradar tareas sensibles a precision numerica (matematicas, codigo de baja tolerancia) frente al modelo base; no hay evaluacion publicada.
- Requiere 18,49 GB en GPU mas 11,52 GB en RAM compartida: el rendimiento depende del ancho de banda de host y de la configuracion TP/EP, no solo de la GPU.
- La adaptacion KO-LoRA esta orientada a coreano; no hay datos de impacto en ingles o chino mas alla de la mencion de que el guardia de idioma deja pasar peticiones JSON/GBNF.
- Limitacion de contexto e idiomas adicionales no disponibles; no se confirma soporte de tool calling ni de agentes.
- Licencia Apache 2.0 en la metadata, sin restricciones comerciales conocidas; aun asi, conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de uso comercial en produccion.
- No hay garantias de reproducibilidad de los pesos exactos (el repo pesa 30,0 GB, superior al nucleo reportado) ni versionado de cuantizacion mas alla de la fecha de actualizacion (2026-12-28).

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (Volta sm_70): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (herramienta de cuantizacion): https://github.com/wjsghk7664/VTQ
- Configuracion interactiva de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
