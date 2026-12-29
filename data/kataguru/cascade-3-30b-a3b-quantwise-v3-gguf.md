# kataguru/Cascade-3-30B-A3B-QuantWise-v3-GGUF

## Resumen

Cascade-3-30B-A3B-QuantWise-v3-GGUF es una cuantización GGUF de precisión mixta (con etiquetas quantwise, quantwise-v3 y gptq) del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario kataguru el 26 de diciembre de 2026. El modelo base es un transformer híbrido con Mamba-2 y atención, arquitectura MoE con 31,58B parámetros totales y aproximadamente 3,5B activos, activación squared-ReLU y 23 expertos de dimensión 128. El problema que aborda esta cuantización es la reducción del peso del modelo manteniendo la fidelidad respecto al BF16 original en GPUs de 16-32 GiB, mediante corrección de polaridad UP > DOWN, formatos de bloque ≤ 64 (Q2_0, MXFP4, IQ4_NL, Q5_0) y GPTQ de Cholesky con compensación ridge para activaciones relu2.

La relevancia preside en que el repositorio ha quedado como puntero de archivo: los GGUF de la versión v3 han sido eliminados y el autor redirige a la versión v4.1 (12/12 victorias byte-exactas en Fresh-48, hasta un 39,0 % menos KLD en finés) con tres niveles de calidad (Good 16,74 GiB, Medium 12,90 GiB, Small 9,05 GiB). Los identificadores de idiomas declarados son en, fi y multilingual, y la licencia es la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Mamba-2 + atención) con capa MoE squared-ReLU de 23 expertos × 128 |
| Parametros totales | 31,58B (según model card; «alcance del recuento de parámetros sin verificar» en los metadatos de Hugging Face) |
| Parametros activos | Aproximadamente 3,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precisión mixta: IQ4_NL, Q5_0, Q2_0, MXFP4; embd en BF16 |
| Idiomas soportados | en, fi, multilingual |
| Licencia | nvidia-open-model-license (etiqueta «other») |
| Formato de pesos | GGUF (compatible con llama.cpp sin modificaciones y LM Studio) |

## Arquitectura y entrenamiento

El modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B es un híbrido Mamba-2 y atención con capas MoE squared-ReLU. Según la model card, la función de activación es max(0, x W_up)^2, lo que provoca una asimetría de polaridad en la cuantización: el error de cuantización de W_up se eleva al cuadrado, con 2,01× MSE medio y 3,18× pico frente a W_down en capas MoE intermedias a profundas (L08-L51). Las dimensiones 2688 (42×64) y 1856 (29×64) no son divisibles por QK_K = 256, por lo que llama-quantize estándar aplica un fallback silencioso a IQ4_NL/Q4_0 y produce artefactos de unos 18 GiB que no caben en GPUs de 16 GiB.

La cuantización QuantWise v3 combina tres técnicas: corrección de polaridad UP > DOWN a bytes idénticos, formatos de bloque ≤ 64 y GPTQ de Cholesky con compensación ridege en el dominio squared-ReLU sobre los 2.944 expertos (100 %), empaquetado directo en Q2_0 y exploración de polaridades +d y -d bajo compuerta de aceptación con X_val retenida. El modelo no describe el procedimiento de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO): no disponible.

## Capacidades

- Generación de texto en inglés, finés y multilingüe (etiqueta multilingual).
- Razonamiento de dominio, con resultados publicados de GPQA-Diamond @ 4k, y capacidad de resolución de problemas de profundidad media-alta.
- Generación de código: los archivos recogen HumanEval y HumanEval+ como métricas de evaluación.
- Compatibilidad con llama.cpp estándar (versión ≥ b13709) y LM Studio, según la model card.
- El modelo base es un modelo de texto (pipeline: text-generation); no hay soporte declarado de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Generación de código en local sobre GPU de 16 GiB: el archivo 14,1 GiB IQ4_NL-Q2_0 alcanza 81,71 % en HumanEval+ frente a 80,49 % del BF16 (p = 0,839), lo que permite usarlo como sustituto equiparable a un modelo cuatro veces mayor con 127 tok/s en una RTX 5060 Ti.
- Razonamiento cuantitativo en producción con presupuesto limitado de VRAM: GPQA-198 @ 4k se mantiene en 36,87 % en el archivo de 14,1 GiB, frente a 9,09 % en cuantización estándar.
- Despliegue de asistentes multilingües (inglés-finés) en máquinas Apple Silicon: existe edición MLX de 13,65 GiB con la misma cuantización y soporte de stock mlx-lm, orientada a Mac M1-M5.
- Evaluación de cuantizaciones y comparación de fidelidad: el repositorio incluye el script cascade3_gptq_q20_engine.py y el preprint de Zenodo, útil para validar metodologías de cuantización en arquitecturas MoE squared-ReLU.
- Inferencia por lotes de alto rendimiento: 375,3 tok/s en una RTX 5090 con el archivo 19,5 GiB RCO (HumanEval+ 83,54 %, KLD 0,0377), adecuado para generaciones masivas con un solo acelerador.
- Servir modelos en LPU/local mediante Ollama o llama.cpp en entornos REST: el formato GGUF estándar y la compatibilidad con llama.cpp permiten integrarlo en pipelines existentes.
- Migración de una instalación v3 a v4.1: el repositorio v3 actúa como archivo y remite a v4.1 para obtener los archivos vigentes (16,74/12,90/9,05 GiB).

## Benchmarks y rendimiento

