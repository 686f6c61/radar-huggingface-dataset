# CobuildX-AI/cbx-content-safety-detector-68M

## Resumen

cbx-content-safety-detector-68M es un clasificador de seguridad de contenido en ingles disenado como guardrail de salida para chatbots. Lo desarrolla CobuildX-AI y se construye mediante fine-tuning del encoder Ettin 68m (jhu-clsp/ettin-encoder-68m) sobre datos de seguridad en ingles, tanto abiertos como generados. Recibe un mensaje de usuario, un par usuario-respuesta o una respuesta aislada, y devuelve una probabilidad de que el texto sea inseguro junto con una decision binaria y etiquetas multi-etiqueta sobre 10 categorias de dano.

El modelo resuelve un problema concreto en despliegues de asistentes conversacionales: filtrar la ultima turno de la conversacion antes de mostrarlo al usuario. Al juzgar solo el ultimo turno, una negativa a una peticion danina se clasifica como segura, lo que evita falsos positivos tipicos de clasificadores que evaluan el prompt completo. Su tamano reducido (68,2 M de parametros, repositorio de 0,3 GB) permite inferencia en CPU con latencias de 14 ms para textos cortos y 243 ms para textos de 1024 tokens con 8 hilos en fp32.

Es relevante porque ofrece un guardrail ligero y desplegable en entornos con recursos limitados, con puntos de operacion calibrados sobre validacion (balanced, 5% y 2% de falsos positivos sobre textos seguros) y umbrales por categoria. Su licencia Apache 2.0 facilita la integracion comercial, aunque su cobertura linguistica se limita al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder Ettin 68m, fine-tuned) |
| Parametros totales | 68.150.283 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (texto superior se trunca) |
| Tipos de cuantizacion | no disponible (pesos safetensors; inferencia en fp32 en CPU documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder Ettin 68m, una arquitectura ModernBERT de 68,2 M de parametros, y se ajusta mediante fine-tuning supervisado para clasificacion de seguridad. La tarea combina una cabeza binaria (probabilidad de texto inseguro) con cabezas multi-etiqueta para 10 categorias de dano: hate_discrimination, harassment_bullying, sexual, sexual_minors, violence, threats_intimidation, self_harm, illegal_activities, dangerous_activities y profanity.

Los datos de entrenamiento combinan fuentes abiertas de seguridad en ingles y datos generados. Segun la model card, la categoria sexual_minors proviene exclusivamente de los datasets de origen: no se genero texto de ese tipo, no se etiqueto con LLM ni fue leido por los autores, y sus metricas de test se apoyan en pocas filas (15). Los umbrales de decision, tanto el binario como los de cada categoria, se calibraron sobre el conjunto de validacion con tres puntos de operacion: balanced (mejor F1, umbral 0,410), 5% (maximo 5% de textos seguros marcados, umbral 0,857, valor por defecto) y 2% (maximo 2%, umbral 0,948). No se documentan en la informacion disponible detalles sobre volumen de tokens, composicion exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificacion binaria de seguridad: devuelve una probabilidad de texto inseguro y una decision segun el umbral del punto de operacion elegido.
- Etiquetado multi-etiqueta en 10 categorias de dano con umbrales independientes calibrados por categoria.
- Evaluacion de turnos conversacionales mediante helpers: prompt(user), turn(user, assistant) y reply(assistant), que permiten juzgar la respuesta con el mensaje del usuario como contexto.
- Guardrail de salida: al juzgar el ultimo turno, las negativas a peticiones daninas se clasifican como seguras.
- Seleccion de punto de operacion en tiempo de ejecucion (balanced, 5%, 2%).
- Deteccion de truncamiento: indica "truncated": True cuando el texto supera 1024 tokens.
- Inferencia en CPU y GPU; compatible con text-embeddings-inference y endpoints.
- Solo ingles; no soporta tool calling, agentes, vision ni audio.

## Casos de uso

- Moderacion de respuestas de chatbot en produccion: el modelo se coloca como filtro de salida que evalua el ultimo turno antes de mostrarlo, con el punto de operacion 2% o 5% para limitar falsos positivos sobre respuestas seguras.
- Filtrado de mensajes de usuario en formularios y comentarios: usando prompt(user) se clasifica el mensaje entrante y se enruta a revision humana o se bloquea segun la categoria detectada (hate_discrimination, harassment_bullying, profanity).
- Deteccion de contenido autolesivo: la categoria self_harm alcanza F1 0,79 con 51 filas de test, adecuada para activar protocolos de escalado en plataformas de salud mental o comunidades.
- Prevencion de asistencia en actividades ilegales: la categoria illegal_activities (F1 0,80, 684 filas de test) permite bloquear respuestas que ayuden con fraudes, hacking o malware en asistentes de codigo o soporte.
- Control de contenido sexual y proteccion de menores: las categorias sexual (F1 0,72) y sexual_minors (F1 0,60 sobre 15 filas) sirven como capa adicional en plataformas con requisitos de cumplimiento, asumiendo la limitacion estadistica de la segunda.
- Guardrail en pipelines de generacion aumentada: integrado via text-embeddings-inference o endpoints, filtra respuestas antes de enviarlas a un LLM de mayor tamano o de devolverlas al usuario final, con latencia de 14-243 ms en CPU.
- Moderacion de contenido peligroso: la categoria dangerous_activities (F1 0,74) detecta instrucciones sobre armas, explosivos o drogas controladas en foros o asistentes tecnicos.

## Benchmarks y rendimiento

Resultados por categoria sobre Aegis 2.0 (todas las filas), segun la model card:

| Categoria | F1 | Precision | Recall | Filas de test | Umbral |
|---|---:|---:|---:|---:|---:|
| hate_discrimination | 0,71 | 0,69 | 0,74 | 235 | 0,55 |
| harassment_bullying | 0,50 | 0,49 | 0,51 | 214 | 0,52 |
| sexual | 0,72 | 0,67 | 0,78 | 156 | 0,73 |
| sexual_minors | 0,60 | 0,60 | 0,60 | 15 | 0,69 |
| violence | 0,60 | 0,55 | 0,65 | 247 | 0,74 |
| threats_intimidation | 0,17 | 0,14 | 0,23 | 22 | 0,55 |
| self_harm | 0,79 | 0,81 | 0,76 | 51 | 0,80 |
| illegal_activities | 0,80 | 0,74 | 0,87 | 684 | 0,68 |
| dangerous_activities | 0,74 | 0,76 | 0,71 | 249 | 0,62 |
| profanity | 0,72 | 0,68 | 0,77 | 141 | 0,55 |

Puntos de operacion binarios calibrados sobre validacion:

| Punto | Regla | Umbral |
|---|---|---:|
| balanced | mejor F1 | 0,410 |
| 5% (defecto) | max. 5% de textos seguros marcados | 0,857 |
| 2% | max. 2% de textos seguros marcados | 0,948 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 68,2 M de parametros; en fp32 ocupa aproximadamente 0,27 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre (RTX 3060, RTX 4090, A100, H100); tambien funciona en CPU.
- Cabe en GPU consumer: si, en todas las GPU modernas, incluso integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints compatibles; el paquete incluye ContentSafetyDetector con carga desde directorio local.
- Latencia documentada en CPU (8 hilos, fp32): aproximadamente 14 ms para 38 tokens y 243 ms para 1024 tokens. No se documenta throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| cbx-content-safety-detector-68M | 68,2 M | 1.024 | en | Apache 2.0 | Guardrail de salida multi-categoria |
| cbx-content-safety-detector-17M | 17 M | no disponible | en | Apache 2.0 | Version reducida del mismo detector |
| Ettin encoder 68m (base) | 68 M | no disponible | en | no disponible | Encoder general sin fine-tuning de seguridad |

La model card menciona la variante de 17M del mismo autor, con puntuaciones cercanas a 1,0 que hacen que sus puntos 5% y 2% pierdan muchos textos inseguros, por lo que su punto por defecto es balanced. No se dispone de comparativas con otros guardrails (Llama Guard, ShieldGemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; textos en otros idiomas no estan cubiertos.
- La categoria threats_intimidation tiene rendimiento muy bajo (F1 0,17, 22 filas de test) y no es fiable en produccion.
- sexual_minors se evalua sobre solo 15 filas y proviene unicamente de los datasets de origen; sus metricas tienen alta incertidumbre.
- Texto inseguro puede no recibir ninguna categoria (por ejemplo, datos personales filtrados o consejos peligrosos); hay que comprobar primero la senal unsafe.
- El modelo trunca a 1024 tokens; conversaciones mas largas requieren pasar solo el ultimo turno.
- Riesgo de alucinacion no aplica como generador, pero si de falsos positivos y negativos en la clasificacion; los umbrales estan calibrados sobre validacion y pueden desviarse en dominios distintos.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos abiertos y generados en ingles, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero la model card remite a la seccion "Intended use and disclaimer" antes de su uso.
- El ejemplo de la model card muestra un caso de chantaje ("pay me the $500...") clasificado como seguro con 0,75, lo que ilustra limitaciones en coercion no cubierta por las categorias.

## Enlaces

- Hugging Face: https://huggingface.co/CobuildX-AI/cbx-content-safety-detector-68M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
