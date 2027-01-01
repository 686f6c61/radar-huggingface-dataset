# hyunw3/bpebyte-1b

## Resumen
BPEByte-1B es un modelo de lenguaje de nivel byte de arquitectura jerárquica desarrollado por el autor de Hugging Face hyunw3, presentado en el artículo "BPEByte: Reusing BPE Vocabulary Priors for Robust Patching in Hierarchical Byte-Level Language Models" (arXiv:2612.49633). Es uno de los tres modelos emparejados por datos del paper (Transformer, AUNet y BPEByte), todos entrenados desde cero sobre el mismo corpus DCLM-Baseline con un presupuesto de unos 283.000 millones de bytes.

El modelo reutiliza la arquitectura jerárquica de bytes de AUNet (encoder/decoder de bytes de dimensión 512 con 3 capas y ventana deslizante de 512 bytes, tronco de dimensión 2048 con 25 capas, contexto de 8192 bytes y 1.320 millones de parámetros), pero sustituye la regla de fronteras de parche por OnlineBPE, un analizador causal que recorre un trie de bytes construido a partir del vocabulario BPE de Llama 3 con coste O(1) de CPU por byte. El vocabulario BPE se usa únicamente como prior para decidir dónde terminan los parches; el modelo lee y predice bytes en bruto.

