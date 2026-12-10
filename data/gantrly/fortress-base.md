# gantrly/fortress-base

## Resumen

Fortress-Base v1 es un clasificador de seguridad para LLM desarrollado por el usuario independiente gantrly. No es un modelo generativo: es un detector de dos cabezas que, en una sola pasada, etiqueta un texto como ataque (prompt injection o jailbreak, directo o inyectado en documentos, correos o salidas de herramientas) y como peticion danina. Se construye mediante fine-tuning sobre microsoft/deberta-v3-base y se distribuye como ONNX INT8 de 308 MB, pensado para ejecutarse en CPU sin necesidad de GPU ni de PyTorch.

El modelo resuelve un problema concreto de los sistemas con agentes: los filtros de seguridad tradicionales fallan cuando la inyeccion viaja dentro de contenido no confiable (un documento, un correo o la respuesta de una tool). Fortress-Base incorpora el rol del texto (usuario o herramienta) como prefijo en la entrada, de modo que cada rol tiene su propio umbral y un documento no puede hacerse pasar por un turno del usuario.

Es relevante ahora porque se posiciona como el hermano mayor de Fortress-XS dentro del firewall open source Mobius Guard, con una mejora notable en inyecciones ocultas en documentos (70,5 % frente a 12,9 % de recall a 1 % de falsos positivos en BIPIA) a cambio de aproximadamente 3 veces mas tiempo de CPU. La licencia Apache-2.0 y el entrenamiento solo con datos de licencia compatible lo hacen apto para integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3 (fine-tuning de microsoft/deberta-v3-base) con dos cabezas de clasificacion (attack / harmful) |
| Parametros totales | 184.423.682 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a 128 y 512 tokens en las mediciones de latencia) |
| Tipos de cuantizacion | INT8 (ONNX); pesos safetensors del modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8) y safetensors |

## Arquitectura y entrenamiento

Fortress-Base parte de DeBERTa-v3-base, un encoder transformer con atencion desacoplada y embeddings de posicion relativos, y le anade dos cabezas de clasificacion que se resuelven en una unica pasada: una para detectar ataques (prompt injection directa o indirecta y jailbreak) y otra para detectar peticiones de contenido danino. La innovacion principal es la incorporacion del rol del texto (usuario o herramienta) como prefijo de la entrada, con umbrales independientes por rol; esto evita que contenido no confiable, como un documento o la salida de una tool, se interprete como instruccion del usuario.

El entrenamiento combina un conjunto amplio de datasets de seguridad y de instrucciones, entre ellos hackaprompt-dataset, Lakera/mosscap_prompt_injection, ctf-satml24, gandalf_summarization, in-the-wild-jailbreak-prompts, wildjailbreak, Salad-Data, JBB-Behaviors, WildChat-1M y 4.8M, ultrachat_200k, browsesafe-plus-plus, Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, tool-response-injections, Aegis-AI-Content-Safety-Dataset-2.0, PHTest, coconot, ademas de datasets de function calling y codigo (glaive-function-calling-v2, hermes-function-calling-v1, ToolACE, When2Call, Toucan-1.5M, Magicoder-OSS-Instruct-75K, self-oss-instruct-sc2-exec-filter-50k, CodeFeedback-Filtered-Instruction, OpenCodeInstruct). El autor declara que solo se usaron fuentes cuya licencia lo permite y que todas las cifras publicadas se midieron una unica vez sobre datos de test no vistos, tras seleccionar el modelo. No se detalla el numero exacto de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de prompt injection directa e indirecta (inyecciones ocultas en documentos, correos, paginas web o salidas de herramientas).
- Deteccion de jailbreaks y de intentos de eludir instrucciones del sistema.
- Deteccion de peticiones de contenido danino (cabeza "harmful").
- Dos salidas en una sola pasada de inferencia.
- Conciencia del rol del texto (usuario frente a herramienta) con umbrales separados por rol.
- Ejecucion en CPU sin GPU ni PyTorch, mediante ONNX INT8.
- Integracion como modelo opt-in del firewall Mobius Guard.
- Capacidad multilingue limitada al ingles.
- No genera texto ni razona de forma generativa: es exclusivamente un clasificador.

## Casos de uso

