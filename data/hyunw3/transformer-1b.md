# hyunw3/transformer-1b

## Resumen
Transformer (1B scale, data-matched) es un modelo de lenguaje base de tipo decoder-only desarrollado por hyunw3 que forma parte del estudio comparativo del paper "BPEByte: Reusing BPE Vocabulary Priors for Robust Patching in Hierarchical Byte-Level Language Models" (arXiv:2612.49633). Se trata de uno de los tres modelos emparejados del paper (Transformer, AUNet y BPEByte), todos entrenados desde cero sobre el mismo corpus DCLM-Baseline con un presupuesto objetivo de unos 283.000 millones de bytes.

Concretamente, este checkpoint es la línea base de subpalabras (subword baseline): un Transformer estilo Llama de 1.810 millones de parametros totales (unos 1.300 millones sin contar embeddings), dimension 2048, 25 capas, 16 cabezas de atencion, RoPE con theta 10.000 y una ventana de contexto de 4.096 tokens. Utiliza el tokenizador BPE de Llama 3 (128.256 tokens) y ha sido entrenado durante 60.000 pasos, lo que equivale a unos 62.900 millones de tokens (4,548 bytes/token, aproximadamente 286.000 millones de bytes).

Es relevante en el contexto de investigacion sobre modelos byte-level y tokenizacion jerarquica: sirve como punto de referencia controlado para medir si las propuestas byte-level (AUNet, BPEByte) mejoran la robustez frente a perturbaciones sin sacrificar calidad de modelado. Es un modelo base sin ajuste de instrucciones, orientado a investigacion y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RoPE, theta 10.000), 25 capas, 16 cabezas, dim 2048 |
| Parametros totales | 1.809.946.624 (~1,81B); ~1,3B sin embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles |
| Licencia | BSD 3-Clause (pesos y codigo propio); el tokenizer.model se rige por Llama 3 Community License |
| Formato de pesos | safetensors (fp32), 7,2 GB de tamano de repositorio |

## Arquitectura y entrenamiento
El modelo es un Transformer decoder-only inspirado en Llama: 25 capas, dimension de modelo 2048, 16 cabezas de atencion, embeddings rotatorios (RoPE) con theta 10.000 y contexto de 4.096 tokens. Opera sobre el tokenizador BPE de Llama 3 con un vocabulario de 128.256 tokens. Los pesos se publican en fp32 dentro de un unico `model.safetensors` (entrada `model` del checkpoint consolidado de lingua, sin estado del optimizador), acompanado de `params.json` con la configuracion de entrenamiento.

El entrenamiento se realizo desde cero sobre el dataset DCLM-Baseline (CC-BY-4.0) con un presupuesto de aproximadamente 283.000 millones de bytes, siguiendo la receta de AU-Net "Dim = 2048 (1B model)". Durante 60.000 pasos consumio unos 62.900 millones de tokens (4,548 bytes/token). El codigo de carga y evaluacion deriva de Meta Lingua (BSD 3-Clause), y el modelo se distribuye como base model sin RLHF, DPO ni ajuste de instrucciones.

## Capacidades
- Generacion de texto autoregresiva en ingles como modelo base (no instruct).
- Modelado de lenguaje de subpalabras con vocabulario BPE de 128.256 tokens y contexto de 4.096 tokens.
- Evaluacion compatible con LM Evaluation Harness (`build_eval_lm` expone `loglikelihood` y `generate_until`).
- Razonamiento de contexto largo limitado: obtiene 97,8 % en la media de S-NIAH-1/2/3 en las longitudes soportadas.
- Capacidad multilingue: solo ingles.
- No dispone de tool calling, soporte de agentes, vision, audio ni modo de razonamiento explicito (es un modelo base).

## Casos de uso
- Linea base en investigacion sobre tokenizacion: reproduccion de los resultados del paper BPEByte comparando este Transformer con AUNet y BPEByte bajo el mismo presupuesto de datos, para aislar el efecto de la tokenizacion.
- Evaluacion de robustez frente a perturbaciones: medir caidas de exactitud ante ruido de caracteres, erratas, eliminacion de espacios y perturbaciones de frontera de prompt usando las tareas HellaSwag/ARC-E/ARC-C/PIQA con los scripts incluidos.
- Punto de partida para fine-tuning: al ser un modelo base de 1,8B con licencia BSD 3-Clause y pesos en safetensors, puede adaptarse a tareas especificas de dominio en ingles con SFT o LoRA.
- Experimentos de perplexity y modelado de lenguaje: calculo de bits-per-byte sobre ventanas retenidas de DCLM-Baseline (0,886 BPB reportado) para comparar arquitecturas.
- Estudio de latencia y eficiencia por byte: el paper reporta prefill de 11,6 ms/KiB y decode de 1,71 ms/byte en una RTX A5000 en bf16, util para benchmarking de decodificadores.
- Validacion de pipelines de evaluacion de LM: los scripts de carga garantizan log-likelihoods identicos bit a bit al checkpoint original (comprobado en 40 pasajes de LAMBADA), lo que permite verificar integraciones de harness de evaluacion.
- Investigacion academica comparada: referencia para estudios sobre tokens por byte (4,67 B/patch en este modelo) y su impacto en el rendimiento downstream.

## Benchmarks y rendimiento