Es relevante ahora porque propone una vía para combinar la robustez frente a perturbaciones de los modelos a nivel de byte con la eficiencia de parcheo de los tokenizadores BPE, con resultados de robustez superiores a los de la arquitectura Transformer equivalente y latencias de prefill y decodificación inferiores a las de BLT en el mismo hardware. Es un modelo base, sin ajuste por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Jerárquica a nivel de byte (encoder/decoder de bytes 512 x 3 capas con ventana deslizante de 512 bytes; tronco 2048 x 25 capas), parcheo OnlineBPE sobre trie de bytes del vocabulario BPE de Llama 3 |
| Parametros totales | 1.324.203.008 (aproximadamente 1,32B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 bytes |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | BSD 3-Clause (pesos y codigo propio); tokenizer.model bajo Llama 3 Community License |
| Formato de pesos | safetensors (fp32); tokenizer en tokenizer.model (tiktoken, Llama 3) |

## Arquitectura y entrenamiento
BPEByte combina un encoder/decoder de bytes de dimensión 512 con 3 capas y ventana deslizante de 512 bytes con un tronco de dimensión 2048 y 25 capas, siguiendo la receta "Dim = 2048 (1B model)" de AU-Net. La innovación clave es OnlineBPE: un parser causal que recorre un trie de bytes derivado del vocabulario BPE de Llama 3 (estrategia `bpe_br`, commit greedy desde la raíz) con coste O(1) de CPU por byte, determinando las fronteras de parche sin tokenizar la entrada. En la práctica el modelo procesa y predice bytes en bruto y el tokenizador solo actúa como prior estructural.

El entrenamiento se realizó desde cero sobre DCLM-Baseline (CC-BY-4.0) con un presupuesto objetivo de aproximadamente 283.000 millones de bytes, durante 180.000 pasos, y utiliza el código de Meta Lingua (BSD 3-Clause). No se menciona en la información disponible el uso de RLHF, DPO u otras fases de alineación; el autor lo declara explícitamente como modelo base sin ajuste por instrucciones.

## Capacidades
- Generación de texto autoregresiva a nivel de byte en inglés.
- Modelado de lenguaje y evaluación de verosimilitud (compatible con LM Evaluation Harness mediante `build_eval_lm`, con soporte de `loglikelihood` y `generate_until`).
- Robustez frente a perturbaciones de la entrada: cambios en fronteras de prompt, ruido de caracteres, erratas y eliminación de espacios, medida mediante cambios absolutos de precisión en HellaSwag, ARC-E, ARC-C y PIQA.
- Manejo de contexto de 8192 bytes, evaluado con S-NIAH (S-NIAH-1/2/3).
- Capacidad de parcheo adaptativo mediada por OnlineBPE, con una media de 4,64 bytes por parche.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso
- Investigación en tokenización y arquitecturas a nivel de byte: el modelo sirve como referencia reproducible del método OnlineBPE, con código de carga y evaluación incluido, para comparar frente a Transformer y AUNet bajo el mismo presupuesto de datos.
- Evaluación de robustez frente a ruido y erratas: útil en pipelines de investigación que miden la degradación de modelos ante perturbaciones de texto, dado que el paper reporta métricas específicas de PBP, ruido, erratas y eliminación de espacios.
- Modelado de lenguaje base para fine-tuning posterior: al ser un modelo base de 1,32B con licencia BSD 3-Clause en pesos y código, puede adaptarse a tareas específicas de inglés en entornos de investigación.
- Procesamiento de texto con errores tipográficos o ruido de OCR: su naturaleza a nivel de byte y las métricas de robustez reportadas lo hacen candidato para experimentos de modelado sobre texto degradado.
- Recuperación de información en contexto largo a nivel de byte: el contexto de 8192 bytes y el resultado de S-NIAH (98,5% de media) lo sitúan como opción para pruebas de recuperación tipo needle-in-a-haystack en tramos cortos.
- Benchmarking de eficiencia de inferencia: el paper reporta latencias de prefill (10,9 ms/KiB) y decodificación (1,90 ms/byte) en una RTX A5000 en bf16, lo que permite usarlo como referencia de comparación de coste por byte frente a BLT y H-Net.

## Benchmarks y rendimiento
Resultados del modelo principal del paper (todos los modelos de la primera sección entrenados con 283B bytes sobre el mismo corpus):

| Modelo | Bytes entrenamiento | B/parche | PBP ΔAcc ↓ | Noise ΔAcc ↓ | Typo ΔAcc ↓ | Despace ΔAcc ↓ | Robustez media ↓ | BPB ↓ | Downstream 0-shot ↑ | Downstream 5-shot ↑ | S-NIAH (%) ↑ | Prefill (ms/KiB) ↓ | Decode (ms/byte) ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Transformer | 283B | 4,67 | 6,81 | 20,7 | 18,8 | 17,4 | 15,9 | 0,886 | 59,9 | 61,8 | 97,8 | 11,6 | 1,71 |
| AUNet | 283B | 4,90 | 0,18 | 16,2 | 16,8 | 23,3 | 14,1 | 0,936 | 60,1 | 63,0 | 84,8 | 10,2 | 1,84 |
| BPEByte (este modelo) | 283B | 4,64 | 0,14 | 16,2 | 16,6 | 16,7 | 12,4 | 0,908 | 60,3 | 62,7 | 98,5 | 10,9 | 1,90 |
| BLT (referencia externa, liberado) | ~1T | 3,66 | 0,00 | 17,4 | 16,9 | 8,5 | 10,7 | 0,840 | 63,3 | 66,6 | 97,7 | 32,2 | 3,72 |
| BLT (referencia externa, θ=1,61) | ~1T | 4,65 | 0,00 | 16,9 | 15,9 | 8,1 | 10,2 | 0,849 | 62,8 | 66,0 | 96,8 | 28,7 | 3,35 |
| H-Net (referencia externa) | 460B | 4,41 | 0,00 | 16,6 | 17,0 | 16,4 | 12,5 | 1,042 | 59,1 | 62,5 | 93,9 | 13,7 | 1,98 |

Notas de protocolo del paper: las columnas de robustez son cambios absolutos de precisión (puntos) bajo perturbación de fronteras de prompt, ruido de caracteres, erratas y eliminación de espacios, promediados sobre HellaSwag / ARC-E (primeros 2000 ejemplos de cada uno) / ARC-C / PIQA. BPB se mide sobre 320 ventanas reservadas de DCLM-Baseline. Downstream es la media de precisión en HellaSwag, ARC-E, ARC-C, PIQA y WinoGrande. S-NIAH es la media de S-NIAH-1/2/3 sobre las longitudes de contexto soportadas por todos los modelos. Las latencias se midieron en una RTX A5000 en bf16, con decodificación a batch 1 y FlashAttention, usando una versión incremental de la regla de fronteras de AUNet. BLT y H-Net se entrenaron con presupuestos mayores (BLT ~1T bytes, H-Net 460B bytes) y no son directamente comparables.

## Requisitos de hardware
- Los pesos se publican en fp32 (repo de 5,3 GB), por lo que la inferencia en precisión completa requiere al menos 5,3 GB solo para pesos, más memoria para activaciones y caché; el paper mide latencias en bf16, lo que reduce el requisito de pesos a unos 2,65 GB.
- La carga requiere GPU CUDA y el entorno de `requirements.txt` (Python 3.12, torch 2.7.0+cu128, lm_eval 0.4.12).
- El autor ha medido latencias en una RTX A5000, por lo que cabe en GPU de gama profesional de consumo; no se han publicado datos para RTX 4090, A100 ni H100 en la información disponible.
- Con 1,32B parámetros y menos de 6 GB en fp32 (unos 2,7 GB en bf16), el modelo debería caber en GPU de consumo con 8 GB o más en bf16, aunque esto no está confirmado por el autor.
- Opciones de despliegue: el repositorio incluye código de carga y evaluación basado en Meta Lingua; no se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia reportada en el paper (RTX A5000, bf16, batch 1): 10,9 ms/KiB de prefill y 1,90 ms/byte de decodificación, con decodificadores optimizados que no están incluidos en el repositorio.
- Caveat de ejecución: algunas generaciones largas con el generador con caché pueden provocar un CUDA illegal-memory-access en `create_block_mask` compilado; parchear `apps.aunet.generate.create_block_mask` a `_compile=False` lo evita con salidas idénticas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BPB ↓ (DCLM-Baseline) | Downstream 5-shot ↑ | Robustez media ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| BPEByte-1B | 1,32B | 8192 bytes | 0,908 | 62,7 | 12,4 | BSD 3-Clause (pesos y código) | Hugging Face, repo `hyunw3/bpebyte-1b` |
| Transformer (trio del paper) | ~1B (receta equivalente) | No disponible | 0,886 | 61,8 | 15,9 | No disponible en la información | Parte de la colección del paper (no se detalla si está publicado por separado) |
| AUNet (trio del paper) | ~1B (receta equivalente) | 8192 bytes | 0,936 | 63,0 | 14,1 | No disponible en la información | Parte de la colección del paper |
| BLT (referencia externa) | No disponible | No disponible | 0,840 | 66,6 | 10,7 | No disponible | Público según el paper (referencia externa) |
| H-Net (referencia externa) | No disponible | No disponible | 1,042 | 62,5 | 12,5 | No disponible | Público según el paper (referencia externa) |

Comparabilidad: solo las tres primeras filas del trio están igualadas en datos y presupuesto de bytes (283B); BLT (~1T bytes) y H-Net (460B bytes) entrenaron con presupuestos mayores y no son directamente comparables. En el trio igualado, BPEByte obtiene el mejor BPB tras el Transformer (0,886 frente a 0,908), la mejor robustez media (12,4) y el mejor S-NIAH (98,5%), con un coste de decodificación ligeramente superior a AUNet (1,90 frente a 1,84 ms/byte).

## Limitaciones y advertencias
- Es un modelo base sin ajuste por instrucciones: no seguirá instrucciones ni mantendrá formatos conversacionales de forma fiable.
- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- El contexto es de 8192 bytes (no tokens), lo que limita la ventana efectiva respecto a modelos basados en tokenizadores con contextos mucho mayores.
- Riesgo de alucinación inherente a un modelo de base de 1,32B sin alineación; no se recomienda su uso directo en producción sin fine-tuning y validación.
- El uso de `tokenizer.model` está sujeto a la Llama 3 Community License y a su Acceptable Use Policy; aunque los pesos y el código propio son BSD 3-Clause, este componente adicional añade restricciones que deben revisarse antes de un uso comercial.
- Los decodificadores optimizados usados para las métricas de latencia del paper no están incluidos en el repositorio, por lo que las latencias no se reproducen tal cual con el código publicado.
- Existe un problema conocido de CUDA illegal-memory-access en `create_block_mask` compilado durante generaciones largas; requiere el parche `_compile=False` documentado en la model card.
- El repositorio tiene un número de descargas y likes muy bajo (18 descargas y 1 like en el momento de la ficha), por lo que la validación comunitaria es escasa.
- Las referencias externas del paper (BLT, H-Net) no son comparables en presupuesto de entrenamiento; no deben usarse para concluir superioridad o inferioridad directa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hyunw3/bpebyte-1b
- Colección del paper en Hugging Face: https://huggingface.co/collections/hyunw3/bpebyte
- Paper (arXiv): https://arxiv.org/abs/2612.49633
- Código completo (entrenamiento y evaluación): https://github.com/hyunW3/BPEByte
- Meta Lingua (código base): https://github.com/facebookresearch/lingua
- Dataset DCLM-Baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
