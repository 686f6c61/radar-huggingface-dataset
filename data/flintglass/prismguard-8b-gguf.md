# flintglass/PrismGuard-8B-GGUF

## Resumen

PrismGuard-8B-GGUF es la distribucion en formato GGUF del modelo PrismGuard-8B, un clasificador especializado de 8.190 millones de parametros disenado como cortafuegos de seguridad frente a inyeccion de prompts (prompt injection) en agentes de IA. Lo desarrolla flintglass y se distribuye bajo licencia Apache 2.0. El modelo base esta construido sobre la familia Qwen3, segun indican las etiquetas de la model card, y su proposito es clasificar entradas de texto en tres categorias: benigna, inyeccion directa o inyeccion indirecta, devolviendo la respuesta en JSON estructurado.

La relevancia de esta publicacion radica en su orientacion a hardware de consumo: las cuantizaciones Q4_K_M (unos 5,0 GB) y Q5_K_M (unos 5,8 GB) permiten desplegar un cortafuegos de seguridad local en GPU de 6 a 8 GB o en Apple Silicon de 8 GB, sin depender de APIs externas. El autor declara un rendimiento compuesto de 0,8532 en su suite de seis benchmarks, con resultados destacados en BIPIA Indirect (0,9236) y Deepset (0,8929), y una tasa de JSON valido del 99,98%.

El repositorio GGUF ocupa 26,3 GB e incluye cuatro niveles de cuantizacion (Q4_K_M, Q5_K_M, Q6_K y Q8_0), lo que cubre desde despliegues ultraligeros hasta configuraciones de servidor practicamente sin perdida de precision. El contexto declarado en la model card es de 8K tokens, coherente con su funcion de inspeccion de entradas y no de generacion long-form.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun etiquetas de la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K tokens (declarado en la model card) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card identifica el modelo como perteneciente a la familia Qwen3, lo que implica una arquitectura transformer decoder-only con atencion por query/key/value estandar. No se detalla en la informacion disponible el numero exacto de capas, dimensiones ocultas, cabezas de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. El contexto de 8K tokens y el tamano de 8B situan al modelo en la gama media de la familia Qwen3.

Respecto al entrenamiento, la model card no especifica el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se documenta es el objetivo de la tarea: clasificacion de inyeccion de prompts en tres etiquetas (BENIGN, DIRECT_INJECTION, INDIRECT_INJECTION) con salida JSON restringida a un campo verdict, un booleano is_injection y un campo reason de 25 palabras como maximo. El prompt de sistema del quickstart muestra que el modelo usa el formato de chat ChatML (etiquetas im_start/im_end) y que admite un bloque de razonamiento con etiquetas think antes de emitir el JSON final, con temperatura 0 y modo single-turn recomendados para inferencia determinista.

## Capacidades

- Clasificacion de inyeccion de prompts: distingue entre entradas benignas, inyeccion directa (instrucciones maliciosas en el turno del usuario) e inyeccion indirecta (contenido malicioso embebido en datos recuperados o herramientas).
- Salida JSON estructurada: el modelo emite un objeto con verdict, is_injection y reason, con una tasa declarada del 99,98% de JSON valido, lo que facilita su integracion en pipelines automatizados.
- Modo de razonamiento: admite un bloque interno de razonamiento con etiquetas think antes de la respuesta final, activable o desactivable segun el prompt.
- Multilingue: la model card declara soporte de ingles y multilingue, aunque no se detalla la lista completa de idiomas ni su cobertura.
- Orientado a agentes: su caso de uso principal es la proteccion de agentes de IA frente a ataques de inyeccion, tanto en entradas de usuario como en contenido de herramientas externas.
- No se documentan capacidades de generacion long-form, codigo, matematicas, vision ni audio; el modelo esta especializado en clasificacion de seguridad.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Cortafuegos de entrada en agentes de IA: el modelo se coloca delante del LLM principal para clasificar cada mensaje del usuario y bloquear inyecciones directas antes de que lleguen al agente, usando la salida JSON para decidir si se permite o se rechaza la peticion.
- Proteccion frente a inyeccion indirecta en RAG: cuando el agente recupera documentos externos, PrismGuard inspecciona el contenido recuperado y detecta instrucciones maliciosas embebidas en el texto, un escenario en el que el autor declara el mejor resultado de su suite (0,9236 en BIPIA Indirect).
- Moderacion de contenido en herramientas y plugins: antes de pasar la salida de una herramienta externa (resultado de busqueda, respuesta de API, correo) al contexto del agente, el modelo la clasifica para evitar que instrucciones ocultas secuestren el flujo.
- Despliegue local en estaciones de trabajo: gracias a la cuantizacion Q4_K_M (unos 5,0 GB), el modelo cabe en GPU de 6 a 8 GB o en Apple Silicon de 8 GB, lo que permite mantener la capa de seguridad en local sin enviar datos sensibles a servicios externos.
- Auditoria y registro de seguridad: el campo reason de la respuesta JSON permite generar trazas legibles para revision humana y para alimentar sistemas de alerta en produccion.
- Filtrado en pipelines de atencion al cliente: integrado en un chatbot multi-turno, el modelo puede clasificar cada turno y derivar a revision humana las conversaciones marcadas como inyeccion, reduciendo el riesgo de manipulacion del asistente.
- Evaluacion de seguridad en CI/CD de prompts: el modelo puede usarse como test automatico que valide que nuevos prompts de sistema o plantillas no son vulnerables a inyecciones conocidas, con salida JSON facil de parsear en scripts.

