# hyunw3/aunet-1b

## Resumen

AUNet-1B es un modelo de lenguaje jerarquico a nivel de byte desarrollado por hyunw3 (Hyunwoong Bae, Jihwan Kwak y Taesup Moon) como parte del trabajo de investigacion "BPEByte: Reusing BPE Vocabulary Priors for Robust Patching in Hierarchical Byte-Level Language Models" (arXiv:2612.49633). Es uno de los tres modelos emparejados del paper (Transformer, AUNet y BPEByte), todos entrenados desde cero sobre el mismo corpus DCLM-Baseline con un presupuesto objetivo de aproximadamente 283.000 millones de bytes.

El modelo sigue la receta "Dim = 2048 (1B model)" de AU-Net: los bytes (vocabulario de 258 simbolos) pasan por un encoder de bytes (dimension 512, 3 capas, ventana deslizante de 512 bytes), se agrupan en fronteras de palabra definidas por una regla regex ("word1"), se procesan en un trunk a nivel de patch (dimension 2048, 25 capas) y se expanden de vuelta mediante un decoder de bytes (dimension 512, 3 capas). El resultado es un modelo de 1.324.203.008 parametros con 8.192 bytes de contexto, entrenado durante 180.000 pasos.

Su relevancia radica en que aborda la robustez frente a perturbaciones de frontera de prompt, ruido de caracteres, erratas y eliminacion de espacios, un punto debil de los tokenizadores BPE clasicos. Es un modelo base (sin ajuste por instrucciones) de licencia BSD 3-Clause, publicado con el codigo necesario para cargarlo y evaluarlo con LM Evaluation Harness.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Jerarquica a nivel de byte con patching por palabras (AU-Net: byte encoder + trunk de patches + byte decoder) |
| Parametros totales | 1.324.203.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan variantes GGUF ni AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | BSD 3-Clause |
| Formato de pesos | safetensors (fp32), con codigo Python de carga y `params.json` |

## Arquitectura y entrenamiento

AUNet es un modelo jerarquico de tres etapas. La primera es un byte encoder de dimension 512 con 3 capas y ventana deslizante de 512 bytes que procesa directamente secuencias de bytes con vocabulario de 258 simbolos. La segunda es un parser de patches que agrupa los bytes en fronteras de palabra segun una regla regex denominada "word1"; el resultado son patches con una media de 4,90 bytes por patch (B/patch). La tercera es un trunk a nivel de patch de dimension 2048 y 25 capas, seguido de un byte decoder de dimension 512 y 3 capas que expande la representacion de vuelta a bytes. En total, 1,32B de parametros.

El entrenamiento se realizo desde cero sobre DCLM-Baseline (CC-BY-4.0) con un presupuesto de aproximadamente 283.000 millones de bytes y 180.000 pasos, siguiendo la receta de AU-Net para el modelo de 1B. No se documenta en la informacion disponible el uso de RLHF, DPO ni ajuste por instrucciones: se trata explicitamente de un modelo base. El codigo de carga deriva de Meta Lingua (BSD 3-Clause) y se distribuye junto a los pesos.

## Capacidades

- Generacion de texto autoregresiva a nivel de byte en ingles.
- Modelado de lenguaje y evaluacion de log-likelihood compatibles con LM Evaluation Harness (`loglikelihood` y `generate_until`).
- Robustez frente a perturbaciones de frontera de prompt, ruido de caracteres, erratas y eliminacion de espacios, medida en HellaSwag, ARC-E, ARC-C y PIQA.
- Evaluacion de contexto largo de tipo S-NIAH (S-NIAH-1/2/3) sobre las longitudes soportadas.
- Tokenizacion byte-level sin vocabulario BPE aprendido (vocabulario de 258 simbolos).
- No dispone de ajuste por instrucciones, tool calling, function calling, modo de razonamiento explicito, vision ni audio segun la informacion disponible.

## Casos de uso

