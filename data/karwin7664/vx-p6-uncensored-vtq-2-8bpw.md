# karwin7664/VX-P6-Uncensored-VTQ-2.8bpw

## Resumen

VX-P6-Uncensored-VTQ-2.8bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization), sin calibración (zero-imatrix), del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, a su vez derivado de Qwen/Qwen3.8-Flash-Next. Lo publica el usuario karwin7664 y está diseñado específicamente para GPUs NVIDIA Volta (sm_70, Tesla V100 y Titan V) mediante el motor VoltaXceed del mismo autor.

El modelo base es un MoE de arquitectura qwen4exp con 48 capas y 176.943.899.520 parámetros totales. La cuantización mantiene los expertos enrutados en VTQ_T2P5 (gate/up) y VTQ_T3 (down) con SQNR de 12.81 y 16.17 dB, proyecciones densas en Q8_0 sin pérdida y router en BF16. El repo ocupa 78,2 GB: 47,49 GB de shards GPU a 3,02 bpw, 28,80 GB de PLE en RAM cuantizado en IQ4_NL y un drafter universal mtp.vxd de 1,89 GB.

Su relevancia radica en que permite ejecutar un MoE de ~177 B parámetros en hardware Volta de 64 GB (4x V100-16GB o 2x V100-32GB) más 28,80 GB de RAM de host, algo que los kernels estándar no cubren. Es una variante "uncensored" con licencia comunitaria de Qwen y soporte de decodificación especulativa mediante MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4exp, 48 capas) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ_T2P5 (gate/up), VTQ_T3 (down), Q8_0 (proyecciones densas), BF16 (router), IQ4_NL (PLE) |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (other) |
| Formato de pesos | GGUF v3 (tipos nativos VTQ_T2..VTQ_T5, IDs 64..69) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de tipo Mixture of Experts (qwen4exp) con 48 capas y 176,9 B de parámetros. La variante Uncensored fue derivada por orcarouter y posteriormente cuantizada por mradermacher y karwin7664. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

La innovación principal está en la capa de cuantización: los bloques GGUF de 128 elementos (Layer 1) se swizzlean en tiempo de carga mediante memcpy O(1) a super-tiles Quadpair de Volta mma.sync.aligned.m8n8k4 con forma [M=8 x K=128] (Layer 2). Esto elimina el staging en memoria compartida (0 B SMEM), las barreras de warp, las operaciones IMUL de 32 bits y los planos residuales xsum, usando residuos de centro exacto 0.0f (0x6000 Direct-HMMA). Los expertos enrutados se cuantizan en VTQ_T2P5 y VTQ_T3, lo que produce un tamaño final de 3,02 bpw en núcleo GPU, y el PLE (embedding de posiciones) se mantiene en RAM en IQ4_NL.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento multi-paso y modo agente, propio de la familia Qwen3.
- Capacidad de decodificación especulativa mediante MTP (multi-token prediction) con drafter universal mtp.vxd.
- Vocabulario de draft de 64K tokens incluido (qwen38fn_vocab64k_ids.txt y qwen38fn_popularity.txt).
- Compatible con drafters auxiliares 4+1 de la familia vx-p6.
- Variante "uncensored" sin los filtros de rechazo del modelo original.

## Casos de uso

