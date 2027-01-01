# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw

## Resumen
VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw es una cuantización GGUF de 3,4 bits por peso de Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 dentro de su ecosistema CUDAXceed / VoltaXceed. Emplea VTQ 1.0 (Volta Tensor-Core Lattice Quantization), un esquema de cuantización vectorial sin calibración (zero-imatrix) diseñado para ejecutarse de forma nativa en Tensor Cores de NVIDIA Volta (`sm_70`, V100 y Titan V), con dispatch también en Ampere, Ada, Hopper y Blackwell.
El modelo base es un MoE de 56.376.690.560 parámetros totales con 40 capas de tronco, dimensión oculta 2048, 256 expertos enrutados con 8 activos más 1 compartido y `d_ff = 512`; es decir, un ratio de activación muy bajo orientado a eficiencia en inferencia. El pack incluye además MTP (multi-token prediction) de diciembre y soporte de decodificación especulativa vía `DFlash2-B16`.
Su relevancia práctica es que permite ejecutar un MoE de 35 mil millones de parámetros activos (A3B) en tarjetas Volta de segunda mano con 16 GB de VRAM apoyándose en un shard PLE residente en RAM (`IQ4_NL`, 11,52 GB) y compresión extrema del resto de pesos. El repo ocupa 28,7 GB, con 1716 descargas y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (`qwen4exp`): 40 capas de tronco, `H = 2048`, 256 expertos enrutados, `d_ff = 512`, más MTP drafter |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); el nombre indica 35B / A3B |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (el nombre indica ~3B activos; dato exacto no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VTQ 1.0 `VTQ_T3` (`gate`/`up`) y `VTQ_T3P5` (`down`) para expertos enrutados; `Q8_0` para proyecciones densas; routers en `BF16`; shard PLE en `IQ4_NL`; media global de 3,4 bpw |
| Idiomas soportados | ko (coreano), en (inglés), zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (layout de dos capas: bloques de 128 elementos en disco, supertiles `[M=8 × K=128]` en carga) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es una red de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, de los cuales 8 se activan por token más un experto compartido, con dimensión de feed-forward de 512 y dimensión oculta de 2048. No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus ni si se aplicó RLHF o DPO en la información proporcionada.

La cuantización VTQ 1.0 es un esquema vectorial/en celosía (`lattice`) sin calibración (zero-imatrix) que genera GGUF v3. Se aplica una receta por tipo de tensor: `VTQ_T3` en `gate` y `up`, `VTQ_T3P5` en `down` de los expertos enrutados, con valores de SQNR de 16,17 y 18,92 dB respectivamente (equiparables o superiores a Q3_K_M / Q4_0), proyecciones densas en `Q8_0` con un mapeo KO-LoRA (`m=0.15`) y routers sin pérdida en `BF16`. El diseño de dos capas permite un layout de disco independiente por fila (100 % sliceable para offload en 1 GPU, pipeline parallelism, TP+EP y configuraciones asimétricas de VRAM) que se reordena en carga mediante `memcpy` O(1) a supertiles `[8 × 128]` para la instrucción `mma.sync.aligned.m8n8k4` de Volta, sin staging en SMEM, sin `__syncwarp`, sin multiplicaciones enteras y con HMMA directo de residuo central exacto `0.0f`. El paquete incluye el drafter MTP oficial de diciembre para decodificación especulativa.

## Capacidades
- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento multi-paso y soporte de decodificación especulativa con MTP (`DFlash2-B16`), que acelera la inferencia sin cambios en la salida.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema de motores CUDAXceed / VoltaXceed.
- Ejecución nativa en Tensor Cores Volta `sm_70` y mediante builds compatibles en Turing, Ampere, Ada, Hopper y Blackwell.
- Soporte de offload parcial y paralelismo tensor/pipeline/expert-parallel (layout sliceable por filas).
- Capacidades de function calling y agentes: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Inferencia económica sobre V100 de segunda mano: el pack está pensado para `2× Tesla V100-SXM2-16GB` en TP-2; el core GPU cabe en 17,15 GB y el shard PLE (11,52 GB) se resuelve en RAM. Es la vía para explotar hardware Volta barato con un MoE moderno.
- Servicio multilingüe coreano-inglés-chino: el modelo cubre los tres idiomas etiquetados (`ko`, `en`, `zh`), lo que permite atender bases de usuarios asiáticas con un único despliegue en lugar de tres modelos separados.
- Chat con baja latencia mediante decodificación especulativa: usar el drafter MTP incluido para generar varios tokens por paso del verificador; el autor reporta hasta 663,5 tok/s en `VTQ-5.1bpw` con TP-2, lo que da una referencia de orden de magnitud para entornos con throughput crítico.
- Clústeres con VRAM asimétrica o memoria heterogénea: el layout independiente por filas permite repartir capas entre GPU, RAM y nodos con PP o TP+EP, útil en montajes con tarjetas distintas o memoria host abundante.
- Prototipado en estaciones de trabajo con poca VRAM: el shard PLE en RAM (`IQ4_NL`) desplaza la memoria de embeddings/lookup fuera de la GPU y hace viable el modelo en configuraciones de 16-24 GB.
- Integración en pipelines propios de inferencia CUDA: los motores VoltaXceed, AmpereXceed, AdaXceed, HopperXceed o BlackwellXceed exponen kernels nativos para el layout VTQ, de modo que el modelo se puede empaquetar como servicio interno sin depender de frameworks generalistas.
- Evaluación y benchmarking de cuantizadores: el repositorio publica comparativas entre `VTQ` y `FITQ` a igual bpw, lo que lo convierte en una referencia útil para investigadores que midan el impacto de cuantización en modelos MoE.

## Benchmarks y rendimiento
El autor reporta un único dato experimental de throughput: en `2× Tesla V100-SXM2-16GB` con `TP-2` y `DFlash2-B16`, la variante `VTQ-5.1bpw` alcanza hasta **663,5 tok/s** de forma exacta y sin pérdida, entre un 10 % y un 31,7 % más rápida que `FITQ-5.1bpw`, con 20-25 W menos de consumo de GPU. Este dato corresponde a 5,1 bpw y a una configuración distinta del modelo publicado a 3,4 bpw; no es directamente extrapolable.

| Metrica | VX-Qwen4-35B-A3B-KO-VTQ | Notas |
|---|---|---|
| Throughput (VTQ-5.1bpw, 2×V100-SXM2-16GB, TP-2, DFlash2-B16) | 663,5 tok/s | Hasta; ganancia del 10 %-31,7 % frente a FITQ-5.1bpw |
| Consumo de GPU | 20-25 W menos que FITQ-5.1bpw | Dato del autor en la misma configuración |
| SQNR expertos enrutados | 16,17 / 18,92 dB (`gate`/`up` T3 y `down` T3P5) | Superior a Q3_K_M / Q4_0 según el autor |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM del core en GPU: 17,15 GB para el paquete completo en la configuración del autor; se añade un shard PLE `IQ4_NL` de 11,52 GB residente en RAM del sistema, por lo que hace falta al menos esa cantidad de memoria host libre.
- GPU objetivo principal: NVIDIA Volta `sm_70` (Tesla V100, Titan V), con configuración validada en `2× V100-SXM2-16GB`.
- GPU compatibles: Turing (`sm_75`: T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (`sm_80/86`: A100, CMP 170HX, RTX 30), Ada (`sm_89`: RTX 40, L40S, RTX 6000 Ada), Hopper (`sm_90a`: H100 SXM5/PCIe/NVL, H200, GH200) y Blackwell (`sm_100a/103a/120a/121a`: B200, B300, RTX PRO 6000, RTX 50, DGX Spark).
- ¿Cabe en GPU de consumo? El core de 17,15 GB no entra en tarjetas de 16 GB; entra en tarjetas de 24 GB con margen limitado y se puede trocear por filas para configuraciones asimétricas con offload en RAM.
- Motores de despliegue: CUDAXceed (hub unificado) y los forks por arquitectura (VoltaXceed como implementación nativa principal; TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed como compatibles). No se menciona soporte en la información proporcionada para vLLM, llama.cpp, Ollama ni TGI, y el layout VTQ requiere kernels específicos del ecosistema Xceed.
- Latencia y throughput: el único dato conocido es el del autor con VTQ-5.1bpw en 2× V100-SXM2-16GB (hasta 663,5 tok/s); no hay datos para el modelo a 3,4 bpw ni para GPU de consumo.
- Despliegue en nube: el autor enlaza plantillas de un clic para Vast.ai y RunPod con "GPU Gate" de 5 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw | 56,4 B totales (A3B) | No disponible | GGUF v3 VTQ 1.0 a 3,4 bpw | Apache 2.0 | Específico para Volta, ninguna cifra de benchmark de tarea publicada |
| Qwen/Qwen4-35B-A3B (base) | 56,4 B totales (A3B) | No disponible | Safetensors en BF16 (según el repo base; dato no verificado) | Apache 2.0 | Requiere ~112 GB en BF16; no entra en V100 de 16 GB |
| VTQ-5.1bpw (variante del mismo autor) | 56,4 B totales (A3B) | No disponible | GGUF v3 VTQ a 5,1 bpw | Apache 2.0 | Más calidad de cuantización, mayor tamaño; 663,5 tok/s en 2× V100-SXM2-16GB |
| FITQ-5.1bpw (referencia del autor) | 56,4 B totales (A3B) | No disponible | GGUF v3 FITQ | No disponible | Base de comparativa de throughput y consumo frente a VTQ-5.1bpw |

No se dispone de datos en la información proporcionada para construir una comparativa frente a modelos densos de tamaño equiparable (por ejemplo, en la franja de 30-35 B activos) con cifras de parámetros, contexto, benchmark y licencia. La comparación se limita por tanto a las variantes del propio base y a la del autor.

## Limitaciones y advertencias
- La cuantización a 3,4 bpw media introduce pérdida de fidelidad: los expertos enrutados con `VTQ_T3`/`VTQ_T3P5` tienen SQNR de 16,17 y 18,92 dB, niveles propios de formatos de 3-4 bits; puede haber degradación sensible en tareas de razonamiento, matemáticas y generación de código respecto al modelo BF16.
- El modelo base es un MoE: la precisión puede variar según el enrutado y el dominio, y no se han publicado evaluaciones de tarea por idioma.
- El shard PLE reside en RAM (11,52 GB en `IQ4_NL`); en máquinas con memoria host insuficiente o ancho de banda de PCIe limitado, el cuello de botella se desplaza a la memoria del sistema.
- El runtime requerido es específico del ecosistema CUDAXceed / VoltaXceed; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que complica la integración en stacks estándar y supone una dependencia de un ecosistema pequeño mantenido por una sola persona.
- La licencia Apache 2.0 del repo permite uso comercial, pero no se aclara si se heredan restricciones adicionales del modelo base Qwen4 ni si la licencia cubre los pesos derivados; conviene verificar la licencia del repositorio base antes de producción.
- Sesgos conocidos: no disponibles en la información proporcionada. La cobertura idiomática se limita a coreano, inglés y chino; no se garantiza comportamiento en castellano.
- Riesgo de alucinación: inherente a un modelo generativo cuantizado; no hay datos de evaluación en la información disponible.
- Los benchmarks de throughput del autor corresponden a otra variante (5,1 bpw) y a un hardware concreto; no deben extrapolarse al 3,4 bpw.
- Contexto máximo: no documentado, lo que impide dimensionar aplicaciones de ventana larga sin pruebas previas.
- El repo muestra 0 likes y un título con indicaciones de que se trata de una publicación de experimentación (`qwen4exp`); conviene validar sus resultados antes de usarlo en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (build nativo para V100): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Qwen4-35B-A3B-KO-VTQ-3.4bpw
- Plantilla en RunPod: https://runpod.io?ref=f5b5tjov
- Repositorio de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
