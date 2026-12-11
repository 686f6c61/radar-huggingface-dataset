# jerymy-k/qwen2.5-1.5b-ecommerce-support-lora

## Resumen

El modelo `jerymy-k/qwen2.5-1.5b-ecommerce-support-lora` es un adaptador LoRA sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por el usuario jerymy-k, que especializa un modelo conversacional de proposito general en la atencion al cliente para tiendas en linea. Cubre dominios concretos como pedidos, pagos, reembolsos, entregas y gestion de cuentas, y esta pensado para integrarse en flujos de soporte automatizado donde se requiere un tono controlado y respuestas ajustadas a plantillas de negocio.

El adaptador se entrena sobre el dataset Bitext Customer Support (26.872 pares, 27 intenciones), con un subconjunto estratificado de 6.000 conversaciones de entrenamiento y 800 de validacion. La propuesta es relevante porque demuestra que un modelo pequeno de 1.5 mil millones de parametros, mediante un adaptador de tan solo 4,4 millones de parametros entrenables (0,28% del total), puede mejorar drasticamente metricas de similitud y reducir la invencion de hechos en un dominio vertical concreto.

La arquitectura subyacente es un transformer decoder-only de Qwen2.5 con 1.5B parametros, y el adaptador se distribuye como pesos PEFT en formato safetensors. La licencia es Apache 2.0 y el idioma declarado es exclusivamente ingles. El modelo esta pensado para despliegues ligeros, incluso en GPU de consumo, y su uso principal es la generacion de respuestas de soporte con placeholders que un backend debe completar con datos reales de la empresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 1.5B (modelo base) + 4,4M entrenables en el adaptador (0,28%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar. El entrenamiento utiliza LoRA con rango r=16, alpha=32 y dropout 0,05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, lo que resulta en 4,4 millones de parametros entrenables. La funcion objetivo es supervised fine-tuning con TRL `SFTTrainer`, calculando la perdida unicamente sobre la respuesta del asistente, con learning rate 2e-4, scheduler coseno, batch efectivo de 16, precision bf16, longitud maxima de 512 tokens y hasta 10 epocas con early stopping (mejor epoca: 5). El entrenamiento se realizo en una sola RTX 5080 en 26 minutos.

Los datos provienen del Bitext Customer Support LLM Chatbot Training Dataset, con 26.872 pares y 27 intenciones, dividido 80/10/10 agrupado por instruccion. Se utilizo un subconjunto estratificado de 6.000 conversaciones de entrenamiento y 800 de validacion. No se menciona el uso de RLHF ni DPO; el proceso es exclusivamente SFT supervisado sobre respuestas de referencia. La innovacion principal no es arquitectonica sino de eficiencia: un adaptador minimo que transforma el estilo y el dominio de un modelo pequeno con un coste de entrenamiento muy bajo.

## Capacidades

- Generacion de texto conversacional especializado en soporte al cliente de comercio electronico.
- Cobertura de intenciones de pedidos, pagos, reembolsos, entregas y gestion de cuentas.
- Respuestas ajustadas a plantillas del dataset Bitext, con placeholders como `{{Order Number}}` o `{{Customer Support Phone Number}}`.
- Reduccion de invencion de hechos: 0% de respuestas con hechos inventados en la evaluacion de 200 conversaciones de test, frente al 6% del modelo base.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Atencion al cliente automatizada en tiendas en linea: el adaptador genera respuestas de soporte para consultas sobre pedidos, pagos y reembolsos siguiendo el estilo del dataset Bitext, con placeholders que el backend sustituye por datos reales del cliente.
- Clasificacion y respuesta a intenciones de soporte: al estar entrenado sobre 27 intenciones del dataset Bitext, puede utilizarse para enrutar o responder consultas frecuentes en un chatbot de primer nivel.
- Generacion de borradores para agentes humanos: el modelo produce respuestas base que un agente de soporte revisa y completa con datos de la empresa, reduciendo el tiempo de redaccion.
- Prototipado rapido de asistentes verticales: al ser un adaptador LoRA de 4,4M parametros sobre un modelo de 1.5B, permite iterar y desplegar en hardware modesto para validar flujos de soporte antes de invertir en modelos mayores.
- Sistemas de FAQ dinamicas: el modelo puede generar respuestas a preguntas frecuentes sobre envios, devoluciones y metodos de pago, manteniendo un tono consistente y evitando inventar politicas.
- Educacion y formacion de equipos de soporte: las respuestas generadas sirven como ejemplos de referencia de como estructurar contestaciones sobre procedimientos de comercio electronico.
- Despliegue en entornos con recursos limitados: al requerir solo el modelo base de 1.5B mas el adaptador, puede ejecutarse en GPU de consumo o en CPU con cuantizacion del modelo base, adecuado para demos y pruebas internas.

## Benchmarks y rendimiento

Evaluacion sobre 200 conversaciones de test, comparando el modelo base con el adaptador:

| Metrica | Modelo base | Adaptador |
|---|---:|---:|
| BLEU | 7,7 | 30,3 |
| ROUGE-L | 21,1 | 39,8 |
| BERTScore-F1 | 20,8 | 49,3 |
| Respuestas con hechos inventados | 6% | 0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en bf16 requiere aproximadamente 3 GB; en cuantizacion de 8 bits alrededor de 1,5-2 GB; en 4 bits alrededor de 1 GB. El adaptador anade unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16, como RTX 3060, RTX 4060, RTX 4090; para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo con 4 GB o mas.
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte de adaptadores LoRA), llama.cpp u Ollama tras fusionar el adaptador y convertir a GGUF, TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento se realizo en una RTX 5080 en 26 minutos, lo que sugiere un coste de inferencia bajo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-ecommerce-support-lora | 1.5B + 4,4M adaptador | no disponible | Soporte e-commerce (LoRA) | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | no disponible | Conversacional general | apache-2.0 | Hugging Face |
| Adaptadores de soporte al cliente sobre modelos pequenos | variable | variable | Soporte generico | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las respuestas siguen de cerca la plantilla del dataset Bitext e incluyen placeholders como `{{Order Number}}` o `{{Customer Support Phone Number}}`, que un backend real debe sustituir por datos de la empresa.
- El modelo puede describir procedimientos genericos que no coinciden con el sistema real de una empresa concreta.
- Idioma limitado al ingles; no se declara soporte multilingue.
- Riesgo de alucinacion reducido en la evaluacion (0% de hechos inventados), pero no eliminado en escenarios fuera de la distribucion del dataset de entrenamiento.
- No se documentan sesgos conocidos en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct debe verificarse por separado.
- No se documenta soporte de tool calling ni de agentes, por lo que su integracion en pipelines que requieran acciones verificables debe implementarse externamente.
- Al ser un adaptador con 0 descargas y 0 likes, no existe validacion comunitaria independiente de su rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jerymy-k/qwen2.5-1.5b-ecommerce-support-lora
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/jerymy-k/ecommerce-support-ai
- Repositorio GitHub (codigo, notebooks y evaluacion): https://github.com/jerymy-k/E-Commerce-Support-AI
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset Bitext Customer Support: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
