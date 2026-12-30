# ggufvault/Huihui-Qwen3.5-0.8B-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3.5-0.8B-abliterated-i1-GGUF es un repositorio de pesos cuantizados en formato GGUF creado por ggufvault a partir de huihui-ai/Huihui-Qwen3.5-0.8B-abliterated, la variante «abliterada» del modelo multimodal Qwen3.5-0.8B de Qwen (base original: Qwen/Qwen3.5-0.8B). Se trata de un modelo de generacion de texto a partir de imagen y texto (pipeline image-text-to-text) de aproximadamente 773 millones de parametros segun los metadatos del Hub (el autor declara 873M en la model card). El problema que resuelve es la ejecucion local y ligera de un modelo visual-lenguaje conversacional en equipos sin GPU dedicada o con VRAM muy limitada.

La relevancia actual reside en que permite llevar un modelo multimodal con soporte de herramientas (tool calling), plantilla ChatML y modo de razonamiento (etiquetas think) a entornos de consumo mediante cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) y un proyector multimodal mmproj para llama.cpp. La variante «abliterated» es una modificacion del modelo original que elimina las direcciones de rechazo, lo que cambia radicalmente el perfil de seguridad respecto al modelo upstream y exige especial cautela en despliegues de produccion.

El repositorio ocupa 1,7 GB y agrupa todas las cuantizaciones anunciadas. No dispone de descargas ni likes en el momento de la consulta (0/0) y fue publicado y actualizado el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 772.845.888 segun metadatos del Hub (la model card declara 873M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil i1-GGUF con iMatrix); las Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en un repositorio aparte |
| Idiomas soportados | no disponible (los metadatos del Hub no los listan) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para la torre de vision |

## Arquitectura y entrenamiento