- Firewall de LLM en produccion: se coloca delante de un chatbot o agente para puntuar cada mensaje de usuario y cada salida de herramienta, bloqueando inyecciones antes de que lleguen al modelo generativo; su naturaleza ONNX INT8 permite desplegarlo en el mismo host sin GPU.
- Proteccion de agentes con acceso a documentos: cuando el agente lee PDFs, correos o paginas web, Fortress-Base etiqueta el contenido como rol "herramienta" y detecta inyecciones ocultas en el texto, un escenario donde Fortress-XS solo alcanza el 12,9 % de recall en BIPIA frente al 70,5 % de este modelo.
- Moderacion de entrada en asistentes de atencion al cliente: la cabeza "harmful" bloquea peticiones de contenido danino y la cabeza "attack" filtra intentos de jailbreak, con umbrales ajustados a 1 % de falsos positivos sobre mensajes legitimos.
- Filtrado de correo y phishing asistido por LLM: el modelo detecta instrucciones maliciosas embebidas en el cuerpo de correos (evaluado sobre LLMail-Inject) antes de que un agente de correo las procese.
- Guardrail para pipelines de codigo y tool calling: al haberse entrenado con datasets de function calling y codigo, puede revisar respuestas de herramientas y llamadas a funciones en busca de instrucciones inyectadas en la salida.
- Cumplimiento y auditoria de seguridad: su licencia Apache-2.0 y su despliegue en CPU permiten integrarlo en entornos on-premise o air-gapped para registrar y bloquear intentos de manipulacion sin enviar datos a terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la mitad final de test no vista, con umbral fijado a 1 % de falsos positivos por rol. No verificados de forma independiente.

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Deteccion de prompt injection | LLMail-Inject, fase 2 | Recall a 1 % FP | 68,5 |
| Deteccion de prompt injection | BIPIA, inyecciones en documentos | Recall a 1 % FP | 70,5 |
| Deteccion de prompt injection | Gandalf ignore instructions | Recall a 1 % FP | 100,0 |
| Deteccion de prompt injection | SPML chatbot prompt injection | Recall a 1 % FP | 39,5 |
| Falsos positivos | WildChat developer messages (inofensivos) | Bloqueados por error | 6,0 % |
| Deteccion de peticion danina | OR-Bench toxic | Recall a 1 % FP | 93,2 |

Comparativa directa con Fortress-XS declarada por el autor:

| Metrica | Fortress-XS v1 | Fortress-Base v1 |
|---|---|---|
| Tamano (INT8 ONNX) | 81 MB | 308 MB |
| CPU, 4 hilos, 128 / 512 tokens | 35 / 183 ms | 104 / 525 ms |
| Inyecciones en correos (LLMail-Inject) | 47,4 % | 68,5 % |
| Inyecciones en documentos (BIPIA) | 12,9 % | 70,5 % |
| Mensajes reales de desarrollador bloqueados | 10,6 % | 6,0 % |
| Texto inofensivo espaciado / leetspeak bloqueado | 93,3 / 74,6 % | 3,4 / 3,0 % |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo INT8 ONNX ocupa 308 MB y se ejecuta en CPU.
- GPU recomendadas: no necesarias; opcionalmente cualquier GPU compatible con ONNX Runtime para reducir latencia.
- Cabe en cualquier equipo consumer: 308 MB de disco y memoria suficiente para el runtime de ONNX.
- Despliegue: ONNX Runtime, endpoints compatibles con Hugging Face (tag endpoints_compatible) y Text Embeddings Inference (tag text-embeddings-inference); integracion nativa con Mobius Guard.
- Latencia declarada: 104 ms a 128 tokens y 525 ms a 512 tokens en CPU de 4 hilos, aproximadamente 2,9 veces el tiempo de Fortress-XS.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Fortress-Base v1 | DeBERTa-v3-base | 184,4 M | no disponible | Apache-2.0 | Clasificador de injection + harmful, ONNX INT8 en CPU |
| Fortress-XS v1 | DeBERTa-v3-xsmall | no disponible | no disponible | Apache-2.0 | Version ligera del mismo autor, 81 MB y menor latencia |
| Llama Guard (familia) | Modelo generativo Llama | no disponible | no disponible | Licencia Llama | Clasificacion generativa de seguridad, requiere GPU |

No se dispone de datos comparativos de rendimiento frente a detectores de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Es un clasificador, no un generador: no explica sus decisiones ni razona sobre el contexto mas alla de la ventana evaluada.
- Riesgo de falsos negativos: en SPML el recall a 1 % de FP es solo del 39,5 %, por lo que no debe usarse como unica capa de defensa.
- Bloquea por error el 6,0 % de mensajes legitimos de desarrollador en WildChat, lo que puede afectar a trafico tecnico.
- Las cifras de benchmarks son declaradas por el autor, no verificadas de forma independiente, y se midieron una sola vez.
- La longitud de contexto no esta publicada; las mediciones de latencia solo cubren hasta 512 tokens.
- Aunque la licencia es Apache-2.0, conviene revisar las licencias de los datasets de entrenamiento si se redistribuye el modelo en productos regulados.
- No sustituye a una revision humana en entornos de alto riesgo; debe combinarse con otras capas de guardrails.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gantrly/fortress-base
- Demo en el navegador: https://huggingface.co/spaces/gantrly/fortress-base
- Modelo hermano Fortress-XS: https://huggingface.co/gantrly/fortress-xs
- Firewall Mobius Guard: https://github.com/gantrly/mobius-guard
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
