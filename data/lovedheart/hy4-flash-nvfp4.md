# lovedheart/Hy4-flash-NVFP4

## Resumen

Hy4-flash es un modelo multimodal de tipo Mixture-of-Experts desarrollado por Tencent Hunyuan. Acepta entradas de texto e imagen y genera texto, con una ventana de contexto de hasta 1M tokens. Su diseño busca un equilibrio entre coste y capacidad: 220B parámetros totales (de los cuales 64B corresponden a parámetros Engram) pero solo 12B activos por token, lo que reduce el coste computacional en inferencia manteniendo una calidad alta.

La arquitectura combina un backbone de lenguaje de 42 capas (una capa densa y 41 capas MoE) con Hyper-Connections de identidad (iHC) para el flujo de información entre capas, atención híbrida que intercala atención dispersa (IndexPool) y sliding-window attention en ratio 1:3, y LatentMoE donde los expertos enrutados operan en un espacio latente de menor dimensión. Cada token activa 16 de 512 expertos enrutados más un experto compartido. Incorpora además un codificador visual adaptado de SigLIP2-So400m-Patch16-Res512 conectado mediante un proyector MLP, y un drafter especulativo DFly2 de 5 capas y 0,85B parámetros que reutiliza la caché KV del modelo objetivo.

El checkpoint concreto de esta ficha es Hy4-flash-NVFP4, una cuantización W4A16 NVFP4 de los expertos MoE enrutados (41 capas dispersas × 512 expertos) más FP6 e2m3 para las tablas Engram, manteniendo en BF16 el resto de componentes (atención, expertos compartidos, router, ViT, embeddings, lm_head y normas). Es relevante porque permite desplegar un modelo de 220B con un peso real de aproximadamente 94 GiB, reduciendo los requisitos de VRAM frente al checkpoint en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con atención híbrida (IndexPool + SWA 1:3), LatentMoE, Engram (n-gram embeddings) e Hyper-Connections de identidad; backbone de 42 capas (1 densa + 41 MoE) |
| Parametros totales | 130.781.541.942 (según safetensors del checkpoint cuantizado); el modelo base declara 220B totales incluyendo 64B de Engram |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | W4A16 NVFP4 (e2m1, group 16 along K) en expertos MoE enrutados; FP6 e2m3 con escala por fila en tablas Engram; BF16 en atención/DSA, expertos compartidos, router, capa densa L0, MTP/DFly draft, embed, lm_head, ViT y normas |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | safetensors (153 archivos, esquema de cuantización `modelopt_hybrid` / `MIXED_PRECISION`) |

## Arquitectura y entrenamiento

El backbone de lenguaje consta de 42 capas: una capa densa de feed-forward y 41 capas MoE. Cada token activa 16 de 512 expertos enrutados más un experto compartido, y los expertos enrutados operan en un espacio latente de menor dimensión (LatentMoE). La atención es híbrida: se intercalan atención dispersa (IndexPool) y sliding-window attention en ratio 1:3. Las Hyper-Connections de identidad (iHC) gestionan el flujo de información entre capas. El modelo incorpora además representaciones aprendidas de bigramas y trigramas (Engram), recuperadas mediante búsquedas hash multi-cabeza en las capas 1, 11, 21 y 31.

La parte multimodal se resuelve con un codificador visual adaptado de SigLIP2-So400m-Patch16-Res512 conectado al backbone mediante un proyector MLP. Para decodificación especulativa incorpora DFly2, un drafter de 5 capas y 0,85B parámetros que reutiliza la caché KV y los índices dispersos del modelo objetivo, permitiendo decodificación especulativa de contexto largo con coste bajo y constante.

