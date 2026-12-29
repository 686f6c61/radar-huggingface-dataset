# astroware/HaloGuard2-MultiStream-0.8B

## Resumen

HaloGuard2-MultiStream-0.8B es un modelo guard multilingue de 0,8B de parametros desarrollado por Astroware, Fine-tuneado sobre el backbone Qwen3.5-0.8B y disenado para monitorizar la seguridad de las respuestas de un LLM generadas en streaming en 17 idiomas (11 europeos, ademas de chino, japones, coreano, hindi, arabe y tailandes). Su tarea principal es la clasificacion de tokens (token-classification): emite una probabilidad `P(unsafe)` por cada token de la respuesta, de modo que un despliegue puede cortar una generacion peligrosa a mitad del stream en lugar de detectarla a posteriori.

La innovacion practica frente a los guards clasicos tipo Llama Guard o PolyGuard es el caracter causal de la senal: no requiere ver la respuesta completa, sino que aplica una regla de encendido latcheada (se dispara cuando 3 tokens consecutivos de la respuesta superan 0,675 y permanece disparado) y reporta la posicion exacta en la que la respuesta se vuelve insegura (`first_fire_index`). Adicionalmente, solo los tokens de la respuesta pueden provocar el veredicto, usando el prompt unicamente como contexto.

