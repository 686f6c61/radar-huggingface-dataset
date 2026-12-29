# hyunw3/aunet-1b

## Resumen
AUNet-1b es un modelo de lenguaje base de escala 1B desarrollado por el usuario hyunw3, presentado como parte del trío de modelos emparejados por datos del paper "BPEByte: Reusing BPE Vocabulary Priors for Robust Patching in Hierarchical Byte-Level Language Models". Es un modelo jerárquico de nivel byte que segmenta secuencias en parches a nivel de palabra mediante una regla regex y procesa esos parches en un trunk de 25 capas con dimensión 2048.

El modelo resuelve el problema de la robustez frente a perturbaciones en el texto (ruido de caracteres, erratas, eliminación de espacios y cambios en los límites del prompt) que afecta a los modelos basados en tokenización BPE, manteniendo un rendimiento downstream comparable. Se entrena desde cero sobre DCLM-Baseline con un presupuesto de aproximadamente 283 mil millones de bytes, siguiendo la receta "Dim = 2048 (1B model)" de AU-Net.

Es relevante ahora porque forma parte de una comparativa controlada (mismos datos y mismo presupuesto de bytes) frente a un Transformer estándar y a BPEByte, lo que permite aislar el efecto de la arquitectura jerárquica de parches de palabra. Es un modelo base, sin ajuste por instrucciones, y su uso está orientado a investigación y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Jerárquica byte-level con parcheado a nivel de palabra (AU-Net): encoder de bytes (dim 512, 3 capas, ventana deslizante de 512 bytes), trunk de parches (dim 2048, 25 capas) y decoder de bytes (dim 512, 3 capas) |
| Parametros totales | 1.324.203.008 (1,32B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 bytes |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (pesos y código propio); BSD 3-Clause para el código derivado de Meta Lingua |
| Formato de pesos | safetensors (fp32), acompañado de `params.json` y código de carga en `code/` |

## Arquitectura y entrenamiento
AUNet es un modelo jerárquico de nivel byte con vocabulario de 258 símbolos. Los bytes pasan por un byte encoder de dimensión 512 con 3 capas y ventana deslizante de 512 bytes; a continuación se agrupan en parches en los límites de palabra definidos por una regla regex (`word1`), con una media de 4,90 bytes por parche. Esos parches se procesan en un trunk de dimensión 2048 con 25 capas y se expanden de vuelta mediante un byte decoder de dimensión 512 con 3 capas. La longitud de contexto es de 8.192 bytes.

El entrenamiento se realizó desde cero sobre DCLM-Baseline (CC-BY-4.0) con un presupuesto objetivo de unos 283B bytes, durante 180.000 pasos, usando el framework Meta Lingua. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones: se trata de un modelo base. La innovación destacable es el esquema de parcheado por límites de palabra, que busca reducir la sensibilidad a perturbaciones de superficie respecto a la tokenización BPE.

## Capacidades
- Generación de texto autoregresiva a nivel de byte sobre inglés.
- Modelado de lenguaje y evaluación de log-likelihood (compatible con LM Evaluation Harness mediante `build_eval_lm`).
- Evaluación few-shot y zero-shot en tareas downstream (HellaSwag, ARC-E, ARC-C, PIQA, WinoGrande).
- Robustez frente a perturbaciones: cambios en límites de prompt, ruido de caracteres, erratas y eliminación de espacios.
- Recuperación de contexto largo en pruebas S-NIAH (S-NIAH-1/2/3).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito (etiquetas think) según la información disponible.

## Casos de uso
- Investigación en tokenización y arquitecturas byte-level: el modelo sirve como referencia controlada (mismos datos y presupuesto que un Transformer y BPEByte) para estudiar el impacto del parcheado jerárquico en robustez y perplejidad. Es adecuado porque su configuración está emparejada por datos.
- Evaluación de robustez frente a ruido: se puede usar para medir la degradación de exactitud bajo erratas, ruido de caracteres y eliminación de espacios, gracias a sus métricas publicadas de robustez (ΔAcc por perturbación).
- Benchmarking reproducido con LM Evaluation Harness: el repositorio incluye `build_eval_lm` compatible con `lm_eval`, lo que permite integrar el modelo en pipelines de evaluación estándar (por ejemplo, LAMBADA, HellaSwag, ARC).
- Estudio de latencia y throughput de decodificación byte-level: el paper reporta latencias en RTX A5000 con prefill de 10,2 ms/KiB y decodificación de 1,84 ms/byte, útil para comparar costes de inferencia entre enfoques.
- Base para experimentos de ajuste posterior (fine-tuning): al ser un modelo base de 1,32B con licencia MIT, puede servir como punto de partida para tareas específicas de inglés en investigación.
- Análisis de recuperación de contexto largo: con 8.192 bytes de contexto y soporte de S-NIAH, se puede emplear en experimentos de atención sobre ventanas largas a nivel byte.

## Benchmarks y rendimiento

| Modelo | Bytes de entrenamiento | B/patch | PBP ΔAcc ↓ | Noise ΔAcc ↓ | Typo ΔAcc ↓ | Despace ΔAcc ↓ | Robustez media ↓ | BPB ↓ | Downstream 0-shot ↑ | Downstream 5-shot ↑ | S-NIAH (%) ↑ | Prefill (ms/KiB) ↓ | Decode (ms/byte) ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Transformer | 283B | 4,67 | 6,81 | 20,7 | 18,8 | 17,4 | 15,9 | 0,886 | 59,9 | 61,8 | 97,8 | 11,6 | 1,71 |
| AUNet (este modelo) | 283B | 4,90 | 0,18 | 16,2 | 16,8 | 23,3 | 14,1 | 0,936 | 60,1 | 63,0 | 84,8 | 10,2 | 1,84 |
| BPEByte | 283B | 4,64 | 0,14 | 16,2 | 16,6 | 16,7 | 12,4 | 0,908 | 60,3 | 62,7 | 98,5 | 10,9 | 1,90 |
| BLT (released)† | ~1T | 3,66 | 0,00 | 17,4 | 16,9 | 8,5 | 10,7 | 0,840 | 63,3 | 66,6 | 97,7 | 32,2 | 3,72 |
| BLT (θ=1,61)† | ~1T | 4,65 | 0,00 | 16,9 | 15,9 | 8,1 | 10,2 | 0,849 | 62,8 | 66,0 | 96,8 | 28,7 | 3,35 |
| H-Net‡ | 460B | 4,41 | 0,00 | 16,6 | 17,0 | 16,4 | 12,5 | 1,042 | 59,1 | 62,5 | 93,9 | 13,7 | 1,98 |

Las tres primeras filas forman el trío emparejado por datos. BLT y H-Net son referencias externas entrenadas con presupuestos mayores (BLT ~1T bytes, H-Net 460B bytes) y no son directamente comparables. Las métricas de robustez son cambios absolutos de exactitud en puntos, promediados sobre HellaSwag, ARC-E (2.000 primeros ítems), ARC-C y PIQA. BPB se mide sobre 320 ventanas retenidas de DCLM-Baseline. Downstream es la media de exactitud en HellaSwag, ARC-E, ARC-C, PIQA y WinoGrande. Latencia medida en una RTX A5000 en bf16, decodificación con batch size 1 y FlashAttention; los decoders optimizados usados para esas latencias no están incluidos en el repositorio.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 5,3 GB y los pesos están en fp32 (1,32B parámetros ≈ 5,3 GB), por lo que en fp32 se requiere algo más de 5 GB de VRAM. En bf16 serían aproximadamente 2,7 GB de pesos (más memoria de activaciones y caché).
- GPU recomendadas: la evaluación del paper se realizó en una RTX A5000; el modelo requiere GPU CUDA según la model card.
- Cabe en GPU consumer con 8 GB o más de VRAM en bf16; en fp32 se recomienda al menos 8-12 GB.
- Opciones de despliegue: el repositorio proporciona código propio basado en Meta Lingua (`load_model.py`, `build_eval_lm`) y requiere Python 3.12 con torch 2.7.0+cu128 y lm_eval 0.4.12. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en RTX A5000 bf16, prefill de 10,2 ms/KiB y decodificación de 1,84 ms/byte (batch size 1, con decoders optimizados no incluidos en el repo).
- Caveat técnico: algunas generaciones largas con el generador cacheado pueden provocar un error de acceso ilegal a memoria CUDA en `create_block_mask` compilado; parchear `apps.aunet.generate.create_block_mask` a `_compile=False` lo evita con salidas idénticas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB ↓ | Downstream 0-shot ↑ | Robustez media ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| AUNet (este modelo) | 1,32B | 8.192 bytes | 0,936 | 60,1 | 14,1 | MIT | Hugging Face (hyunw3/aunet-1b) |
| Transformer (trío del paper) | 1B (receta equivalente) | no disponible | 0,886 | 59,9 | 15,9 | no disponible | no disponible |
| BPEByte (trío del paper) | 1B (receta equivalente) | no disponible | 0,908 | 60,3 | 12,4 | no disponible | colección hyunw3/bpebyte |
| BLT | no disponible | no disponible | 0,840 | 63,3 | 10,7 | no disponible | pesos liberados (presupuesto ~1T bytes) |
| H-Net | no disponible | no disponible | 1,042 | 59,1 | 12,5 | no disponible | pesos liberados (presupuesto 460B bytes) |

## Limitaciones y advertencias
- Es un modelo base sin ajuste por instrucciones: no está optimizado para seguir instrucciones ni para diálogo.
- Solo soporta inglés; no hay datos de multilingüismo.
- El contexto es de 8.192 bytes, significativamente más corto que los modelos basados en tokens de tamaño comparable en la práctica, aunque la unidad sea distinta (bytes frente a tokens).
- Riesgo de alucinación inherente a un modelo base de 1,32B entrenado con 283B bytes; no se reportan métricas de factualidad.
- En S-NIAH obtiene 84,8%, por debajo del Transformer (97,8%) y de BPEByte (98,5%) dentro del trío emparejado.
- En la perturbación de eliminación de espacios (Despace ΔAcc) empeora más que el Transformer (23,3 frente a 17,4 puntos de caída).
- El código de carga y evaluación es el subconjunto de Meta Lingua incluido en el repositorio; no hay integración documentada con frameworks de servido estándar.
- Las latencias publicadas usan decoders optimizados que no están incluidos en el repositorio, por lo que no son reproducibles directamente con el código publicado.
- Licencia MIT para pesos y código propio, pero el código derivado de Meta Lingua está bajo BSD 3-Clause; hay que respetar ambas.
- Los datos de entrenamiento (DCLM-Baseline) están bajo CC-BY-4.0; revisar obligaciones de atribución si se redistribuye.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hyunw3/aunet-1b
- Colección BPEByte: https://huggingface.co/collections/hyunw3/bpebyte
- Paper referenciado: "BPEByte: Reusing BPE Vocabulary Priors for Robust Patching in Hierarchical Byte-Level Language Models" (no se proporciona URL en la información disponible)
- Dataset: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Meta Lingua: https://github.com/facebookresearch/lingua
