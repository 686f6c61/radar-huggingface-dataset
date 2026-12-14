# karwin7664/VX-P6-Uncensored-VTQ-5.1bpw

## Resumen

VX-P6-Uncensored-VTQ-5.1bpw es una cuantización GGUF de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, una variante sin censura del Qwen/Qwen3.8-Flash-Next de arquitectura MoE con 48 capas. El modelo base tiene 176.943.899.520 parámetros totales según los metadatos del Hub. La build ha sido desarrollada por el usuario karwin7664 y está optimizada específicamente para GPU NVIDIA Volta (sm_70: Tesla V100 y Titan V) mediante el motor de inferencia VoltaXceed.

El modelo resuelve un problema concreto: ejecutar un modelo MoE de gran tamaño en hardware Volta sin calibración (zero-imatrix) y con cuantización de precisión mixta. Emplea VTQ_T5 para los expertos MoE enrutados (gate/up y down), Q8_0 sin pérdida para las proyecciones densas y BF16 para el router. El repositorio ocupa 113,4 GB e incluye shards de núcleo GPU de 82,73 GB a 5,26 bpw, más 28,80 GB de PLE IQ4_NL residente en RAM y un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa.

Es relevante porque demuestra una vía de cuantización nativa para sm_70 con bloques de 128 elementos que se reordenan en tiempo de carga a supertiles mma.m8n8k4 sin staging en memoria compartida, lo que permite ejecutar un MoE de ~177.000 millones de parámetros en configuraciones multi-V100 de 96 GB. No obstante, requiere el motor VoltaXceed: llama.cpp estándar no soporta los tipos de tensor VTQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4exp), 48 capas |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la tabla de tiers menciona 128K f16 KV para el tier 3.4bpw) |
| Tipos de cuantizacion | VTQ_T5 (expertos MoE gate/up y down), Q8_0 (proyecciones densas), BF16 (router), IQ4_NL (PLE en RAM), formato VTQ 1.0 con tipos de tensor GGUF nativos 64..69 |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF v3 (6 shards, 82,73 GB a 5,26 bpw) + mtp.vxd (1,89 GB) + vocabulario de draft de 64K |

## Arquitectura y entrenamiento

El modelo base es un MoE de 48 capas identificado como qwen4exp, con 176.943.899.520 parámetros totales. Esta build no es un entrenamiento nuevo, sino una cuantización del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored (a su vez derivado de Qwen/Qwen3.8-Flash-Next). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de esta build reside en la cuantización VTQ 1.0 sin calibración (zero-imatrix). Los expertos MoE enrutados se cuantizan con VTQ_T5 en gate/up y down, con un SQNR medido de 28,37 dB en ambos casos. Las proyecciones densas se conservan en Q8_0 sin pérdida y el router en BF16. A nivel de kernel, los bloques GGUF de 128 elementos (Layer 1) se reordenan en tiempo de carga mediante memcpy O(1) a supertiles Quadpair [M=8 × K=128] para mma.sync.aligned.m8n8k4 de Volta (Layer 2), eliminando el staging en memoria compartida (0 B SMEM), las barreras de warp, la multiplicación IMUL de 32 bits y los planos residuales xsum. Incluye además un drafter universal mtp.vxd para decodificación especulativa, compatible con drafters auxiliares 4+1 como karwin7664/vx-p6-ko-dmtp y karwin7664/vx-p6-ko-dflash2-gen3.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento multi-paso y decodificación especulativa mediante el drafter mtp.vxd incluido.
- Variante "uncensored": el modelo base ha sido modificado para reducir rechazos de contenido.
- Compatibilidad con servidor HTTP estilo OpenAI/Ollama a través de VoltaXceed (`vx serve`).
- Soporte de cuantización mixta por capa con tipos de tensor VTQ nativos en GGUF.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Inferencia de un MoE de ~177.000 millones de parámetros en clústeres Volta: permite desplegar el modelo en 6× V100-16GB o 3× V100-32GB (96 GB) con 28,80 GB de PLE en RAM, aprovechando kernels HMMA nativos de sm_70 sin necesidad de GPU Ampere o superior.
- Servidor de chat compatible con OpenAI: el comando `vx serve` expone un endpoint HTTP en localhost:8080, lo que facilita integrar el modelo en aplicaciones existentes que hablan la API de OpenAI u Ollama.
- Generación de texto en coreano, inglés y chino: los tres idiomas declarados permiten atender casos de atención al cliente o generación de contenido multilingüe en esos mercados.
- Decodificación especulativa de baja latencia: el drafter mtp.vxd de 1,89 GB y el vocabulario de draft de 64K permiten acelerar la generación en modo `--no-relax` estricto, útil en aplicaciones interactivas.
- Investigación en cuantización sin calibración: el formato VTQ 1.0 y el codec público (wjsghk7664/VTQ) sirven como referencia para estudiar cuantización de lattice en tensor cores Volta con métricas SQNR documentadas por tier.
- Evaluación comparativa de tiers de cuantización: la escalera de 7 tiers (2,2 a 5,1 bpw) con SQNR medidos permite seleccionar el equilibrio precisión/VRAM para distintos presupuestos de hardware.
- Contenido sin filtros editoriales: la variante uncensored es adecuada para investigación en seguridad, red teaming o generación creativa sin restricciones de rechazo, siempre dentro de los términos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización (SQNR) por tier:

