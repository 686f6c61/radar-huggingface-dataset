# mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko. El modelo aplica un proceso quirúrgico de "de-refusal" (eliminación de comportamientos de rechazo) y "de-slop" (limpieza de respuestas de baja calidad) mediante el motor Lancet, y se finaliza con un entrenamiento GRPO con compuertas ("gated unslop GRPO"). El objetivo es restaurar la utilidad del modelo base sin el deterioro del razonamiento que provoca la abliteración ingenua.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 56.823.261.843 parámetros totales y la designación A3B del modelo base, que indica aproximadamente 3.000 millones de parámetros activos por token. El checkpoint se exporta en FP8 (E4M3) listo para proveedores, sin código personalizado, sin `trust_remote_code` y sin `auto_map`, de modo que se integra directamente en vLLM, proveedores de OpenRouter, GGUF y MLX. Incluye soporte de decodificación especulativa mediante MTP (multi-token prediction).

El modelo es relevante para desarrolladores que necesitan un MoE de gran tamaño con comportamiento menos restrictivo y respuestas más limpias, manteniendo capacidades de razonamiento, código, uso de herramientas y agentes. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y está disponible en safetensors, GGUF y FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivado de Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3.000 millones (designación A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3) oficial; GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0); BF16 |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF, FP8 (E4M3) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos. Sobre esa base se aplica el motor Lancet, descrito por el autor como una cirugía de subespacio bi-proyectada que preserva la norma: la dirección de rechazo se identifica tanto en la proyección de entrada (flujo residual) como en la de salida (unembedding), se elimina de forma bidireccional y se preserva la norma residual. Según la model card, esto mantiene intactos el 96 % de los expertos y produce un desplazamiento nulo de los pesos del router MoE y del controlador de bucle, con un factor de cresta máximo de fila de 18,48 (por debajo del umbral de 25,0).

El ajuste fino se completa con un entrenamiento GRPO con compuertas ("gated unslop GRPO") orientado a eliminar respuestas de baja calidad. Los conjuntos de datos empleados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El checkpoint final se exporta en FP8 (E4M3) y conserva soporte de decodificación especulativa mediante MTP. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición detallada del dataset más allá de los nombres citados.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (resultados declarados en MATH-500 y GSM8K).
- Generación de código y tareas de SQL (dataset Tenet-Incident-SQL-RLVR).
- Uso de herramientas y function calling (etiquetas agentic y tool-use).
- Comportamiento agéntico y razonamiento multi-paso.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Decodificación especulativa mediante MTP para acelerar la inferencia.
- Comportamiento "uncensored" y "abliterated": menor tendencia al rechazo de peticiones.
- Capacidades multilingües en inglés, chino y ruso.
- Modo de razonamiento con etiquetas think (según la model card del ecosistema Tenet).

## Casos de uso

- Asistencia al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto amplio y un comportamiento menos restrictivo, adecuado para flujos de soporte donde las respuestas evasivas son un problema.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir código, con cuantización FP8 para reducir el coste de VRAM en servidores.
- Agentes autónomos multi-paso: sus capacidades agentic y de uso de herramientas permiten encadenar llamadas a APIs y razonamiento intermedio en tareas complejas.
- Análisis de datos y SQL: el ajuste con Tenet-Incident-SQL-RLVR lo orienta a la generación y depuración de consultas SQL en entornos de analítica.
- Razonamiento matemático y resolución de problemas: los resultados declarados en MATH-500 (86,8 %) y GSM8K (94,9 % de precisión) lo hacen apto para tutoría o verificación de cálculos.
- Despliegue local en estaciones de trabajo: la disponibilidad de GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) permite ejecutarlo con llama.cpp, Ollama o LM Studio en hardware de consumo con la VRAM adecuada.
- Investigación sobre alineación y abliteración: sirve como caso de estudio para evaluar el impacto de la cirugía de subespacio en el razonamiento y la calidad de respuesta.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,785582 |
| IFEval | Instruction-level Strict Accuracy | 0,85012 |
| MATH-500 | Accuracy | 0,868 |
| GSM8K | Strict Match | 0,854435 |
| GSM8K | Accuracy | 0,949204 |
| GSM8K | Flexible Extract | 0,949204 |
| GPQA Diamond | Accuracy (zero-shot) | 0,69697 |
| MMLU-Pro | Accuracy | 0,764881 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 113,7 GB; en FP8 (E4M3) el peso ronda los 57 GB, por lo que se necesitan al menos 64 GB de VRAM para cargarlo completo sin cuantización adicional.
- En GGUF Q4_K_M el tamaño se reduce aproximadamente a un tercio del FP8, lo que permite su ejecución en GPUs de consumo con 24 GB o más (RTX 4090, RTX 3090), aunque con posibles desbordamientos a memoria del sistema.
- GPU recomendadas para FP8: A100 80 GB, H100 80 GB, L40S 48 GB (con posible offload), o múltiples GPUs.
- Cabe en GPU de consumo únicamente con cuantizaciones GGUF bajas (IQ4_XS, Q4_K_M) y contextos moderados.
- Opciones de despliegue: vLLM (soporte nativo, sin `trust_remote_code`), llama.cpp, Ollama, LM Studio, MLX y proveedores de OpenRouter.
- Latencia y throughput: no disponibles. El soporte de decodificación especulativa mediante MTP debería mejorar el throughput respecto a la decodificación estándar, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 | 56,8 B (MoE, ~3 B activos) | No disponible | Apache 2.0 | HF (safetensors, GGUF, FP8) |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B (MoE, ~3 B activos) | No disponible | Apache 2.0 | HF |
| Alternativas abliterated de la familia Tenet | No disponible | No disponible | Apache 2.0 | HF (colección Tenet v3) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y no han sido verificados de forma independiente (campo `verified: false`).
- El proceso de abliteración elimina comportamientos de rechazo, lo que puede aumentar el riesgo de generar contenido inapropiado o inseguro en producción; requiere filtros y salvaguardas externas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas específicas.
- Idiomas soportados limitados a inglés, chino y ruso; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible en la información proporcionada.
- El autor advierte de que los cuantizadores automáticos de terceros degradan la ortogonalidad del subespacio Lancet y los pesos del router MoE; recomienda usar los GGUF oficiales con protección CKA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen4-35B-A3B para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Space de auditoría FP8 y abliteración: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Notebook Colab de LoRA Studio: https://github.com/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
