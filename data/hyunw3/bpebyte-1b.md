# hyunw3/bpebyte-1b

## Resumen

BPEByte 1B es un modelo de lenguaje base de arquitectura jerarquica a nivel de byte desarrollado por el autor hyunw3, publicado en Hugging Face junto con el paper "BPEByte: Reusing BPE Vocabulary Priors for Robust Patching in Hierarchical Byte-Level Language Models". El modelo combina un encoder/decoder de bytes con un trunk tipo transformer de 25 capas y 1.324.203.008 parametros totales, y reutiliza el vocabulario BPE de Llama 3 como prior para decidir donde terminan los "patches" (fronteras de segmentacion) mediante un parser causal llamado OnlineBPE, mientras que lee y predice bytes crudos.

Es relevante porque forma parte de un trio de modelos entrenados con datos y presupuesto identicos (un transformer estandar, AUNet y este BPEByte, todos sobre DCLM-Baseline con unos 283B de bytes) para aislar el efecto de la tokenizacion y la segmentacion en robustez ante perturbaciones a nivel de caracter. BPEByte obtiene mejor robustez media (12,4 puntos de cambio de accuracy frente a 15,9 del transformer) y mejor rendimiento en S-NIAH (98,5%) que sus pares data-matched, con una latencia de prefill y decodificacion competitiva frente a BLT y H-Net.

Se trata de un checkpoint de investigacion, sin instruction tuning, orientado a evaluacion con LM Evaluation Harness y a experimentacion sobre tokenizacion byte-level.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Jerarquica byte-level: encoder/decoder de bytes (dim 512, 3 capas, ventana deslizante de 512 bytes) + trunk transformer (dim 2048, 25 capas) |
| Parametros totales | 1.324.203.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | en |
| Licencia | MIT (pesos y codigo propio); codigo derivado de Meta Lingua bajo BSD 3-Clause; tokenizer.model bajo Llama 3 Community License |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

BPEByte sigue la receta de AU-Net ("Dim = 2048, 1B model"): un encoder y decoder de bytes con dimension 512 y 3 capas y ventana deslizante de 512 bytes, conectados a un trunk transformer de dimension 2048 y 25 capas, con un contexto total de 8.192 bytes. La novedad principal es que las fronteras de patch se generan con OnlineBPE, un parser causal que recorre un trie de bytes construido a partir del vocabulario BPE de Llama 3 (estrategia `bpe_br`, commit root-greedy) con O(1) de trabajo de CPU por byte. El vocabulario BPE solo se usa como prior de segmentacion; el modelo entra y sale en bytes crudos.

El entrenamiento es from scratch sobre DCLM-Baseline (CC-BY-4.0), con un objetivo de unos 283B bytes y 180.000 pasos. Forma parte de un trio data-matched junto con un transformer estandar y AUNet, pensados para comparaciones controladas. Es un modelo base, sin RLHF, DPO ni instruction tuning.

## Capacidades

- Generacion de texto y modelado de lenguaje a nivel de byte en ingles.
- Evaluacion de log-likelihood (compatible con LM Evaluation Harness via `build_eval_lm`).
- Generacion autoregresiva con `generate_until`.
- Razonamiento en tareas de multiple choice 0-shot y 5-shot (HellaSwag, ARC-E, ARC-C, PIQA, WinoGrande).
- Recuperacion en contexto tipo needle-in-a-haystack (S-NIAH-1/2/3) con resultados del 98,5%.
- Robustez ante perturbaciones de prompt, ruido de caracteres, typos y eliminacion de espacios.
- No dispone de instruction tuning, tool calling, soporte de agentes ni capacidades de vision o audio.

## Casos de uso

- Investigacion en tokenizacion: sirve como baseline byte-level con prior BPE para comparar frente a transformers con tokenizador fijo en experimentos controlados.
- Evaluacion de robustez adversarial: su menor degradacion frente a typos y ruido de caracteres (16,6 y 16,2 puntos frente a 18,8 y 20,7 del transformer data-matched) lo hace adecuado para estudiar comportamiento ante texto sucio.
- Recuperacion de informacion en contexto largo: con 8.192 bytes de contexto y 98,5% en S-NIAH, se puede usar en pruebas de localizacion de informacion en documentos.
- Modelado de lenguaje de bajo nivel: util en tareas donde la estructura de bytes importa (correccion ortografica, analisis de texto con errores).
- Benchmarking de decodificacion especulativa y segmentacion: el parser OnlineBPE permite experimentar con estrategias de patch sin cambiar el modelo.
- Base para fine-tuning posterior: al ser un modelo base MIT en ingles, se puede adaptar a tareas concretas de clasificacion o generacion.