| Tier | Tamano nucleo | Receta MoE (gate,up / down) | SQNR (gu / dn) | VRAM recomendada |
|---|---:|---|---:|---|
| VX-P6-Uncensored-VTQ-2.2bpw | 37,43 GB (2,38 bpw) | VTQ_T2 / VTQ_T2 | 10,22 / 10,21 dB | 48 GB |
| VX-P6-Uncensored-VTQ-2.8bpw | 47,49 GB (3,02 bpw) | VTQ_T2P5 / VTQ_T3 | 12,81 / 16,17 dB | 64 GB |
| VX-P6-Uncensored-VTQ-3.4bpw | 55,05 GB (3,50 bpw) | VTQ_T3 / VTQ_T3P5 | 16,17 / 18,93 dB | 64 GB |
| VX-P6-Uncensored-VTQ-3.7bpw | 60,08 GB (3,82 bpw) | VTQ_T3P5 / VTQ_T3P5 | 18,93 / 18,93 dB | 64-80 GB |
| VX-P6-Uncensored-VTQ-4.2bpw | 67,63 GB (4,30 bpw) | VTQ_T4 / VTQ_T4 | 22,31 / 22,31 dB | 80 GB |
| VX-P6-Uncensored-VTQ-4.5bpw | 72,66 GB (4,62 bpw) | VTQ_T4 / VTQ_T5 | 22,31 / 28,37 dB | 80-96 GB |
| VX-P6-Uncensored-VTQ-5.1bpw | 82,73 GB (5,26 bpw) | VTQ_T5 / VTQ_T5 | 28,37 / 28,37 dB | 96 GB |
| VX-P6-Uncensored-Q8_0 (ref) | 133,6 GB (8,50 bpw) | Q8_0 / Q8_0 | Referencia | Multi-nodo / RAM |

## Requisitos de hardware

- VRAM estimada: 96 GB de VRAM para los shards de núcleo GPU (82,73 GB) más 28,80 GB de PLE IQ4_NL residente en RAM del host.
- GPU recomendadas: 6× Tesla V100-16GB o 3× Tesla V100-32GB (arquitectura Volta, sm_70). También compatible con Titan V.
- GPU consumer: no cabe en GPU consumer; el modelo está diseñado exclusivamente para Volta y requiere el motor VoltaXceed.
- Opciones de despliegue: VoltaXceed (`./build-volta/vx chat` y `./build-volta/vx serve` con servidor HTTP compatible OpenAI/Ollama). llama.cpp estándar no soporta los tipos de tensor VTQ; para una alternativa compatible con llama.cpp existe el tier karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Latencia y throughput: no disponibles en la información proporcionada.
- Verificación de integridad: se incluye SHA256SUMS.txt para validar los shards antes de la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-5.1bpw | 176.943.899.520 | no disponible | VTQ_T5 + Q8_0 + BF16 + IQ4_NL | qwen-community-license-1.0 | Solo VoltaXceed, Volta sm_70 |
| VX-P6-Uncensored-VTQ-3.4bpw | 176.943.899.520 | 128K f16 KV (segun tabla) | VTQ_T3 / VTQ_T3P5 | qwen-community-license-1.0 | Solo VoltaXceed, 64 GB |
| VX-P6-Uncensored-Q8_0 | 176.943.899.520 | no disponible | Q8_0 | qwen-community-license-1.0 | Multi-nodo / RAM offload |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | pesos originales | qwen-community-license-1.0 | Hugging Face, llama.cpp estándar |

## Limitaciones y advertencias

- Dependencia de motor: los tipos de tensor VTQ_T2..VTQ_T5 (64..69) solo los decodifica VoltaXceed; llama.cpp upstream no los soporta.
- Hardware restringido: optimizado para sm_70 (Volta); no está pensado para Ampere, Ada ni Hopper.
- Variante uncensored: el modelo base ha sido modificado para reducir rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado y requiere controles de seguridad en producción.
- Riesgo de alucinación: no hay benchmarks publicados que cuantifiquen la degradación respecto al modelo base; el SQNR de 28,37 dB indica fidelidad de cuantización, no calidad de razonamiento.
- Idiomas limitados: solo inglés, coreano y chino; no se declara soporte de castellano.
- Licencia: qwen-community-license-1.0 con cláusulas comunitarias; es necesario revisar el archivo LICENSE antes de uso comercial.
- Contexto: no se especifica la longitud de contexto nativa en la información disponible.
- Metadatos del Hub: 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente (creado el 2026-12-14) y no cuenta con validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Codec VTQ: https://github.com/wjsghk7664/VTQ
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Drafter auxiliar: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar alternativo: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Referencia Q8_0: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
