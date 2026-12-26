# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw es una cuantizacion GGUF v3 especializada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 bajo licencia Apache 2.0. Emplea el esquema VTQ 1.0 (Volta Tensor-Core Lattice Quantization) a 2,2 bits por peso (bpw), disenado especificamente para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V) mediante el motor de inferencia VoltaXceed.

El modelo base es un transformer MoE con 40 capas de tronco, dimension oculta de 2048, 256 expertos enrutados con 8 activos mas 1 compartido y dimension de feed-forward de 512. Los metadatos del Hub reportan 56.376.690.560 parametros totales en pesos, y el repositorio ocupa 24,0 GB. La cuantizacion reduce el footprint MoE un 19% respecto a Q2_K y anade una adaptacion LoRA para coreano (m=0,15) que reduce la fuga de tokens extranjeros de 1,9206% a 0,0219% (factor 87,7x).

Es relevante porque permite ejecutar un MoE de la familia Qwen4 en hardware Volta, ampliamente disponible en entornos academicos y de segundo mercado, con decodificacion especulativa embebida (MTP oficial del 7 de diciembre) y un shard PLE residente en RAM compartida de 11,52 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas de tronco, H=2048, 256 expertos enrutados, 8 activos + 1 compartido, d_ff=512) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible (el identificador indica A3B, 3B activos, pero no se detalla en la informacion) |
| Longitud de contexto | No disponible (vocabulario draft de 64K para hangul; contexto completo no especificado) |
| Tipos de cuantizacion | VTQ 1.0 a 2,2 bpw: VTQ_T2 en expertos MoE enrutados, Q8_0 sin perdidas en proyecciones densas, BF16 en routers, IQ4_NL en shard PLE y expertos MTP |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh); capacidades CJK adicionales segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 con bloques de disco de 128 elementos, dispatos como Super-Tiles [M=8 x K=128] en tiempo de carga |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas, dimension oculta 2048, 256 expertos enrutados de los cuales 8 se activan por token mas 1 experto compartido, y dimension de feed-forward de 512. La cuantizacion VTQ 1.0 es un esquema de lattices vectoriales libre de calibracion (zero-imatrix) con diseno de doble capa: bloques GGUF independientes por fila de 128 elementos, segmentables al 100% para offload de 1 GPU, pipeline parallelism, tensor+expert parallelism y VRAM asimetrica, que se convierten en tiempo de carga mediante memcpy O(1) en Super-Tiles Quadpair compatibles con la instruccion `mma.sync.aligned.m8n8k4` de Volta, sin staging de SMEM, sin sincronizacion de warp, sin IMUL y con HMMA directo de precision exacta.

El recetario VTQ_T2 se aplica a las proyecciones gate, up y down de los expertos MoE enrutados con SQNR de 10,21/10,21 dB, mientras las proyecciones densas se mantienen en Q8_0 y los routers en BF16. Se incorpora una adaptacion LoRA para coreano (m=0,15) en las proyecciones densas Q8_0. La decodificacion especulativa se apoya en la capa MTP oficial `blk.40` embebida (de la actualizacion oficial del 7 de diciembre de 2026) cuantizada en Q8_0 densa e IQ4_NL en expertos, junto con un vocabulario draft de 64K que preserva el hangul. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional e instruccional en coreano, ingles y chino.
- Razonamiento de multiples pasos y uso de modo conversacional.
- Cuantizacion optimizada para GPUs Volta `sm_70` (V100, Titan V) con el motor VoltaXceed.
- Decodificacion especulativa mediante MTP oficial embebido (`blk.40`) y vocabulario draft de 64K para hangul.
- Adaptacion LoRA para coreano (m=0,15) que reduce fuga de tokens extranjeros de 1,9206% a 0,0219%.
- Compatibilidad con `--lang-guard auto` en VoltaXceed que filtra escapes CJK sin alterar peticiones JSON/GBNF estructuradas ni prompts en chino o japones.
- Soporte para peticiones estructuradas JSON/GBNF.
- Compatibilidad con el ecosistema Xceed (CUDAXceed, VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed).
- No se documenta soporte de tool calling, agentes, vision, audio ni parametros activos detallados en la informacion disponible.

## Casos de uso

