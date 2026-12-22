# legeriergeek/trime-3.38

## Resumen

trime-3.38 es un modelo de lenguaje de 99,6 millones de parámetros desarrollado por el usuario de Hugging Face legeriergeek, presentado como la variante con ajuste supervisado (SFT) de su modelo base trime-3.00. Se trata de un transformer decoder-only de escala muy reducida, entrenado desde cero sobre 3,2 mil millones de tokens y afinado posteriormente con 310 millones de tokens procedentes de un subconjunto curado de SmolTalk. Su tokenizador maneja 32.000 tokens y la ventana de contexto es de 2.048 tokens.

El modelo resuelve el problema clásico de los modelos base pequeños: continuar texto en lugar de responder instrucciones. El SFT le enseña a contestar de forma dirigida y concisa, manteniendo intacto el conocimiento adquirido durante el preentrenamiento. Su relevancia radica en el coste extremo de entrenamiento (aproximadamente 3 dólares en total, 0,38 dólares para el SFT) y en el hecho de que fue entrenado, evaluado y documentado por un agente de código autónomo (Nexus Auto sobre OpenCode), lo que lo convierte en un caso singular de ingeniería automatizada.

El formato de chat es un dialecto ChatML en texto plano, ya que el tokenizador solo dispone de `<|endoftext|>` como token especial. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia nanolm) |
| Parametros totales | 99.637.888 (99,6M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion GGUF no publicada) |
| Idiomas soportados | Ingles (segun tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tokenizador | 32.000 tokens; unico token especial `<|endoftext|>` |
| Tamano del repositorio | 0,4 GB |
| Formato de chat | ChatML en texto plano (`<|im_start|>` / `<|im_end|>`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 99,6 millones de parámetros, perteneciente a la familia nanolm. Fue preentrenado desde cero sobre 3,2 mil millones de tokens. Sobre esa base se aplicó un ajuste supervisado (SFT) con 310 millones de tokens extraídos de un subconjunto curado de SmolTalk, que incluye chat general, restricciones, reescritura, resumen, código self-instruct, matemáticas simples y conversaciones con system prompt, además de un pequeño conjunto repetido de "identidad" para que el modelo pueda responder preguntas sobre su propio origen.

El entrenamiento SFT utilizó pérdida únicamente sobre los tokens del asistente (preguntas y system prompts enmascarados), optimizador AdamW con tasa de aprendizaje 2e-4, decaimiento coseno y 2.339 pasos, completados en 119 minutos sobre una RTX 3080 alquilada. Se realizó además un pulido de identidad de 120 pasos (6 minutos) para corregir la atribución de autoría. No se menciona uso de RLHF ni DPO. La innovación destacable no es arquitectónica sino de proceso: el pipeline completo fue escrito y ejecutado por un agente de código autónomo.

## Capacidades

- Generación de texto conversacional con formato ChatML en texto plano.
- Seguimiento de instrucciones básico: el SFT le permite responder en lugar de continuar el prompt.
- Tareas de reescritura, resumen y restricciones simples, heredadas del subconjunto de SmolTalk.
- Generación de código self-instruct y matemáticas simples a nivel introductorio.
- Conversaciones con system prompt.
- Capacidad de responder preguntas sobre su propia identidad y procedencia (tras el pulido de identidad).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los tags.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado educativo de pipelines de entrenamiento: el modelo sirve como ejemplo reproducible de preentrenamiento más SFT a coste mínimo (unos 3 dólares), útil para aprender el flujo completo con un transformer real.
- Experimentación con agentes de código autónomos: permite estudiar cómo un agente puede escribir, ejecutar y documentar un pipeline de entrenamiento de principio a fin.
- Evaluación de metodologías de SFT: su comparativa base frente a SFT (mismo conocimiento, distinto comportamiento) lo convierte en un banco de pruebas controlado para medir el efecto del ajuste supervisado sin cambiar el cuerpo del modelo.
- Chatbot de demostración en entornos con recursos mínimos: con 99,6M de parámetros y pesos de 0,4 GB, cabe en cualquier GPU consumer e incluso en CPU para pruebas de integración.
- Benchmarking de harnesses de evaluación: útil para validar la configuración de lm-eval, IFEval, IFBench o Multi-IF en modelos pequeños antes de escalar a modelos mayores.
- Generación de texto breve con restricciones de formato: tareas de resumen o reescritura de fragmentos cortos dentro de la ventana de 2.048 tokens, en aplicaciones donde el coste por inferencia debe ser prácticamente nulo.
- Investigación sobre formatos de chat sin tokens especiales: caso de estudio de un dialecto ChatML implementado con marcadores en texto plano.

## Benchmarks y rendimiento

Resultados de loglikelihood (500 ejemplos por tarea, `acc_norm`, formato lm-eval):

| Tarea | Base trime-3.00 | trime-3.38 | Delta |
|---|---:|---:|---:|
| HellaSwag | 30,2 | 29,8 | -0,4 |
| ARC-Easy | 45,2 | 46,2 | +1,0 |
| PIQA | 61,6 | 62,4 | +0,8 |
| Media (3 tareas) | 45,7 | 46,1 | +0,5 |

Pérdida de validación supervisada: 1,6486.

Benchmarks de seguimiento de instrucciones (decodificación greedy, temperatura 0, `max_new_tokens=700`; métrica principal: IFEval prompt-strict, IFBench prompt-loose, Multi-IF media por turno strict):

| Modelo | Parametros | IFEval | IFBench | Multi-IF |
|---|---:|---:|---:|---:|
| trime-3.38 | 99,6M | 17,0 | 11,3 | 13,9* |
| KLM 1.6 | 99M | 66,9 | 25,0 | 63,2 |
| LFM2.5-230M | 230M | 66,0 | 42,0 | 60,4 |
| Granite 4.0-H-350M | 350M | 55,1 | 20,7 | 41,7 |
| Qwen3.5-0.8B | 0,8B | 52,1 | 21,0 | no disponible |
| SmolLM2-1.7B | 1,7B | 48,8 | 20,0 | 43,3 |

\* La evaluación Multi-IF de trime cubre 60 de los 909 diálogos en inglés; el desglose por turno es 25,0 / 11,7 / 5,0 (strict). El modelo satisface el 28,8 % de las restricciones individuales de IFEval pero solo el 17,0 % de los prompts completos, que apilan unas dos restricciones cada uno.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en fp16 (99,6M de parámetros) más overhead de activaciones y contexto; menos de 1 GB en la práctica.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el propio entrenamiento se realizó en una RTX 3080. También funciona en CPU para pruebas.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4090, e incluso iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería declarada, con `custom_code`), y previsiblemente llama.cpp u Ollama si se convierte a GGUF, aunque no se publican pesos GGUF oficiales.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, la inferencia en GPU consumer debería ser de milisegundos por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| trime-3.38 | 99,6M | 2.048 | 17,0 | Apache 2.0 | Hugging Face |
| KLM 1.6 | 99M | no disponible | 66,9 | no disponible | Hugging Face |
| LFM2.5-230M | 230M | no disponible | 66,0 | no disponible | Hugging Face |
| Granite 4.0-H-350M | 350M | no disponible | 55,1 | no disponible | Hugging Face |
| Qwen3.5-0.8B | 0,8B | no disponible | 52,1 | no disponible | Hugging Face |
| SmolLM2-1.7B | 1,7B | no disponible | 48,8 | no disponible | Hugging Face |

El modelo compite en la categoría de menos de 100M de parámetros, donde KLM 1.6 es el rival directo en tamaño y lo supera ampliamente en seguimiento de instrucciones. Frente a modelos de 230M a 1,7B, trime-3.38 queda muy por detrás en IFEval, IFBench y Multi-IF, lo que es coherente con su escala y con un presupuesto de entrenamiento de 3,2B de tokens.

## Limitaciones y advertencias

- Conocimiento muy limitado: solo 3,2B de tokens de preentrenamiento; el SFT no añade hechos nuevos, únicamente comportamiento.
- Alto riesgo de alucinación: el modelo responde con seguridad incluso cuando está equivocado, según advierte la propia model card.
- Seguimiento de instrucciones débil: 17,0 en IFEval frente a 66,9 de un modelo del mismo tamaño; falla especialmente cuando se apilan varias restricciones en un mismo prompt.
- Contexto corto: 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idioma: solo inglés según los tags; no se declara soporte multilingüe.
- Formato de chat no estándar: ChatML en texto plano sin tokens especiales dedicados, lo que exige que el cliente formatee correctamente los marcadores.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para producción en tareas que requieran fiabilidad factual o seguimiento estricto de instrucciones.
- Entrenado por un agente autónomo: la model card atribuye la ingeniería al agente y la financiación a legeriergeek; conviene tener en cuenta la ausencia de revisión humana detallada del pipeline.
- Sin datos publicados sobre cuantización, latencia, throughput ni evaluación en casos de uso reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/legeriergeek/trime-3.38
- Modelo base trime-3.00: https://huggingface.co/legeriergeek/trime-3.00
- Versión previa trime-3.00-v2: https://huggingface.co/legeriergeek/trime-3.00-v2
- Perfil del autor: https://huggingface.co/legeriergeek
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Nexus Auto (Fireworks): https://fireworks.ai
- OpenCode: https://opencode.ai
