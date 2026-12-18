# IteraCompute/clef-2-MXFP4

## Resumen

clef-2-MXFP4 es una cuantización de precisión mixta en formato OCP MXFP4 del modelo multimodal Cloudflare/clef-2 (SystemOne), un modelo de decisión con arquitectura MoE desarrollada por Cloudflare. La build la publica IteraCompute y combina pesos MXFP4 (W4A16) en las capas FusedMoE con una tabla PLE comprimida a FP8-E4M3, manteniendo en BF16 nativo todas las capas sensibles (Gated DeltaNet, atención dispersa QSA, routers, expertos compartidos, codificador visual y la cabeza de esquema conjunta). El resultado reduce el backbone en disco de 105,84 GiB a 42,70 GiB (-59,6%) y los pesos residentes en GPU a 23,63 GiB, lo que permite ejecutar el modelo en una única GPU de 32 GB.

La relevancia de esta ficha es práctica: es una de las primeras builds públicas con formato OCP MXFP4 cross-GPU para un MoE multimodal, con soporte para NVIDIA Blackwell, Marlin (Hopper/Ampere) y AMD ROCm mediante vLLM y compressed-tensors. Está pensada para despliegues de decisión estructurada con salida JSON calibrada y para entornos donde el presupuesto de VRAM es limitado pero se necesita mantener la fidelidad de la cabeza de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (Qwen4 MoE) con capas Gated DeltaNet, atención dispersa QSA y 334 Hyper-Connections |
| Parametros totales | no disponible (el autor advierte de que el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, E8M0 MSE) en 80 stacks FusedMoE; FP8-E4M3 en la tabla PLE de 20B; BF16 nativo en el resto |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vllm |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clef-2, un modelo de decisión multimodal de la familia SystemOne construido sobre una arquitectura Qwen4 MoE. Incluye 40 capas MoE con 80 stacks FusedMoE (20.480 slices de expertos), 30 capas Gated DeltaNet, 10 capas de atención dispersa QSA, 40 expertos compartidos, 40 routers y 334 Hyper-Connections. El componente multimodal es un codificador de visión con 333 tensores (`model.visual.*`). Dispone además de una tabla PLE de 20B parámetros (38,15 GiB en BF16) y de una cabeza de esquema conjunta (`joint_head.safetensors`, 208,25 MiB) que produce probabilidades de decisión calibradas.

