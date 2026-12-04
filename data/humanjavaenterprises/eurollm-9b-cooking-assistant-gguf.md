# HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant-GGUF

## Resumen

EuroLLM-9B Cooking Assistant (GGUF) es una cuantización en formato GGUF de un ajuste fino del modelo EuroLLM-9B-Instruct, desarrollado por Humanjava Enterprises sobre la base del modelo europeo del consorcio UTTER. Resuelve un problema muy concreto: asistir en tareas culinarias multilingües (escalado de recetas, preguntas sobre ingredientes, técnicas y seguridad alimentaria) leyendo la receta que el usuario proporciona, en lugar de memorizarla. Su relevancia radica en dos aspectos: por un lado, su linaje auditable, ya que todos los modelos que intervinieron en el entrenamiento y la evaluación son de pesos abiertos de laboratorios europeos (EuroLLM, Apertus, Mistral); por otro, su diseño explícito para la abstención cuando falta la receta.

El modelo tiene 9.152.319.488 parámetros (aproximadamente 9,15 mil millones) y se distribuye en cuantizaciones Q4_K_M, Q6_K, Q8_0 y BF16, lo que permite ejecutarlo en GPUs de consumo desde 8 GB de VRAM. Soporta ocho idiomas europeos (inglés, alemán, español, francés, italiano, neerlandés, portugués, polaco y sueco) y emplea una plantilla de chat ChatML sin modo de razonamiento.

Es importante señalar que se trata de un ajuste fino no oficial, no respaldado por el proyecto EuroLLM ni por el consorcio UTTER, y que en preguntas generales de cocina rinde por debajo del modelo base del que parte (54,9 % frente a 64,6 %). Está pensado para un flujo de trabajo concreto: ajuste fino para el comportamiento, recuperación para los hechos y herramientas para los números.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de EuroLLM-9B-Instruct) |
| Parametros totales | 9.152.319.488 (aproximadamente 9,15 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (5,6 GB), Q6_K (7,5 GB), Q8_0 (9,7 GB), BF16 (18,3 GB); imatrix de 12 MB |
| Idiomas soportados | en, de, es, fr, it, nl, pt, pl, sv |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); safetensors en el repo base sin cuantizar |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (con pares de preferencia, según se deduce de la mención a "preference pairs" en la revisión humana pendiente) sobre EuroLLM-9B-Instruct, un transformer decoder-only de aproximadamente 9,15 mil millones de parámetros. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card menciona etiquetas de entrenamiento y pares de preferencia, lo que sugiere un proceso de ajuste con datos anotados, pero sin detallar el algoritmo.

La innovación técnica destacable no está en la arquitectura, sino en el diseño del linaje y la evaluación: todos los modelos que escribieron, etiquetaron, filtraron o votaron en el entrenamiento y la evaluación son de pesos abiertos de laboratorios europeos (EuroLLM del consorcio UTTER, Apertus de la Swiss AI Initiative, Mistral-Small y Magistral-Small de Mistral AI), y un panel independiente externo a esa cadena verifica las cifras. Las cuantizaciones Q4_K_M y Q6_K se construyeron con una importance matrix calculada sobre conversaciones de entrenamiento en formato chat, ninguna de las cuales forma parte del conjunto de evaluación. Cada archivo GGUF incorpora la plantilla de chat y el system prompt por defecto.

## Capacidades

- Generación de texto conversacional multilingüe en ocho idiomas europeos, respondiendo en el idioma en que se formula la pregunta.
- Lectura y comprensión de recetas proporcionadas en el turno del usuario: responde a partir del texto entregado, no de memoria.
- Escalado de recetas: aritmética de cantidades, recuentos impares de huevos, instrucciones del tipo "sal al gusto" y advertencias sobre tamaño de sartén y tiempos de cocción, entrenados específicamente.
- Abstención ante recetas ausentes: cuando no dispone de la receta, normalmente la solicita o responde con una cantidad claramente hipotética (por ejemplo, "si tu receta pide 1 taza, usa 3 tazas"), aunque todavía inventa detalles en el 11,4 % de esas preguntas.
- Respuesta a preguntas generales de cocina (ingredientes, técnicas, seguridad alimentaria), con rendimiento inferior al modelo base.
- Sin soporte de tool calling ni function calling documentado en la información disponible.
- Sin modo de razonamiento (no hay etiquetas think) ni capacidades de visión o audio.
- Plantilla de chat ChatML con system prompt entrenado y system prompt por defecto que incluye la identidad del modelo.

## Casos de uso

