# mph/Qwen4-35B-A3B-MXFP8

## Resumen

Qwen4-35B-A3B-MXFP8 es una cuantización de precisión mixta del modelo vision-lenguaje Qwen4-35B-A3B desarrollado por el equipo Qwen (Alibaba). La conversión la ha publicado el usuario mph en Hugging Face utilizando NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0. El modelo base es un transformer híbrido de tipo MoE con 40 capas que combina 30 capas Gated DeltaNet (atención lineal) con 10 capas de atención dispersa, 256 expertos enrutados con top-8 más un experto compartido, hiper-conexiones de 4 vías, una capa PLE y una cabeza MTP de una capa. El contexto alcanza 1.048.576 tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran contexto en una única GPU profesional de 96 GiB, algo inviable con los pesos en BF16. La receta MXFP8 almacena pesos y activaciones en FP8 (E4M3) con escalas E8M0 compartidas cada 32 elementos, de forma dinámica y sin calibración, y deja en BF16 las partes sensibles: torre de visión, embeddings, routers MoE, experto compartido, Gated DeltaNet y la cabeza MTP.

El checkpoint ocupa unos 57 GiB en disco, con aproximadamente 38 GiB de pesos residentes en GPU y la tabla PLE N-gram en FP8 (unos 19,1 GiB) fijada en RAM de host y recolectada por token. Está verificado sobre una NVIDIA RTX PRO 6000 Blackwell con la imagen `vllm/vllm-openai:qwen4`, usando caché KV NVFP4 y decodificación especulativa MTP con 3 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con vision tower: 40 capas (30 Gated DeltaNet + 10 atención dispersa), 256 expertos enrutados top-8 + experto compartido, hiper-conexiones 4 vías, capa PLE, cabeza MTP de 1 capa |
| Parametros totales | 56.823.261.809 (según safetensors) |
| Parametros activos | No disponible (top-8 de 256 expertos enrutados, más experto compartido) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 (E4M3 con escalas E8M0 por bloque de 32) en atención dispersa y expertos enrutados; FP8 (float8_e4m3fn) en la tabla PLE N-gram; BF16 en el resto; caché KV NVFP4; caché del indexador QSA en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, quant_method: modelopt, MIXED_PRECISION) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un `Qwen4MoeForConditionalGeneration` de tipo vision-lenguaje. Su tronco combina 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención dispersa, lo que reduce el coste computacional del contexto largo frente a un transformer denso. La capa MoE contiene 256 expertos enrutados con activación top-8 más un experto compartido, y se apoya en hiper-conexiones de 4 vías para mejorar el flujo de gradiente y la estabilidad. Incluye además una capa PLE (tabla N-gram de embeddings) y una cabeza MTP de una capa para decodificación especulativa.

Esta ficha concreta no aporta información sobre el volumen de tokens de entrenamiento ni sobre el pipeline de alineación (RLHF/DPO) del modelo base. La innovación técnica de esta publicación es la receta de cuantización: MXFP8 dinámico y sin calibración sobre proyecciones q/k/v/o de la atención dispersa, el indexador QSA y las proyecciones gate/up/down de los expertos enrutados, manteniendo en BF16 la torre de visión, embeddings, routers, experto compartido, Gated DeltaNet y cabeza MTP. La tabla PLE se toma directamente en FP8 del checkpoint oficial `Qwen4-35B-A3B-FP8` y se inserta en lugar de la versión BF16. No se almacenan escalas KV en el checkpoint: la receta se apoya en las escalas QAT de Qwen4.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante torre de visión en BF16.
- Tool calling y function calling: la imagen de vLLM incluye los parsers `qwen4` para tool-call y razonamiento.
- Razonamiento multi-paso y modo de pensamiento, gestionado por el reasoning parser de Qwen4.
- Decodificación especulativa MTP con 3 tokens borrador para acelerar la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Servido opcional solo texto mediante `--language-model-only`, prescindiendo de la torre de visión.

## Casos de uso