Esta build no es un reentrenamiento, sino una cuantización post-entrenamiento: los 80 stacks FusedMoE pasan a OCP MXFP4 con búsqueda de escala E8M0 por bloque (group_size=32, minimizando distorsión MSE sobre {e-1, e, e+1}), logrando un SQNR medio de 18,907 dB (mínimo 17,76 dB, RMSE aproximado del 11,34%). La tabla PLE se comprime a FP8-E4M3 (19,07 GiB). Todas las capas sensibles —Gated DeltaNet, QSA, Hyper-Connections, routers, expertos compartidos, visión, embeddings, `lm_head` y los 31 tensores `mtp.*`— permanecen en BF16 nativo sin tocar. La construcción se hizo desde el commit fijado `0fe0dd34811ce7402715d7f37ea48ae3147394df`, con verificación estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`. No se han publicado detalles sobre el dataset de entrenamiento original ni sobre el uso de RLHF o DPO en esta ficha.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada image-text-to-text).
- Salida estructurada (structured-output) con cabeza de esquema conjunta calibrada en BF16 nativo, apta para decisiones con probabilidades.
- Razonamiento multi-paso orientado a decisión (decision-model), con soporte de modo thinking mediante etiquetas think.
- Comprensión de imágenes a través del codificador visual.
- Capacidades multilingües (inglés, chino y multilingüe declarado).
- Soporte de decodificación especulativa mediante los tensores `mtp.*` (multi-token prediction) conservados en BF16.
- Compatible con vLLM y con el ecosistema compressed-tensors.

## Casos de uso

- Sistemas de decisión con salida JSON: la cabeza `joint_head.safetensors` en BF16 nativo permite obtener probabilidades calibradas por clase, útil en clasificación de tickets, enrutamiento de peticiones o scoring de riesgo.
- Atención al cliente multimodal: el modelo acepta imágenes junto con texto, por lo que puede gestionar conversaciones con capturas de pantalla, documentos escaneados o fotos de producto.
- Enrutamiento y moderación de contenido: el modo decision-model permite etiquetar contenido con umbrales de confianza ajustables, y la cuantización MXFP4 mantiene el coste por inferencia bajo en una única GPU de 32 GB.
- Procesamiento documental con visión: extracción de campos estructurados desde documentos mixtos (texto e imagen) con salida en esquema fijo.
- Despliegue en clúster heterogéneo: la build es compatible con NVIDIA Blackwell, Marlin (Hopper/Ampere) y AMD ROCm, lo que permite reutilizar GPUs existentes sin recompilar.
- Investigación en cuantización: el repositorio publica SQNR, `quantization-run.json` y el toolkit `IteraCompute/qwen4-35b-a3b-quant`, lo que lo convierte en referencia reproducible para comparar MXFP4 frente a NVFP4 en un MoE multimodal.
- Razonamiento asistido con decodificación especulativa: los tensores MTP permiten acelerar la generación en vLLM en entornos de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR lineal medio | 18,907 dB |
| SQNR lineal mínimo | 17,76 dB |
| RMSE aproximado | 11,34% |
| Backbone en disco | 42,70 GiB (frente a 105,84 GiB en BF16, -59,6%) |
| Pesos residentes en GPU | 23,63 GiB + 0,20 GiB de cabeza BF16 |
| Tabla PLE (RAM/SSD) | 19,07 GiB en FP8-E4M3 |

## Requisitos de hardware

- VRAM estimada para inferencia: 23,63 GiB de backbone + 0,20 GiB de cabeza BF16 residentes en GPU; la tabla PLE de 19,07 GiB puede quedar en RAM de host o SSD con `--engram-config '{"disk_offload":true}'`.
- GPU recomendadas: 1× 32 GB (RTX 5090, Blackwell), 1× 40–48 GB (A100, L40S) o 1× 96 GB si se quiere mantener todo en GPU sin offload del PLE.
- Cabe en consumer GPU: sí, en una RTX 5090 de 32 GB con offload del PLE; no cabe en GPUs de 24 GB sin offload adicional.
- Opciones de despliegue: vLLM (librería declarada), con kernels Marlin para Hopper/Ampere, rutas Blackwell y ROCm; no se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Backbone en disco | Backbone en GPU | PLE (RAM/SSD) | SQNR medio | Licencia | Tier de GPU |
|---|---:|---:|---:|---:|---|---|
| Cloudflare/clef-2 (BF16) | 105,84 GiB | ~67,69 GiB (+0,20 GiB) | 38,15 GiB (BF16) | Referencia | Apache-2.0 | 1× 96 GB o 2× 48/80 GB |
| IteraCompute/clef-2-NVFP4 | 43,64 GiB | 24,57 GiB (+0,20 GiB) | 19,07 GiB (FP8-E4M3) | 20,476 dB | Apache-2.0 | 1× 32 GB RTX 5090 · 1× 40–48 GB |
| IteraCompute/clef-2-MXFP4 | 42,70 GiB | 23,63 GiB (+0,20 GiB) | 19,07 GiB (FP8-E4M3) | 18,907 dB | Apache-2.0 | 1× 32 GB (Blackwell · Marlin · ROCm) |

Frente a la versión NVFP4 hermana, MXFP4 ocupa ligeramente menos disco y VRAM (unos 0,94 GiB menos en GPU) a cambio de un SQNR ~1,57 dB inferior, y ofrece compatibilidad con el estándar abierto OCP MXFP4, lo que amplía el soporte a AMD ROCm además de Blackwell y Marlin.

## Limitaciones y advertencias

- El SQNR medio de 18,907 dB y el mínimo de 17,76 dB implican una pérdida de fidelidad no trivial en las capas MoE cuantizadas; conviene validar tareas sensibles con la versión NVFP4 o BF16.
- El recuento de parámetros no está verificado por el autor; no debe inferirse el tamaño del modelo a partir de las etiquetas del repositorio.
- La tabla PLE de 19,07 GiB debe residir en RAM o SSD; sin offload, el requisito de VRAM crece hasta ~43 GiB, lo que descarta GPUs de 32 GB.
- No se han publicado benchmarks de tareas ni evaluación de sesgos; el riesgo de alucinación no está cuantificado.
- El modelo está orientado a decisión estructurada y salida con esquema; usos generativos abiertos fuera de ese marco no están validados por el autor.
- La licencia Apache-2.0 permite uso comercial, pero la cuantización es una build de terceros sobre Cloudflare/clef-2; conviene revisar la model card original para condiciones adicionales.
- La información sobre longitud de contexto y parámetros activos no está disponible, lo que limita la planificación de cargas con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/clef-2-MXFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Build hermana NVFP4: https://huggingface.co/IteraCompute/clef-2-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
