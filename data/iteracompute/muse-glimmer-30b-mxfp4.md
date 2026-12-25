# IteraCompute/Muse-Glimmer-30B-MXFP4

## Resumen

Muse-Glimmer-30B-MXFP4 es una cuantización en formato OCP MXFP4 del modelo multimodal Muse-Glimmer-30B, desarrollado originalmente por Meta Superintelligence Lab y cuantizado por IteraCompute. Se trata de un modelo de visión-lenguaje (image-text-to-text) orientado a tareas agénticas, con una arquitectura híbrida de atención de ventana deslizante (SWA) y atención global repartida en 52 capas, y una ventana de contexto de 128K+ tokens.

La relevancia de esta versión reside en la compresión: reduce el artefacto de pesos BF16 de 55,46 GiB a 21,04 GiB (-62,1%), lo que permite ejecutar un modelo de 30B en una única GPU de 24 GB (RTX 4090, 3090, L4) o 32 GB (RTX 5090, AMD Instinct). La cuantización emplea `compressed-tensors` con codificación MXFP4 (E2M1, grupo de 32, exponente compartido E8M0 en uint8 seleccionado mediante búsqueda MSE de 3 candidatos) y protege en BF16 nativo los 50 niveles del `vision_tower`, el `vision_adapter`, el `vision_projection`, los embeddings de 202K entradas, el `lm_head` y todas las LayerNorms.

La licencia es Apache 2.0, heredada del modelo base, y el soporte de idiomas declarado es inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) con decodificador híbrido SWA + atención global; 52 capas |
| Parametros totales | 30B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K+ tokens (ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, group_size=32, exponente E8M0 en uint8, búsqueda MSE de 3 candidatos); BF16 nativo en visión, embeddings, lm_head y LayerNorms |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 21,04 GiB / 22,59 GB); compatible con `compressed-tensors` y vLLM |

## Arquitectura y entrenamiento

El modelo base es un VLM de 30B con un decodificador de lenguaje de 52 capas que alterna atención de ventana deslizante (SWA) y atención global, junto con un `vision_tower` de 50 capas, un `vision_adapter` con proyecciones `fc1`/`fc2` y un `vision_projection`. El vocabulario de embeddings tiene 202K entradas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta versión es la cuantización MXFP4: se cuantizan 416 matrices lineales densas del decodificador (12,45 GiB empaquetados) mientras se mantienen en BF16 8,59 GiB correspondientes a la torre de visión, adaptador, proyección, embeddings, lm_head y LayerNorms. La reconstrucción de pesos mide un SQNR medio de 18,918 dB (mínimo 17,99 dB, RMSE equivalente 11,33%) sobre 1.852 tensores de salida frente a la revisión `1b461a26` del modelo base. La verificación incluyó divisibilidad por grupo 32, formas de escalas E8M0, ausencia de NaN/Inf y `SHA256SUMS` bit-exactos.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Comprensión de imágenes mediante torre de visión de 50 capas en BF16.
- Soporte de conversación multi-turno con contexto largo (128K+ tokens).
- Capacidades agénticas y de razonamiento multi-paso (el modelo base se describe como "Multimodal Agentic VLM").
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con endpoints OpenAI-compatible a través de vLLM.
- No se declara soporte explícito de tool calling, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, documentos escaneados) gracias a su ventana de 128K+ tokens y a la torre de visión en BF16.
- Análisis de documentos e imágenes en local: al caber en una GPU de 24 GB, permite desplegar un VLM de 30B en estaciones de trabajo sin depender de la nube, útil para extracción de información de facturas o formularios.
- Asistentes de escritorio agénticos: la compatibilidad con vLLM y endpoints OpenAI permite integrarlo en aplicaciones de escritorio (el ecosistema IteraCompute incluye IteraBot) para tareas de razonamiento multi-paso con entrada visual.
- Generación de descripciones y etiquetado de imágenes a escala: el formato MXFP4 reduce el coste por inferencia y permite procesar lotes de imágenes en GPUs consumer.
- Prototipado de pipelines de visión-lenguaje en investigación: la licencia Apache 2.0 y los pesos safetensors facilitan la experimentación y el ajuste fino sobre el modelo cuantizado.
- Despliegue en hardware AMD ROCm: el soporte declarado de ROCm permite ejecutar el modelo en Instinct o GPUs AMD de 32 GB, ampliando las opciones de infraestructura.
- Evaluación comparativa de cuantizaciones: la versión NVFP4 y la MXFP4 del mismo modelo permiten medir el impacto de cada esquema de cuantización en calidad y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor está vacío (`results: []`). El único dato de rendimiento declarado es el SQNR de reconstrucción de pesos de 18,918 dB (mínimo 17,99 dB, RMSE equivalente 11,33%).

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto de pesos ocupa 21,04 GiB (22,59 GB); con overhead de KV cache y activaciones, el objetivo mínimo declarado es una GPU de 24 GB o 32 GB.
- GPU recomendadas: NVIDIA Blackwell (SM100+, W4A4 nativo), Ampere/Ada/Hopper mediante Marlin W4A16 (A100, H100, RTX 3090, RTX 4090, L4), RTX 5090 (32 GB) y AMD Instinct con ROCm.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090, L4 (24 GB) y RTX 5090 (32 GB).
- Opciones de despliegue: vLLM >= 0.8.5 con `compressed-tensors` y `transformers >= 4.51.0`; ejemplo oficial con `--dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.92`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-MXFP4 (este) | 30B | 128K+ | MXFP4 (21,04 GiB) | Apache 2.0 | Hugging Face, vLLM |
| Muse-Glimmer-30B (BF16 upstream) | 30B | 128K+ | BF16 (55,46 GiB) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B-NVFP4 | 30B | 128K+ | NVFP4 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de otros fabricantes; la comparativa se limita a las variantes del mismo modelo base publicadas por IteraCompute y Meta.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: SQNR medio de 18,918 dB y RMSE equivalente del 11,33% en la reconstrucción de pesos; puede degradar tareas sensibles a precisión numérica.
- Solo se declaran inglés y chino; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- El recuento de parámetros de 30B no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El soporte de cuantización MXFP4 requiere versiones recientes de vLLM y `compressed-tensors`; en GPUs no Blackwell se usa Marlin W4A16, con posibles diferencias de rendimiento.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base upstream.
- El modelo se publicó el 25 de diciembre de 2026 con 0 descargas y 0 likes; no hay evidencia comunitaria de validación en producción.
- No se declara soporte explícito de tool calling ni de modo de razonamiento extendido, lo que limita su uso directo en pipelines agénticos que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Muse-Glimmer-30B-MXFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Versión NVFP4: https://huggingface.co/IteraCompute/Muse-Glimmer-30B-NVFP4
- Colección de cuantizaciones FP4/FP8: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/
- Página de modelos: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/40_colab_muse_glimmer_30b_nvfp4_mxfp4.ipynb
- Microsoft Store (IteraBot): https://apps.microsoft.com/detail/9MT45W3LQC6N
- API: https://api.iteracompute.com
