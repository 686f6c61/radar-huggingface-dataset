# fabriciocarraro/LFM3-1.7B-BR

## Resumen

LFM3-1.7B-BR es un ajuste fino (post-entrenamiento) del modelo LiquidAI/LFM3-1.7B, desarrollado por Fabricio Carraro como proyecto comunitario independiente y no como lanzamiento oficial de Liquid AI. El objetivo es adaptar un modelo compacto de 1.700 millones de parametros al portugues de Brasil para tareas de agente con herramientas, ejecucion de tareas sobre contexto proporcionado y seguimiento de instrucciones, tanto en modo thinking como sin thinking.

El modelo parte de la arquitectura LFM3 de Liquid AI, orientada a despliegue en el borde (edge), y anade un entrenamiento especifico en portugues brasileno que corrige problemas observados en el modelo base: la emision de etiquetas think a mitad de respuesta en modo sin thinking y el envoltorio de respuestas JSON en tool calls inventadas. Segun la model card, estas correcciones elevan el rendimiento en salida estructurada (de 86,8 a 95,8) y en ASSIN 2 (de 1,3 a 91,3), ademas de mejorar el seguimiento de instrucciones en ingles (IFEval +12,5, IFBench +5,9) y el conocimiento de cultura brasilena (BRoverbs +17,7 con thinking).

