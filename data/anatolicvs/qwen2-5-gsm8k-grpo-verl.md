# anatolicvs/qwen2.5-gsm8k-grpo-verl

## Resumen

`anatolicvs/qwen2.5-gsm8k-grpo-verl` es un ajuste fino por refuerzo del modelo Qwen2.5-1.5B-Instruct publicado por el usuario anatolicvs en Hugging Face. Se trata de un experimento de posentrenamiento con GRPO (Group Relative Policy Optimization) sobre las 7.473 preguntas de entrenamiento del conjunto GSM8K, ejecutado con la librería verl. El resultado es un checkpoint fusionado de aproximadamente 1.543 millones de parámetros, con licencia Apache-2.0 y pesos en formato safetensors.

El interés del modelo no radica en una arquitectura novedosa, sino en su valor como referencia reproducible: documenta el pipeline completo (código, configuración de Slurm, número de job, versión de verl) para aplicar RL a un modelo instruct de 1.5B y medir tanto la precisión matemática como la eficiencia del proceso de entrenamiento. Es relevante ahora porque las técnicas de RL ligero sobre modelos pequeños permiten mejorar razonamiento aritmético sin acceso a clústeres masivos, y este checkpoint sirve como caso práctico verificable.

Al ser un modelo de 1.5B parámetros, cabe en GPU de consumo y puede desplegarse con transformers o con servidores compatibles con text-generation-inference, lo que facilita su evaluación inmediata por parte de desarrolladores e investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con posentrenamiento GRPO |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tambien tokenizer.json, chat_template.jinja, config.json) |

## Arquitectura y entrenamiento

La base es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5. Sobre él se aplicó GRPO mediante verl (commit `da2978e`), generando 8 respuestas por pregunta sobre las 7.473 preguntas de entrenamiento de GSM8K. La función de recompensa es basada en reglas, y la pérdida combina PPO clip loss con una pérdida KL respecto al modelo de partida para evitar deriva excesiva. El proceso es un RL ligero: no se reentrena desde cero, sino que se optimiza la política del modelo instruct preexistente.

Los artefactos publicados incluyen el checkpoint fusionado, plantilla de chat, configuración de generación y el archivo `SOURCE_STEP` que identifica el paso de entrenamiento del que provienen los pesos. El modelo card no detalla número de tokens vistos, tamaño de lote ni hiperparámetros concretos más allá de las 8 respuestas por pregunta y el job Slurm 26185145. Tampoco se indica el uso de SFT adicional, DPO ni RLHF alternativo.

## Capacidades

