# IteraCompute/IteraCoder-9B-Adaptive-NVFP4

## Resumen

IteraCoder-9B-Adaptive-NVFP4 es la versión cuantizada a 4 bits en formato NVFP4 del modelo IteraCoder-9B-Adaptive, desarrollado por IteraCompute. Se trata de un fine-tune de dos etapas (LoRA SFT seguido de ORPO) sobre Qwen3.5-9B de Alibaba, orientado a tareas de generación de código, razonamiento adaptativo y uso de herramientas en entornos de agente (swe-agent). Esta variante concreta aplica cuantización de pesos W4A16 mediante la librería compressed-tensors, reduciendo el peso del checkpoint de 17,98 GiB en BF16 a 8,73 GiB.

El modelo conserva intactas en BF16 varias subsistemas críticos: el codificador visual completo (model.visual.*), las compuertas de la arquitectura Gated-DeltaNet, las capas de decodificación especulativa MTP (multi-token prediction) y los embeddings. Solo los 200 matrices lineales del tronco lingüístico se cuantizan a NVFP4 con group_size=16, escalas de bloque FP8-E4M3 y escalas globales compartidas en FP32. El resultado es un modelo multimodal (image-text-to-text) que cabe en GPUs de consumo con 12 GB o más de VRAM.

La relevancia de esta ficha radica en que combina tres tendencias actuales: cuantización de precisión muy baja (FP4) para hardware Blackwell, razonamiento adaptativo con overhead reducido de etiquetas think, y un pipeline de agente de código con tool calling nativo. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención + Gated-DeltaNet) con MTP y codificador visual; derivado de Qwen3.5-9B |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con --max-model-len 32768) |
| Tipos de cuantizacion | NVFP4 W4A16, group_size=16, escalas de bloque FP8-E4M3 y escalas globales FP32; subsistemas visual, MTP, embeddings, normas y compuertas DeltaNet en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (nvfp4-pack-quantized), 2 shards, 1.175 tensores |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen/Qwen3.5-9B mediante un pipeline de dos etapas: primero LoRA SFT y después ORPO (Odds Ratio Preference Optimization), usando el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. La arquitectura subyacente combina atención transformer con capas Gated-DeltaNet (un mecanismo de estado recurrente con compuertas de decaimiento), además de un codificador visual para entrada image-text-to-text y capas MTP para decodificación especulativa. El checkpoint cuantizado mantiene el 100% de estos subsistemas en BF16 nativo, lo que preserva la fidelidad de la visión, las compuertas y la predicción multi-token.

La cuantización NVFP4 se aplica únicamente a 200 matrices lineales del tronco lingüístico, con escalas globales compartidas y co-fusionadas para los operadores de vLLM (gate_up_proj, qkv_proj, in_proj_qkvz). El SQNR medio de reconstrucción lineal es de 20,470 dB (mínimo 20,44 dB, RMSE relativo ~9,47%). El entrenamiento del modelo padre incluye un modo de razonamiento adaptativo que reduce el overhead de las etiquetas think en un 7,0% global (8,7% en tareas rápidas de un solo paso con herramientas), lo que se traduce en una latencia de finalización de solicitud única de 1,00x (sin penalización).

## Capacidades

- Generación de texto y razonamiento con modo adaptativo de etiquetas think, que reduce tokens de razonamiento en tareas simples.
- Generación y edición de código en contextos de agente (swe-agent), incluyendo tareas de un solo paso y multi-paso.
- Tool calling / function calling nativo, con parser qwen3_xml y soporte de auto-tool-choice en vLLM.
- Razonamiento multi-paso y uso de agentes con planificación y ejecución de herramientas.
- Capacidades multimodales image-text-to-text gracias al codificador visual conservado en BF16.
- Decodificación especulativa mediante capas MTP, que acelera la generación.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con reasoning parser qwen3 para extraer cadenas de razonamiento.

## Casos de uso

- Agente de código en producción: el modelo puede integrarse en pipelines de CI/CD para resolver issues de repositorios, generar parches y ejecutar tests, aprovechando el tool calling nativo y el contexto de 32.768 tokens para manejar archivos y trazas largas.
- Asistente de terminal y automatización de tareas DevOps: con function calling y modo de razonamiento adaptativo, puede decidir cuándo invocar comandos o APIs sin generar cadenas de pensamiento excesivas en tareas rutinarias.
- Revisión de código multimodal: al aceptar entradas image-text-to-text, puede analizar capturas de pantalla de errores, diagramas de arquitectura o interfaces junto con el código fuente para sugerir correcciones.
- Generación de tests unitarios y documentación técnica: el fine-tune sobre SFT+ORPO está orientado a código, por lo que puede producir tests, docstrings y explicaciones a partir de fragmentos de repositorio.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 8,73 GiB, cabe en tarjetas Blackwell de 12 GB o más (RTX 5060 Ti, 5070, 5080, 5090) dejando espacio para caché KV y ejecución concurrente.
- Servicio de agente conversacional multi-turno para soporte técnico de desarrollo: el contexto de 32.768 tokens permite mantener historiales largos de conversación con fragmentos de código y resultados de herramientas.
- Evaluación e investigación de cuantización FP4: útil para estudiar la degradación de calidad en W4A16 con group_size=16 sobre tareas de código y agentes, dado el SQNR publicado.