- Investigacion sobre tokenizacion byte-level: el modelo sirve como referencia emparejada (mismos datos y presupuesto de bytes) frente a un Transformer BPE y a BPEByte para aislar el efecto de la estrategia de patching.
- Evaluacion de robustez a perturbaciones de entrada: util para medir degradacion de accuracy bajo erratas, ruido de caracteres o eliminacion de espacios en tareas de comprension, comparando con modelos BPE.
- Reproduccion de resultados del paper: el repositorio incluye `load_model.py` y `build_eval_lm`, verificado bit a bit contra el checkpoint original en 40 pasajes de LAMBADA.
- Estudio de eficiencia en prefill y decode: con 10,2 ms/KiB de prefill y 1,84 ms/byte de decode en una RTX A5000 en bf16, es adecuado para analizar el coste de los modelos byte-level frente a BPE.
- Base para ajuste fino posterior: al ser un modelo base con licencia BSD 3-Clause y pesos safetensors, puede servir de punto de partida para experimentos de adaptacion a tareas concretas en ingles.
- Analisis de modelos jerarquicos con pooling en fronteras de palabra: permite estudiar como afecta la regla regex de segmentacion (word1) al rendimiento en tareas downstream y a la longitud media de patch.

## Benchmarks y rendimiento

| Modelo | Bytes de entrenamiento | B/patch | PBP ΔAcc ↓ | Noise ΔAcc ↓ | Typo ΔAcc ↓ | Despace ΔAcc ↓ | Robustez media ↓ | BPB ↓ | Downstream 0-shot ↑ | Downstream 5-shot ↑ | S-NIAH (%) ↑ | Prefill (ms/KiB) ↓ | Decode (ms/byte) ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Transformer | 283B | 4,67 | 6,81 | 20,7 | 18,8 | 17,4 | 15,9 | 0,886 | 59,9 | 61,8 | 97,8 | 11,6 | 1,71 |
| AUNet (este modelo) | 283B | 4,90 | 0,18 | 16,2 | 16,8 | 23,3 | 14,1 | 0,936 | 60,1 | 63,0 | 84,8 | 10,2 | 1,84 |
| BPEByte | 283B | 4,64 | 0,14 | 16,2 | 16,6 | 16,7 | 12,4 | 0,908 | 60,3 | 62,7 | 98,5 | 10,9 | 1,90 |
| BLT (released, referencia externa) | ~1T | 3,66 | 0,00 | 17,4 | 16,9 | 8,5 | 10,7 | 0,840 | 63,3 | 66,6 | 97,7 | 32,2 | 3,72 |
| BLT (θ=1,61, referencia externa) | ~1T | 4,65 | 0,00 | 16,9 | 15,9 | 8,1 | 10,2 | 0,849 | 62,8 | 66,0 | 96,8 | 28,7 | 3,35 |
| H-Net (referencia externa) | 460B | 4,41 | 0,00 | 16,6 | 17,0 | 16,4 | 12,5 | 1,042 | 59,1 | 62,5 | 93,9 | 13,7 | 1,98 |

