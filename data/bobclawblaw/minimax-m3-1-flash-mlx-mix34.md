# BobClawblaw/MiniMax-M3.1-Flash-MLX-mix34

## Resumen

MiniMax-M3.1-Flash-MLX-mix34 es un checkpoint cuantizado de la comunidad derivado de MiniMaxAI/MiniMax-M3.1-Flash, publicado por BobClawblaw. No es un modelo entrenado desde cero, sino una conversión con pérdida (lossy) del release original a un formato de cuantizacion afín de MLX, pensada para ejecutarse en un único Apple M5 Ultra con 256 GB de memoria unificada mediante el motor nativo Metal de TensorFold (familia `minimax_m3`).

El modelo conserva la arquitectura multimodal `minimax_m3_vl` del release (el modelo de lenguaje vive bajo `text_config`), con expertos enrutados cuantizados de forma mixta: 4 bits en las 26 capas con mayor error de salida y 3 bits en el resto, mientras que atención, experto compartido, capas densas, embeddings y cabeza de salida se mantienen en 8 bits. Incluye además la torre de visión en bf16 y dos drafters para decodificacion especulativa (DSpark y DFlash2).

Su relevancia es acotada: se trata de un artefacto de nicho para Apple Silicon, con 123 descargas y 1 like en el momento de la consulta, y no carga en mlx-lm ni en mlx-vlm porque depende de un motor externo (TensorFold) cuya pull request de soporte seguía en revisión. La ventana de contexto declarada en 256 GB es de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `minimax_m3_vl` con mezcla de expertos (MoE) enrutados; el modelo de lenguaje reside en `text_config` |
| Parametros totales | no disponible (el recuento del Hub no esta verificado y el repo ocupa 218,7 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en 256 GB (la variante mix256k sacrifica calidad por una ventana mayor) |
| Tipos de cuantizacion | Expertos enrutados: 4-bit afín (grupos de 128) en 26 de 60 capas y 3-bit afín (grupos de 64) en el resto; atención, experto compartido, capas densas, embeddings y cabeza: 8-bit afín (grupos de 64); router en fp32; torre de visión y proyector en bf16 (convolución de patch en fp32) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax Community License (`minimax-community`); el drafter DFlash2 es Apache-2.0 |
| Formato de pesos | safetensors (MLX affine quantization) con ficheros separados `model-vision.safetensors`, `model-dspark.safetensors` y `model-dflash2.safetensors`; librería declarada `tensorfold` |

## Arquitectura y entrenamiento

El checkpoint parte de la revision `54e4e69d` de MiniMaxAI/MiniMax-M3.1-Flash y no incorpora entrenamiento nuevo: es una recuantizacion con pérdida. Los expertos enrutados originales en NVFP4 se reajustan por mínimos cuadrados (escalas y sesgos ajustados a los valores NVFP4, no un simple redondeo al vecino más cercano) a dos anchos distintos según la sensibilidad de cada capa, medida por el error de salida sobre activaciones capturadas. Las 26 capas que más ganan (19-31, 33, 40, 42-44, 48-50, 52, 53 y 57-59 de 60) reciben 4 bits con grupos de 128; las restantes, 3 bits con grupos de 64.

Atención (q, k, v y las proyecciones del indexador lightning), experto compartido, capas densas, embeddings y cabeza de salida pasan de MXFP8 a 8-bit afín con grupos de 64, partiendo de bf16 exacto antes de cuantizar. El router se mantiene en fp32 tal como se publicó. El `config.json` es el del release, con el bloque `quantization` de MLX sustituyendo al original y los bloques `dflash2` y `dspark` de los drafters al lado; el modelo no es compatible con mlx-lm ni mlx-vlm.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base MiniMax-M3.1-Flash (no se detallan capacidades específicas en la información disponible).
- Procesamiento de imagen mediante torre de visión y proyector en bf16 (`model-vision.safetensors`), al tratarse de un modelo `minimax_m3_vl`.
- Decodificación especulativa con dos drafters incluidos: la cabeza DSpark del release y DFlash2 de incoai, con proyecciones en el mismo layout afín; el motor carga solo uno.
- Atención con indexador lightning (proyecciones cuantizadas a 8 bits).
- Soporte de tool calling, agentes, modo thinking, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el checkpoint está dimensionado para servirse en un único Apple M5 Ultra con 256 GB de memoria unificada usando el motor Metal de TensorFold, lo que permite ejecutar un modelo MoE multimodal de gran tamaño sin GPU dedicada.
- Evaluación de cuantizaciones mixtas: sirve como referencia práctica para medir el compromiso calidad/memoria de una asignación 4/3 bits por capa frente a alternativas como mix256k, con métricas de divergencia KL y acuerdo top-1 publicadas.
- Decodificación especulativa en local: los drafters DSpark y DFlash2 permiten acelerar la generación en el motor TensorFold, seleccionando uno de los dos según el compromiso de memoria y velocidad.
- Flujos multimodales en estación de trabajo: la torre de visión en bf16 posibilita tareas de comprensión de imagen junto con generación de texto en el mismo proceso, sin cuantizar la parte visual.
- Investigación sobre cuantización afín en MLX: el layout (grupos de 128 y 64, router fp32, capas sensibles a 4 bits) es un caso de estudio reproducible para quienes diseñan recetas de cuantización para motores Metal.
- Prototipado de asistentes con contexto medio: la ventana de 32.768 tokens en 256 GB cubre conversaciones multi-turno y documentos de tamaño moderado, siempre que el entorno de despliegue sea Apple Silicon con TensorFold.

## Benchmarks y rendimiento

Calidad medida como divergencia KL del siguiente token y acuerdo top-1 frente a los pesos NVFP4 del release, sobre las 1.024 posiciones de un chat, con teacher forcing y la caché key/value bf16 exacta de TensorFold (engine cb35b7c28):

| Checkpoint | KL media | Acuerdo top-1 |
|---|---|---|
| mix34 | 0,244 | 80,7% |
| mix256k | 0,295 | 78,4% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La receta enlazada por el autor reporta suites de calidad y velocidades, pero no se incluyen en los datos proporcionados.

## Requisitos de hardware

- Memoria: aproximadamente 204 GiB en total, incluyendo DSpark y DFlash2 (el motor carga un solo drafter); el repo del Hub ocupa 218,7 GB.
- Hardware objetivo: un Apple M5 Ultra con 256 GB de memoria unificada, único配置 para el que el autor declara la ventana de 32.768 tokens.
- GPU consumer: no cabe en GPUs consumer convencionales (RTX 4090, etc.) por el volumen de pesos; no está pensado para CUDA.
- Despliegue: exclusivamente mediante el motor TensorFold (familia `minimax_m3`, pull request #1235 en revisión) con la receta `BobClawblaw/minimax-m31-flash-mlx-m5-ultra`. No carga en mlx-lm ni mlx-vlm; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Relación | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMaxAI/MiniMax-M3.1-Flash (release) | Modelo base, pesos NVFP4/MXFP8 originales | no disponible | Referencia (KL 0) | MiniMax Community License | Hugging Face |
| BobClawblaw/MiniMax-M3.1-Flash-MLX-mix256k | Variante hermana con ventana mayor | Mayor que 32.768 tokens (valor exacto no disponible) | KL 0,295; top-1 78,4% | MiniMax Community License | Hugging Face |
| incoai/MiniMax-M3.1-Flash-DFlash2 | Drafter incluido en este checkpoint, no un modelo completo | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros autores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión con pérdida: la KL media de 0,244 y el acuerdo top-1 del 80,7% implican degradación medible frente a los pesos NVFP4 del release.
- Dependencia de un motor no estándar: la pull request de TensorFold (#1235) estaba en revisión; sin ese soporte, el checkpoint no es utilizable en mlx-lm ni mlx-vlm.
- Licencia restrictiva: la MiniMax Community License es gratuita solo para uso no comercial; el uso comercial requiere la atribución y el aviso o autorización que describe. El drafter DFlash2 tiene licencia Apache-2.0, distinta del resto.
- Contexto limitado a 32.768 tokens en 256 GB; ampliarlo exige la variante mix256k, con peor calidad.
- Idiomas soportados no declarados en la información disponible, por lo que no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no hay datos específicos publicados para este checkpoint; deben asumirse los del modelo base.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño o VRAM.
- Adopción muy baja (123 descargas, 1 like) y mantenimiento comunitario, sin garantías de soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/MiniMax-M3.1-Flash-MLX-mix34
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Drafter DFlash2: https://huggingface.co/incoai/MiniMax-M3.1-Flash-DFlash2
- Motor TensorFold: https://github.com/ashhart/TensorFold
- Pull request de soporte `minimax_m3`: https://github.com/ashhart/TensorFold/pull/1235
- Receta de despliegue: https://github.com/BobClawblaw/minimax-m31-flash-mlx-m5-ultra