Es relevante para quienes necesitan un modelo pequeno, desplegable en hardware modesto, con buen comportamiento agentico y de formato en portugues, y con licencia LFM 1.0. El repositorio ocupa 3,5 GB y acumula 716 descargas y 23 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (Liquid AI), transformer con codigo personalizado (custom_code) |
| Parametros totales | 1.728.801.536 (1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt (portugues, con enfasis en pt-BR), en |
| Licencia | LFM 1.0 (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM3 de Liquid AI, una familia de modelos compactos disenada para inferencia en el borde. La model card no detalla la composicion interna (atencion, capas recurrentes o hibridas) ni el numero de tokens de entrenamiento. El repositorio requiere `trust_remote_code` por el uso de codigo personalizado en la libreria transformers.

El ajuste fino es un post-entrenamiento sobre LiquidAI/LFM3-1.7B orientado a tres frentes: agentes con herramientas, tareas sobre contexto proporcionado y seguimiento de instrucciones, en modos thinking y sin thinking. La model card no especifica el volumen ni la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF o DPO. La innovacion destacable es la correccion del comportamiento en modo sin thinking: el modelo base escribia etiquetas think a mitad de respuesta (por ejemplo, "NaoNao") incluso con la configuracion recomendada por Liquid, y este ajuste lo elimina, mejorando el formato de salida estructurada y el rendimiento en ASSIN 2.

## Capacidades

- Generacion de texto conversacional en portugues brasileno e ingles.
- Razonamiento en modo thinking (modo por defecto) y en modo sin thinking.
- Tool calling y function calling para flujos de agente.
- Salida estructurada en JSON fiable (puntuacion de 95,8 en la prueba de Structured Output de la model card).
- Seguimiento de instrucciones multi-turno y en few-shot.
- Tareas sobre contexto proporcionado (lectura y respuesta sobre documentos dados).
- Conocimiento de cultura brasilena (refranes y expresiones, con mejora de 17,7 en BRoverbs con thinking).
- Razonamiento matematico en portugues (MATH-PT 85,1).
- Respuestas con rechazo explicito en escenarios de seguridad agentica (Lumen PT 98,1 con thinking, 98,8 sin thinking).
- Capacidades multilingues limitadas a portugues e ingles.

## Casos de uso

- Agentes con herramientas en portugues: el modelo puede emitir tool calls en formato JSON fiable y encadenar pasos, adecuado para asistentes que consultan APIs o bases de datos en pt-BR.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con seguimiento de instrucciones (CAPITU conversaciones 98,0 con thinking) y respuestas con rechazo explicito ante peticiones inseguras.
- Extraccion de datos estructurados: su rendimiento en salida estructurada (95,8) lo hace apto para convertir texto libre en JSON validado en pipelines de ingestion.
- Procesamiento de documentos en portugues: tareas sobre contexto proporcionado, como resumen o respuesta a preguntas sobre contratos o informes en pt-BR.
- Asistencia educativa en portugues: resolucion de problemas de matematicas (MATH-PT 85,1) y preguntas tipo examen (ENEM 2026 85,6) para tutores automatizados.
- Despliegue en el borde: con 1,7 B de parametros y pesos safetensors de 3,5 GB, encaja en entornos con recursos limitados donde no es viable un modelo mayor.
- Moderacion y seguridad agentica: su alta puntuacion en Lumen PT (98,1/98,8) permite usarlo como capa de decision con rechazos explicitos en flujos automatizados.

## Benchmarks y rendimiento

Resultados de la model card, en portugues con thinking (mejor valor por fila en negrita segun la fuente):

| Benchmark | LFM3-1.7B-BR | LFM3-1.7B | Gemma 4 E2B | MiniCPM5-2B | Qwen3.5-2B |
|---|---|---|---|---|---|
| Lumen PT (seguridad agentica) | **98,1** | 76,8 | 96,4 | 75,2 | 92,6 |
| Structured Output | **98,6** | 98,4 | 93,6 | 97,0 | 67,9 |
| CAPITU (instrucciones) | **97,5** | 96,0 | 82,5 | 90,0 | 69,5 |
| CAPITU conversaciones | **98,0** | 94,0 | 73,0 | 84,0 | 59,0 |
| ASSIN 2 RTE | 91,3 | 87,2 | 91,7 | **92,5** | 87,9 |
| IFBench (items en ingles) | 66,3 | **68,7** | 31,0 | 54,7 | 34,0 |
| MATH-PT | 85,1 | 85,4 | 76,5 | **88,7** | 78,1 |
| Prosa-PT | 41,9 | 45,4 | **47,2** | 32,4 | 34,7 |
| BRoverbs | 58,5 | 40,8 | **70,1** | 46,2 | 49,0 |
| ENEM 2026 | **85,6** | 84,7 | 82,0 | 82,0 | 83,8 |

En modo sin thinking, la model card reporta mejoras frente al base en Structured Output (86,8 a 95,8), ASSIN 2 (1,3 a 91,3), IFEval en ingles (+12,5), IFBench (+5,9) y BRoverbs (+18,2). No se dispone de la tabla completa sin thinking en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 1,7 B de parametros, en fp16 requiere aproximadamente 3,5 GB de pesos, y en cuantizaciones de 8 o 4 bits baja de forma proporcional (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponible; por tamano, cabe en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, y en GPU de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 8 GB o mas de VRAM en fp16 y en modelos con 4-6 GB en cuantizacion de 4 bits (estimacion no confirmada).
- Opciones de despliegue: transformers con `trust_remote_code` (requerido por el codigo personalizado); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-1.7B-BR | 1,7 B | no disponible | LFM 1.0 | Ajuste en pt-BR, tool calling, thinking y sin thinking |
| LFM3-1.7B | 1,7 B | no disponible | LFM 1.0 | Modelo base de Liquid AI, sin ajuste en pt-BR |
| Gemma 4 E2B | no disponible | no disponible | no disponible | Comparable en tamano de borde; mejor en BRoverbs y Prosa-PT |
| MiniCPM5-2B | 2 B aprox. | no disponible | no disponible | Mejor en ASSIN 2 y MATH-PT |
| Qwen3.5-2B | 2 B aprox. | no disponible | no disponible | Peor en formato y conversacion segun la model card |

## Limitaciones y advertencias

- Proyecto comunitario independiente: no es un lanzamiento oficial de Liquid AI.
- Licencia LFM 1.0: revisar las condiciones de uso comercial antes de desplegar en produccion.
- Idiomas limitados a portugues e ingles; el rendimiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion inherente a modelos de 1,7 B, especialmente en tareas de conocimiento factual.
- Rendimiento inferior al base en Prosa-PT (41,9 frente a 45,4 con thinking) e IFBench en ingles (66,3 frente a 68,7).
- Por debajo de Gemma 4 E2B en BRoverbs (58,5 frente a 70,1) y Prosa-PT.
- Requiere `trust_remote_code` por el codigo personalizado, lo que implica revisar el codigo antes de ejecutarlo en entornos sensibles.
- Longitud de contexto no documentada; verificar antes de usarlo con documentos largos.
- No se han publicado detalles sobre sesgos especificos del ajuste en portugues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fabriciocarraro/LFM3-1.7B-BR
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Harness de evaluacion Observatorio Maritaca: https://github.com/maritaca-ai/observatorio-maritaca
