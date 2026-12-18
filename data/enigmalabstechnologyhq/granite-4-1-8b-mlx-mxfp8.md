# EnigmaLabsTechnologyHQ/granite-4.1-8b-mlx-mxfp8

## Resumen

Granite 4.1 8B MLX MXFP8 es una conversión cuantizada del modelo instructivo IBM Granite 4.1 8B, publicada por Enigma Labs Technology HQ para inferencia local en hardware Apple silicon mediante la librería MLX. El modelo original lo desarrolla el equipo Granite de IBM y esta versión aplica cuantización MXFP8 (8 bits en grupos de 32) sin fine-tuning adicional, conservando el tokenizer y la plantilla de chat originales.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8.000 millones de parámetros con 131.072 tokens de contexto en un Mac con memoria unificada, reduciendo el peso de 16,76 GB (BF16) a 8,73 GB (MXFP8) y prácticamente duplicando el throughput: 44,32 tokens/s frente a 23,95 tokens/s en un M5 Max con 48 GB. La concordancia con BF16 en 1.570 preguntas de opción múltiple es del 97,71%.

Se distribuye bajo licencia Apache 2.0 en formato safetensors para MLX, con pesos que promedian 8,33 bits por parámetro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base IBM Granite 4.1 8B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 8B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuración del modelo) |
| Tipos de cuantizacion | MXFP8 (8 bits, grupos de 32; 40 proyecciones de salida de atención y 40 proyecciones down de MLP con 8 bits y grupo de 64); promedio de 8,33 bits por parámetro |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint instructivo IBM Granite 4.1 8B (commit `1504002f650e656a0a3789d99574df12e3e94ed0`). La model card de esta conversión no documenta la arquitectura interna del modelo base, los datos de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esa información corresponde a la ficha del modelo original de IBM, no disponible en la información proporcionada.

La innovación técnica de esta release es exclusivamente la cuantización: MXFP8 con 8 bits en grupos de 32 como configuración por defecto, y un ajuste específico de 8 bits con grupo de 64 para 40 proyecciones de salida de atención y 40 proyecciones down de MLP. No se aplicó fine-tuning adicional tras la conversión. El modelo conserva el tokenizer y la plantilla de chat del checkpoint original.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a preguntas de opción múltiple: evaluado en MMLU, ARC-Challenge y HellaSwag.
- Razonamiento matemático: evaluado en GSM8K con generación greedy y verificación de la respuesta numérica tras `####`.
- Seguimiento de instrucciones y formato: evaluado con un subconjunto de IFEval de 20 comprobaciones de formato de restricción única.
- Contexto largo: la configuración admite hasta 131.072 tokens.
- Capacidades multilingües: no disponible.
- Soporte de tool calling, function calling, agentes o modos de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo de texto).

## Casos de uso

- Asistente conversacional local en Mac: ejecutable con `mlx_lm.chat` sobre Apple silicon; con 9,28 GB de memoria pico medida en un workload corto, cabe en equipos con memoria unificada de 16 GB o superior y permite conversaciones multi-turno sin conexión a la nube.
- Resumen y análisis de documentos largos: la ventana de 131.072 tokens permite procesar informes, contratos o transcripciones extensas en una sola pasada; conviene verificar nombres, cifras y decisiones generadas contra la fuente, según advierte la propia model card.
- Clasificación y respuesta a preguntas de opción múltiple: los resultados en MMLU (69,65%), ARC-C (87,20%) y HellaSwag (84,40%) lo hacen adecuado para tareas de evaluación y filtrado de contenido en local.
- Resolución de problemas matemáticos de primaria y secundaria: 93,00% en GSM8K con generación greedy, útil para tutores educativos o validación de pipelines de razonamiento numérico.
- Generación con restricciones de formato: 90,00% en el subconjunto de IFEval, adecuado para extracción estructurada y respuestas con formato controlado.
- Desarrollo y prototipado en Apple silicon: integración directa con `mlx-lm` mediante `uvx`, sin necesidad de GPU dedicada, para pruebas de prompts, evaluación de plantillas de chat y benchmarking local.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con licencia Apache 2.0, es apto para procesar datos sensibles sin salida a servicios externos.

## Benchmarks y rendimiento

Evaluación local del autor de la conversión (porcentajes sobre muestras locales; WikiText-2 en perplexity, menor es mejor):

| Build | MMLU | ARC-C | HellaSwag | GSM8K | IFEval subset | WikiText-2 PPL ↓ |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 68,95 | 87,60 | 84,40 | 93,00 | 85,00 | 11,6218 |
| MXFP8 | 69,65 | 87,20 | 84,40 | 93,00 | 90,00 | 11,3251 |
| 4-bit | 69,30 | 86,60 | 83,80 | 91,00 | 90,00 | 11,8388 |