| Archivo (GiB) | KLD medio vs BF16 | HumanEval+ | GPQA-198 @ 4k | Velocidad tg128 |
|---|---:|---:|---:|---:|
| Cascade-3-30B-A3B-QuantWise-v3-19.5GiB-RCO.gguf | 0,0377 | 83,54 % (p=0,267) | 58,08 % (p=0,392) | 375,3 tok/s (RTX 5090) |
| Cascade-3-30B-A3B-QuantWise-v3-14.1GiB-IQ4NL-Q2_0.gguf | 0,2105 (5,69× mejor que stock) | 81,71 % (p=0,839) | 36,87 % (9,09 % en stock) | 127,0 tok/s (RTX 5060 Ti 16G) / 396,8 tok/s (RTX 5090) |
| Cascade-3-30B-A3B-QuantWise-v3-13.6GiB-MXFP4-Q2_0.gguf | 0,2365 (5,07× mejor que stock) | no disponible | no disponible | ~130+ tok/s (RTX 5060 Ti 16G) |

La model card indica que el archivo 19,5 GiB logra paridad estadística con el BF16 (58,84 GiB) y que el archivo 14,1 GiB es indistinguible del BF16 en HumanEval (85,37 % vs 85,98 %, p = 1,000) y HumanEval+ (81,71 % vs 80,49 %, p = 0,839). No hay datos de MMLU ni de otras pruebas fuera del alcance indicado.

## Requisitos de hardware

- VRAM estimada: 19,47 GiB para el archivo RCO (24-32 GiB de VRAM), 14,06 GiB para IQ4_NL-Q2_0 y 13,63 GiB para MXFP4-Q2_0 (ambos con cabida en 16 GiB).
- GPUs recomendadas: RTX 3090, RTX 4090 y RTX 5090 para el archivo RCO; RTX 5060 Ti 16G, RTX 4080 y RTX 5080 para los archivos de 14,1 GiB o menos; Mac con 24 GB o más para el archivo de 14,1 GiB y Mac de 32 GB o más para el RCO.
- Modelos Apple Silicon: edición MLX de 13,65 GiB para M1-M5, compatible con mlx-lm y LM Studio MLX.
- Opciones de despliegue: llama.cpp (≥ b13709) y LM Studio para GGUF; mlx-lm y LM Studio MLX para la variante MLX.
- Rendimiento medido: 375,3 tok/s en RTX 5090 con RCO; 127 tok/s en RTX 5060 Ti 16G y 396,8 tok/s en RTX 5090 con IQ4_NL-Q2_0; aproximadamente 130+ tok/s con MXFP4-Q2_0 en 5060 Ti.
- No se mencionan vLLM, Ollama ni TGI en la model card, aunque el formato GGUF es compatible con Ollama por especificación del formato.

## Comparativa con modelos similares

| Modelo | Parámetros totales/activos | Cuantización | Tamaño | HumanEval+ | Licencia |
|---|---|---|---|---|---|
| Cascade-3-30B-A3B QuantWise v3 (este repositorio, 14,1 GiB) | 31,58B / ~3,5B | IQ4_NL + Q2_0 | 14,06 GiB | 81,71 % | NVIDIA Open Model License |
| Cascade-3-30B-A3B QuantWise v4.1 (Good) | 31,58B / ~3,5B | Cuantización v4.1 | 16,74 GiB | no disponible | NVIDIA Open Model License |
| Cuantización estándar IQ4_NL (base) | 31,58B / ~3,5B | IQ4_NL | ~18 GiB | no disponible | NVIDIA Open Model License |
| Cascade-3-30B-A3B QuantWise v3 MLX (Apple Silicon) | 31,58B / ~3,5B | MLX RTN + SOMA | 13,65 GiB | no disponible | NVIDIA Open Model License |

No se dispone de resultados de modelos comparables de otros proveedores en la información disponible.

## Limitaciones y advertencias

- El repositorio v3 ha sido marcado por el autor como superseded; los archivos GGUF han sido eliminados y solo permanecen como puntero de archivo hacia v4.1.
- El tamaño del repositorio (50,6 GB) no debe usarse para inferir el tamaño de los pesos; el autor advierte explícitamente.
- La cuantización está optimizada para la asimetría squared-ReLU con UP > DOWN: transferirla a otros modelos con SwiGLU no es una garantía de calidad.
- La licencia NVIDIA Open Model License no equivale a una licencia de código abierto estándar; revisar términos de uso comercial antes de producción.
- La información sobre entrenamiento del modelo base (tokens, dataset, RLHF) no está disponible en la documentación consultada.
- Los valores de KLD y métricas provienen de evaluación propia del autor (preprint de Zenodo), no de una evaluación externa independiente.
- Idiomas adicionales fuera de en y fi: la etiqueta «multilingual» no está cuantificada con evaluaciones por idioma.
- No se documentan capacidades de tool calling, agentes ni visión.
- El rendimiento medido depende de la GPU y de la versión de llama.cpp; los tok/s no deben extrapolarse sin medir en el hardware destino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/Cascade-3-30B-A3B-QuantWise-v3-GGUF
- Versión vigente v4.1: https://huggingface.co/kataguru/Cascade-3-30B-A3B-QuantWise-v4.1-GGUF
- Edición MLX: https://huggingface.co/kataguru/Cascade-3-30B-A3B-QuantWise-v3-MLX
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Preprint Zenodo (DOI v3): https://doi.org/10.5281/zenodo.25645040
- Registro Zenodo v3: https://zenodo.org/record/25645040
- Preprint Zenodo v4.1: https://doi.org/10.5281/zenodo.25700661
- Código del motor de cuantización: https://github.com/kataguru/LLM_train
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
