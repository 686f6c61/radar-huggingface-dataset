# k3dani/Qwen4-35B-A3B-hu-NVFP4

## Resumen

Qwen4-35B-A3B-hu-NVFP4 es una cuantización NVFP4 del fine-tune húngaro Qwen4-35B-A3B-hu-FP8 (v2), que a su vez deriva del modelo base Qwen/Qwen4-35B-A3B. Lo publica un equipo independiente (k3dani) como artefacto de investigación, no como lanzamiento oficial de Qwen ni de NVIDIA. El modelo mantiene la arquitectura MoE del original (35B parámetros totales, 3B activos) con atención híbrida que incluye capas Gated DeltaNet y un módulo MTP para decodificación especulativa.

La relevancia de esta versión radica en la reducción de huella de memoria: los 122.880 tensores de expertos enrutados se cuantizan a 4 bits (formato NVFP4 de NVIDIA Model Optimizer), pasando de 60 GB en disco (FP8) a 46,9 GB, y de 36,5 GiB en vLLM a 24,8 GiB. Según el autor, en una DGX Spark (GPU GB10) es entre un 15 y un 18 % más rápida con una petición y entre un 44 y un 46 % más rápida con ocho peticiones en paralelo, con una pérdida de calidad de aproximadamente 0,37 % en bits por carácter en húngaro.

El modelo está orientado a texto e imagen (pipeline image-text-to-text), con soporte para húngaro e inglés, y requiere vLLM con el backend `marlin` para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con capas Gated DeltaNet y modulo MTP); tipo `qwen4_moe` |
| Parametros totales | 35B (3B activos) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados: 4 bits E2M1, grupos de 16, escala FP8 E4M3 por grupo y FP32 por tensor); resto en BF16 y FP8 |
| Idiomas soportados | Húngaro (hu) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato de exportacion de NVIDIA Model Optimizer, `quant_method: modelopt`) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del checkpoint húngaro v2 en FP8. Solo se cuantizan los 122.880 tensores de expertos enrutados (40 capas × 256 expertos × gate/up/down) a NVFP4; el resto de componentes —atención, Gated DeltaNet, expertos compartidos, normas, embeddings y `lm_head`— permanece byte a byte idéntico al v2 en BF16. El módulo MTP (draft head) en BF16 proviene del Qwen4-35B-A3B-FP8 original y la tabla de embeddings n-gram en FP8 proviene de RadixArk/Qwen4-35B-A3B-NVFP4.

La cuantización se realizó con NVIDIA Model Optimizer 0.49.0, receta `general/ptq/nvfp4_experts_only_mse-kv_fp8_cast` con algoritmo `local_hessian` y `fp8_scale_sweep: true`, que elige la escala FP8 que minimiza el error de salida ponderado por las activaciones de calibración (H = ΣXᵀX) en lugar del error de pesos. La calibración usó 193 secuencias y 266.781 tokens con una mezcla de Wikipedia húngara (19,8 %), Wikipedia inglesa (20,0 %), EUR-Lex húngaro (15,0 %), TED húngaro (14,9 %), legislación húngara (15,4 %) y conversaciones húngaras de tool calling (15,0 %). La calibración tardó 59 minutos en una GB10.

## Capacidades

- Generación de texto y razonamiento en húngaro e inglés.
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling, con datos de calibración específicos de conversaciones de tool calling en húngaro.
- Modo de razonamiento con etiquetas think (thinking on/off), evaluado en tareas de conocimiento y RAG.
- Decodificación especulativa mediante módulo MTP (un token especulativo).
- Capacidades multilingües limitadas a húngaro e inglés.
- Uso en agentes y razonamiento multi-paso (implícito en el soporte de tool calling y thinking).

## Casos de uso

- Atención al cliente en húngaro: conversaciones multi-turno con tool calling, aprovechando el fine-tune húngaro y la calibración con conversaciones de tool calling para integrar APIs de consulta de pedidos o estado de cuenta.
- Extracción de facturas y documentos legales: el modelo se evaluó en extracción de facturas con temperatura 0 y en texto jurídico húngaro (EUR-Lex, legislación), donde la calibración incluye un 30 % de dominio legal.
- RAG sobre normativa húngara: el modelo muestra tasas de rechazo del 95-98 % cuando la respuesta no está en las fuentes, lo que lo hace adecuado para sistemas de preguntas y respuestas con citas legales.
- Generación de contenido en húngaro: redacción de 300 tareas de escritura evaluadas con juez ciego (puntuación 3,183 frente a 3,230 del FP8), con calidad comparable al v2.
- Despliegue en hardware limitado (DGX Spark / GB10): la reducción a 24,8 GiB en vLLM permite servir el modelo en una sola GPU con menor memoria que la versión FP8.
- Servicio de alto rendimiento con batching: con ocho peticiones en paralelo es un 44-46 % más rápido que el FP8 en GB10, adecuado para servidores de inferencia con concurrencia.
- Investigación en cuantización: como artefacto de investigación reproducible (receta, datos de calibración y comparativas publicadas) para estudiar el impacto de NVFP4 en modelos MoE.

