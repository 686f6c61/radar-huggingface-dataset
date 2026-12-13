# HwanChang0106/Qwen3.5-9B-SKT-full-SFT-2ep

## Resumen

Qwen3.5-9B-SKT-full-SFT-2ep es un ajuste fino supervisado (SFT) de parametros completos sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario HwanChang0106. El modelo esta especializado en trayectorias de agente que utilizan "skills" (ficheros de instrucciones y scripts auxiliares que el agente lee y ejecuta), y se ha entrenado sobre el conjunto de datos SKT (version completa) durante 2 epocas. Es un checkpoint de investigacion dentro de una comparacion controlada de datos de SFT para uso de skills, donde todos los modelos de la comparacion comparten la misma receta y solo varia el conjunto de datos.

El modelo conserva la arquitectura, configuracion, tokenizer y plantilla de chat del modelo base; solo se han entrenado los pesos del modelo de lenguaje. El codificador de vision y la cabeza MTP (multi-token prediction) se copian sin cambios del modelo base, por lo que el modelo mantiene capacidad multimodal image-text-to-text. Cuenta con 9.653.104.368 parametros totales y un contexto de entrenamiento de 262.144 tokens.

Su relevancia es acotada: se trata de un checkpoint de investigacion que, segun la model card, aun no ha sido evaluado. Resulta de interes para quienes investigan el ajuste de agentes con uso de skills, tool calling y razonamiento multi-turno en contextos largos, pero no debe considerarse un modelo listo para produccion sin una evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cabeza MTP; arquitectura del base Qwen3.5-9B (detalle no disponible) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (contexto de entrenamiento; servir con el mismo valor) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada en la informacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con pipeline image-text-to-text que incluye un codificador de vision y una cabeza MTP (multi-token prediction). En este ajuste solo se entrenaron los pesos del modelo de lenguaje; el codificador de vision y la cabeza MTP permanecen intactos respecto al base. La receta es SFT de parametros completos con 2 epocas y 311 pasos de optimizador, batch de 16 trayectorias por paso (empaquetadas, sin padding), learning rate de 1e-5 con decaimiento coseno hasta 0, warmup lineal de 10 pasos (3%), optimizador AdamW (beta 0.9/0.999, epsilon 1e-8, weight decay 0), clipping de gradiente de 1.0 por norma global y precision bf16 mixta con pesos maestros, reduccion de gradientes y estado de Adam en fp32. La perdida se calcula solo sobre los tokens generados por el asistente (razonamiento, contenido, llamadas a herramientas y el token de fin), promediada sobre todos esos tokens en el batch global, entrenando cada turno del asistente exactamente una vez. La longitud maxima por trayectoria es de 262.144 tokens sin truncamiento. El entrenamiento se ejecuto con Megatron-Bridge 0.7.1 / Megatron-Core 0.20.1 sobre 8 GPU H200 con TP2, CP2 y DP2, recomputo completo de activaciones, semilla 1234 y datos rebarajados en cada epoca; duro 49 minutos.