Las columnas de robustez son cambios absolutos de accuracy (puntos) bajo perturbacion de frontera de prompt, ruido de caracteres, erratas y eliminacion de espacios, promediados sobre HellaSwag, ARC-E (primeros 2.000 elementos de cada uno), ARC-C y PIQA. BPB se calcula sobre 320 ventanas retenidas de DCLM-Baseline. Downstream es la accuracy media sobre HellaSwag, ARC-E, ARC-C, PIQA y WinoGrande. S-NIAH es la media de S-NIAH-1/2/3 en las longitudes de contexto soportadas por todos los modelos. Las latencias se midieron en una RTX A5000 en bf16, con decode a batch size 1, con FlashAttention en todos los modelos. BLT y H-Net se ejecutaron con sus pesos y codigo publicados, pero entrenados con presupuestos mayores (BLT ~1T bytes, H-Net 460B bytes), por lo que no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 5,3 GB de pesos (tamano del repo), mas el overhead de activaciones y KV cache; la informacion proporcionada no detalla cifras exactas de VRAM.
- GPU recomendadas: el paper midio latencias en una RTX A5000 en bf16; no se documentan recomendaciones adicionales.
- Compatibilidad con GPU de consumo: no documentada explicitamente en la informacion disponible.
- Opciones de despliegue: el repositorio aporta codigo propio basado en Meta Lingua (`load_model.py`, `build_eval_lm`) para LM Evaluation Harness; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: prefill de 10,2 ms/KiB y decode de 1,84 ms/byte en una RTX A5000 en bf16, a batch size 1, sin los decoders optimizados (que no forman parte del repositorio).
- Nota de ejecucion: algunas generaciones largas con el generador cacheado pueden provocar un CUDA illegal-memory-access en el `create_block_mask` compilado; parchear `apps.aunet.generate.create_block_mask` a `_compile=False` lo evita con salidas identicas.
- Requiere GPU CUDA y el entorno de `requirements.txt` (Python 3.12, torch 2.7.0+cu128, lm_eval 0.4.12).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Downstream 5-shot | Robustez media ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| AUNet-1B (este) | 1,32B | 8.192 bytes | 283B bytes, DCLM-Baseline | 63,0 | 14,1 | BSD 3-Clause | Hugging Face, codigo de evaluacion incluido |
| Transformer (del mismo paper) | ~1B (receta Dim=2048) | 8.192 bytes | 283B bytes, DCLM-Baseline | 61,8 | 15,9 | no disponible para este listado | mismo proyecto (coleccion BPEByte) |
| BPEByte | ~1B (receta Dim=2048) | 8.192 bytes | 283B bytes, DCLM-Baseline | 62,7 | 12,4 | no disponible para este listado | mismo proyecto (coleccion BPEByte) |
| BLT (referencia externa) | no disponible en la informacion | no disponible en la informacion | ~1T bytes | 66,6 | 10,7 | no disponible en la informacion | pesos y codigo publicados (referencia del paper) |
| H-Net (referencia externa) | no disponible en la informacion | no disponible en la informacion | 460B bytes | 62,5 | 12,5 | no disponible en la informacion | pesos y codigo publicados (referencia del paper) |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde de forma fiable a instrucciones conversacionales ni a formatos de chat.
- Solo entrenado y evaluado en ingles; no hay soporte documentado de otros idiomas.
- Ventana de contexto de 8.192 bytes, no de tokens, por lo que el alcance efectivo en caracteres es limitado frente a modelos con contextos de decenas de miles de tokens.
- Peor puntuacion en S-NIAH (84,8%) que sus pares del paper (97,8% y 98,5%), lo que indica menor capacidad de recuperacion en contexto largo frente a BPE.
- El BPB es peor que el del Transformer (0,936 frente a 0,886), aunque su robustez media es mejor (14,1 frente a 15,9).
- Sensible al borrado de espacios (23,3 puntos de caida, la peor de la terna emparejada).
- Riesgo de alucinacion inherente a un modelo base de 1,32B entrenado con 283B bytes; no se reportan tasas medidas.
- Los pesos se distribuyen en fp32 (5,3 GB), lo que encarece el despliegue frente a pesos en bf16 o cuantizados.
- Licencia BSD 3-Clause: permite uso comercial con atribucion, pero el uso de DCLM-Baseline (CC-BY-4.0) exige cumplir sus condiciones de atribucion.
- El codigo de carga deriva de Meta Lingua (BSD 3-Clause); debe respetarse la licencia de la obra derivada.
- El bug conocido de `create_block_mask` compilado puede causar fallos en generaciones largas con el generador cacheado.
- Latencias medidas con decoders no distribuidos en el repositorio, por lo que las cifras publicadas no se reproducen con el codigo proporcionado.
- No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyunw3/aunet-1b
- Paper: https://arxiv.org/abs/2612.49633
- Coleccion BPEByte: https://huggingface.co/collections/hyunw3/bpebyte
- Codigo completo de entrenamiento y evaluacion: https://github.com/hyunW3/BPEByte
- Meta Lingua (base del codigo): https://github.com/facebookresearch/lingua
- Dataset DCLM-Baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
