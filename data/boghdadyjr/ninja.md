# BoghdadyJR/ninja

## Resumen

Ninja es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario BoghdadyJR, orientado a tareas de asistente bilingue (ingles y arabe) con enfasis en uso de herramientas multi-paso, seguimiento de instrucciones en system prompts largos y generacion de codigo. El modelo parte de una arquitectura Qwen3.5 multimodal (pipeline image-text-to-text) con aproximadamente 873 millones de parametros totales y se distribuye bajo licencia Apache 2.0.

La propuesta central es comprobar hasta que punto un modelo por debajo de los 1.000 millones de parametros puede acercarse a un profesor de 27B (Qwen3.5-27B-FP8) en trabajo practico de asistente. Para ello se empleo destilacion supervisada con logit distillation desde las distribuciones top-k del profesor, seguida de entrenamiento con aprendizaje por refuerzo (GRPO) y destilacion on-policy.

Es relevante porque demuestra que un modelo pequeno, desplegable en hardware modesto, puede multiplicar por 7-9 veces el rendimiento del modelo base en flujos de agente con tool calling (83,0% en ingles y 87,5% en arabe frente a 12,5% y 9,5% del base) manteniendo la compatibilidad con el ecosistema Qwen3.5 (plantilla de chat, formato de tool calls y arquitectura).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar del ecosistema transformers/vLLM) |
| Idiomas soportados | ingles (en), arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ninja conserva la arquitectura, la plantilla de chat y el formato de tool calls de Qwen3.5-0.8B, un transformer multimodal capaz de procesar entradas de imagen y texto. El modelo base tiene 873 millones de parametros y el fine-tune no altera esa estructura, por lo que es compatible con cualquier infraestructura que ejecute Qwen3.5-0.8B.

El entrenamiento se realizo en etapas encadenadas. La primera fue destilacion supervisada: se mezclaron datos de chat y codigo en ingles y arabe con licencia Apache 2.0 (HuggingFaceTB/smoltalk, AdaMLLab/smolkalam-arabic-conversational-sft, CohereLabs/aya_dataset, ljvmiranda921/PolyglotTeachers-SFT-Synth-Data, m-a-p/CodeFeedback-Filtered-Instruction), respuestas generadas por el profesor Qwen3.5-27B-FP8 filtradas por un verificador automatico, y ejemplos de tool calling y system prompts largos. Sobre esas respuestas se aplico logit distillation desde las distribuciones top-k del profesor. La segunda etapa consistio en aprendizaje por refuerzo con GRPO y destilacion on-policy, partiendo del checkpoint anterior. La model card se interrumpe en la descripcion de esta segunda etapa, por lo que los detalles completos del proceso de RL no estan disponibles.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y arabe.
- Razonamiento multi-paso orientado a agentes: planificacion, comprobacion de restricciones, ejecucion y confirmacion dentro de un mismo flujo.
- Tool calling y function calling con el formato nativo de Qwen3.5 (parser `qwen3_coder` en vLLM).
- Seguimiento estricto de reglas embebidas en system prompts largos (200-3.300 tokens).
- Generacion de codigo Python funcional, validado con tests unitarios ocultos.
- Razonamiento matematico con modo thinking activado (`enable_thinking=True`).
- Procesamiento de entradas imagen-texto heredado de la arquitectura Qwen3.5.
- Capacidades multilingues limitadas a ingles y arabe.

## Casos de uso

- Atencion al cliente con reservas: el modelo gestiona flujos completos de busqueda, comprobacion de restricciones, reserva y confirmacion con herramientas simuladas, logrando un 83,0% de exito en ingles y 87,5% en arabe en el benchmark interno de reservas. Es adecuado para asistentes transaccionales donde cada paso debe validarse.
- Agentes de reserva de citas en dominios no vistos: con un 55,0% de exito en tareas de citas medicas nunca vistas en entrenamiento (frente al 9,5% del base), sirve para prototipar agentes que deban generalizar a nuevos dominios con herramientas similares.
- Automatizacion de soporte con politicas complejas: al seguir reglas enterradas en system prompts de hasta 3.300 tokens con un 92,3% de acierto en ingles y 91,0% en arabe, encaja en escenarios donde las politicas de negocio son largas y cambian con frecuencia.
- Integracion en pipelines de CI/CD para generacion de codigo: el 93,7% en el test de Python dificil con tests unitarios ocultos lo hace util para autocompletar funciones, generar tests o revisar parches en repositorios, siempre con validacion posterior.
- Asistentes en arabe para mercados regionales: las mejoras en ArabicMMLU (43,4 frente a 38,8 del base) y MMMLU arabe (33,0 frente a 25,7) lo posicionan para herramientas de productividad y atencion en arabe donde el base se queda corto.
- Orquestacion de herramientas en entornos con recursos limitados: con menos de 1.000 millones de parametros puede desplegarse en una sola GPU consumer y servir como capa de enrutamiento de tool calls antes de escalar a modelos mayores.
- Extraccion y formateo de datos estructurados: el entrenamiento incluye tareas de JSON e instrucciones estrictas, por lo que puede usarse para transformar texto libre en JSON validado en flujos de ingestion.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados con vLLM, decodificacion greedy y thinking desactivado salvo indicacion contraria.