Metodología declarada: 570 preguntas MMLU, 500 ARC-Challenge y 500 HellaSwag sin ejemplos; 100 preguntas GSM8K con generación greedy; 20 comprobaciones de formato IFEval; perplexity sobre 40 bloques independientes de 512 tokens del split de test raw de WikiText-2. Las respuestas ausentes y las generaciones que alcanzan 384 tokens cuentan como fallo.

Rendimiento en Apple silicon (MacBook Pro, M5 Max, 48 GB de memoria unificada, MLX 0.32.5, MLX LM 0.32.2):

| Build | Pesos (GB) | Pico (GB) | Tokens/s | Concordancia con BF16 |
|---|---:|---:|---:|---:|
| BF16 | 16,76 | 17,16 | 23,95 | 100,00% |
| MXFP8 | 8,73 | 9,28 | 44,32 | 97,71% |
| 4-bit | 6,45 | 7,04 | 60,09 | 93,25% |

La concordancia se midió sobre 1.570 respuestas de opción múltiple, incluyendo errores compartidos. Las mediciones de generación se hicieron tras un warm-up, promediando tres ejecuciones con 512 tokens de entrada, 256 generados y batch size 1, con una carga de CPU solapada durante parte del test.

## Requisitos de hardware

- VRAM/memoria: 8,73 GB de pesos y 9,28 GB de pico medido en MLX para el workload corto del benchmark. Prompts más largos y otras aplicaciones requieren memoria adicional; la model card solo ha medido el caso corto.
- GPU recomendadas: Apple silicon con memoria unificada; el benchmark se realizó en un M5 Max con 48 GB.
- Cabe en GPU consumer: sí, en equipos Apple silicon con al menos 16 GB de memoria unificada (estimación basada en el pico de 9,28 GB más el margen del sistema operativo). No hay datos para GPUs NVIDIA o AMD.
- Opciones de despliegue: `mlx-lm` (comando `uvx --python 3.12 --from mlx-lm mlx_lm.chat --model EnigmaLabsTechnologyHQ/granite-4.1-8b-mlx-mxfp8`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: 44,32 tokens/s en M5 Max con 512 tokens de entrada y 256 de salida, batch size 1. No se publican cifras de latencia.

## Comparativa con modelos similares

Comparación con otras builds del mismo modelo publicadas por el mismo autor:

| Build | Pesos (GB) | Pico (GB) | Tokens/s | Concordancia BF16 | MMLU | GSM8K | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| BF16 | 16,76 | 17,16 | 23,95 | 100,00% | 68,95 | 93,00 | Apache 2.0 |
| MXFP8 | 8,73 | 9,28 | 44,32 | 97,71% | 69,65 | 93,00 | Apache 2.0 |
| 4-bit | 6,45 | 7,04 | 60,09 | 93,25% | 69,30 | 91,00 | Apache 2.0 |

Frente a modelos de otros fabricantes de tamaño similar (por ejemplo, Llama 3.1 8B o Qwen 2.5 7B), no hay datos comparativos en la información proporcionada; no disponible.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card recomienda verificar las afirmaciones generadas contra la fuente, en especial nombres, números y decisiones en resúmenes.
- Memoria: el pico de 9,28 GB corresponde a un workload corto; contextos largos (hasta 131.072 tokens) y otras aplicaciones aumentan el consumo y no se han medido.
- Diferencias de muestreo: las variaciones de puntuación entre builds pueden deberse a variación de muestreo; las evaluaciones se hicieron sobre muestras locales pequeñas (570, 500, 500, 100 y 20 preguntas), por lo que no son comparables directamente con benchmarks completos.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe más allá de lo que documente el modelo base de IBM.
- Compatibilidad: los pesos están en formato MLX y requieren Apple silicon; no son utilizables directamente en ecosistemas CUDA.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia; no se documentan restricciones adicionales.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EnigmaLabsTechnologyHQ/granite-4.1-8b-mlx-mxfp8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Checkpoint fuente (commit): https://huggingface.co/ibm-granite/granite-4.1-8b/tree/1504002f650e656a0a3789d99574df12e3e94ed0
- Build BF16 del mismo autor: https://huggingface.co/EnigmaLabsTechnologyHQ/granite-4.1-8b-mlx-bf16
- Build 4-bit del mismo autor: https://huggingface.co/EnigmaLabsTechnologyHQ/granite-4.1-8b-mlx-4bit
- Perfil del autor en Hugging Face: https://huggingface.co/EnigmaLabsTechnologyHQ
- Sitio web de Enigma Labs: https://getenigmalabs.com/
- GitHub de Enigma Labs: https://github.com/Enigma-Labs-Technology
- Instalación de uv: https://docs.astral.sh/uv/getting-started/installation/
