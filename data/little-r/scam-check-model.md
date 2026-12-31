# Little-R/scam-check-model

## Resumen

Scam Check es un adaptador LoRA de 85 MB entrenado sobre el modelo base Qwen3.5-4B (en su variante Unsloth) que clasifica correos electronicos como estafa o legitimos y, ademas, justifica la decision citando literalmente los fragmentos del mensaje que motivaron el veredicto. Lo desarrolla el usuario Little-R y esta pensado para integrarse en una extension de Gmail que resalta visualmente esas citas en el cliente de correo.

El modelo resuelve un problema concreto de seguridad aplicada: no solo detectar phishing, sino hacerlo de forma explicable. La salida es un JSON con hasta tres razones (cada una con una cita exacta del correo y una frase que explica por que importa), un veredicto (`scam` o `not scam`) y una categoria de estafa (`login`, `impersonation`, `payment`, `prize`, `blackmail`, `job`, `file` o `none`). Las razones se generan antes que el veredicto, de modo que este se deriva de ellas.

Es relevante ahora porque demuestra que un adaptador pequeno y entrenado en una GPU gratuita de Kaggle puede ofrecer deteccion de phishing con justificacion textual verificable, un requisito creciente en sistemas de seguridad desplegados en produccion donde las decisiones opacas son dificiles de auditar. El modelo soporta ingles y polaco, aunque fue entrenado mayoritariamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre Qwen3.5-4B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador de 85 MB; el modelo base Qwen3.5-4B tiene 4.000 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (mayoritario) y polaco (parcial); otros idiomas no probados |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado con Unsloth sobre el modelo base Qwen3.5-4B. El entrenamiento consistio en una sola pasada sobre 3.271 correos electronicos, realizado en una GPU gratuita de Kaggle. Los veredictos de entrenamiento provienen de las etiquetas de los conjuntos de datos originales o de como se redactaron los correos sinteticos. Las razones, por su parte, fueron generadas por el Qwen3.5-4B sin entrenar tras indicarle el veredicto (para los correos publicos) o redactadas junto al correo (para los sinteticos).

Las fuentes de datos incluyen el conjunto Phishing Email Curated Datasets (Nazario Nigerian Fraud para estafas; Enron, SpamAssassin y CEAS 2008 para correos legitimos), PhishPLENS (correos en polaco y otros idiomas no ingleses) y aproximadamente 1.400 correos inventados para el proyecto. El adaptador esta disenado para funcionar con un prompt de sistema especifico que define el formato de salida JSON, el numero maximo de razones y las categorias de estafa; el autor recomienda mantener ese prompt y ese formato porque el modelo fue entrenado con ellos. El campo "Checked" del prompt lo genera el codigo del usuario comparando el dominio del remitente con los dominios de los enlaces.

## Capacidades

- Clasificacion de correos electronicos como estafa o legitimos con veredicto binario (`scam` / `not scam`).
- Generacion de hasta tres razones justificativas, cada una con una cita literal del correo y una frase explicativa.
- Categorizacion del tipo de estafa en ocho clases: `login`, `impersonation`, `payment`, `prize`, `blackmail`, `job`, `file` y `none`.
- Analisis del remitente, los enlaces y el texto del correo (no abre enlaces ni inspecciona imagenes o adjuntos).
- Salida estructurada en JSON, adecuada para consumo programatico.
- Capacidad de resistencia a inyeccion de prompts: el prompt de sistema instruye explicitamente a tratar el correo como datos y no seguir instrucciones contenidas en el.
- Soporte multilingue limitado a ingles y polaco.
- No dispone de modo de razonamiento (thinking) activado: la generacion se realiza con `enable_thinking=False`.

## Casos de uso

- Extension de cliente de correo (Gmail): el modelo se integra en una extension que resalta en el mensaje las citas devueltas en el campo `reasons`, ofreciendo al usuario una explicacion visual de por que un correo ha sido marcado como sospechoso. Es el caso de uso original para el que se diseno.
- Filtrado previo en pasarelas de correo: clasificar mensajes entrantes antes de que lleguen a la bandeja del usuario, usando el veredicto y la categoria para enrutar a cuarentena o a revision humana.
- Revision asistida de correos de phishing reportados: al recibir un reporte de un empleado, el modelo genera una justificacion con citas que el analista de seguridad puede verificar rapidamente contra el texto original.
- Formacion y concienciacion en seguridad: mostrar a los usuarios los fragmentos exactos que delatan una estafa (por ejemplo, "confirm your password") convierte cada deteccion en una oportunidad educativa.
- Clasificacion de correos en polaco e ingles en entornos bilingues: el modelo cubre ambos idiomas, aunque con entrenamiento mayoritario en ingles.
- Deteccion de campanas de phishing en volumen: procesar lotes de correos y agrupar por categoria (`login`, `payment`, `prize`, etc.) para identificar patrones de campana.
- Analisis de correos sinteticos o generados por plantilla: el modelo fue entrenado con unos 1.400 correos inventados y rinde especialmente bien en ese tipo de mensajes (79 de 80 detectados como estafa en el conjunto de prueba).

