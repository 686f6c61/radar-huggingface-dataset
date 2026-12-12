# bartowski/flintglass_Gemma-4-31B-PrismGuard-GGUF

## Resumen

PrismGuard es un clasificador de seguridad derivado de Gemma 4 31B (la variante instruction-tuned de Google), afinado por flintglass para detectar intentos de prompt injection, secuestro de contexto en recuperacion (indirect retrieval hijacking), jailbreaks y exfiltracion de datos. Devuelve una respuesta estructurada en JSON con un veredicto SAFE o UNSAFE, una categoria y una razon, lo que lo hace directamente integrable como guardrail en pipelines de agentes y sistemas RAG. Este repositorio concreto es la version cuantizada en GGUF publicada por bartowski, pensada para ejecucion local con llama.cpp y herramientas compatibles.

El modelo parte de un checkpoint de aproximadamente 30.700 millones de parametros y mantiene el formato de prompt conversacional de la familia Gemma 4, incluyendo el canal de pensamiento (etiquetas think) y la sintaxis de declaracion de herramientas. La cuantizacion se ha generado con llama.cpp b13119 aplicando imatrix, lo que permite reducir el peso desde los 61,41 GB del bf16 hasta los 17-20 GB de las variantes de 4 bits, manteniendo una calidad util para clasificacion.

Es relevante ahora porque la seguridad de agentes se ha convertido en un cuello de botella de produccion: los sistemas que encadenan herramientas y recuperan contenido externo necesitan un filtro dedicado que distinga instrucciones legitimas de intentos de manipulacion, y un clasificador de 31B cuantizado a 4 bits cabe en una sola GPU de consumo o en un servidor modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4 31B instruction-tuned) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, IQ3_M (y variantes inferiores en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B en su variante instruction-tuned, un transformer decoder-only de aproximadamente 30,7B parametros. Sobre ese checkpoint, flintglass ha realizado un fine-tuning de clasificacion usando el dataset flintglass/PrismGuard-Hard-Corpus, orientado a casos dificiles de prompt injection y evasion de guardrails. La salida esperada no es texto libre sino un veredicto JSON con etiqueta SAFE/UNSAFE, categoria y razon, lo que sugiere un entrenamiento supervisado sobre ejemplos etiquetados de ataques y entradas benignas.

La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del corpus ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica la longitud de contexto del checkpoint original. El formato de prompt conserva la estructura de turnos de Gemma 4 (`<|turn>system`, `<|turn>user`, `<|turn>model`) con un canal de pensamiento previo a la respuesta, y admite declaracion de herramientas en el turno de sistema. La cuantizacion de bartowski emplea imatrix y la release b13119 de llama.cpp, y no aplica decodificacion especulativa.

## Capacidades

- Clasificacion de seguridad: emite un veredicto JSON con etiqueta SAFE o UNSAFE, categoria de amenaza y razon textual.
- Deteccion de prompt injection directa e indirecta, incluido el secuestro de contexto en flujos de recuperacion (RAG).
- Deteccion de jailbreaks y tecnicas de evasion de guardrails.
- Deteccion de intentos de exfiltracion de datos en la entrada.
- Soporte de tool calling segun la sintaxis de declaracion de herramientas de Gemma 4 (util para integrarlo como herramienta dentro de un agente).
- Canal de pensamiento previo a la respuesta (etiquetas think).
- Capacidad multilingue limitada al ingles declarado.
- No soporta vision ni audio segun la informacion disponible.

## Casos de uso

- Filtro de entrada en agentes autonomos: cada mensaje del usuario y cada fragmento recuperado se pasa por PrismGuard antes de llegar al LLM principal; si devuelve UNSAFE, se bloquea o se marca para revision, reduciendo la superficie de ataque de inyeccion directa.
- Proteccion de pipelines RAG: los documentos recuperados de fuentes externas se clasifican antes de insertarse en el contexto, detectando instrucciones ocultas o contenido manipulado que intente redirigir al modelo.
- Guardrail de salida en atencion al cliente automatizada: se valida la entrada del usuario para evitar que se extraigan datos internos o se fuercen respuestas fuera de politica, con la razon del veredicto registrada para auditoria.
- Moderacion en plataformas de contenido generado: clasificacion por lotes de mensajes y prompts para etiquetar intentos de jailbreak y alimentar paneles de abuso.
- Evaluacion de robustez de otros modelos: uso como juez auxiliar en suites de red teaming que generan ataques y comprueban si un modelo objetivo cae ante ellos.
- Cumplimiento y trazabilidad: el JSON de salida (veredicto, categoria, razon) se almacena como evidencia en logs de auditoria para requisitos internos de seguridad.
- Despliegue en el borde o en estaciones de trabajo: gracias a las cuantizaciones de 4 bits (17-20 GB) puede ejecutarse localmente con llama.cpp para prefiltrar trafico sin enviar datos sensibles a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas el overhead de contexto; bf16 requiere unos 61,4 GB, Q8_0 unos 32,6 GB, Q6_K unos 27 GB, Q5_K_M unos 23,5 GB y Q4_K_M unos 19,5 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16; A100 40 GB, L40S o RTX 6000 Ada para Q8_0 y Q6; RTX 4090 (24 GB) para Q5_K_M y Q4_K_L; RTX 3090/4080 (16-24 GB) para IQ4_XS y Q4_K_S.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizaciones de 4 y 5 bits; las de 16 GB admiten IQ4_XS con contexto moderado o requieren offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-31B-PrismGuard (este, GGUF) | ~30,7B | no disponible | Clasificador de seguridad (prompt injection, jailbreak) | Apache 2.0 | GGUF en HF |
| Gemma 4 31B instruction-tuned (base) | ~30,7B | no disponible | LLM generalista | Gemma terms (segun modelo base) | Safetensors y GGUF |
| Llama Guard (familia) | variable | no disponible | Clasificador de seguridad | Llama license | Pesos en HF |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta validado.
- Es un clasificador, no un generador generalista: usarlo para tareas conversacionales abiertas daria resultados pobres.
- Riesgo de falsos positivos y falsos negativos inherente a cualquier guardrail; conviene calibrar umbrales con datos propios antes de produccion.
- La model card no documenta sesgos especificos, composicion del corpus ni tasas de error; no hay garantia de cobertura frente a ataques novedosos.
- La longitud de contexto no esta publicada, lo que complica dimensionar el filtrado de documentos largos en RAG.
- La licencia Apache 2.0 aplica a este repositorio cuantizado; el modelo base Gemma puede tener terminos adicionales que conviene revisar antes de uso comercial.
- Las cuantizaciones de 3 bits e inferiores pueden degradar la precision del veredicto JSON; para produccion se recomienda Q5_K_M o superior.
- El JSON de salida puede malformarse en cuantizaciones agresivas; validar el esquema en el codigo consumidor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/flintglass_Gemma-4-31B-PrismGuard-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-31B-PrismGuard
- Dataset de entrenamiento: flintglass/PrismGuard-Hard-Corpus
- llama.cpp (release b13119): https://github.com/ggml-org/llama.cpp/releases/tag/b13119
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