- Atencion al cliente en coreano: el modelo responde en coreano con el LoRA KO (m=0,15) y el lenguaje guard auto que evitan fugas de tokens extranjeros, lo que resulta adecuado para produccion monolingue con deteccion de prompts cruzados.
- Generacion y edicion de codigo en produccion con salida estructurada JSON/GBNF: el soporte nativo de peticiones JSON/GBNF permite integrarlo en pipelines de validacion de respuestas sin post-procesado adicional.
- Despliegue economico en GPUs Volta: la disponibilidad de V100 de 16 o 32 GB en centros de datos academicos y mercados de segunda mano convierte este GGUF en una opcion viable para experimentacion cuando no se dispone de Ampere o superior.
- Investigacion en decodificacion especulativa: la inclusion del drafter MTP oficial embebido (`blk.40`) y el vocabulario draft de 64K permiten medir ganancias de throughput sin anadir GPUs ni modelos adicionales.
- Prototipado de asistentes multilingues ko/en/zh: el modelo cubre los tres idiomas en una sola ventana, lo que reduce el numero de despliegues para productos con audiencia en Corea, China y mercados angloparlantes.
- Evaluacion comparativa de cuantizaciones MoE: VTQ 2,2 bpw frente a Q2_K ofrece un 19% menos de footprint MoE, lo que permite investigar el compromiso calidad/velocidad en modelos MoE grandes sobre hardware limitado.
- Despliegue con offload shard PLE en RAM compartida: los 11,52 GB del shard IQ4_NL residen en memoria del sistema, lo que permite servir el modelo con 1 GPU Volta de 16 GB o combinaciones asimetricas.

## Benchmarks y rendimiento

Segun la model card, en `2x Tesla V100-SXM2-16GB` (TP-2 + DFlash2-B16) con cuantizacion VTQ-5.1bpw se alcanza hasta 663,5 tok/s sin perdida exacta, entre +10% y +31,7% mas rapido que FITQ-5.1bpw, consumiendo entre 20 y 25 W menos por tarjeta. La informacion proporcionada no detalla resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad para la variante 2,2bpw.

## Requisitos de hardware

- VRAM estimada: el nucleo de GPU ocupa 12,45 GB, mas 11,52 GB del shard PLE IQ4_NL residente en RAM compartida; el repo completo ocupa 24,0 GB.
- GPU recomendadas: Tesla V100-SXM2-16GB (configuracion objetivo con 2 tarjetas TP-2) y Titan V; tambien compatible con Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark).
- Consumer GPU: cabe en tarjetas Volta de 16 GB combinadas con el shard PLE en RAM, sujeto a la configuracion y offload.
- Opciones de despliegue: CUDAXceed (hub unificado sm_61..sm_121a), VoltaXceed (V100/Titan V, sm_70), TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed; la herramienta VTQ permite generar estas cuantizaciones.
- Latencia y throughput: hasta 663,5 tok/s en `2x Tesla V100-SXM2-16GB` con VTQ-5.1bpw; para 2,2 bpw no se reportan cifras especificas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw | 56,38B totales (3B activos segun nombre A3B) | No disponible | 663,5 tok/s en 2x V100 con VTQ-5.1bpw | Apache 2.0 | Hugging Face, CUDAXceed/VoltaXceed |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | Base sin cuantizar | No disponible en la informacion | Hugging Face |
| FITQ-5.1bpw (referencia citada) | Mismo modelo base | No disponible | Entre 10% y 31,7% mas lento que VTQ-5.1bpw | No disponible | No disponible |
| Q2_K (comparativa de huella) | Mismo modelo base | No disponible | Huella MoE 19% mayor que VTQ 2,2bpw | No disponible | Formato GGUF estandar |

## Limitaciones y advertencias

- Riesgo de alucinacion: inherente a los modelos generativos de lenguaje; no hay evaluaciones en la informacion proporcionada.
- Fuga de idioma: la model card documenta fuga base de tokens extranjeros de 1,9206% sin LoRA, reducida a 0,0219% con el LoRA KO; requiere `--lang-guard auto` para llevar los escapes CJK a 0/15.
- Contexto: la longitud completa de contexto no se especifica; el vocabulario draft de 64K es para hangul, no para la ventana completa.
- Idiomas soportados: solo ko, en y zh; prompts en japones se mencionan como excepcion pasante en el guard, pero no hay capacitacion declarada en ese idioma.
- Hardware: el diseno esta optimizado para Volta (V100/Titan V); otros arquitecturas requieren los forks correspondientes de Xceed o ejecucion portable.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse independientemente por su propia licencia y terminos.
- Benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de calidad para la cuantizacion 2,2bpw en la informacion disponible.
- Senales de riesgo: el autor no tiene likes y el repo se publico muy recientemente (13 de diciembre de 2026); las cifras de throughput mencionadas corresponden a la variante 5,1bpw, no a 2,2bpw.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Drafter auxiliar citado: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 (enlace truncado en la model card original)