## Benchmarks y rendimiento

Pérdida en bits por carácter frente al modelo FP8 de referencia (menor es mejor):

| Modelo | Wikipedia húngara | Empresarial y legal húngaro | Wikipedia inglesa |
|---|---:|---:|---:|
| v2 FP8 (referencia) | 0,8484 | 0,6801 | 0,6627 |
| Este modelo | 0,8515 (+0,37 %) | 0,6826 (+0,36 %) | 0,6644 (+0,26 %) |
| Misma receta, escalas MSE sin datos | +0,41 % | +0,54 % | +0,26 % |
| Misma receta, calibración solo húngara | +0,37 % | +0,34 % | +0,31 % |
| NVFP4 de RadixArk injertado sobre v2 | +0,29 % | +0,46 % | +0,25 % |
| Build solo húngaro con kernel W4A4 nativo (FlashInfer) | +0,98 % | — | — |

Calidad y velocidad (vLLM, GB10, `--moe-backend marlin`, MTP con un token especulativo):

| Métrica | v2 FP8 | Este modelo |
|---|---:|---:|
| 300 tareas de escritura húngara, juez ciego 1-5 | 3,230 | 3,183 |
| Respuestas con error de contenido | 54 | 54 |
| `hu-knowledge-hallucination`, leyes de control, cerrado, incorrecto (thinking off/on) | 54,7 % / 24,0 % | 54,0 % / 18,0 % |
| Mismo test con sección relevante (180 leyes), incorrecto (thinking off/on) | 0,4 % / 1,1 % | 0,2 % / 0,9 % |
| RAG, respuesta ausente en las cinco fuentes: rechaza (thinking off/on) | 96,4 % / 98,8 % | 95,2 % / 98,2 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: vLLM carga 24,8 GiB de pesos (frente a 36,5 GiB del FP8); en disco ocupa 46,9 GB.
- GPU recomendadas: NVIDIA GB10 (DGX Spark), donde se realizaron todas las evaluaciones; compatible con GPUs NVIDIA que soporten NVFP4 y el backend marlin de vLLM.
- Cabe en consumer GPU: no disponible (el tamaño de 24,8 GiB de pesos excede la VRAM de GPUs de consumo típicas de 24 GB).
- Opciones de despliegue: vLLM con `--moe-backend marlin`; librería transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: en GB10, 15-18 % más rápido que el FP8 con una petición y 44-46 % más rápido con ocho peticiones en paralelo; aproximadamente 12 GB menos de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (NVFP4) | 35B (3B activos) | no disponible | +0,37 % bits/carácter en húngaro frente a FP8; 24,8 GiB en vLLM | Apache-2.0 | Hugging Face (42 descargas) |
| k3dani/Qwen4-35B-A3B-hu-FP8 (v2) | 35B (3B activos) | no disponible | Referencia; 36,5 GiB en vLLM; 60 GB en disco | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B (3B activos) | no disponible | +0,29 % / +0,46 % / +0,25 % bits/carácter (sin fine-tune húngaro) | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | Base sin fine-tune húngaro | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un artefacto no oficial: no está respaldado por el equipo de Qwen ni por NVIDIA.
- Solo se cuantizan los expertos enrutados; el resto de pesos permanece en BF16/FP8, por lo que el ahorro de memoria es parcial.
- Idiomas limitados a húngaro e inglés; no se garantiza calidad en otros idiomas.
- La calibración incluye un 30 % de dominio legal húngaro, por lo que parte de la mejora en texto legal puede deberse a coincidencia de dominio.
- Riesgo de alucinación: en conocimiento cerrado sobre leyes de control, el 54 % de respuestas son incorrectas con thinking off y el 18 % con thinking on.
- La cuantización introduce una pérdida de calidad medible (0,37 % en húngaro, 0,26 % en inglés en bits por carácter).
- Requiere vLLM con `--moe-backend marlin`; el kernel W4A4 nativo (FlashInfer) empeora la pérdida a +0,98 %.
- El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir el tamaño de pesos o la VRAM.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los componentes de terceros (RadixArk, Qwen) tienen sus propias condiciones que deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-NVFP4
- Modelo base (v2 FP8): https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-FP8
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de referencia (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Repositorio de evaluaciones: https://github.com/k3net/docai-evals/tree/master/evals/hu-knowledge-hallucination