| Modelo | Bytes entrenamiento | B/patch | PBP ΔAcc ↓ | Noise ΔAcc ↓ | Typo ΔAcc ↓ | Despace ΔAcc ↓ | Robustness avg ↓ | BPB ↓ | Downstream 0-shot ↑ | Downstream 5-shot ↑ | S-NIAH (%) ↑ | Prefill (ms/KiB) ↓ | Decode (ms/byte) ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Transformer (este modelo) | 283B | 4,67 | 6,81 | 20,7 | 18,8 | 17,4 | 15,9 | 0,886 | 59,9 | 61,8 | 97,8 | 11,6 | 1,71 |
| AUNet | 283B | 4,90 | 0,18 | 16,2 | 16,8 | 23,3 | 14,1 | 0,936 | 60,1 | 63,0 | 84,8 | 10,2 | 1,84 |
| BPEByte | 283B | 4,64 | 0,14 | 16,2 | 16,6 | 16,7 | 12,4 | 0,908 | 60,3 | 62,7 | 98,5 | 10,9 | 1,90 |
| BLT (released)† | ~1T | 3,66 | 0,00 | 17,4 | 16,9 | 8,5 | 10,7 | 0,840 | 63,3 | 66,6 | 97,7 | 32,2 | 3,72 |
| H-Net‡ | 460B | 4,41 | 0,00 | 16,6 | 17,0 | 16,4 | 12,5 | 1,042 | 59,1 | 62,5 | 93,9 | 13,7 | 1,98 |

Notas: las tres primeras filas son el trio emparejado en datos y presupuesto de bytes.† BLT y ‡ H-Net son referencias externas con presupuestos mayores y no comparables directamente. Las columnas de robustez son cambios absolutos de exactitud (puntos) promediados sobre HellaSwag/ARC-E/ARC-C/PIQA; BPB sobre 320 ventanas retenidas de DCLM-Baseline; Downstream es la media de HellaSwag, ARC-E, ARC-C, PIQA y WinoGrande. Latencia medida en una RTX A5000 en bf16, batch 1, con FlashAttention.

## Requisitos de hardware
- VRAM estimada en fp32: unos 7,2 GB solo para pesos; con activaciones y KV cache para contexto de 4.096 tokens, alrededor de 8-10 GB en bf16/fp16 (alrededor de 4,5 GB de pesos en bf16).
- GPU recomendadas: de memoria suficiente para bf16 a partir de 8-12 GB (RTX 3070/4060 Ti 16 GB, RTX 4080, RTX 4090, A5000, A100, H100). Las mediciones del paper emplean una RTX A5000 en bf16.
- En GPU de consumo: cabe en GPUs consumer con 8 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) usando bf16; en fp32 exige mas de 8 GB.
- Opciones de despliegue: el repositorio incluye codigo de carga basado en Lingua y compatibilidad con LM Evaluation Harness (`build_eval_lm`). No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI; el uso requiere GPU CUDA y Python 3.12 con torch 2.7.0+cu128 y lm_eval 0.4.12.
- Latencia y throughput estimados: prefill 11,6 ms/KiB, decode 1,71 ms/byte en RTX A5000 en bf16, batch 1, con FlashAttention (segun el paper). El throughput en tokens por segundo depende del tokenizador BPE y del hardware; no se publica una cifra directa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Transformer 1B (este) | 1,81B (~1,3B non-embed) | 4.096 | BSD 3-Clause (tokenizer bajo Llama 3) | Base, solo ingles, entrenado con 283B bytes |
| AUNet (del mismo paper) | no disponible en la informacion | no disponible | no disponible | Arquitectura byte-level; 0,936 BPB, robustez media 14,1 |
| BPEByte (del mismo paper) | no disponible en la informacion | no disponible | no disponible | Patching byte-level guiado por vocabulario BPE; 0,908 BPB, robustez media 12,4 |
| BLT (Meta) | no disponible en la informacion | no disponible | no disponible | Referencia externa Byte Latent Transformer; entrenado con ~1T bytes (no comparable directamente) |
| H-Net | no disponible en la informacion | no disponible | no disponible | Referencia externa; 460B bytes (no comparable directamente) |

## Limitaciones y advertencias
- Es un modelo base sin ajuste de instrucciones: no responde a directrices ni mantiene formato conversacional sin SFT adicional.
- Solo soporta ingles.
- Ventana de contexto limitada a 4.096 tokens.
- Como todo modelo de lenguaje, tiene riesgo de alucinacion; no hay datos publicados sobre mitigaciones especificas.
- Sesgos: no se publica analisis de sesgos; los datos provienen de DCLM-Baseline, por lo que hereda los sesgos del corpus.
- Licencia: los pesos y el codigo estan bajo BSD 3-Clause, pero el `tokenizer.model` se rige por la Llama 3 Community License y su Acceptable Use Policy, con las restricciones que ello implica para uso comercial y redistribucion.
- Uso de GPU CUDA requerido para ejecutar el codigo de carga y evaluacion incluido; no se ofrecen alternativas CPU/GGUF documentadas.
- El checkpoint contiene unicamente pesos en fp32 (7,2 GB); el despliegue requiere conversion a bf16/fp16 para reducir huella de memoria.
- El modelo se orienta a investigacion (tag "research") y no a despliegue comercial sin evaluacion adicional.
- Los resultados de robustez muestran peor comportamiento frente a perturbaciones que las alternativas byte-level del mismo paper (robustness avg 15,9 frente a 14,1 y 12,4; PBP ΔAcc 6,81 frente a 0,18 y 0,14), lo que debe considerarse si el caso de uso implica entradas ruidosas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hyunw3/transformer-1b
- Paper arXiv: https://arxiv.org/abs/2612.49633
- Coleccion BPEByte: https://huggingface.co/collections/hyunw3/bpebyte
- Repositorio de codigo: https://github.com/hyunW3/BPEByte
- Meta Lingua: https://github.com/facebookresearch/lingua
- Dataset DCLM-Baseline: dataset referenciado en la model card como `mlfoundations/dclm-baseline-1.0` (no se incluye URL directa en la informacion disponible)