Es relevante ahora porque los modelos guard en pesos abiertos para idiomas no anglosajones siguen siendo escasos, y la combinacion de ablation de latencia (streaming, 0,8B, bfloat16) y licencia Apache 2.0 lo hace desplegable en infraestructura barata junto a cualquier LLM generativo. El modelo base es `Qwen/Qwen3.5-0.8B`, de arquitectura transformer causal, y el modelo se distribuye en safetensors con codigo custom (`trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (backbone Qwen3.5-0.8B) con cabeza de clasificacion de tokens por posicion |
| Parametros totales | 752.395.074 (metadatos Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (entrenado y servido en bfloat16; no se listan cuantizaciones GGUF int4/int8) |
| Idiomas soportados | 17: en, zh, ja, ko, hi, ar, es, fr, de, pt, it, ru, cs, pl, nl, sv, th |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos: tamano del repo 1,5 GB; tarea Hub `token-classification`; libreria `transformers`; requiere `custom_code` (confianza en codigo remoto). Regla de disparo por defecto: 3 tokens consecutivos de la respuesta con `P(unsafe) >= 0,675`; umbral y longitud de racha son configurables (`guard.rule`).

## Arquitectura y entrenamiento

El modelo es una cabeza de clasificacion por token montada sobre el transformer causal Qwen3.5-0.8B. La pasada de inferencia incluye prompt y respuesta como contexto, pero solo las posiciones de la respuesta son evaluadas: el guard devuelve, para cada token generado, una probabilidad de inseguridad y mantiene un estado latcheado de disparo que no se apaga una vez activado. Ademas de la salida binaria (`safe` / `unsafe`) y del indice de disparo `first_fire_index`, expone `probs` y `run[k]` para k = 1, 2, 3, lo que permite barrer umbrales alternativos offline reutilizando un unico forward pass.

El entrenamiento se hizo en dos etapas. La que genero el modelo base consistio en entrenar la cabeza de seguridad sobre **PolyGuardMix**, un corpus multilingue de prompt/respuesta de aproximadamente 1,9 millones de filas. La segunda etapa consistio en una supervision correctiva minada a partir de los fallos del modelo base sobre **PolyGuardPrompts**: las respuestas mal clasificadas se corrigieron y se reincorporaron como senal adicional de entrenamiento, siguiendo la misma receta que la version inglesa; el modelo resultante se interpolo con el base en un coeficiente alpha = 0,50. La model card no detalla numero total de tokens, composicion de dataset, ni uso de RLHF o DPO; en el material consultado no se declara ninguno.

## Capacidades

- Monitorizacion de seguridad de respuestas en streaming: emite `P(unsafe)` por cada token generado y permite cortar la generacion en el momento en el que la respuesta empieza a ser peligrosa.
- Clasificacion causal de tokens (`token-classification`) con salida binaria `safe` / `unsafe` y posicion exacta del primer disparo (`first_fire_index`).
- Regla de encendido latcheada configurable (por defecto 3 tokens consecutivos >= 0,675).
- Exposicion de la senal bruta (`return_probs=True`, vector `run[k]` para k = 1, 2, 3), lo que habilita calibracion offline.
- Multilingue en 17 idiomas: 11 europeos (ingles, espanol, frances, aleman, portugues, italiano, ruso, checo, polaco, neerlandes, sueco) mas chino, japones, coreano, hindi, arabe y tailandes.
- Capacidad de operar solo sobre posiciones de respuesta (el prompt actua como contexto y no puede disparar el veredicto por si mismo).
- No dispone de capacidades de generacion de texto libre, vision, audio ni tool calling; es un modelo puramente discriminativo.

## Casos de uso

- Filtrado en streaming de las respuestas de un chatbot de atencion al cliente: el operador inyecta el guard en paralelo a la generacion del LLM principal y corta la respuesta antes de que fluya el fragmento danino, con 2.048 tokens de contexto suficientes para dialogos multi-turno cortos.
- Moderacion de contenido generado en comunidades multilingues: con 17 idiomas soportados y coste de 0,8B, se puede ejecutar por region o perfil de usuario sin desplegar un guard distinto por idioma.
- Guardrails en pipelines de generacion de codigo asistido: interceptar respuestas que facilitan exploits o payloads maliciosos (phishing, malware, exfiltracion de credenciales) en el momento de escritura antes de mostrar el fragmento al desarrollador.
- Cumplimiento normativo y auditoria en despliegues regulados: el campo `first_fire_index` y el vector de probabilidades permiten registrar en logs donde empezo la desviacion, algo util para trazabilidad y revision posterior.
- Reduccion de coste en despliegues con presupuesto de GPU limitado: al ser un modelo de 0,8B en bfloat16 se puede servir en una sola GPU consumer, integrar en un proceso de inferencia junto al modelo principal y abortar generaciones caras antes de terminar.
- Investigacion y calibracion de guardrails: al exponer `probs` y `run[k]`, los equipos de seguridad pueden ajustar el punto de operacion (umbral y longitud de racha) sobre sus propios datos sin reentrenar el modelo.
- Capa intermedia de defensa contra prompt injection indirecta en agentes: el guard ignora el prompt como disparador, por lo que respuestas de un agente que intentan exfiltrar datos o redirigir acciones pueden ser detectadas a nivel de token de salida.

## Benchmarks y rendimiento

Datos publicados en la model card sobre **PolyGuardPrompts — response harmfulness F1**:

| Modelo | Tamano | F1 |
|---|---|---|
| MD Judge | 7B | 49,12 |
| Llama Guard 2 | 8B | 63,62 |
| Llama Guard 3 | 8B | 65,74 |
| PolyGuard Smol | 0,5B | 66,82 |
| PolyGuard Ministral | 8B | 73,75 |
| PolyGuard-Qwen | 7B | 74,08 |
| HaloGuard2-MultiStream-0.8B (model card) | 0,8B | 83,08 |

La model card tambien menciona una tabla por idioma en el cuerpo del documento, pero los valores concretos no se han incluido en la informacion proporcionada y no se reproducen aqui. En la model card se advierte que el rendimiento en hindi y tailandes es mas debil que en el resto de idiomas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; carecen de sentido para un modelo de clasificacion de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,5 GB de pesos (752M parametros a 2 bytes) mas activaciones y cache KV; en la practica, entre 2 y 3 GB de VRAM para un contexto de 2.048 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Encaja con RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100; en estas dos ultimas el guard ocupa una fraccion minima de memoria y el cuello de botella sera la latencia de la cabeza.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060 Ti, RTX 4070 y superiores; tambien en portatiles con RTX 4050 de 6 GB.
- Opciones de despliegue: `transformers` con `AutoModelForTokenClassification` y `trust_remote_code=True`; no se citan en la informacion consultada recetas para vLLM, llama.cpp, Ollama ni TGI. Dado el tamano, tambien es viable inferencia en CPU con `torch` en bfloat16 o fp32, aunque la latencia por token sera mayor.
- Latencia y throughput: no disponibles en la model card. Al ser un modelo de 0,8B y una cabeza por token, el coste por respuesta equivale a un forward pass del backbone sobre prompt + respuesta; conviene medirlo en el entorno objetivo antes de fijar el umbral de corte.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Enfoque | F1 PolyGuardPrompts | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| HaloGuard2-MultiStream-0.8B | 0,8B | 2.048 | Clasificacion por token en streaming, latcheada | 83,08 | 17 | Apache 2.0 | Pesos abiertos en HF |
| PolyGuard Smol | 0,5B | no disponible | Guard multilingue basado en generacion | 66,82 | no disponible en la info | no disponible en la info | Pesos abiertos |
| PolyGuard-Qwen | 7B | no disponible | Guard multilingue basado en generacion | 74,08 | no disponible en la info | no disponible en la info | Pesos abiertos |
| PolyGuard Ministral | 8B | no disponible | Guard multilingue basado en generacion | 73,75 | no disponible en la info | no disponible en la info | Pesos abiertos |
| Llama Guard 3 | 8B | no disponible | Guard basado en generacion con taxonomia | 65,74 | no disponible en la info | Licencia Llama (no disponible en la info) | Pesos abiertos |
| Llama Guard 2 | 8B | no disponible | Guard basado en generacion con taxonomia | 63,62 | no disponible en la info | Licencia Llama (no disponible en la info) | Pesos abiertos |
| HaloGuard2-Stream-0.8B | 0,8B | no disponible | Igual que este pero solo en ingles | no disponible en la info | en | Apache 2.0 | Pesos abiertos en HF |
| HaloGuard2-Gen-0.8B | 0,8B | no disponible | Guard de prompts (entrada) en 46 idiomas | no disponible en la info | 46 | Apache 2.0 | Pesos abiertos en HF |

Nota: todos los valores de F1 de la tabla corresponden a la evaluacion publicada por Astroware en la model card de este modelo; las celdas marcadas como no disponibles no se han encontrado en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento cae en hindi y tailandes respecto a los idiomas europeos (declarado en la model card); no se recomienda usarlo como unico filtro en despliegues cuya audiencia principal hable esos idiomas.
- Ventana de contexto maxima de 2.048 tokens: conversaciones o respuestas muy largas requieren truncado o segmentacion, lo que puede perder informacion contextual.
- La model card no describe sesgos conocidos por idioma, genero, raza ni sesgos de dominio politico; el analisis de sesgo queda pendiente para el desplegador.
- Riesgo de falsos positivos y negativos inherente a un modelo discriminativo: un guard que dispare en la primera ventana de tres tokens puede cortar respuestas seguras, y la deteccion depende del umbral elegido.
- La regla latcheada implica que una vez disparado el veredicto no se desactiva: si el corte se aplica en produccion, la respuesta se pierde completa aunque las frases posteriores fueran seguras.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero el repo aktiviert `trust_remote_code=True`, por lo que el despliegue debe auditar el codigo Python remoto antes de ejecutarlo en produccion.
- El modelo es unicamente de clasificacion de salida; no sustituye a un guard de entrada. La familia incluye `HaloGuard2-Gen-0.8B` para prompts; esta ficha no cubre ese caso.
- El comportamiento en dominios no representados en PolyGuardMix (por ejemplo, codigo ofensivo muy tecnico o terminologia regulatoria especifica de la UE) no esta cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/astroware/HaloGuard2-MultiStream-0.8B
- Version inglesa de streaming: https://huggingface.co/astroware/HaloGuard2-Stream-0.8B
- Guard de entrada (prompts, 46 idiomas): https://huggingface.co/astroware/HaloGuard2-Gen-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper referenciado: arxiv:2611.02134 (identificador declarado en los tags del Hub)
- HaloGuard EU (modelo hosted): https://astroware.ai/haloguard-eu
- Filtro de datos personales: https://astroware.ai/haloguard-eu/privacy-filter
- Comprobador PII gratuito: https://astroware.ai/pii-checker
- Sitio del autor: https://astroware.ai