- Despliegue de un MoE de gran tamaño en hardware Volta: permite ejecutar un modelo de 176,9 B parámetros en 4x V100-16GB o 2x V100-32GB más 28,80 GB de RAM de host, usando kernels nativos sm_70 que otros formatos no ofrecen.
- Decodificación especulativa acelerada: el drafter mtp.vxd integrado reduce la latencia por token en comparación con la decodificación autorregresiva, lo que mejora el throughput en generación de texto largo.
- Entornos investigativos con hardware legado: laboratorios con V100 que no pueden migrar a Ampere/Hopper pueden evaluar un modelo de escala 177 B a 3,02 bpw sin acceso a GPUs modernas.
- Generación de texto sin restricciones de contenido: la variante Uncensored es adecuada para estudios de alineación y sesgos, red-teaming o generación creativa sin filtros de rechazo.
- Procesamiento multilingüe en inglés, coreano y chino: útil para servicios de contenido en esos idiomas.
- Sistemas conversacionales de investigación: el pipeline text-generation y los endpoints compatibles del modelo permiten integrarlo en prototipos de chat multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato objetivo de calidad es el SQNR de los tensores cuantizados (12,81 dB para VTQ_T2P5 y 16,17 dB para VTQ_T3) y el tamaño (3,02 bpw, 47,49 GB en GPU). No hay MMLU, HumanEval, GSM8K ni comparativas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 47,49 GB de núcleo GPU (shards VTQ a 3,02 bpw) más 28,80 GB de RAM de host para el PLE IQ4_NL. El drafter mtp.vxd añade 1,89 GB.
- GPU objetivo: Tesla V100 (4x V100-16GB o 2x V100-32GB) y Titan V (sm_70). El autor indica compatibilidad con el resto de la familia de motores CUDAXceed (Turing sm_75, Ampere sm_80/86, Ada sm_89, Hopper sm_90a, Blackwell sm_100a/103a/120a/121a).
- Consumer GPU: no es ejecutable en GPUs de consumo típicas por el tamaño del peso (47,5 GB solo en GPU) y la dependencia de kernels nativos VTQ.
- Opciones de despliegue: VoltaXceed (objetivo principal), CUDAXceed (hub unificado) o los forks por arquitectura del autor. No es compatible con llama.cpp estándar, vLLM ni Ollama, porque los tipos VTQ_T2..VTQ_T5 son específicos del motor de este ecosistema.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-2.8bpw | 176,9 B (MoE) | no disponible | VTQ 1.0 3,02 bpw + IQ4_NL | qwen-community-1.0 | V100/Titan V nativo, resto vía CUDAXceed |
| Qwen/Qwen3.8-Flash-Next | 176,9 B (MoE) | no disponible | safetensors FP16/BF16 | qwen-community-1.0 | GPUs amplias |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | qwen-community-1.0 (heredada) | no disponible |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | GGUF estándar (Llama.cpp) | qwen-community-1.0 (heredada) | GPUs consumer y servidor |

La ventaja del modelo de karwin7664 es el tamaño reducido (3,02 bpw) y el soporte nativo de kernels Volta; la desventaja es que queda atado a su ecosistema de motores.

## Limitaciones y advertencias

- Licencia qwen-community-license-1.0: hay que leer los términos (LICENSE) antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Solo idiomas inglés, coreano y chino; no hay soporte declarado para castellano.
- El modelo es una variante "uncensored", lo que implica mayor riesgo de contenido inapropiado en producción; requiere filtros propios.
- Riesgo de alucinación propio de los modelos generativos, agravado por la cuantización (SQNR de 12,81 dB en VTQ_T2P5, la más agresiva).
- El PLE se ejecuta desde RAM de host (28,80 GB), lo que introduce latencia adicional y exige al menos 29 GB de memoria del sistema.
- No es compatible con vLLM, llama.cpp ni Ollama; los tipos de tensor VTQ son nativos de CUDAXceed/VoltaXceed, lo que limita la portabilidad de la infraestructura.
- No hay datos públicos de longitud de contexto, parámetros activos, benchmarks ni latencia; cualquier decisión de producción debe validarse con pruebas propias.
- El autor no ofrece garantías explícitas en la información disponible; el proyecto se distribuye desde una cuenta individual, con 0 likes y 1058 descargas en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-2.8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Repositorio del motor: https://github.com/wjsghk7664/CUDAXceed
- Fork Volta: https://github.com/wjsghk7664/VoltaXceed
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Discusiones y benchmarks del autor: https://github.com/wjsghk7664/CUDAXceed/discussions
- Simulador y setup de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Drafter auxiliar: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar alternativo: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