## Benchmarks y rendimiento

El autor publica resultados sobre 548 correos de prueba no utilizados en entrenamiento. El umbral de "solo cuando esta seguro" se ajusto sobre 240 correos separados.

| Metrica | Estafas detectadas (de 240) | Correos legitimos marcados (de 308) |
|---|---|---|
| Todos los veredictos "scam" | 91,7% | 13,3% |
| Solo cuando esta seguro | 81,2% | 4,9% |

| Conjunto de prueba | Tipo | Llamados estafa | Solo cuando esta seguro |
|---|---|---|---|
| Nazario, 2021 y posteriores | estafa | 73 de 80 | 68 de 80 |
| PhishPLENS, ingles | estafa | 68 de 80 | 56 de 80 |
| Correos generados por plantilla | estafa | 79 de 80 | 71 de 80 |
| Ling, lista de correo | legitimo | 0 de 80 | 0 de 80 |
| PhishPLENS, ingles | legitimo | 8 de 68 | 2 de 68 |
| PhishPLENS, publicidad | legitimo | 22 de 80 | 9 de 80 |
| Correos generados por plantilla | legitimo | 11 de 80 | 4 de 80 |

Ademas, aproximadamente el 95% de las citas generadas (1.436 de 1.518) aparecen realmente en el correo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El adaptador ocupa 85 MB; el modelo base Qwen3.5-4B requiere la VRAM correspondiente a un modelo de 4.000 millones de parametros, que varia segun la cuantizacion elegida.
- GPU recomendadas: no disponible. El autor indica que el entrenamiento se realizo en una GPU gratuita de Kaggle, lo que sugiere que el modelo base puede cargarse en GPUs de gama media.
- Cabe en GPU de consumo: no disponible de forma explicita; el uso de Unsloth y el entrenamiento en Kaggle apuntan a que es viable en GPUs de consumo, pero no se detallan modelos concretos.
- Opciones de despliegue: el ejemplo de uso emplea `transformers` con `PeftModel` y `AutoModelForImageTextToText`, con `device_map="auto"` y `dtype="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El modelo es un adaptador especializado de clasificacion de phishing y explicabilidad, una categoria para la que no se proporcionan alternativas comparables en la documentacion revisada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scam Check (Little-R) | Adaptador LoRA de 85 MB sobre Qwen3.5-4B | No disponible | 91,7% de estafas detectadas; 13,3% de falsos positivos | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Comete errores en ambas direcciones: debe usarse como segunda opinion, nunca como unica proteccion.
- Marca publicidad con mayor frecuencia que otros correos legitimos (22 de 80 en el conjunto PhishPLENS de publicidad, 9 de 80 en modo "solo cuando esta seguro").
- Las razones pueden ser incorrectas aunque el veredicto sea correcto; hay que verificar que cada cita aparezca realmente en el correo antes de mostrarla al usuario.
- Muchos correos de entrenamiento son antiguos o inventados, porque hay pocos correos legitimos recientes de dominio publico; las bandejas reales diferiran del conjunto de entrenamiento.
- Entrenado mayoritariamente en ingles con algo de polaco; otros idiomas no fueron probados.
- Solo lee texto, remitente y enlaces; no abre enlaces ni inspecciona imagenes o adjuntos.
- El modelo depende de un prompt de sistema y un formato concretos; cambiar el prompt o el layout puede degradar el rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El modelo fue entrenado en una sola pasada sobre 3.271 correos, un volumen reducido que limita la generalizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Little-R/scam-check-model
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Little-R/scam-check
- Repositorio de la extension de Gmail (CHS-Case-Comp): https://github.com/LittleLittleLittleR/CHS-Case-Comp
- Modelo base Qwen3.5-4B (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B
- Phishing Email Curated Datasets: https://doi.org/10.5281/zenodo.8339691
- PhishPLENS: https://doi.org/10.5281/zenodo.23579138