Los datos de entrenamiento son SKT, un conjunto no publico de 2.487 trayectorias de agente exitosas recogidas con el harness opencode y un profesor DeepSeek-V4-Pro, donde cada tarea requiere 1, 2 o 3 skills (k1/k2/k3 = 1.215/776/496). Antes del entrenamiento se reconstruyo el system prompt y el esquema de herramientas exactos de opencode, se renderizo cada trayectoria como una unica muestra con la plantilla de chat del modelo conservando el razonamiento de turnos previos, y se aplico un filtro de longitud a 262.144 tokens sin truncar (la muestra mas larga fue de unos 53k tokens). Se verifico que no hubiera solapamiento con SkillsBench y Skill-Use-Bench mediante coincidencia de id, solapamiento de 13-gramas y similitud TF-IDF. Las estadisticas del conjunto con el tokenizer de Qwen3.5-9B son 37,5M tokens por epoca y 4,50M tokens de asistente entrenados por epoca, con longitud p50 de 14,0k, p90 de 20,9k y maximo de 53,5k tokens. La perdida media por epoca fue de 0,2606 (epoca 1, paso 156, perdida final 0,1967) y 0,1480 (epoca 2, paso 311, perdida final 0,1240), partiendo de 0,3414 en el paso 1.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto largo (hasta 262.144 tokens), manteniendo el razonamiento de turnos anteriores como en opencode.
- Uso de skills: lectura y ejecucion de ficheros de instrucciones y scripts auxiliares especificos de tarea, incluyendo tareas que combinan 1, 2 o 3 skills.
- Tool calling / function calling, con esquema de herramientas compatible con el harness opencode y parsers de vLLM indicados en la model card (qwen3_coder).
- Comportamiento de agente multi-paso: trayectorias completas de resolucion de tareas con llamadas a herramientas y razonamiento intermedio.
- Capacidad multimodal image-text-to-text heredada del modelo base (codificador de vision intacto), aunque el ajuste no entrena esa parte.
- Capacidad de prediccion multi-token (cabeza MTP) heredada del base, no reentrenada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo en terminal: el modelo esta entrenado con trayectorias de opencode y su esquema de herramientas, por lo que encaja en flujos de agente que leen ficheros, ejecutan comandos y aplican skills de tarea, sirviendose del contexto de 262.144 tokens para mantener el historial completo de la sesion.
- Automatizacion de tareas con skills reutilizables: permite orquestar agentes que cargan ficheros de instrucciones y scripts auxiliares para tareas concretas, aprovechando que el entrenamiento cubre tareas con 1, 2 y 3 skills.
- Investigacion sobre datos de SFT para agentes: como checkpoint de una comparacion controlada donde solo cambia el conjunto de datos, sirve para analizar el efecto del uso de skills en el comportamiento del agente frente al modelo base.
- Evaluacion de razonamiento multi-turno en contexto largo: util para experimentar con conversaciones y trayectorias de hasta decenas de miles de tokens con el razonamiento previo conservado.
- Integracion en pipelines con vLLM o SGLang: la model card indica que el checkpoint se carga igual que el base y ofrece un comando de servicio con parser de razonamiento y de tool calls, lo que facilita desplegarlo en infraestructura de inferencia existente.
- Prototipado de asistentes multimodales con herramientas: al conservar el codificador de vision, puede emplearse en escenarios que combinan imagen y texto con llamadas a herramientas, aunque sin garantias de rendimiento por la falta de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo aun no ha sido evaluado. Solo se dispone de las perdidas de entrenamiento: 0,2606 de media en la epoca 1 (0,1967 en el ultimo paso) y 0,1480 de media en la epoca 2 (0,1240 en el ultimo paso), partiendo de 0,3414 en el paso 1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano, con 9.653.104.368 parametros en bf16/fp16 los pesos ocupan aproximadamente 19,3 GB (coincide con el tamano del repo), por lo que se necesita margen adicional para cache KV y activaciones; con cuantizacion a 8 bits o 4 bits el requisito baja, pero no se han publicado valores concretos.
- GPU recomendadas: el entrenamiento uso 8 GPU H200, pero para inferencia la model card no especifica hardware objetivo; por tamano, GPU de datacenter como A100 o H100 son adecuadas.
- Cabe en GPU de consumo: no confirmado en la informacion; en bf16 los pesos rondan los 19,3 GB, lo que excede la VRAM de la mayoria de GPU de consumo actuales, aunque podria caber en modelos con 24 GB o mas solo con cuantizacion y sin datos publicados que lo confirmen.
- Opciones de despliegue: transformers, vLLM y SGLang segun la model card. El comando indicado es `vllm serve <this-repo> --max-model-len 262144 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3.5-9B-SKT-full-SFT-2ep | 9.653.104.368 | 262.144 tokens | SFT de agente con skills sobre Qwen3.5-9B | Apache 2.0 | Checkpoint de investigacion, sin evaluar |
| Qwen/Qwen3.5-9B (base) | no disponible en la informacion | no disponible en la informacion | Modelo base multimodal image-text-to-text | Apache 2.0 (heredada por el ajuste) | Modelo publicado por Qwen |
| Otros modelos de la comparacion controlada | no disponible | no disponible | Misma receta, distinto conjunto de datos de skills | no disponible | Checkpoints de investigacion |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Modelo sin evaluar: la model card afirma explicitamente que aun no ha sido evaluado, por lo que no hay evidencia publica de su rendimiento en tareas reales.
- Dataset no publicado: SKT es un conjunto no publico y no se libera, lo que limita la reproducibilidad del ajuste.
- Riesgo de sobreajuste al harness: el entrenamiento reconstruye el system prompt y el esquema de herramientas de opencode, de modo que el comportamiento puede degradarse fuera de ese entorno o con otros esquemas de herramientas.
- Sesgos conocidos: no disponibles en la informacion; al derivar de Qwen3.5-9B, podria heredar los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no cuantificado; sin evaluacion no puede descartarse, especialmente en tareas fuera de la distribucion de skills entrenadas.
- Limitaciones de contexto e idioma: el contexto de entrenamiento es de 262.144 tokens y la model card recomienda servir con el mismo valor; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 heredada del base, lo que permite uso comercial segun esa licencia, pero el autor no ofrece garantias y el modelo no ha sido validado para produccion.
- Uso en produccion: al ser un checkpoint de investigacion de un unico autor, con 0 descargas y 0 likes en el momento de la consulta, se recomienda tratarlo como material experimental y validarlo antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HwanChang0106/Qwen3.5-9B-SKT-full-SFT-2ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
