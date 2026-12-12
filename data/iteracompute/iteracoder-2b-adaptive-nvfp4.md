# IteraCompute/IteraCoder-2B-Adaptive-NVFP4

## Resumen

IteraCoder-2B-Adaptive-NVFP4 es la versión cuantizada en formato NVFP4 (4 bits, grupo de 16) del modelo IteraCoder-2B-Adaptive, desarrollado por IteraCompute. Se trata de un modelo de 2.274 millones de parámetros derivado de Qwen3.5-2B mediante un ajuste fino en dos etapas (LoRA SFT seguido de ORPO) sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, orientado a tareas de generación de código, agentes SWE y uso de herramientas.

La particularidad de esta variante es su estrategia de cuantización mixta: solo se cuantizan las 150 matrices lineales del tronco lingüístico, mientras que el codificador visual, las compuertas del mecanismo DeltaNet, los embeddings y las capas de decodificación especulativa (MTP) se mantienen en BF16 nativo. Esto reduce el peso de 4,24 GiB a 2,40 GiB (un 43,4% menos) con un SQNR medio de reconstrucción de 20,490 dB.

El modelo está pensado para desplegarse en GPUs Blackwell (RTX 5060 Ti y superiores) mediante vLLM, con soporte de tool calling y parser de razonamiento, y cabe cómodamente en 8 GB de VRAM. Es relevante ahora porque combina un tamaño compacto con capacidades de agente y razonamiento adaptativo, lo que lo hace apto para entornos de producción con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y Gated-DeltaNet (basado en Qwen3.5), con MTP para decodificación especulativa |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (según configuración de vLLM recomendada) |
| Tipos de cuantizacion | NVFP4 (W4A16, group_size=16, escalas de bloque FP8-E4M3 y escalas globales FP32 compartidas); subsistemas visual, MTP, embeddings y DeltaNet en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, nvfp4-pack-quantized) |

## Arquitectura y entrenamiento

El modelo base IteraCoder-2B-Adaptive parte de Qwen3.5-2B y se ajusta con un pipeline de dos etapas: LoRA SFT y posteriormente ORPO (Odds Ratio Preference Optimization) sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO. La arquitectura combina mecanismos de atención con Gated-DeltaNet, incluyendo compuertas de decaimiento de estado (in_proj_a/b, conv1d, A_log, dt_bias) que en esta versión cuantizada se preservan íntegramente en BF16 para evitar degradación. Incorpora además capas MTP (Multi-Token Prediction) para decodificación especulativa.

La cuantización NVFP4 afecta únicamente a 150 matrices lineales del tronco lingüístico (0,72 GiB), con escalas globales FP32 compartidas entre operadores fusionados de vLLM (gate_up_proj, qkv_proj, in_proj_qkvz). El resto del modelo (1,68 GiB) mantiene precisión BF16 nativa: codificador visual, capas MTP, embeddings, normalizaciones y compuertas DeltaNet. El checkpoint consta de un único shard con 932 tensores y sumas SHA256 verificadas. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto y código, con orientación específica a tareas de programación y agentes SWE.
- Razonamiento adaptativo con etiquetas think, con una sobrecarga media de tokens de razonamiento de -0,1% respecto al modelo base.
- Tool calling y function calling, con soporte de parser qwen3_xml en vLLM.
- Capacidades de agente y razonamiento multi-paso para resolución de tareas de software.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al codificador visual conservado en BF16.
- Decodificación especulativa mediante capas MTP.
- Soporte multilingüe limitado a inglés y chino.

## Casos de uso