El modelo es una arquitectura de tipo generador condicional multimodal Qwen3_5ForConditionalGeneration, es decir, un transformer de lenguaje acoplado a una torre de vision que codifica imagenes y videos mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>` y sus equivalentes para video). La plantilla Jinja2 embebida en `tokenizer.chat_template` (7.755 caracteres) gestiona contenido multimodal por mensaje y permite system prompt, mensajes de usuario con imagenes, y llamadas a herramientas en formato JSON envueltas en `<tools>` y `<tool_call>`.

Sobre el entrenamiento del modelo original Qwen3.5-0.8B y de su variante abliterated no hay datos en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si documenta el autor es el proceso de cuantizacion: cuantizacion iMatrix ponderada con llama.cpp y proyector multimodal `vlm_mmproj_sota`, calibrada con el corpus `bartowski_v6` (mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico CoT y codigo) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta calibracion protege las capas sensibles del proyector visual.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y tokens EOS `<|im_end|>` y `<|im_start|>`.
- Comprension de imagenes y video (image-text-to-text) mediante el proyector mmproj y tokens visuales dedicados.
- Soporte de modo de razonamiento con etiquetas think, heredado de Qwen3.5.
- Soporte de tool calling y function calling con formato JSON declarado en plantilla Jinja2.
- Razonamiento matematico de tipo chain-of-thought (el corpus de calibracion incluye GSM8K).
- Generacion de codigo (el corpus de calibracion incluye Python Code Instructions).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Perfil «abliterated/uncensored»: el modelo responde con una menor tasa de rechazos que el modelo upstream.

## Casos de uso

- Asistente de escritorio multimodal en CPU o GPU integrada: el modelo cabe en cuantizacion IQ4_XS o IQ3_M en menos de 1 GB de memoria y puede servir descripciones de imagenes y conversaciones en herramientas como Ollama, LM Studio o Jan sin hardware dedicado.
- Atencion al cliente automatizada de bajo coste: el modelo gestiona conversaciones multi-turno con plantilla ChatML y puede invocar funciones de consulta de pedidos mediante tool calling en formato JSON, todo sobre infraestructura modesta.
- Transcripcion descriptiva de capturas de pantalla en tiempo real: con el proyector mmproj puede describir imagenes enviadas por el usuario en el contexto de una aplicacion de escritorio (por ejemplo, defectos reportados por un usuario) y generar un informe textual estructurado.
- Asistente de programacion local en entornos con limitaciones de redes: genera fragmentos de codigo Python y explica errores a partir de capturas de terminal o fragmentos de codigo pegados como imagen.
- Apoyo a la accesibilidad: describe imagenes y diagramas para usuarios con discapacidad visual y responde preguntas de seguimiento sobre el contenido, gracias a la combinacion de vision y chat multi-turno.
- Automatizacion de clasificacion y etiquetado de imagenes en pipelines locales: dada la ligereza del modelo, puede procesarse lotes de imagenes en un pipeline con llama.cpp y almacenar las descripciones en una base vectorial.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo, en un entorno controlado, con la advertencia de que su tasa de respuesta a peticiones sensibles es mucho mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 1,7 GB, pero cada cuantizacion concreta se situa en el rango aproximado de 0,4-0,6 GB de pesos para IQ3_M/IQ4_XS/IQ4_NL, mas el mmproj (cuantizacion no cifrada en la model card) y las KV cache.
- GPU recomendadas: al ser un modelo de menos de 0,9 mil millones de parametros, funciona en GPU de consumo como RTX 3050, RTX 4060, RTX 4090; tambien en Apple Silicon (M1 y superiores) y en GPU integradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (incluso con 4 GB de VRAM). Tambien cabe en CPU con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados por el autor); la cuantizacion GGUF tambien es compatible con servidores tipo llama-server.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-0.8B-abliterated (i1-GGUF) | 773M (declarado 873M) | no disponible | vision, chat, tool calling, modo think, abliterated | apache-2.0 | GGUF en este repo |
| Qwen/Qwen3.5-0.8B (upstream) | ~0,8B | no disponible | vision, chat, tool calling | apache-2.0 | pesos originales en HF |
| huihui-ai/Huihui-Qwen3.5-0.8B-abliterated (base abliterated) | ~0,8B | no disponible | vision, chat, tool calling, abliterated | apache-2.0 | pesos originales en HF |
| ggufvault/Huihui-Qwen3.5-0.8B-abliterated-GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | ~0,8B | no disponible | vision, chat | apache-2.0 | cuantizacion estandar en HF |

No se dispone de resultados comparativos de rendimiento entre estas variantes en la informacion provided.

## Limitaciones y advertencias

- La variante abliterated elimina direcciones de rechazo: el modelo puede generar contenido sensible o danino que el modelo original bloquearia. Requiere filtros propios en produccion.
- Riesgo de alucinacion: con 0,8B de parametros y ventana de contexto no documentada, es esperable un rendimiento limitado en tareas de razonamiento complejo y una menor fidelidad factual que modelos mas grandes.
- Idiomas soportados no disponibles: la model card no documenta el multilingue; en la practica el modelo procede de una familia Qwen con soporte amplio, pero la cobertura no esta verificada aqui.
- La cuantizacion iMatrix (especialmente IQ3_M) puede degradar la precision del proyector visual; conviene validar con muestras en el dominio objetivo.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificaciones con atribucion; no obstante, la modificacion abliterated puede estar sujeta a requisitos de notificacion de cambios.
- El repositorio tiene 0 descargas y 0 likes, y se publico en la misma fecha de la consulta: no existe validacion comunitaria ni verificacion independiente de la calidad de las cuantizaciones.
- La model card declara 873M de parametros mientras los metadatos del Hub indican 772.845.888: hay una discrepancia de tamano no explicada.
- No se ha documentado el contexto maximo soportado, lo que dificulta planificar el uso en conversaciones largas o documentos con muchas imagenes.

## Enlaces

- Repositorio cuantizado (Hugging Face): https://huggingface.co/ggufvault/Huihui-Qwen3.5-0.8B-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-0.8B-abliterated
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de cuantizaciones estandar: https://huggingface.co/ggufvault/Huihui-Qwen3.5-0.8B-abliterated-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
