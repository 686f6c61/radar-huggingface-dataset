# minhnguyent546/lfm25-350m-nemotron-schema-grpo

## Resumen

lfm25-350m-nemotron-schema-grpo es un ajuste fino de LiquidAI/LFM2.5-350M, un modelo de lenguaje de 354 millones de parametros desarrollado originalmente por Liquid AI con arquitectura LFM2. El autor del ajuste, minhnguyent546, lo ha especializado mediante GRPO (Group Relative Policy Optimization) sobre el dataset nvidia/Nemotron-RL-instruction_following-structured_outputs para mejorar la generacion de salidas JSON estructuradas y el cumplimiento de esquemas.

El modelo resuelve un problema concreto: forzar a un modelo pequeno a producir JSON valido segun un esquema definido, algo critico en pipelines de extraccion de datos, tool calling y agentes automatizados. A diferencia del ajuste supervisado clasico, el uso de GRPO con recompensas especificas (validez de esquema, formato JSON, numero de campos) permite optimizar directamente la tasa de cumplimiento estructural en lugar de solo imitar ejemplos.

Con 354 millones de parametros y un repositorio de 0,7 GB, es un modelo disenado para despliegue en entornos con recursos limitados, incluyendo CPU y GPUs de consumo. Su relevancia actual radica en la demanda creciente de modelos pequenos capaces de generar salidas estructuradas fiables para integrarse en sistemas de function calling y automatizacion sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer, segun familia LFM2 de Liquid AI) |
| Parametros totales | 354.483.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |
| Modelo base | LiquidAI/LFM2.5-350M |
| Libreria | transformers |
| Tamano del repositorio | 0,7 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un transformer de la familia LFM2 de Liquid AI optimizado para eficiencia en dispositivos. Sobre esta base, el autor aplico un ajuste fino con TRL usando GRPO, una variante de aprendizaje por refuerzo que optimiza recompensas agregadas sobre grupos de respuestas generadas. El dataset de entrenamiento es nvidia/Nemotron-RL-instruction_following-structured_outputs, centrado en el seguimiento de instrucciones con salidas estructuradas.

Las recompensas utilizadas durante el entrenamiento incluyen la validez del esquema, el formato JSON, el numero de campos y una recompensa global de validacion de esquema. El checkpoint evaluado corresponde a la variante fusionada (merged) tras 200 pasos de entrenamiento, evaluada con vLLM sobre el split de validacion del dataset. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato de chat.
- Generacion de salidas JSON estructuradas y ajuste a esquemas definidos.
- Seguimiento de instrucciones con restricciones de formato y numero de campos.
- Optimizado para structured output y validacion de esquemas.
- Soporte de tool calling y function calling derivado de la generacion JSON fiable (inferido del objetivo del ajuste, no confirmado explicitamente en la informacion disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Extraccion de datos estructurados: el modelo puede convertir texto libre en JSON conforme a un esquema predefinido, aprovechando su entrenamiento con recompensas de validez de esquema para reducir salidas malformadas en pipelines de ingestion de datos.
- Function calling en agentes: al generar JSON valido con campos controlados, puede actuar como capa de enrutamiento de llamadas a herramientas en sistemas de agentes ligeros desplegados en local.
- Relleno de formularios automatizado: su capacidad de respetar el numero de campos y el formato permite mapear entradas no estructuradas a formularios con campos fijos en aplicaciones de back office.
- Validacion y normalizacion de respuestas: puede usarse como componente de post-procesado que reformatea texto libre a un esquema JSON estricto antes de almacenarlo en bases de datos.
- Despliegue en edge o entornos con recursos limitados: con 354 millones de parametros y 0,7 GB de pesos, es viable en CPUs y GPUs de consumo para tareas de structured output de baja latencia.
- Prototipado de pipelines de RL: sirve como referencia para experimentar con GRPO y recompensas de formato en modelos pequenos antes de escalar a modelos mayores.
- Clasificacion con salida estructurada: puede emitir etiquetas y metadatos en JSON para tareas de categorizacion donde se requiere un formato estricto consumible por programas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion[:200] del dataset Nemotron structured outputs, checkpoint merged tras 200 pasos, evaluado con vLLM. No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Fully schema-valid rate | 0,7059 |
| Schema validation reward | 0,8647 |
| JSON format reward | 0,9510 |
| Field count reward | 0,8897 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,7-1 GB para los pesos, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto, no disponible).
- En cuantizacion de 8 bits: en torno a 0,4 GB de pesos; en 4 bits: en torno a 0,2 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM para FP16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo y es viable en CPU para cargas moderadas.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado en la evaluacion del autor), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lfm25-350m-nemotron-schema-grpo | 354 M | no disponible | Structured output via GRPO | lfm1.0 | Gated en Hugging Face |
| LiquidAI/LFM2.5-350M (base) | 350 M | no disponible | Modelo base generalista | lfm1.0 | Hugging Face |
| Alternativas de structured output de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Licencia lfm1.0: es necesario revisar los terminos para uso comercial, ya que la licencia se etiqueta como "other" y puede imponer restricciones.
- Modelo de 354 millones de parametros: capacidad de razonamiento y conocimiento general limitados en comparacion con modelos de mayor tamano; su punto fuerte es el formato estructurado, no la comprension profunda.
- Tasa de validez completa de esquema del 70,59 por ciento: aproximadamente tres de cada diez salidas no cumplen el esquema completo, lo que exige validacion y reintentos en produccion.
- Riesgo de alucinacion en los valores de los campos generados, incluso cuando el JSON es sintacticamente valido.
- Idiomas soportados no documentados; no se garantiza un buen rendimiento en castellano.
- Resultados de benchmarks declarados por el autor y no verificados de forma independiente.
- Sin informacion sobre sesgos conocidos, longitud de contexto maxima ni comportamiento en conversaciones multi-turno largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minhnguyent546/lfm25-350m-nemotron-schema-grpo
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-RL-instruction_following-structured_outputs
- TRL (libreria de entrenamiento): https://github.com/huggingface/trl
- vLLM (motor de inferencia usado en la evaluacion): https://github.com/vllm-project/vllm