- Análisis de documentos extensos: el contexto de 1.048.576 tokens permite ingerir informes, contratos o bases de código completas en una sola pasada sin fragmentación, aprovechando las capas Gated DeltaNet para contener el coste de atención.
- Asistentes con memoria de conversación prolongada: la ventana completa y la caché KV NVFP4 permiten mantener unas 6 secuencias concurrentes a longitud máxima en una GPU de 96 GiB, adecuado para atención al cliente multi-sesión.
- Agentes autónomos con tool calling: los parsers `qwen4` de tool-call y razonamiento en vLLM permiten integrar el modelo en pipelines de agentes que encadenan llamadas a APIs y razonamiento multi-paso.
- Procesamiento de imágenes en producción: la torre de visión en BF16 posibilita tareas de image-text-to-text (descripción, extracción de datos de capturas o documentos escaneados) sin degradar la calidad visual por la cuantización.
- Generación y revisión de código en CI/CD: el soporte de tool calling y contexto largo permite analizar repositorios completos y proponer parches dentro de pipelines automatizados.
- Despliegue en una sola GPU profesional: con unos 38 GiB de pesos residentes y la tabla PLE en RAM de host, encaja en una RTX PRO 6000 Blackwell de 96 GiB, lo que abarata el coste frente a configuraciones multi-GPU.
- Investigación sobre cuantización: sirve como referencia reproducible de una receta MXFP8 con ModelOpt sobre un MoE multimodal, útil para estudiar el impacto de la precisión mixta en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 38 GiB de pesos residentes en GPU; la tabla PLE FP8 (unos 19,1 GiB) permanece en RAM de host y se recolecta por token. Hay que reservar espacio adicional para la caché KV NVFP4.
- GPU verificada: NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB) con la imagen `vllm/vllm-openai:qwen4`.
- Los kernels MXFP8 de MoE para SM100 requieren compute capability 10.x; en SM 12.0 se seleccionan `MarlinExperts` (W8A16) para los expertos enrutados y `FlashInferCutlassMxfp8LinearKernel` para atención dispersa y el indexador QSA.
- Cabe en GPU de consumo: no disponible en la información proporcionada; el tamaño de pesos residentes y la necesidad de RAM de host para la tabla PLE apuntan a GPUs profesionales.
- Despliegue: vLLM con la imagen `qwen4` (frontend Rust opcional con `VLLM_USE_RUST_FRONTEND=1`), `--trust-remote-code`, `--enable-prefix-caching`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--gpu-memory-utilization 0.95` y decodificación especulativa MTP con 3 tokens.
- Con utilización de memoria 0.95 cabe el contexto completo de 1.048.576 tokens con espacio para unas 6 secuencias concurrentes a longitud máxima.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP8 (esta ficha) | 56,8 mil millones | 1.048.576 | MXFP8 + FP8 PLE, BF16 parcial | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (base) | 56,8 mil millones | 1.048.576 | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | No disponible | 1.048.576 | FP8 | Apache 2.0 | Hugging Face |

La diferencia principal frente al modelo base es el menor uso de VRAM y el soporte de caché KV NVFP4; frente a la versión FP8 oficial, esta receta aplica MXFP8 por bloques de 32 en atención dispersa y expertos enrutados y reutiliza la tabla PLE FP8 del checkpoint oficial.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; conviene evaluar sesgos del modelo base antes de producción.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan evaluaciones específicas en esta ficha.
- Idiomas soportados: no disponibles; la cobertura multilingüe debe validarse empíricamente.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los componentes de terceros (ModelOpt, kernels de vLLM).
- La receta MXFP8 no almacena escalas KV y depende de las escalas QAT de Qwen4; cambios en el runtime o en la versión de vLLM pueden afectar la calidad.
- Los kernels MXFP8 de MoE para SM100 no se seleccionan en SM 12.0; en esa GPU se usa MarlinExperts W8A16, lo que puede alterar el rendimiento esperado.
- La tabla PLE en RAM de host añade latencia de recolección por token y requiere suficiente memoria del sistema.
- Es necesario dejar margen para la caché KV NVFP4; con utilización de memoria superior a 0.95 puede no caber el contexto completo.
- Verificado únicamente con la imagen `vllm/vllm-openai:qwen4`; otros runtimes (llama.cpp, TGI, Ollama) no están documentados para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mph/Qwen4-35B-A3B-MXFP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
