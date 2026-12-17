# IteraCompute/IteraCoder-27B-Adaptive-NVFP4

## Resumen

IteraCoder-27B-Adaptive-NVFP4 es la versión cuantizada en NVFP4 (4 bits, W4A16) del modelo IteraCoder-27B-Adaptive de IteraCompute, un fine-tune de dos etapas (LoRA SFT + ORPO) sobre Qwen/Qwen3.5-27B orientado a generación de código, agentes SWE y uso de herramientas. Emplea el formato `compressed-tensors` `nvfp4-pack-quantized` con `group_size=16`, escalas de bloque FP8-E4M3 y escalas globales FP32 compartidas para los operadores fusionados de vLLM.

El objetivo de esta variante es reducir la huella de memoria un 62,9 % (de 51,75 GiB en BF16 a 19,18 GiB) manteniendo intactos en BF16 los subsistemas críticos: el codificador visual, las puertas DeltaNet, los embeddings, las normas y las capas MTP de decodificación especulativa. El resultado cabe en GPUs de 24 GB o más y está pensado para ejecutarse en hardware NVIDIA Blackwell con vLLM, con soporte nativo de tool calling, razonamiento adaptativo y entrada de imagen y texto.

Su relevancia actual radica en que permite desplegar un modelo de 27B con capacidades de agente y visión en GPUs de consumo de gama alta (RTX 50-series) sin renunciar a la precisión del codificador visual ni a la decodificación especulativa, algo poco habitual en cuantizaciones de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido basado en Qwen3.5 (atención con Gated-DeltaNet y capas MTP de decodificación especulativa); codificador visual incluido |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor configurado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (W4A16, 4 bits, `group_size=16`, escalas de bloque FP8-E4M3 y escalas globales FP32); subsistemas visual, MTP, embeddings, normas y puertas DeltaNet en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `compressed-tensors` (`nvfp4-pack-quantized`), safetensors en 5 shards, 1.999 tensores, con `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base IteraCoder-27B-Adaptive parte de Qwen/Qwen3.5-27B y se afina en dos etapas: LoRA SFT seguido de ORPO, sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. La arquitectura hereda de Qwen3.5 un diseño híbrido con atención Gated-DeltaNet (puertas de decaimiento de estado), capas MTP (multi-token prediction) para decodificación especulativa y un codificador visual para entrada image-text-to-text.

La cuantización NVFP4 se aplica a 400 matrices lineales del tronco de lenguaje (12,74 GiB cuantizados), mientras que 6,43 GiB correspondientes a `model.visual.*`, `mtp.*`, `embed_tokens`, normas, `in_proj_a/b`, `conv1d`, `A_log` y `dt_bias` se mantienen en BF16 nativo. Las escalas globales FP32 se comparten entre los operadores fusionados de vLLM (`gate_up_proj`, `qkv_proj`, `in_proj_qkvz`). La calidad de reconstrucción medida es de 20,462 dB de SQNR lineal medio (mínimo 20,43 dB, ~9,48 % de RMSE relativo).

El fine-tune introduce un modo de razonamiento adaptativo (etiquetas think) que reduce el overhead medio de tokens de razonamiento un 3,6 % global y un 14,4 % en tareas rápidas de un solo paso (código y tool use), lo que se traduce en una latencia de finalización 1,02× más rápida por petición individual.

## Capacidades

- Generación de texto y razonamiento con modo adaptativo (etiquetas think) que ajusta la profundidad de razonamiento según la tarea.
- Generación y edición de código orientada a tareas de ingeniería de software (etiqueta swe-agent).
- Tool calling y function calling nativo, con parser `qwen3_xml` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso y uso como agente en bucles de herramientas.
- Entrada multimodal image-text-to-text mediante codificador visual en BF16.
- Decodificación especulativa mediante capas MTP.
- Capacidades multilingües limitadas a inglés y chino.
- Razonamiento matemático y de propósito general heredado del modelo base Qwen3.5-27B.

## Casos de uso

- Agente de ingeniería de software (SWE-agent): el modelo puede resolver incidencias de repositorio mediante bucles de tool calling sobre el sistema de ficheros y la shell, aprovechando la ventana de 32.768 tokens para mantener el contexto del código y el historial de acciones.
- Asistente de programación en IDE o CLI: con tool calling nativo y modo de razonamiento adaptativo, responde con menor overhead de tokens en tareas rápidas de un solo paso, reduciendo la latencia percibida por el desarrollador.
- Atención al cliente con contexto largo: la ventana de 32.768 tokens permite gestionar conversaciones multi-turno con historial extenso y documentación adjunta, aunque limitado a inglés y chino.
- Automatización de pipelines CI/CD: el modelo puede invocar herramientas para consultar logs, abrir pull requests o ejecutar análisis estáticos, integrándose vía API compatible con OpenAI en vLLM.
- Procesamiento de documentación técnica con imágenes: el codificador visual en BF16 permite interpretar diagramas de arquitectura, capturas de errores o esquemas junto con texto para generar explicaciones o parches.
- Despliegue local en estación de trabajo: al caber en GPUs de 24 GB o más, es viable ejecutar un asistente de código con visión en una RTX 5090 o RTX PRO 6000 sin depender de la nube.
- Evaluación de agentes en entornos simulados: su soporte de multi-step reasoning y tool calling lo hace adecuado para benchmarks de agentes y pruebas de robustez en entornos controlados.

## Benchmarks y rendimiento

| Benchmark | IteraCoder-27B-Adaptive (NVFP4) | Qwen/Qwen3.5-27B (base) | Diferencia |
|---|---|---|---|
| 36-Task Deterministic Benchmark Pass@1 (`max_new_tokens=512`) | 66,7 % | 66,7 % | +0,0 pp |
| Overhead medio de tokens think | -3,6 % (global), -14,4 % en tareas rápidas | referencia | mejora |
| Latencia de finalización por petición | 1,02× más rápida | referencia | mejora |
| SQNR lineal medio de reconstrucción | 20,462 dB (mín. 20,43 dB) | n/a | n/a |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 19,18 GiB (20,59 GB); con caché KV para 32.768 tokens se recomienda un mínimo de 24 GB de VRAM.
- GPU recomendadas: NVIDIA Blackwell (RTX 5060 Ti, 5070, 5080, 5090, RTX PRO 6000, B200/GB200), según el autor.
- Para GPUs Ampere/Ada (RTX 30/40-series) con Marlin o AMD ROCm, el autor recomienda la variante gemela IteraCoder-27B-Adaptive-MXFP4.
- Cabe en GPU de consumo: sí, en RTX 50-series de 24 GB o más (por ejemplo RTX 5090); no está pensado para GPUs con menos de 24 GB.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3` y `--max-model-len 32768`.
- Latencia y throughput: el autor reporta una latencia de finalización 1,02× más rápida por petición individual frente al modelo base, gracias a la reducción del overhead de tokens think; no se publican cifras absolutas de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-27B-Adaptive-NVFP4 | No disponible (base 27B) | 32.768 tokens | 66,7 % Pass@1 en benchmark de 36 tareas; SQNR 20,462 dB | Apache 2.0 | Hugging Face, vLLM (Blackwell) |
| IteraCoder-27B-Adaptive (BF16) | 27B (según nombre) | No disponible | 66,7 % Pass@1; 51,75 GiB | Apache 2.0 | Hugging Face |
| IteraCoder-27B-Adaptive-MXFP4 | 27B (según nombre) | No disponible | No disponible | Apache 2.0 | Hugging Face, vLLM (Ampere/Ada/ROCm) |
| Qwen/Qwen3.5-27B | 27B (según nombre) | No disponible | 66,7 % Pass@1 (referencia) | No disponible en la información | Hugging Face |

La comparativa se limita a la familia IteraCoder y su modelo base Qwen3.5-27B, ya que no se han proporcionado datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; el fine-tune con ORPO no elimina este comportamiento.
- La cuantización NVFP4 introduce un error de reconstrucción (~9,48 % de RMSE relativo, SQNR 20,462 dB); aunque el benchmark de 36 tareas no muestra degradación, tareas sensibles a precisión numérica podrían verse afectadas.
- Dependencia de hardware Blackwell: en GPUs Ampere/Ada o AMD ROCm se debe usar la variante MXFP4, lo que añade una decisión de despliegue.
- El recuento de parámetros del repositorio está sin verificar; no se debe inferir el tamaño exacto de pesos ni la VRAM a partir de él.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones de Qwen3.5-27B; conviene revisar la licencia del modelo base antes de producción.
- El modelo está orientado a código y agentes; su comportamiento fuera de ese dominio no está documentado.
- No se publican benchmarks estándar (MMLU, HumanEval, GSM8K), lo que dificulta la comparación con alternativas fuera de la familia IteraCoder.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive-NVFP4
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive-MXFP4
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de fine-tune: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Colección de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Plataforma IteraCompute: https://iteracompute.com/
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
