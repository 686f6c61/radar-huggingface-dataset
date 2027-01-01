# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw es una cuantización GGUF v3 del modelo Qwen/Qwen4-35B-A3B, desarrollada por el usuario karwin7664 mediante su esquema VTQ 1.0 (Volta Tensor-Core Lattice Quantization), un método de cuantización vectorial/entramado sin calibración (zero-imatrix) orientado específicamente a GPUs NVIDIA Volta (Tesla V100 y Titan V, `sm_70`).

El modelo original es un transformer MoE con 40 capas de tronco, dimensión oculta H = 2048, 256 expertos enrutados de los que se activan 8 más 1 compartido, y `d_ff = 512` (denominación `qwen4exp`). Esta versión emplea una receta mixta: `VTQ_T4` en las proyecciones `gate`/`up` de los expertos, `VTQ_T5` en las proyecciones `down`, proyecciones densas en `Q8_0` con una LoRA ligera (KO-LoRA, m=0.15) y routers en BF16.

Es relevante porque demuestra cómo ejecutar un MoE de ~35.000 millones de parámetros activos (56.376.690.560 parámetros totales según los metadatos del Hub) en hardware Volta mediante un layout de bloques de 128 elementos que se reordena en tiempo de carga a super-tiles `mma.sync.m8n8k4`, junto con un borrador MTP oficial de diciembre y decodificación especulativa. La cuantización se publica a 4,5 bits por peso (con variantes VTQ-5.1bpw mencionadas en la model card) y soporta coreano, inglés y chino.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp): 40 capas de tronco, H=2048, 256 expertos enrutados / 8 activos + 1 compartido, d_ff=512 |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 a 4,5 bpw (VTQ_T4 en gate/up, VTQ_T5 en down), Q8_0 en proyecciones densas, BF16 en routers; se menciona también una variante VTQ-5.1bpw; shard PLE en IQ4_NL |
| Idiomas soportados | ko, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (bloques de 128 elementos, compatibles con el ecosistema Xceed/CUDAXceed) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas, 256 expertos enrutados (8 activos más uno compartido) y dimensión de feed-forward de 512. Esta cuantización preserva los routers en BF16 para no degradar el enrutamiento y aplica cuantización VTQ por bloques de 128 elementos; el layout de disco es independiente de filas (totalmente divisible para offload a 1 GPU, PP, TP+EP y VRAM asimétrica) y se transforma en tiempo de carga con `memcpy` O(1) a super-tiles `mma.sync.aligned.m8n8k4` para Volta, sin staging en memoria compartida ni `__syncwarp`. La receta VTQ_T4 (gate/up) y VTQ_T5 (down) reporta SQNR de 22,31 / 28,36 dB, equivalente a grado Q5_K_M.

La model card no detalla el corpus de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO). Incluye un borrador MTP (multi-token prediction) oficial de diciembre para decodificación especulativa; en 2× Tesla V100-SXM2-16GB con TP-2 y DFlash2-B16 se reportan hasta 663,5 tok/s con la variante VTQ-5.1bpw, entre un +10 % y un +31,7 % más rápida que FITQ-5.1bpw. La cuantización emplea KO-LoRA (m=0.15) sobre las proyecciones densas.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento y generación de código (heredados del modelo base; no se detallan evaluaciones).
- Decodificación especulativa mediante borrador MTP oficial integrado.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline `text-generation`.
- Ejecución nativa en GPUs Volta (`sm_70`) y compatible con Turing, Ampere, Ada, Hopper y Blackwell mediante los forks de Xceed.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en infraestructura Volta existente: permite servir un MoE de ~35B en Tesla V100 (16 GB) repartiendo 21,85 GB de núcleo en GPU y 11,52 GB de shard PLE en RAM, evitando migrar a Ampere u Hopper.
- Atención al cliente en coreano: el modelo está ajustado y cuantizado específicamente para coreano (tag `korean`), con soporte adicional de inglés y chino para clientes multilingües.
- Inferencia de alto rendimiento con decodificación especulativa: el borrador MTP integrado alcanza hasta 663,5 tok/s en 2× V100 con TP-2, adecuado para cargas interactivas con latencia estricta.
- Servicio multiusuario con VRAM asimétrica: el layout por bloques de 128 elementos permite offload parcial y TP+EP, útil en clústeres con GPUs de distinta capacidad.
- Evaluación de cuantización sin calibración: el método VTQ 1.0 (zero-imatrix) permite reproducir cuantizaciones de modelos Qwen4 MoE sin dataset de calibración.
- Integración en pipelines de generación de texto vía endpoints compatibles (por ejemplo, servicios gestionados o gateways compatibles con la API de chat).
- Prototipado de agentes conversacionales en entornos de investigación con presupuesto de cómputo limitado (aprovechando la reducción de 56,4B a ~33,4 GB en disco).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son el SQNR de la cuantización (22,31 / 28,36 dB) y el rendimiento de decodificación especulativa en 2× Tesla V100-SXM2-16GB (hasta 663,5 tok/s con VTQ-5.1bpw, +10 % a +31,7 % frente a FITQ-5.1bpw).

