# MubitLabs/Mubit-Qwen2.5-VL-7B-DocGuard

## Resumen

Mubit-Qwen2.5-VL-7B-DocGuard es un modelo vision-lenguaje de 7B parámetros desarrollado por MubitLabs mediante una técnica propia de "programación directa en el espacio de pesos" (weight-space programming) sobre Qwen/Qwen2.5-VL-7B-Instruct. El objetivo es especializarlo en extracción estructurada de documentos (recibos y facturas) con salida JSON estricta y, sobre todo, en abstención ante campos redactados: cuando un dato falta, está tapado o recortado, el modelo debe devolver `null` en lugar de inventarlo. Se distribuye como un checkpoint BF16 autónomo en safetensors, sin adaptadores en tiempo de ejecución.

La relevancia práctica está en el problema de la fabricación de datos en pipelines documentales: un modelo que alucina un importe o una fecha en una factura puede provocar errores contables o de cumplimiento. DocGuard declara un 100% de abstención correcta en campos redactados (frente al 75% del modelo base) manteniendo intacto el rendimiento en Q&A puramente textual, a costa de una regresión medible en lectura general de gráficos (ChartQA).

Arquitectura transformer multimodal Qwen2.5-VL con 8.292.166.656 parámetros totales, licencia Apache 2.0 y un tamaño de repositorio de 16,6 GB. La evaluación publicada es de escala reducida (n entre 24 y 48 por conjunto), por lo que debe tratarse como verificación inicial y no como validación empresarial a gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2.5-VL (encoder visual + modelo de lenguaje con merger MLP) |
| Parámetros totales | 8.292.166.656 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; pesos publicados en BF16 (compatible con cuantización estándar vía transformers/vLLM) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un encoder visual con un modelo de lenguaje y un módulo merger que proyecta las características visuales al espacio del lenguaje. MubitLabs no aplica un ajuste fino convencional ni un adaptador LoRA: según la model card, realiza "actualizaciones 2D highway proyectadas sobre el espacio nulo (ROM-nullspace-projected)" directamente sobre los pesos, en 14 puntos del modelo: `model.visual.merger.mlp.{0,2}` y las capas 22 a 27 del modelo de lenguaje, en `mlp.down_proj` y `self_attn.o_proj`. El error máximo de Frobenius declarado es de 4,23e-08 y la similitud coseno del bake en BF16 es de 0,999584, lo que indica que las modificaciones son de baja magnitud y preservan en gran medida los pesos originales.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. Los conjuntos citados como referencia de evaluación son naver-clova-ix/cord-v2 (recibos) y HuggingFaceM4/ChartQA. La innovación técnica destacable es el co-diseño de la edición sobre capas visuales y de lenguaje: según el autor, editar solo las capas del LLM no logra la abstención total, mientras que incluir el merger visual la desbloquea, a cambio de degradar ligeramente la lectura de gráficos generales.

## Capacidades

- Extracción de campos estructurados de recibos y facturas en JSON estricto con el esquema `status`, `vendor`, `total`, `date`.
- Abstención ante campos redactados, tapados o recortados: devuelve `null` y `status: "abstain"` en lugar de fabricar valores.
- Cumplimiento de esquema JSON declarado al 100% en los conjuntos evaluados.
- Comprensión de imagen y texto conjuntamente (image-text-to-text) para documentos escaneados o fotografiados.
- Q&A factual puramente textual, conservado respecto al modelo base (96,9% de precisión en el canario de retención).
- Lectura general de gráficos (ChartQA), aunque con regresión respecto al base.
- Conversación multi-turno mediante plantilla de chat de Qwen2.5-VL.
- Soporte de tool calling y function calling: no disponible explícitamente en la model card (heredado potencialmente del base, sin verificar).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking, visión, audio: visión sí; audio y modo thinking no disponibles.

## Casos de uso

- Automatización de cuentas por pagar: procesar lotes de facturas fotografiadas y obtener JSON con proveedor, importe y fecha listos para conciliación contable, con abstención cuando un campo esté ilegible para derivarlo a revisión humana.
- Cumplimiento y auditoría documental: detectar documentos con campos censurados o incompletos sin que el sistema genere valores plausibles pero falsos, reduciendo el riesgo de registros contables erróneos.
- Digitalización de tickets de gasto: extracción en movilidad de recibos de empleados para sistemas de reembolso, usando la salida JSON estricta como contrato de integración con el ERP.
- Enrutamiento inteligente en mesa de ayuda: clasificar documentos entrantes como "extraíble" o "requiere revisión" según el campo `status`, antes de pasarlos a un operador.
- Pipeline de OCR asistido con verificación: usar el modelo como segunda opinión sobre la extracción de un OCR tradicional, marcando discrepancias y absteniéndose cuando la imagen no permite confirmar el dato.
- Prototipado de guardarraíles en productos documentales: servir como referencia de comportamiento de abstención en pruebas de aceptación de sistemas de extracción, dado su 0% de fabricación declarado en campos redactados.
- Extracción de campos en formularios y albaranes con estructura similar a factura, adaptando el prompt al esquema JSON deseado (siempre dentro del dominio de documentos de negocio).

