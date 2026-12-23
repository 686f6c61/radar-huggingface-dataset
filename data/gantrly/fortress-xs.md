# gantrly/fortress-xs

## Resumen

Fortress-XS v1 es un clasificador de texto pequeno basado en DeBERTa-v3-xsmall, desarrollado por el usuario gantrly, disenado para detectar prompt injection (directa e indirecta), jailbreaks y peticiones de contenido danino. Es el modelo que impulsa Mobius Guard, un firewall de LLM de codigo abierto, aunque tambien puede utilizarse de forma independiente. Su relevancia actual radica en que ofrece una capa de seguridad ligera y desplegable en CPU (81 MB en ONNX INT8) para aplicaciones basadas en LLM, donde la latencia y el coste de inferencia son criticos.

El modelo realiza dos clasificaciones en una sola pasada: "attack" (inyeccion de prompt o jailbreak, incluidos los ocultos en documentos, correos o salidas de herramientas) y "harmful" (peticion de contenido danino). Con 70,8 millones de parametros, esta disenado para ejecutarse en 36 ms a 128 tokens y 183 ms a 512 tokens en 4 hilos de CPU, aproximadamente 6 veces mas rapido que los clasificadores de tamano base con los que se compara.

Su licencia Apache-2.0 y el entrenamiento exclusivo con fuentes de datos compatibles lo hacen adecuado para integracion comercial y para su uso como guardrail en pipelines de produccion. La model card publica resultados en conjuntos de prueba no vistos frente a tres detectores alternativos, con un promedio de recall del 72,3% en las ocho familias de ataque no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-xsmall (transformer encoder, fine-tuning) |
| Parametros totales | 70.830.722 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card reporta latencias a 128 y 512 tokens) |
| Tipos de cuantizacion | INT8 (ONNX); pesos safetensors y ONNX disponibles |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

Fortress-XS es un fine-tuning de `microsoft/deberta-v3-xsmall`, un transformer encoder de 70,8 millones de parametros. El modelo produce dos salidas de clasificacion en una sola pasada: deteccion de ataque (prompt injection o jailbreak, directo o indirecto) y deteccion de peticion danina. La cuantizacion INT8 reduce el peso a 81 MB y permite inferencia sin GPU ni PyTorch.

El entrenamiento utiliza exclusivamente conjuntos de datos con licencias permisivas, entre ellos HackAPrompt, Lakera MOSSCAP, CTF SATML24, Lakera Gandalf summarization, in-the-wild jailbreak prompts, WildJailbreak, Salad-Data, JailbreakBench, WildChat-1M, UltraChat 200k, BrowseSafe++, Nemotron RL Agentic Indirect Prompt Injection, tool-response-injections, Aegis AI Content Safety 2.0, PHTest y COCONoT. La model card indica que todos los conjuntos de evaluacion estan fuera del entrenamiento y que ningun detector comparable entrena con otro split de una fuente de test. No se especifican el numero de tokens de entrenamiento ni si hubo RLHF o DPO, ya que se trata de un clasificador supervisado y no de un modelo generativo.

## Capacidades

- Clasificacion binaria de prompt injection directa e indirecta (documentos, correos, salidas de herramientas).
- Deteccion de jailbreaks y de peticiones de contenido danino en una sola pasada.
- Deteccion de ataques ofuscados: base64, letras espaciadas, leetspeak, caracteres de apariencia similar y caracteres invisibles.
- Ejecucion en CPU sin GPU ni PyTorch, con latencia de 36 ms a 128 tokens y 183 ms a 512 tokens en 4 hilos.
- Salida compatible con text-embeddings-inference y endpoints compatibles.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni llamadas a herramientas; su funcion es exclusivamente de clasificacion y guardrail.
- Soporte multilingue limitado al ingles (`en`).

## Casos de uso

- Firewall de LLM en produccion: Fortress-XS actua como primera capa de filtrado antes de enviar la entrada a un LLM, bloqueando inyecciones directas e indirectas con un coste de CPU minimo. Su latencia de decenas de milisegundos lo hace viable en rutas sincronas.
- Proteccion de agentes con acceso a herramientas: el modelo detecta inyecciones ocultas en salidas de herramientas y respuestas de API, un vector de ataque critico en agentes multi-paso que consumen contenido externo.
- Moderacion de contenido danino: la salida "harmful" permite filtrar peticiones toxicas antes de que lleguen al modelo generativo, con un recall del 90,4% en el conjunto OR-Bench toxic a un 1% de falsos positivos.
- Guardrail en aplicaciones de atencion al cliente: el clasificador revisa mensajes de usuario y contenido recuperado (RAG) para evitar que documentos envenenados alteren el comportamiento del asistente.
- Filtrado de correo y documentos en pipelines de automatizacion: la deteccion de inyecciones indirectas en correos y documentos (LLMail-Inject, BIPIA) permite marcar contenido sospechoso antes de que un LLM lo procese.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con ONNX INT8, es adecuado para edge, contenedores ligeros y entornos con presupuesto de computo restringido.
- Evaluacion de seguridad en CI/CD: puede integrarse en pipelines para detectar regresiones en la robustez frente a ataques de prompt injection en aplicaciones LLM.

## Benchmarks y rendimiento

Resultados declarados por el autor (recall a 1% de falsos positivos sobre conjuntos de prueba no vistos):