## Benchmarks y rendimiento

Los datos disponibles provienen del modelo padre (heredados por la cuantización) y se midieron con max_new_tokens=512 en un conjunto determinista de 36 tareas.

| Benchmark | IteraCoder-9B-Adaptive (padre) | Qwen/Qwen3.5-9B (base) | Diferencia |
|---|---|---|---|
| Pass@1 en 36 tareas deterministas | 47,2% | 55,6% | -8,3 pp |
| Overhead medio de tokens think (global) | -7,0% | no disponible | no disponible |
| Overhead de tokens think en tareas rápidas (tool/code de un paso) | -8,7% | no disponible | no disponible |
| Latencia de finalización de solicitud única | 1,00x | no disponible | no disponible |

No se han publicado resultados de benchmarks específicos para la versión NVFP4 en la información disponible; los valores anteriores corresponden al checkpoint BF16 padre.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,73 GiB de pesos, más caché KV y overhead; el autor indica que cabe cómodamente en 12 GB o más de VRAM con margen para caché KV.
- GPU recomendadas: NVIDIA Blackwell (RTX 5060 Ti, 5070, 5080, 5090, RTX PRO 6000, B200/GB200) por soporte nativo de NVFP4.
- Para GPUs Ampere/Ada (RTX 30/40 series) o AMD ROCm, el autor recomienda usar la variante hermana MXFP4 (IteraCoder-9B-Adaptive-MXFP4).
- Cabe en GPU de consumo: sí, en Blackwell de 12 GB o más.
- Opciones de despliegue: vLLM con --quantization compressed-tensors, --enable-auto-tool-choice, --tool-call-parser qwen3_xml, --reasoning-parser qwen3 y --max-model-len 32768.
- Latencia y throughput: no se publican cifras de throughput; el autor reporta latencia de finalización de solicitud única de 1,00x respecto al modelo padre gracias a la reducción de overhead de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-9B-Adaptive-NVFP4 | 9,65B | 32.768 | NVFP4 W4A16 (8,73 GiB) | Apache 2.0 | Orientado a código y agentes; requiere Blackwell para NVFP4 |
| IteraCoder-9B-Adaptive-MXFP4 | 9,65B | 32.768 | MXFP4 (variante OCP) | Apache 2.0 | Alternativa para Ampere/Ada y ROCm |
| IteraCoder-9B-Adaptive (BF16) | 9,65B | 32.768 | BF16 (17,98 GiB) | Apache 2.0 | Checkpoint padre sin cuantizar |
| Qwen/Qwen3.5-9B | 9B (aprox.) | no disponible | BF16 | no disponible en la informacion | Modelo base del fine-tune; 55,6% Pass@1 en 36 tareas |

## Limitaciones y advertencias

- El fine-tune pierde 8,3 puntos porcentuales de Pass@1 frente al Qwen3.5-9B base en el conjunto de 36 tareas deterministas (47,2% frente a 55,6%), por lo que no es adecuado si se prioriza el máximo rendimiento bruto en benchmarks generales.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La cuantización NVFP4 introduce un error de reconstrucción medio de 20,470 dB SQNR (RMSE relativo ~9,47%), lo que puede degradar tareas sensibles a la precisión numérica.
- Requiere hardware Blackwell para aprovechar NVFP4; en GPUs Ampere/Ada o ROCm debe usarse la variante MXFP4.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en código y llamadas a herramientas; se recomienda validación de salidas en producción.
- No se han publicado evaluaciones de sesgo para esta variante; el modelo hereda los sesgos del dataset SFT/ORPO y del Qwen3.5-9B base.
- El contexto máximo documentado es de 32.768 tokens en la configuración de despliegue; no se confirma si el modelo soporta ventanas mayores.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar el cumplimiento de las licencias de los datos de entrenamiento del modelo base Qwen3.5-9B.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive-NVFP4
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive-MXFP4
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Colección IteraCoder Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Organización en Hugging Face: https://huggingface.co/IteraCompute
- Repositorio de entrenamiento y evaluación: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Sitio web: https://iteracompute.com/