## Requisitos de hardware

- VRAM del núcleo en GPU: 21,85 GB según la model card (shard PLE en RAM: 11,52 GB en IQ4_NL).
- Tamaño del repositorio: 33,4 GB.
- GPU objetivo principal: NVIDIA Volta `sm_70` (Tesla V100 SXM2/PCIe, Titan V).
- Compatibilidad nativa/portable: Turing (T4, 2080 Ti, Quadro RTX), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200, GH200) y Blackwell (B200, RTX 50, DGX Spark) mediante CUDAXceed o los forks por arquitectura.
- En consumer GPU: no cabe en una única RTX 4090 (24 GB) sin offload adicional; en V100-16GB requiere repartir el núcleo entre GPU y RAM o usar TP-2.
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed (V100/Titan V), forks TuringXceed/AmpereXceed/AdaXceed/HopperXceed/BlackwellXceed, y plantillas 1-Click de Vast.ai y RunPod.
- Throughput: hasta 663,5 tok/s con decodificación especulativa en 2× V100-SXM2-16GB con TP-2 y DFlash2-B16 (variante VTQ-5.1bpw).

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw (esta ficha) | 56,38B | no disponible | 663,5 tok/s (spec. dec. en 2× V100) | Apache 2.0 | Hugging Face + engines Xceed |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |
| Variante FITQ-5.1bpw (mencionada) | no disponible | no disponible | ~10-31,7 % menor que VTQ-5.1bpw | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni riesgo de alucinación.
- La cuantización a 4,5 bpw introduce pérdida respecto a BF16 (SQNR de 22,31/28,36 dB en expertos), aunque el autor la equipara a Q5_K_M.
- El soporte de idiomas se limita a coreano, inglés y chino; no se garantiza calidad en castellano.
- La longitud de contexto y los datos de entrenamiento del modelo base no están disponibles, lo que impide dimensionar tareas de contexto largo.
- El modelo depende del ecosistema de motores Xceed (CUDAXceed y forks) para el layout nativo Volta; la compatibilidad con llama.cpp u otros motores estándar no se menciona.
- Los datos de rendimiento (663,5 tok/s) corresponden a la variante VTQ-5.1bpw y a una configuración concreta (2× V100-SXM2-16GB, TP-2, DFlash2-B16), no a esta misma cuantización de 4,5 bpw.
- La licencia Apache 2.0 permite uso comercial, si bien conviene verificar los términos de los repositorios de los engines (CUDAXceed/VTQ).
- Es una adaptación (quantization) orientada a coreano con KO-LoRA; el comportamiento en inglés y chino puede diferir del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- VTQ (herramienta de cuantización): https://github.com/wjsghk7664/VTQ
- Plantilla Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Qwen4-35B-A3B-KO-VTQ-4.5bpw
- RunPod: https://runpod.io?ref=f5b5tjov
