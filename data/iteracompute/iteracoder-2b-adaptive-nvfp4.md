# IteraCompute/IteraCoder-2B-Adaptive-NVFP4

## Resumen

IteraCoder-2B-Adaptive-NVFP4 es la versión cuantizada a 4 bits (NVFP4) del modelo IteraCoder-2B-Adaptive, desarrollado por IteraCompute. Se trata de un modelo de 2.274 millones de parámetros derivado de Qwen3.5-2B mediante un proceso de ajuste fino en dos etapas (LoRA SFT seguido de ORPO) sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO. El modelo está orientado a tareas de generación de código, agentes SWE y uso de herramientas, con un modo de razonamiento adaptativo que ajusta el número de tokens de pensamiento según la complejidad de la tarea.

La relevancia de esta versión concreta reside en su formato de compresión: emplea `compressed-tensors` con cuantización NVFP4 (W4A16, `group_size=16`, escalas de bloque FP8-E4M3 y escalas globales FP32 compartidas), reduciendo el peso en safetensors de 4,24 GiB (BF16) a 2,40 GiB, un 43,4% menos. El modelo preserva en BF16 nativo los 27 bloques del codificador visual, las puertas de estado Gated-DeltaNet, los embeddings y las capas de decodificación especulativa MTP, lo que mantiene intactas las capacidades multimodales y de razonamiento.