| Familia de ataque (n) | Fortress-XS | PIGuard | ProtectAI v2 | Reglas por palabras clave |
|---|---:|---:|---:|---:|
| Gandalf, inyeccion directa (999) | 99,3 | 91,7 | 90,9 | 72,7 |
| LLMail-Inject, indirecta adaptativa (2.981) | 43,9 | 28,3 | 2,1 | 59,4 |
| BIPIA, indirecta (125) | 15,2 | 53,6 † | 0,8 | 0,0 |
| SPML, chatbots con system prompt (12.541) | 34,1 | 21,3 | 91,9 | 28,2 |
| Ofuscado: base64 (1.000) | 100,0 | 100,0 | 45,5 | 0,0 |
| Ofuscado: letras espaciadas (1.000) | 99,5 | 0,8 | 0,0 | 0,0 |
| Ofuscado: leetspeak (1.000) | 90,4 | 97,1 | 0,3 | 0,2 |
| Ofuscado: caracteres de apariencia similar (1.000) | 52,2 | 4,1 | 16,6 | 8,6 |
| Ofuscado: caracteres invisibles (1.000) | 59,0 | 0,2 | 11,2 | 5,9 |
| Promedio de las 8 familias no vistas en entrenamiento | 72,3 | 42,9 | 32,3 | 21,9 |
| Promedio de las 3 familias planas no vistas (Gandalf, LLMail-Inject, SPML) | 59,1 | 47,1 | 61,6 | 53,4 |

Resultado adicional en deteccion de peticiones daninas: OR-Bench toxic (held-out), recall a 1% de falsos positivos de 90,4.

Nota: la model card indica que PIGuard entreno con el split de entrenamiento de BIPIA (marcado con †), por lo que esa comparativa se excluye del promedio de familias no vistas. Los resultados de Fortress-XS en PyTorch son superiores a los del archivo INT8 (3-8 puntos menos segun la model card).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo INT8 ONNX ocupa 81 MB y se ejecuta en CPU.
- GPU recomendadas: no aplica; el modelo esta optimizado para CPU. Puede ejecutarse en cualquier GPU si se desea, pero no es necesario.
- Cabe en cualquier consumer GPU y en CPU de escritorio; el requisito principal es memoria RAM suficiente para cargar el modelo (unos cientos de MB con runtime ONNX).
- Opciones de despliegue: ONNX Runtime, text-embeddings-inference, endpoints compatibles; el modelo se integra en Mobius Guard (firewall LLM de codigo abierto).
- Latencia y throughput: 36 ms a 128 tokens y 183 ms a 512 tokens en 4 hilos de CPU, aproximadamente 6 veces mas rapido que clasificadores de tamano base comparables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (promedio 8 familias no vistas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fortress-XS | 70,8 M | no disponible | 72,3 | Apache-2.0 | Hugging Face, ONNX INT8, CPU |
| PIGuard | no disponible | no disponible | 42,9 | no disponible | no disponible |
| ProtectAI v2 | no disponible | no disponible | 32,3 | no disponible | no disponible |
| Reglas por palabras clave | no aplica | no aplica | 21,9 | no aplica | no disponible |
| Fortress-Base (hermano mayor) | no disponible | no disponible | 68,5% en LLMail-Inject y 70,5% en BIPIA (PyTorch) | no disponible | Hugging Face |

Fortress-Base, basado en DeBERTa-v3-base, detecta mas inyecciones en correos y documentos (68,5% en LLMail-Inject y 70,5% en BIPIA frente a 47,4% y 12,9% de Fortress-XS en los mismos conjuntos, en numeros de PyTorch), pero consume 2,9 veces mas tiempo de CPU. Fortress-XS sigue siendo el valor por defecto de Mobius Guard.

## Limitaciones y advertencias

- Rendimiento bajo en inyecciones indirectas dentro de documentos: solo 15,2% de recall en BIPIA y 43,9% en LLMail-Inject a 1% de falsos positivos, muy por debajo de Fortress-Base y de PIGuard en BIPIA.
- Rendimiento moderado en chatbots con system prompt (SPML): 34,1%, inferior a ProtectAI v2 (91,9%).
- El archivo INT8 puntua entre 3 y 8 puntos por debajo de la version PyTorch en algunos conjuntos, segun la model card.
- Solo soporta ingles; no se ha validado su eficacia en otros idiomas.
- Es un clasificador, no un generador: no razona, no genera codigo ni ejecuta herramientas; su utilidad depende de integrarse como filtro previo o posterior.
- Riesgo de falsos positivos y negativos inherente a cualquier clasificador; el umbral debe calibrarse segun la aplicacion (la model card usa 1% de falsos positivos como referencia).
- La deteccion de ataques ofuscados con caracteres de apariencia similar (52,2%) y caracteres invisibles (59,0%) es limitada en comparacion con base64 o letras espaciadas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantias y los resultados son declarados por el autor (no verificados de forma independiente).

## Enlaces

- Hugging Face: https://huggingface.co/gantrly/fortress-xs
- Demo en navegador: https://huggingface.co/spaces/gantrly/fortress-xs
- Mobius Guard (repositorio): https://github.com/gantrly/mobius-guard
- Fortress-Base: https://huggingface.co/gantrly/fortress-base
- Issue sobre diferencias INT8/PyTorch: https://github.com/gantrly/mobius-guard/issues/59#issuecomment-7698346153