## Benchmarks y rendimiento

Datos del paper, comparando el trio data-matched (283B bytes) con referencias externas no directamente comparables.

| Modelo | Bytes entrenamiento | B/patch | Robustez avg (delta acc) | BPB | Downstream 0-shot | Downstream 5-shot | S-NIAH (%) | Prefill (ms/KiB) | Decode (ms/byte) |
|---|---|---|---|---|---|---|---|---|---|
| Transformer | 283B | 4,67 | 15,9 | 0,886 | 59,9 | 61,8 | 97,8 | 11,6 | 1,71 |
| AUNet | 283B | 4,90 | 14,1 | 0,936 | 60,1 | 63,0 | 84,8 | 10,2 | 1,84 |
| BPEByte (este modelo) | 283B | 4,64 | 12,4 | 0,908 | 60,3 | 62,7 | 98,5 | 10,9 | 1,90 |
| BLT (released) | ~1T | 3,66 | 10,7 | 0,840 | 63,3 | 66,6 | 97,7 | 32,2 | 3,72 |
| H-Net | 460B | 4,41 | 12,5 | 1,042 | 59,1 | 62,5 | 93,9 | 13,7 | 1,98 |

Desglose de robustez por perturbacion (delta de accuracy, puntos): BPEByte 0,14 (PBP), 16,2 (Noise), 16,6 (Typo), 16,7 (Despace); Transformer 6,81, 20,7, 18,8, 17,4; AUNet 0,18, 16,2, 16,8, 23,3. Latencias medidas en una RTX A5000 en bf16 con FlashAttention y batch 1. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Inferencia en fp32 requiere al menos ~5,3 GB de pesos; requiere GPU CUDA segun la model card.
- Entorno de evaluacion fijado a torch 2.7.0+cu128 y lm_eval 0.4.12 (Python 3.12).
- GPU recomendadas: RTX A5000 (usada en el paper), A100, H100; cabe en GPUs consumer con >=8 GB de VRAM en bf16/fp16 (no hay cuantizaciones publicadas).
- Latencias de referencia en RTX A5000: prefill 10,9 ms/KiB; decodificacion 1,90 ms/byte.
- Opciones de despliegue: carga via codigo propio incluido en el repo (`load_model.py`), compatible con LM Evaluation Harness; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Caveat tecnico: algunas generaciones largas con el generador cacheado pueden provocar un CUDA illegal-memory-access en `create_block_mask`; se recomienda parchear `apps.aunet.generate.create_block_mask` a `_compile=False`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BPEByte 1B | 1,32B | 8.192 bytes | DCLM-Baseline, 283B bytes | MIT (pesos), Llama 3 para tokenizer | Hugging Face |
| AUNet (trio) | mismo diseno 1B | 8.192 bytes | DCLM-Baseline, 283B bytes | no disponible en la informacion | coleccion del autor |
| Transformer (trio) | 1B | 8.192 bytes | DCLM-Baseline, 283B bytes | no disponible en la informacion | coleccion del autor |
| BLT | ~1T bytes entrenamiento | no disponible | ~1T bytes | no disponible | pesos liberados |
| H-Net | no disponible | no disponible | 460B bytes | no disponible | pesos liberados |

BPEByte iguala o supera a sus pares data-matched en robustez media y S-NIAH, con BPB intermedio (0,908) y mejor que AUNet (0,936) pero peor que el transformer (0,886). Frente a BLT y H-Net, la comparacion no es directa por diferencias de presupuesto de entrenamiento.

## Limitaciones y advertencias

- Modelo base sin instruction tuning: no sigue instrucciones ni conversa de forma natural sin fine-tuning.
- Solo ingles: la model card declara `en`.
- Ventana de contexto de 8.192 bytes, muy inferior a modelos modernos de 32K-128K tokens.
- Pesos en fp32 con repo de 5,3 GB; no hay cuantizaciones oficiales.
- Licencia MIT en pesos, pero `tokenizer.model` es material Llama 3 bajo Llama 3 Community License y Acceptable Use Policy, lo que impone restricciones adicionales en su uso.
- Riesgo de alucinacion propio de un modelo base entrenado con 283B bytes, mucho menor que modelos frontier.
- Bug conocido en `create_block_mask` con generaciones largas cacheadas.
- Los decodificadores optimizados usados en las latencias del paper no estan en el repositorio.
- Sin descargas ni likes en el momento de redactar: ecosistema y mantenimiento no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/hyunw3/bpebyte-1b
- Coleccion BPEByte: https://huggingface.co/collections/hyunw3/bpebyte
- Dataset: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Meta Lingua: https://github.com/facebookresearch/lingua