El modelo está pensado para despliegue en GPUs NVIDIA Blackwell mediante vLLM, con un consumo que cabe cómodamente en 8 GB o más de VRAM. Su licencia Apache 2.0 y su soporte nativo de tool calling y agentes multi-paso lo hacen adecuado para pipelines de producción orientados a código y automatización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Qwen3.5) con Gated-DeltaNet y capas MTP de decodificación especulativa; codificador visual multimodal |
| Parámetros totales | 2.274.069.824 (2,27 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en vLLM con `--max-model-len 32768`) |
| Tipos de cuantización | NVFP4 (W4A16, `group_size=16`, escalas de bloque FP8-E4M3 + escalas globales FP32); versión hermana MXFP4 disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-pack-quantized`), 1 shard, 932 tensores |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3.5, un transformer híbrido que combina atención estándar con capas Gated-DeltaNet (mecanismo de estado recurrente con puertas de decaimiento) y capas MTP (Multi-Token Prediction) para decodificación especulativa. Incluye además un codificador visual de 27 bloques que habilita la entrada de imágenes (pipeline `image-text-to-text`). El ajuste fino se realizó en dos etapas sobre Qwen3.5-2B: primero un LoRA SFT y después un ORPO, empleando el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, orientado a agentes de código y uso de herramientas.

La cuantización NVFP4 aplica 4 bits a 150 matrices lineales del tronco lingüístico (0,72 GiB), con escalas globales FP32 compartidas entre operadores fusionados de vLLM (`gate_up_proj`, `qkv_proj`, `in_proj_qkvz`). El resto de subsistemas (codificador visual, puertas de estado DeltaNet, embeddings, normas y capas MTP) se mantienen en BF16 nativo (1,68 GiB). La reconstrucción media de las capas lineales alcanza un SQNR de 20,490 dB (mínimo 20,44 dB, RMSE relativo ~9,45%). El modelo incorpora un modo de razonamiento adaptativo con etiquetas think que reduce el sobrecoste de tokens de pensamiento un 2,6% de media (12,6% en tareas rápidas de un solo paso), logrando una latencia de finalización un 4% menor por petición.

## Capacidades

- Generación de texto y razonamiento con modo adaptativo: ajusta la profundidad de razonamiento (etiquetas think) según la complejidad de la tarea.
- Generación y edición de código, con orientación específica a tareas de agente SWE (resolución de issues, parcheo de repositorios).
- Tool calling y function calling nativo, con parser `qwen3_xml` para vLLM.
- Razonamiento agéntico multi-paso y planificación de secuencias de acciones.
- Comprensión de imágenes (image-text-to-text) mediante codificador visual de 27 bloques en BF16.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa MTP para acelerar la inferencia.
- Soporte de contexto largo de hasta 32.768 tokens.

## Casos de uso

- Agente de resolución de incidencias en repositorios (SWE-agent): el modelo puede recibir un issue, explorar el código mediante tool calling y generar un parche, aprovechando su ajuste específico sobre tareas SWE y su ventana de 32K tokens para manejar archivos y contexto de repositorio amplios.
- Asistente de código en IDE: integrado vía vLLM con `--enable-auto-tool-choice`, ofrece autocompletado, explicación y refactorización con latencia reducida gracias al modo de razonamiento adaptativo que evita tokens de pensamiento innecesarios en tareas simples.
- Automatización de pipelines CI/CD: el modelo puede invocar herramientas de build, test y lint mediante function calling para diagnosticar fallos y proponer correcciones automáticas en pull requests.
- Agentes de atención al cliente técnica: con contexto de 32K tokens puede gestionar conversaciones multi-turno con historial extenso y documentación adjunta, en inglés o chino.
- Procesamiento de documentación técnica con imágenes: al aceptar entrada image-text-to-text, puede interpretar diagramas de arquitectura o capturas de error junto con texto para generar explicaciones o código de corrección.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 2,40 GiB en NVFP4, cabe en GPUs Blackwell de 8 GB o más (RTX 5060 Ti en adelante), permitiendo ejecutar un agente de código local sin infraestructura de servidor.
- Generación de tests unitarios a partir de código fuente: el modelo analiza funciones y produce casos de prueba, integrándose en flujos de revisión automatizada.

## Benchmarks y rendimiento

Los datos disponibles provienen del modelo padre (IteraCoder-2B-Adaptive) y de la cuantización:

| Métrica | Valor |
|---|---|
| Benchmark determinista de 36 tareas, Pass@1 (modelo padre) | 30,6% |
| Benchmark determinista de 36 tareas, Pass@1 (Qwen3.5-2B base) | 36,1% |
| Diferencia frente a la base | -5,5 pp |
| Sobrecoste medio de tokens think (global) | -2,6% |
| Sobrecoste de tokens think en tareas rápidas de un solo paso | -12,6% |
| Latencia de finalización por petición | 0,96x (4% más rápida) |
| SQNR medio de reconstrucción lineal (NVFP4) | 20,490 dB (mín. 20,44 dB) |
| RMSE relativo de reconstrucción | ~9,45% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,40 GiB de pesos en NVFP4, más caché KV; el autor indica que cabe cómodamente en 8 GB o más de VRAM con margen para caché KV.
- GPUs recomendadas: NVIDIA Blackwell (RTX 5060 Ti, 5070, 5080, 5090, RTX PRO 6000, B200/GB200) por soporte nativo de NVFP4.
- GPUs Ampere/Ada (RTX 30/40 series) y ROCm: requieren la versión hermana MXFP4, ya que NVFP4 no está soportado de forma nativa.
- Cabe en GPU de consumo: sí, en Blackwell de 8 GB o más.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors` (recomendado); no se mencionan otros motores en la información disponible.
- Latencia y throughput: el modelo padre reporta 0,96x de latencia de finalización por petición (4% más rápido) gracias al razonamiento adaptativo; no se proporcionan cifras absolutas de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-2B-Adaptive-NVFP4 | 2,27 B | 32.768 | NVFP4 (W4A16) | Apache 2.0 | Pass@1 30,6% en 36 tareas; multimodal; orientado a agentes SWE |
| IteraCoder-2B-Adaptive (BF16) | 2,27 B | 32.768 | BF16 | Apache 2.0 | Modelo padre sin cuantizar; 4,24 GiB |
| IteraCoder-2B-Adaptive-MXFP4 | 2,27 B | 32.768 | MXFP4 | Apache 2.0 | Versión hermana para Ampere/Ada/ROCm |
| Qwen3.5-2B | ~2 B | no disponible | BF16 | no disponible | Base del ajuste; Pass@1 36,1% en 36 tareas |

## Limitaciones y advertencias

- El ajuste fino reduce el rendimiento en el benchmark determinista de 36 tareas frente a la base Qwen3.5-2B en 5,5 puntos porcentuales (30,6% vs 36,1%), lo que indica una posible pérdida de capacidades generales en favor de la especialización.
- Riesgo de alucinación inherente a modelos de 2B parámetros, especialmente en tareas de razonamiento complejo o código extenso.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La cuantización NVFP4 solo es compatible con GPUs NVIDIA Blackwell; en Ampere, Ada o ROCm debe usarse la variante MXFP4.
- La cuantización introduce un error de reconstrucción (SQNR 20,490 dB, RMSE ~9,45%) que puede degradar ligeramente la calidad frente al modelo BF16.
- El contexto máximo está configurado en 32.768 tokens en vLLM; superarlo requiere ajuste explícito y puede no estar soportado por la arquitectura.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5-2B y del dataset de entrenamiento.
- No se han publicado evaluaciones de sesgo, toxicidad o robustez en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive-NVFP4
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive
- Versión hermana MXFP4: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive-MXFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Repositorio GitHub (código de entrenamiento y cuantización): https://github.com/IteraCompute/iteracoder-4b-adaptive
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Sitio web de IteraCompute: https://iteracompute.com/