- Generacion de texto conversacional y de razonamiento aritmetico, heredada de la base Qwen2.5-1.5B-Instruct y reforzada con GRPO sobre problemas de matematicas escolares.
- Razonamiento paso a paso en problemas de aritmetica de primaria (estilo GSM8K).
- Soporte de plantilla de chat (chat_template.jinja), adecuada para conversaciones multi-turno.
- Compatible con endpoints de text-generation-inference, segun los tags del Hub.
- Capacidades de tool calling y function calling: no disponibles en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso general: no disponibles en la informacion proporcionada; el RL se ha orientado especificamente a GSM8K.
- Capacidades multilingues: no disponibles; el modelo card no declara idiomas.
- Capacidades de vision, audio o modo thinking explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de RL post-entrenamiento: el checkpoint sirve como referencia reproducible para comparar la ganancia en precision sobre GSM8K frente al Qwen2.5-1.5B-Instruct original, reutilizando el pipeline verl documentado.
- Investigacion sobre recompensas basadas en reglas: permite estudiar cómo el reward rule-based y la pérdida KL afectan al comportamiento del modelo en aritmética elemental.
- Prototipado de tutores de matemáticas escolares: el modelo puede generar explicaciones paso a paso en problemas de primaria, con la ventaja de caber en una GPU de consumo.
- Pruebas de ingeniería de sistemas de entrenamiento: el modelo card documenta los tiempos por paso y la reanudación tras fallos, útil como benchmark de infraestructura.
- Generacion de datos sinteticos de problemas aritmeticos: el modelo puede utilizarse como generador de soluciones paso a paso para ampliar conjuntos de entrenamiento matemático.
- Evaluacion comparativa con la variante gdpo del mismo autor (`anatolicvs/qwen2.5-1.5b-gsm8k-grpo-gdpo`), para analizar el efecto de distintas configuraciones GRPO sobre un modelo base común.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card describe la metodología (GRPO sobre GSM8K con verl, 8 respuestas por pregunta, recompensa basada en reglas) pero no incluye una tabla de precisión en test ni comparación numérica con modelos alternativos.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 3.1 GB solo de pesos; con activaciones y KV cache, la cifra práctica se sitúa alrededor de 4-6 GB según la arquitectura Qwen2.5-1.5B.
- Cuantización: no se ha publicado información sobre versiones GGUF o cuantizadas; el repo solo contiene safetensors. Sería necesario cuantizar por cuenta propia para uso en VRAM reducida.
- GPU recomendadas: cualquier GPU con al menos 6 GB en fp16 (RTX 3060, RTX 4070, etc.). Para entrenamiento GRPO se requieren GPU de datacenter (el modelo card menciona un Slurm job, típico de A100 o H100 en clústeres, pero no se detalla el hardware exacto).
- Despliegue: compatible con transformers, text-generation-inference (endpoints_compatible en el Hub), y técnicamente convertible a llama.cpp/Ollama mediante cuantización GGUF, aunque no se distribuye en ese formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; el model card menciona que el pipeline mide la velocidad por paso, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anatolicvs/qwen2.5-gsm8k-grpo-verl | ~1.5B | no disponible | no publicado | Apache-2.0 | Hugging Face y Kaggle |
| Qwen/Qwen2.5-1.5B-Instruct (base) | ~1.5B | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| anatolicvs/qwen2.5-1.5b-gsm8k-grpo-gdpo | ~1.5B (según origen) | no disponible | no publicado | Apache-2.0 (asumida por origen) | Hugging Face |
| Modelos aritméticos específicos de similar tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita a la familia indicada en el propio model card; no se dispone de datos numéricos de rendimiento para establecer una tabla cuantitativa.

## Limitaciones y advertencias

- Sesgos: heredados de Qwen2.5-1.5B-Instruct; no se documenta análisis de sesgos tras el ajuste GRPO.
- Riesgo de alucinación: el modelo está especializado en aritmética escolar; fuera de ese dominio puede responder con seguridad aparente pero sin garantías. No hay evaluación de generalización publicada.
- Limitaciones de contexto e idioma: no se documentan ni la ventana de contexto efectiva ni los idiomas soportados tras el ajuste; el entrenamiento GRPO se realizó solo sobre GSM8K (inglés, aritmética elemental).
- Sobreajuste al dominio: 8 muestras por pregunta sobre 7.473 preguntas de GSM8K puede provocar especialización excesiva y degradar otras capacidades del instruct base; no se proporcionan pruebas de regresión.
- Licencia: Apache-2.0 en el modelo y sus insumos (Qwen2.5-1.5B-Instruct, verl), mientras que openai/gsm8k es MIT; el uso comercial está permitido, pero conviene revisar las obligaciones de atribución de cada licencia.
- Reproducibilidad: se documentan el commit de verl, el job Slurm y el paso del checkpoint (`SOURCE_STEP`), pero faltan hiperparámetros completos (tasa de aprendizaje, KL coef, número de épocas), lo que limita la reproducción exacta.
- Madurez: el modelo tiene 150 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación, no un modelo validado para producción.

## Enlaces

- Modelo en Hugging Face: <https://huggingface.co/anatolicvs/qwen2.5-gsm8k-grpo-verl>
- Código de entrenamiento (verl): <https://github.com/anatolicvs/intelligentmachinevision/tree/main/reinforcement_learning/verl>
- Modelo base: <https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct>
- Dataset GSM8K: <https://huggingface.co/datasets/openai/gsm8k>
- Librería verl: <https://github.com/verl-project/verl>
- Réplica en Kaggle: <https://www.kaggle.com/models/aytacozkan/qwen2-5-gsm8k-grpo-verl>
- Variante gdpo comparable: <https://huggingface.co/anatolicvs/qwen2.5-1.5b-gsm8k-grpo-gdpo>