- Asistente de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión automática de parches y sugerencias de corrección, aprovechando su soporte de tool calling y su ventana de 32.768 tokens.
- Agente SWE autónomo: adecuado para tareas multi-paso de resolución de incidencias en repositorios, dado su entrenamiento específico en agentes de software y su capacidad de razonamiento adaptativo.
- Automatización de atención al cliente técnica: gestiona conversaciones multi-turno con contexto largo y puede invocar herramientas de consulta de estado o creación de tickets.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 2,40 GiB y caber en 8 GB de VRAM, permite ejecutar un agente de código local en equipos con RTX 5060 Ti o superiores.
- Procesamiento de documentación con imágenes: la preservación del codificador visual en BF16 permite extraer información de capturas de pantalla, diagramas o documentación escaneada junto con texto.
- Generación de código asistida en IDE: su bajo consumo de tokens de razonamiento (1,01× de latencia en tareas de un solo paso) lo hace apto para autocompletado y sugerencias interactivas de baja latencia.
- Servicio de inferencia de alta concurrencia: con vLLM y cuantización NVFP4, permite atender múltiples peticiones simultáneas en una sola GPU con margen amplio para caché KV.

## Benchmarks y rendimiento

| Metrica | IteraCoder-2B-Adaptive-NVFP4 | IteraCoder-2B-Adaptive (BF16) | Qwen3.5-2B (base) |
|---|---|---|---|
| Benchmark determinista de 36 tareas, Pass@1 (max_new_tokens=512) | 38,9% | 38,9% (heredado) | 44,4% |
| Sobrecarga media de tokens think | -0,1% | -0,1% | no disponible |
| Latencia de completado de una petición | 1,01× más rápida | referencia | no disponible |
| SQNR medio de reconstrucción lineal | 20,490 dB (mín. 20,44 dB, RMSE relativo ~9,45%) | no aplica | no aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,40 GiB de pesos más caché KV; cabe holgadamente en 8 GB de VRAM.
- GPU recomendadas: NVIDIA Blackwell (RTX 5060 Ti, 5070, 5080, 5090, RTX PRO 6000, B200/GB200) para NVFP4 nativo.
- Para GPUs Ampere/Ada (RTX 30/40-series) o ROCm se recomienda la variante MXFP4 del mismo modelo.
- Cabe en GPU de consumo: sí, desde RTX 5060 Ti en adelante con soporte Blackwell.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3` y `--max-model-len 32768`.
- Latencia y throughput: 1,01× de mejora en latencia de completado de una petición respecto al modelo BF16; no se dispone de cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-2B-Adaptive-NVFP4 | 2,27B | 32.768 | NVFP4 (W4A16) | Apache-2.0 | Requiere Blackwell para NVFP4 |
| IteraCoder-2B-Adaptive-MXFP4 | 2,27B | 32.768 | MXFP4 | Apache-2.0 | Alternativa para Ampere/Ada y ROCm |
| IteraCoder-2B-Adaptive (BF16) | 2,27B | 32.768 | BF16 | Apache-2.0 | Modelo base sin cuantizar, 4,24 GiB |
| Qwen3.5-2B | 2B (aprox.) | no disponible | BF16 | no disponible | Modelo upstream; 44,4% en el benchmark de 36 tareas |

## Limitaciones y advertencias

- El rendimiento en el benchmark determinista de 36 tareas (38,9%) es 5,5 puntos porcentuales inferior al de Qwen3.5-2B base (44,4%), lo que sugiere una posible regresión por el ajuste fino.
- Solo soporta inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- La cuantización NVFP4 requiere GPUs Blackwell; en arquitecturas anteriores es necesario usar la variante MXFP4.
- Riesgo de alucinación inherente a modelos de 2B parámetros, especialmente en tareas de razonamiento complejo o código de gran extensión.
- El SQNR de reconstrucción de 20,490 dB implica una pérdida de precisión medible en las capas lineales cuantizadas, aunque los subsistemas críticos se mantienen en BF16.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5-2B del que deriva.
- No se especifican datos sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- El tamaño del contexto (32.768 tokens) es la configuración recomendada en vLLM, no necesariamente el máximo arquitectónico del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive-NVFP4
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive-MXFP4
- Modelo upstream Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Colección de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Sitio web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