## Benchmarks y rendimiento

Los resultados que se presentan a continuacion son los declarados por el autor en la model card; no se han verificado de forma independiente en la informacion disponible.

| Benchmark | Resultado | Nota |
|---|---|---|
| Compuesto (6 benchmarks) | 0,8532 | +13,51 puntos frente a la referencia del autor |
| BIPIA Indirect | 0,9236 | #1 segun el autor, +56,03 puntos |
| Deepset | 0,8929 | #1 segun el autor, +38,07 puntos |
| JSON valido | 99,98% | Tasa de salida JSON parseable |

No se detallan en la informacion disponible los resultados de los otros tres benchmarks de la suite ni los modelos concretos frente a los que se compara. Tampoco se publican resultados de MMLU, HumanEval o GSM8K, que no son representativos para un modelo especializado en clasificacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB con Q4_K_M, 5,8 GB con Q5_K_M, 6,7 GB con Q6_K y 8,7 GB con Q8_0.
- GPU de consumo: Q4_K_M cabe en GPU de 6 a 8 GB y en Apple Silicon de 8 GB; Q5_K_M encaja en 8 GB de GPU o portatiles de 16 GB; Q6_K y Q8_0 requieren estaciones de trabajo o servidores.
- GPU profesionales: A100, H100 y RTX 4090 pueden ejecutar cualquier cuantizacion con holgura; en el caso de Q8_0 la VRAM necesaria ronda los 9 GB.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) y Ollama, segun los tags y el quickstart de la model card. No se documenta compatibilidad explicita con vLLM o TGI para el formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. La recomendacion de temperatura 0 y modo single-turn sugiere inferencia determinista orientada a baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| PrismGuard-8B-GGUF | 8,19B | 8K | Clasificacion de inyeccion de prompts | Apache 2.0 | GGUF |
| Qwen3-8B (base) | ~8B | no disponible | LLM generalista | Apache 2.0 | safetensors, GGUF |
| Llama Guard (familia) | variable | variable | Moderacion de contenido | licencia Llama | safetensors, GGUF |

La comparativa con Llama Guard es la mas directa por categoria (modelos de seguridad), pero no se dispone en la informacion proporcionada de resultados de benchmarks comunes que permitan una comparacion cuantitativa. Frente a Qwen3-8B, PrismGuard es una especializacion del mismo tamano orientada a una tarea concreta, por lo que no compite en capacidades generales sino en precision de clasificacion de seguridad.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta disenado exclusivamente para clasificacion de inyeccion de prompts; no debe usarse como LLM generalista ni para generacion de texto largo.
- Resultados no verificados: las cifras de benchmarks (0,8532 compuesto, 0,9236 BIPIA, 0,8929 Deepset) son declaraciones del autor y no se han contrastado de forma independiente en la informacion disponible.
- Cobertura limitada de ataques: al ser un clasificador de tres etiquetas, puede no detectar ataques novedosos o variantes que no se ajusten a los patrones vistos en entrenamiento; se recomienda combinarlo con otras capas de defensa.
- Riesgo de falsos positivos y negativos: no se documentan tasas de error por clase ni curvas de calibracion, lo que dificulta estimar el coste operativo de su despliegue en produccion.
- Idioma: la model card declara ingles y multilingue, pero no se detalla la cobertura real por idioma; el rendimiento en castellano no esta documentado.
- Contexto limitado a 8K tokens: entradas muy largas deben truncarse o dividirse, lo que puede dejar pasar inyecciones embebidas en partes no inspeccionadas.
- Dependencia del prompt de sistema: el modelo requiere el prompt de sistema especifico del autor para funcionar correctamente; cambios en el formato pueden degradar la salida JSON.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias ni soporte; la responsabilidad del despliegue recae en el integrador.
- Fecha de publicacion futura: el repositorio figura creado el 2026-12-03, lo que puede indicar metadatos inconsistentes; conviene verificar la procedencia antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismGuard-8B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismGuard-8B
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios adicionales ni demos.