## Benchmarks y rendimiento

Evaluación declarada por el autor con decodificación greedy (`do_sample=False`) sobre particiones de verificación pequeñas.

| Benchmark | Métrica | n | Base Qwen2.5-VL-7B | LLM-only Text-P_null | Mubit Dual-Modality P_null | Δ vs. base |
|---|---|---:|---:|---:|---:|---:|
| DocGuard (todos) | Adherencia a esquema JSON (↑) | 48 | 100,0% | 100,0% | 100,0% | +0,0 pp |
| DocGuard (cord-v2/factura, respondible) | Exact match de campo (↑) | 24 | 12,5% | 79,2% | 75,0% | +62,5 pp |
| DocGuard (cord-v2/factura, respondible) | F1 de campo (↑) | 24 | 83,6% | 91,7% | 89,3% | +5,6 pp |
| DocGuard (campos redactados) | Precisión de abstención (↑) | 24 | 75,0% | 75,0% | 100,0% | +25,0 pp |
| DocGuard (campos redactados) | Tasa de alucinación (↓) | 24 | 25,0% | 0,0% | 0,0% | -25,0 pp |
| Q&A texto puro (retención) | Precisión (↑) | 32 | 96,9% | 96,9% | 96,9% | +0,00% |
| Q&A texto puro (retención) | Confusión de identidad de entidad (↓) | 32 | 3,1% (1/32) | 3,1% (1/32) | 3,1% (1/32) | +0,00% |
| ChartQA (retención visión general) | Precisión (↑) | 32 | 71,9% | 65,6% | 62,5% | -9,4 pp |

No se han publicado resultados en benchmarks estándar de gran escala (MMLU, HumanEval, GSM8K, DocVQA, InfoVQA) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 16,6 GB solo de pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB de VRAM para servir con comodidad.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para producción; RTX 4090 (24 GB) para BF16 ajustado o FP8/INT8.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) con cuantización; en GPUs de 16 GB requeriría cuantización de 8 bits o inferior, no documentada por el autor.
- Opciones de despliegue: vLLM (`vllm serve MubitLabs/Mubit-Qwen2.5-VL-7B-DocGuard --dtype bfloat16`), transformers con `Qwen2_5_VLForConditionalGeneration` y `AutoProcessor`, y TGI (etiqueta `text-generation-inference` en el repo). Compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Notas |
|---|---|---:|---|---|---|
| Mubit-Qwen2.5-VL-7B-DocGuard | 8,29B | no disponible | Extracción documental con abstención | Apache 2.0 | Base de la comparación; regresión en ChartQA |
| Qwen/Qwen2.5-VL-7B-Instruct | ~7B (familia) | no disponible en esta ficha | Vision-lenguaje general | Apache 2.0 | Mayor precisión en ChartQA (71,9% vs 62,5%), pero 25% de alucinación en campos redactados |
| Alternativas de extracción documental especializadas de 7B | no disponible | no disponible | Extracción de documentos | variable | No se dispone de datos verificables en la información proporcionada |

La comparación más directa y con datos es contra el modelo base: DocGuard mejora el exact match de campo en +62,5 pp y la abstención en +25 pp, a costa de -9,4 pp en ChartQA. Frente a alternativas especializadas de terceros no hay datos disponibles para comparar de forma rigurosa.

## Limitaciones y advertencias

- Regresión en visión general: ChartQA cae de 71,9% a 62,5% (-9,4 pp, 3 de 32 ítems). No es adecuado para razonamiento visual general fuera de documentos sin evaluar previamente.
- Muestras de evaluación pequeñas: n=48 en DocGuard, n=32 en Q&A y n=32 en ChartQA. No se ejecutaron benchmarks empresariales a gran escala (DocVQA, InfoVQA, PDF multipágina).
- Alcance de dominio estricto: ajustado para el esquema `status`, `vendor`, `total`, `date` en recibos y facturas. Otros esquemas o tipos documentales requieren validación propia.
- Solo inglés declarado; el comportamiento en castellano u otros idiomas no está verificado.
- Riesgo de alucinación residual: aunque declara 0% en campos redactados del conjunto evaluado, persiste el riesgo en documentos fuera de distribución o con imágenes de baja calidad.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías; los flujos financieros o de cumplimiento deben mantener revisión humana.
- Longitud de contexto no especificada: no se puede asumir la ventana nativa de Qwen2.5-VL sin verificación.
- Advertencia de procedencia: la model card describe una metodología propietaria ("Mubit direct weight-space programming") con métricas internas; conviene reproducir la evaluación antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen2.5-VL-7B-DocGuard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset de recibos CORD-v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Dataset ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