- Asistente de cocina integrado en una aplicación de recetas: la app recupera la receta de su base de datos y la inserta en el turno del usuario; el modelo la lee y responde preguntas sobre ella en el idioma del usuario. Adecuado porque su diseño está optimizado para responder a partir de texto proporcionado (83,8 % de acierto con receta mostrada).
- Escalado de raciones para catering o cocina doméstica: el modelo ajusta cantidades, gestiona huevos impares y añade advertencias sobre tamaño de molde y tiempo de cocción, tareas entrenadas de forma específica.
- Atención al cliente de una marca de alimentación o supermercado en línea: conversaciones multi-turno sobre ingredientes, sustituciones y seguridad alimentaria en ocho idiomas europeos, con abstención cuando falta información.
- Asistente de seguridad alimentaria en aplicaciones de salud o nutrición: responde sobre conservación, temperaturas y compatibilidad de ingredientes, con la cautela de que conviene validar las respuestas críticas con fuentes oficiales.
- Despliegue local en dispositivos con GPU de consumo: con Q4_K_M cabe en 8 GB de VRAM, lo que permite ejecutarlo en un portátil o en un equipo de cocina conectado sin depender de la nube.
- Generación de variantes y sustituciones de ingredientes a partir de una receta dada: el modelo propone alternativas manteniendo las proporciones, útil en planificadores de menús o apps de dieta.
- Evaluación de la calidad de respuestas culinarias en pipelines de investigación: el conjunto de evaluación de 682 preguntas y el diseño de paneles de votación sirven como referencia para comparar ajustes finos en el dominio culinario.

## Benchmarks y rendimiento

Los resultados publicados se refieren a un conjunto fijo de 682 preguntas culinarias retenidas, con dos paneles de evaluación (panel de votación europeo y panel independiente):

| Metrica | Resultado (panel europeo) | Resultado (panel independiente) |
|---|---|---|
| Correcto con receta mostrada | 83,8 % | 83,8 % |
| Inventa detalles sin receta | 11,4 % | 14,3 % |
| Preguntas generales de cocina | 54,9 % | no disponible |

Comparación con el modelo base en preguntas generales de cocina: 54,9 % frente a 64,6 % de EuroLLM-9B-Instruct. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,6 GB con Q4_K_M, 7,5 GB con Q6_K, 9,7 GB con Q8_0 y 18,3 GB con BF16.
- GPU recomendadas: cualquier GPU con 8 GB o más para Q4_K_M; 10 GB o más para Q6_K; 12 GB o más para Q8_0; 24 GB o más para BF16.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 8 GB (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070) y con Q6_K en tarjetas de 10 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...:Q4_K_M` o `vveerrgg/eurollm-9b-cooking-assistant:q6_k`), LM Studio; los pesos completos en safetensors permiten usar Transformers y vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento culinario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EuroLLM-9B Cooking Assistant (este) | 9,15 mil millones | no disponible | 83,8 % con receta; 54,9 % general | apache-2.0 | GGUF y safetensors en HF |
| EuroLLM-9B-Instruct (base) | 9,15 mil millones | no disponible | 64,6 % general | no disponible en la informacion | HF (proyecto UTTER) |
| Qwen3-8B Cooking Assistant | aproximadamente 8 mil millones | no disponible | no disponible | no disponible en la informacion | GGUF en HF (misma familia) |
| GLM-4-9B Cooking Assistant | aproximadamente 9 mil millones | no disponible | no disponible | no disponible en la informacion | GGUF en HF (misma familia) |
| Olmo-3-7B Cooking Assistant | aproximadamente 7 mil millones | no disponible | no disponible | no disponible en la informacion | GGUF en HF (misma familia) |

## Limitaciones y advertencias

- En preguntas generales de cocina rinde por debajo del modelo base del que parte (54,9 % frente a 64,6 %), por lo que no es adecuado como asistente culinario general sin receta.
- Inventa detalles en el 11,4 % de las preguntas que requieren una receta no proporcionada (14,3 % según el panel independiente); la abstención no es perfecta.
- No memoriza recetas: requiere que la aplicación recupere y entregue la receta en el turno del usuario.
- La revisión humana de las etiquetas de entrenamiento está pendiente; se prevé una revisión de 100 elementos (50 respuestas aceptadas y 50 pares de preferencia) cuyos resultados se añadirán a la model card.
- Es un ajuste fino no oficial, no realizado ni respaldado por el proyecto EuroLLM ni por el consorcio UTTER.
- La información disponible no detalla sesgos conocidos, datos de contexto máximo ni restricciones adicionales de la licencia apache-2.0 para uso comercial.
- Los datos de evaluación proceden de un conjunto fijo de 682 preguntas; no hay benchmarks estándar publicados que permitan comparaciones amplias con otros modelos.
- No dispone de modo de razonamiento ni de soporte documentado de tool calling, lo que limita su uso en pipelines de agentes complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant-GGUF
- Modelo base sin cuantizar: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant
- Ollama: https://ollama.com/vveerrgg/eurollm-9b-cooking-assistant
- Guía en GitHub: https://github.com/HumanjavaEnterprises/qwen3-8b-cooking-assistant/tree/main/eurollm-9b
- Hermano Qwen3-8B: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant-GGUF
- Hermano GLM-4-9B: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant-GGUF
- Hermano Olmo-3-7B: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