En cuanto a la cuantización de este checkpoint: los expertos MoE enrutados (41 capas × 512 expertos, 62.976 matrices gate/up/down) se cuantizan a NVFP4 e2m1 W4A16 weight-only con esquema 4-over-6, grupo 16 a lo largo de K, con escala fp8-e4m3 por bloque de 16 y `weight_scale_2` fp32 por tensor. El error medido frente al original BF16 es SNR 21,22 dB, rel-L2 0,0869, coseno 0,9962 y KL ~7e-3. Las tablas Engram (capas 1/11/21/31, ~165M filas × 96) se almacenan en FP6 e2m3 con escala fp32 por fila (SQNR 32,3 dB, rel-L2 2,42%, ~2,0% de filas anuladas); el FP6 es solo de almacenamiento y el loader lo convierte sin pérdida a fp8-e4m3, sin necesidad de hardware FP6. El resto de componentes permanece en BF16. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Comprensión de imágenes mediante el codificador visual SigLIP2-So400m-Patch16-Res512 y el proyector MLP.
- Razonamiento y conversación multi-turno con ventana de contexto de hasta 1M tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Decodificación especulativa de contexto largo mediante el drafter DFly2 integrado.
- Recuperación de representaciones n-gram (Engram) para mejorar el modelado de secuencias.
- Compatible con endpoints (tag `endpoints_compatible`) y con API compatible con OpenAI según la model card del modelo base.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar entradas de hasta 1M tokens combinando texto e imágenes, adecuado para revisar informes extensos, contratos con anexos gráficos o expedientes completos en una sola pasada.
- Asistencia sobre capturas y diagramas: gracias al codificador visual SigLIP2, puede describir, interpretar y responder preguntas sobre diagramas técnicos, gráficos o capturas de pantalla en flujos de soporte.
- Atención al cliente multimodal: gestiona conversaciones multi-turno con contexto largo y entradas de imagen, útil para tickets que incluyen capturas de error o fotos de producto.
- Procesamiento por lotes en servidores con VRAM limitada: el checkpoint NVFP4 reduce el peso real a ~94 GiB, lo que permite desplegar un modelo de 220B en nodos con menos memoria que la versión BF16.
- Investigación sobre cuantización: sirve como referencia reproducible para estudiar el impacto de NVFP4 W4A16 y FP6 en modelos MoE multimodales, con CSVs de error por capa y por matriz incluidos.
- Generación aumentada por recuperación sobre corpus extensos: la ventana de 1M tokens permite incluir grandes volúmenes de contexto recuperado sin truncar.
- Prototipado de asistentes visuales en entornos de desarrollo: al ser compatible con transformers y API compatible con OpenAI, se integra en pipelines existentes para pruebas de concepto con entrada de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del checkpoint cuantizado incluye únicamente métricas de error de cuantización frente al original BF16 (SNR, rel-L2, coseno y KL), no resultados de evaluación de tareas.

| Metrica de cuantizacion | Valor |
|---|---|
| SNR expertos MoE (NVFP4) | 21,22 dB |
| rel-L2 expertos MoE | 0,0869 |
| Coseno expertos MoE | 0,9962 |
| KL expertos MoE | ~7e-3 |
| SQNR tablas Engram (FP6 e2m3) | 32,3 dB |
| rel-L2 tablas Engram | 2,42% |
| Filas Engram anuladas | ~2,0% |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 150,4 GB, con 141 GiB nominales y ~94 GiB reales (las tablas Engram están enlazadas simbólicamente). Para inferencia se necesita espacio para pesos (~94 GiB reales) más caché KV y activaciones, por lo que se recomienda al menos 1 GPU de 80 GB con mayor presión de memoria o varias GPUs en paralelo.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU (por ejemplo, 2× A100/H100) para acomodar pesos y caché KV de contexto largo.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB, etc.) por el tamaño del checkpoint cuantizado; para esos entornos sería necesario un checkpoint con cuantización más agresiva (por ejemplo, GGUF de menor precisión) o descarga en CPU.
- Opciones de despliegue: transformers (librería declarada), vLLM y SGLang según la model card del modelo base; también se referencia un GGUF en `AngelSlim/Hy4-flash-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada. El drafter DFly2 está diseñado para decodificación especulativa de contexto largo con coste bajo y constante.
- Nota de despliegue: los 12 archivos de tablas Engram son enlaces simbólicos a `/media/lovedheart/models/Hy4-flash-FP3`; es necesario mantener esa ruta montada o ejecutar `copy_hy4_nvfp4_rest.py` para materializar los archivos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-NVFP4 (este) | 130,8B en checkpoint cuantizado (220B declarados en el base, incl. 64B Engram) | 12B | 1M | tencent-hy-license | Hugging Face (90 descargas) |
| tencent/Hy4-flash (base BF16) | 220B (incl. 64B Engram) | 12B | 1M | tencent-hy-license | Hugging Face, ModelScope, GitCode |
| Hy4 (versión anterior) | no disponible | no disponible | no disponible | tencent-hy-license | Hugging Face |
| AngelSlim/Hy4-flash-GGUF | no disponible | no disponible | no disponible | tencent-hy-license | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia tencent-hy-license es de tipo "other"; es necesario revisar sus términos antes de cualquier uso comercial.
- El checkpoint es una cuantización NVFP4/FP6: introduce un error medible frente al BF16 original (rel-L2 de 0,0869 en expertos MoE, 2,42% en tablas Engram, ~2,0% de filas Engram anuladas), lo que puede degradar ligeramente la calidad en tareas sensibles.
- Los archivos de tablas Engram son enlaces simbólicos; si no se mantiene la ruta original montada ni se materializan, el modelo no cargará correctamente.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponible; conviene validar el comportamiento multilingüe antes de producción.
- El tamaño del checkpoint (~94 GiB reales) limita el despliegue a hardware de gama alta o configuraciones multi-GPU; no es viable en GPUs de consumo sin cuantizaciones adicionales.
- Soporte de tool calling y de agentes no confirmado en la información disponible; verificar antes de diseñar pipelines que dependan de ello.

## Enlaces

- Checkpoint cuantizado: https://huggingface.co/lovedheart/Hy4-flash-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- README en chino: https://huggingface.co/tencent/Hy4-flash/blob/main/README_CN.md
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4-flash
- GGUF: https://huggingface.co/AngelSlim/Hy4-flash-GGUF
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4-flash
- GitCode: https://ai.gitcode.com/tencent_hunyuan/Hy4-flash