| Benchmark | Qwen3.5-0.8B (base) | Ninja | Qwen3.5-27B-FP8 (profesor) |
|---|---|---|---|
| Reservas agente, ingles | 12,5 | 83,0 | 90,5 |
| Reservas agente, arabe | 9,5 | 87,5 | 96,0 |
| Reservas agente, dominio no visto | 9,5 | 55,0 | 95,0 |
| IFEval (prompt strict) | 52,7 | 51,0 | 88,7 |
| MMLU-Redux | 51,7 | 53,8 | 88,2 |
| ArabicMMLU | 38,8 | 43,4 | 70,9 |
| MMMLU (arabe) | 25,7 | 33,0 | 71,1 |
| MMLU-Pro | 32,7 | 27,4 | 79,8 |
| GSM8K | 50,2 | 42,3 | 96,6 |
| MATH-500 | 38,2 | 35,0 | 87,4 |
| Media de 14 areas internas (thinking off) | 45,3 | 82,3 | 89,0 |
| Python dificil (tests ocultos) | 0,3 | 93,7 | 72,3 |
| Reglas de system prompt (EN / AR) | 49,0 / 41,7 | 92,3 / 91,0 | 96,3 / 94,0 |
| BFCL non-live | 48,0 | 72,3 | no disponible |
| Instrucciones dificiles, thinking on | no disponible | 12,3 | no disponible |

Notas: los resultados del profesor marcados con daga en la model card se obtuvieron sobre una submuestra. Las suites internas de 14 areas proceden parcialmente de los mismos generadores que los datos de entrenamiento (semillas disjuntas), por lo que deben tratarse como in-distribution.

## Requisitos de hardware

- VRAM estimada: con 873 millones de parametros en fp16 el modelo ocupa aproximadamente 1,8 GB de pesos; en bf16 similar. La cache KV para 32.768 tokens anade varios GB segun configuracion.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado; A100, H100 o L40S para servicio concurrente con contexto completo.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, especialmente con cuantizacion.
- Opciones de despliegue: vLLM recomendado (con `--enable-auto-tool-choice --tool-call-parser qwen3_coder`), transformers con `AutoModelForImageTextToText` y `AutoProcessor`; no se confirma soporte explicito de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponible; el autor no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Reservas EN/AR | ArabicMMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ninja | 873 M | 32.768 | 83,0 / 87,5 | 43,4 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible | 12,5 / 9,5 | 38,8 | Apache 2.0 | Hugging Face |
| Qwen3.5-27B-FP8 (profesor) | 27 B | no disponible | 90,5 / 96,0 | 70,9 | no disponible | Hugging Face |

La comparativa se limita a los modelos evaluados por el autor; no se dispone de datos de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El fine-tune pierde rendimiento frente al base en GSM8K (42,3 frente a 50,2), MMLU-Pro (27,4 frente a 32,7), MATH-500 (35,0 frente a 38,2) e IFEval (51,0 frente a 52,7) en modo sin thinking; si esos benchmarks son criticos, conviene comparar con el base.
- El modo thinking rinde mal en instrucciones dificiles (12,3), por lo que debe activarse solo para matematicas y desactivarse para tool use y formato estricto.
- Los resultados de las suites internas de 14 areas son parcialmente in-distribution (mismos generadores que el entrenamiento con semillas disjuntas), por lo que sobreestiman el rendimiento real.
- El modelo solo soporta ingles y arabe; no hay datos de otros idiomas.
- Riesgo de alucinacion no cuantificado por el autor; al ser un modelo sub-1B, la fiabilidad en conocimiento factual es limitada.
- Sesgos conocidos: no documentados en la model card.
- La descripcion del entrenamiento se interrumpe en la etapa de RL, por lo que no se detalla la configuracion completa de GRPO ni la composicion final del dataset.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-0.8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BoghdadyJR/ninja
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3.5-27B-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
