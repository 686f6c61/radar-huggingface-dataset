# Beling86/Hy4.1-Flash-3.0BPW

## Resumen

Hy4.1-Flash-3.0BPW es una cuantización de precisión mixta del modelo base tencent/Hy4.1-flash, publicada por el usuario Beling86. Se trata de una conversión orientada a la inferencia en una única GPU Ampere SM80 de 64 GiB (NVIDIA CMP 170HX), con un peso total en GPU de 55,008 GiB (53,421 GiB de backbone cuantizado más 1,587 GiB de cabeza especulativa DFly2.1 en BF16) y una tabla Engram en FP8 de 59,009 GiB descargada a CPU/SSD.

La cuantización emplea AutoRound (SignRoundV2 + NeUQI, 1000 iteraciones) con rotación ortogonal de Hadamard por bloques H_512 aplicada a las 41 capas MoE enrutadas, además de un esquema Pareto de precisión mixta que asigna distintos formatos de grupo (W2g64, W3g64, W3g128, W5g128, W6g128, W8g128) según la sensibilidad de cada componente. El resultado ronda los 2,94 BPW de media y está pensado para servirse con vLLM sobre kernels Humming en SM80.

Su relevancia radica en que demuestra que un modelo MoE de gran tamaño puede comprimirse hasta unos 55 GiB de VRAM con una degradación de perplejidad del 4,6 % respecto al profesor, lo que lo hace desplegable en hardware de gama profesional antigua (Ampere SM80) en lugar de requerir H100 o A100 de 80 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención SWA y DSA, más módulo Engram (tabla de conocimiento externa) y cabeza especulativa DFly2.1 |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta AutoRound: W2g64, W2g128, W3g64, W3g128, W5g128, W6g128, W8g128; Engram en FP8; cabeza DFly2.1 en BF16; rotación Hadamard H_512 en capas MoE |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (repo de 122,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que combina atención con ventana deslizante (SWA) y atención dispersa (DSA), junto con un módulo Engram que actúa como tabla de conocimiento externa en FP8 y una cabeza de decodificación especulativa DFly2.1 en BF16. La cuantización se aplica sobre las 41 capas MoE enrutadas con un calendario de precisión mixta: dos capas en W3g64, veintidós en W3g128, siete en W2g64 y diez en W2g128; las capas de atención SWA usan W5g128, los expertos compartidos W6g128 y las capas DSA, L00, cuellos de botella y lm_head W8g128 simétrico.

La innovación técnica principal es la rotación ortogonal de Hadamard H_512: se fusiona offline en mlp.pre_expert_proj (sin coste en tiempo de ejecución sobre gate_proj y up_proj) y se aplica online antes de down_proj mediante el parámetro moe_hadamard_block_size: 512 en config.json. El ajuste se realizó con AutoRound (SignRoundV2 + NeUQI, 1000 iteraciones, not_use_best_mse=False) usando kernels MoE 3D fusionados (lib/fused_moe_autoround.py). No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto en dominios evaluados por el autor: chat, código, matemáticas y prosa.
- Razonamiento y generación de código, con métricas de divergencia KL específicas por dominio (Top-1 de 89,74 % en código y 85,06 % en matemáticas frente al profesor).
- Decodificación especulativa mediante la cabeza DFly2.1 en BF16, que acelera la generación.
- Recuperación de conocimiento externo mediante la tabla Engram en FP8, descargada a CPU/SSD.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible (el autor indica explícitamente "text-only").

## Casos de uso

- Servicio de inferencia en GPU Ampere SM80 de 64 GiB: el modelo cabe en una NVIDIA CMP 170HX con 55,008 GiB de peso en GPU, lo que permite desplegar un MoE grande en hardware de gama profesional antigua sin necesidad de A100/H100 de 80 GiB.
- Asistente conversacional con contexto largo: el esquema de atención SWA + DSA está diseñado para manejar ventanas extensas; se usaría con vLLM aplicando el parche de fused_humming_moe.py incluido en el repo.
- Generación de código en pipelines de desarrollo: el dominio de código muestra la mejor fidelidad de cuantización (Top-1 89,74 %, KL 0,35056), por lo que es adecuado para autocompletado y revisión de código.
- Razonamiento matemático y resolución de problemas: el dominio de matemáticas mantiene un Top-1 del 85,06 % y KL de 0,38919, apto para tutores o asistentes técnicos.
- Investigación sobre cuantización extrema: el repo documenta la metodología completa (AutoRound, Hadamard H_512, calendario Pareto) y sirve como referencia reproducible para comprimir otros MoE a ~3 BPW.
- Evaluación de decodificación especulativa: la cabeza DFly2.1 en BF16 permite medir ganancias de throughput frente a decodificación autoregresiva estándar en entornos vLLM.
- Despliegue con offload de conocimiento: la tabla Engram en FP8 (59,009 GiB) descargada a SSD/CPU permite servir el modelo con menos VRAM a cambio de latencia adicional en las consultas a Engram.

## Benchmarks y rendimiento

Evaluación de divergencia KL con vocabulario completo en FP32 sobre 24.552 posiciones (24 × 1024), con Engram activo y perplejidad del profesor de 32,673:

| Metrica | v1 (2,85 BPW) | v2 (2,94 BPW) | v3-H512 (2,94 BPW + H_512) | v3 vs v2 | v3 vs v1 |
|---|---:|---:|---:|---:|---:|
| Tamano en GPU | 52,57 GiB | 55,01 GiB | 55,01 GiB | 0,00 GiB | +2,44 GiB |
| KL medio (±SEM) | 0,64773 (±0,0116) | 0,56548 (±0,0106) | 0,56654 (±0,0105) | +0,19 % (empate) | -12,53 % |
| KL mediano | 0,05200 | 0,04334 | 0,04257 | -1,77 % | -18,13 % |
| p99 / p99.9 | 10,183 / 17,964 | 9,039 / 17,079 | 9,148 / 17,123 | +1,2 % / +0,3 % | -10,2 % / -4,7 % |
| Acuerdo Top-1 | 79,08 % | 80,23 % | 80,38 % | +0,16 pp | +1,30 pp |
| PPL cuantizada | 36,901 (+12,9 %) | 34,364 (+5,2 %) | 34,164 (+4,6 %) | -0,200 | -2,737 |

Desglose por dominio (KL medio / Top-1):

| Dominio | v1 | v2 | v3-H512 |
|---|---:|---:|---:|
| Chat (10.230) | 0,86994 / 73,35 % | 0,74032 / 75,04 % | 0,73860 / 75,34 % |
| Codigo (5.115) | 0,40986 / 88,74 % | 0,35939 / 89,52 % | 0,35056 / 89,74 % |
| Matematicas (5.115) | 0,44889 / 83,97 % | 0,38786 / 85,06 % | 0,38919 / 85,06 % |
| Prosa (4.092) | 0,63809 / 75,22 % | 0,60802 / 75,51 % | 0,62805 / 75,46 % |

## Requisitos de hardware

- VRAM estimada: 55,008 GiB en GPU (53,421 GiB de backbone cuantizado más 1,587 GiB de cabeza DFly2.1 en BF16), más 59,009 GiB de tabla Engram en FP8 descargada a CPU/SSD.
- GPU objetivo: NVIDIA CMP 170HX (Ampere SM80, 64 GiB), para la que está específicamente optimizado.
- GPU recomendadas: cualquier Ampere SM80 con 64 GiB o más; no se documenta compatibilidad con otras arquitecturas.
- GPU de consumo: no disponible; el peso en GPU (55 GiB) excede la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: vLLM con los kernels Humming para SM80 y el parche fused_humming_moe.py incluido en vllm_patches/fused_humming_moe.py (aplica la matriz H_512 a activation_output tras self.activation y antes de w2, seguro para CUDA graphs). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única comparación disponible es interna al propio repositorio, entre las versiones v1 (2,85 BPW), v2 (2,94 BPW) y v3-H512 (2,94 BPW), cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- Licencia "other": las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el repositorio del modelo base tencent/Hy4.1-flash.
- Es una cuantización de terceros (Beling86), no una versión oficial de Tencent; la fidelidad depende del esquema AutoRound y de la rotación Hadamard aplicada.
- La degradación de perplejidad frente al profesor es del 4,6 % (PPL 34,164 frente a 32,673), con un KL medio de 0,56654; el dominio de chat es el más afectado (Top-1 75,34 %).
- Requiere un parche manual en vLLM (fused_humming_moe.py) para aplicar la matriz H_512 en tiempo de ejecución; sin él, los pesos de down_proj en base Hadamard producirían resultados incorrectos.
- La tabla Engram en FP8 (59,009 GiB) debe descargarse a CPU/SSD, lo que añade latencia y requiere almacenamiento rápido.
- El modelo es solo texto; no hay soporte de visión ni audio.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto máxima.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño o VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beling86/Hy4.1-Flash-3.0BPW
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Parche vLLM incluido en el repo: vllm_patches/fused_humming_moe.py
- Kernel MoE fusionado incluido en el repo: lib/fused_moe_autoround.py
