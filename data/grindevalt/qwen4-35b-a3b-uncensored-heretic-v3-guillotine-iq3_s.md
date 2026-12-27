# GrinDeValt/Qwen4-35B-A3B-Uncensored-Heretic-v3-Guillotine-IQ3_S

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-Guillotine-IQ3_S es una cuantizacion GGUF de 3 bits (GSQ-RCO-IQ3_S) publicada por el usuario GrinDeValt sobre el modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF. Se trata de una variante derivada de la familia Qwen4 de 35.000 millones de parametros totales con arquitectura Mixture-of-Experts (unos 3.000 millones activos por token, segun el sufijo A3B) a la que se han aplicado tecnicas de "abliteracion" o desensibilizacion (etiquetas heretic, uncensored, decensored) y, en esta publicacion, una poda fisica de expertos por capa mediante la herramienta gguf-guillotine.

El aporte concreto de esta ficha es el recorte de expertos: se ofrecen dos variantes, 160E (160 de 256 expertos por capa, 37,5 % menos) y 192E (192 de 256, 25 % menos), con el objetivo de reducir el peso del shard principal a 11,49 GB y 13,20 GB respectivamente, de modo que el modelo pueda ejecutarse en equipos con 12 GB de VRAM o 16 GB de memoria unificada en Apple Silicon. El modelo se distribuye en dos shards, donde el segundo (11,52 GB, pesos n-gram) es compartido e identico al del modelo base sin modificar.

Es relevante ahora porque muestra un patron de optimizacion orientado a hardware de consumo: poda selectiva de expertos, cuantizacion agresiva a 3 bits y evaluacion con una bateria de 50 tareas agenticas sobre un MacBook Pro M1 Pro de 16 GB, reportando el compromiso entre tamano, velocidad y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Moe) sobre transformer, segun las etiquetas; numero de capas y dimensiones no disponibles |
| Parametros totales | 35.000 millones (denominacion 35B-A3B); expertos por capa: 256 en el modelo completo, 160 o 192 tras la poda |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B); no disponible el desglose exacto tras la poda |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo de la model card; no disponible el maximo oficial soportado |
| Tipos de cuantizacion | GSQ-RCO-IQ3_S (3 bits) en el shard 1; el shard 2 n-gram (11,52 GB) es identico al del base y sirve tanto para GSQ-RCO-IQ3_S como para UD-Q4_K_XL |
| Idiomas soportados | ingles (en) y ruso (ru) declarados; el autor advierte de que la poda reduce masa de router para CJK, arabe y tailandes |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, dividido en dos shards (00001-of-00002 y 00002-of-00002), compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de un modelo MoE derivado de Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos (denominacion 35B-A3B). La publicacion no detalla la arquitectura interna del base (numero de capas, dimension oculta, mecanismo de atencion ni funcion de router), asi que esos datos quedan como no disponibles. Sobre el base se aplicaron dos procesos: una desensibilizacion ("abliteracion"/"heretic") que reduce los rechazos del modelo y, en este repositorio, una poda fisica de expertos (etiquetas expert-pruning, reap, guillotine) realizada con la herramienta gguf-guillotine.

La poda elimina expertos completos por capa antes de la reempaquetacion, de modo que el shard 1 pasa de 16,61 GB (256 expertos) a 11,49 GB (160 expertos) o 13,20 GB (192 expertos) sin recuantizacion adicional de los expertos supervivientes, lo que el autor describe como 0 % de perdida por recuantizacion. El segundo shard contiene pesos n-gram (11,52 GB) que permanecen en RAM o mapeados en memoria (mmap), no en VRAM. No se indica nada sobre datos de entrenamiento, volumen de tokens, composicion del dataset ni proceso de RLHF o DPO; esa informacion no esta disponible. El autor si documenta metricas de masa de router: la variante 160E elimina el 65,42 % de la masa de router para CJK, arabe y tailandes; la 192E elimina el 54,91 % de foreign_cjk pero incorpora la capacidad frontend_ui y lenguajes extra (Go, Java, C#, Swift, Kotlin), conservando el 93,82 % de la masa objetivo.

## Capacidades

- Generacion de texto en ingles y ruso.
- Razonamiento en modo con y sin "thinking": la model card evalua think=off y think=on mediante etiquetas think, aunque no se muestra el literal.
- Tool calling / function calling, con resultados reportados de 13/15, 14/15 y 13/15 en BFCL v4 Tool segun la variante.
- Capacidad de agentes locales y razonamiento multi-paso (etiqueta local_agent; subconjunto de 50 tareas agenticas).
- Generacion de codigo en Python (HumanEval de 15 tareas) y, en la variante 192E, lenguaje Go, Java, C#, Swift y Kotlin.
- Generacion de paginas web: la variante 192E produce paginas dark-mode responsivas en una sola pasada con repeat_penalty=1.0; la variante 160E genera mejor JavaScript/Canvas que CSS.
- Salida en JSON estricto (subconjunto local-agent/RU/JSON).
- Capacidades multilingues limitadas: no hay idiomas adicionales declarados y la poda reduce el enrutamiento para CJK, arabe y tailandes.
- Soporte en llama.cpp con flags de decodificacion especulativa: el ejemplo con bmoe-server incluye --mtp --draft 2.

## Casos de uso

- Asistente local en portatiles Apple Silicon de 16 GB: el shard 160E (11,49 GB) mas el shard n-gram de 11,52 GB cabe en memoria unificada sin swap; el autor reporta 0 MB de crecimiento de swap y 21,3-24,7 tok/s.
- Agentes de tool calling en local: la variante 192E obtiene 14/15 en BFCL v4 Tool, la mejor cifra de las variantes, por lo que es la opcion preferida para pipelines de llamadas a herramientas sin dependencia de la nube.
- Generacion de codigo asistida con verificacion en CI: HumanEval de 15 tareas con 13,5/15 (160E) y 12/15 o 13/15 (192E) permiten usar el modelo como generador de borradores de funcion en entornos de desarrollo con pruebas automatizadas.
- Prototipado de interfaces web: la variante 192E incluye capacidades frontend_ui y genera paginas de aterrizaje responsivas dark-mode en una sola pasada, con la cautela de que el ajuste fino de CSS en 160E es debil.
- Razonamiento con modo lento si/no rapido: think=off da 85-86 % en la bateria de 50 tareas y think=on 78-82 %, lo que permite elegir entre latencia baja (think=off) y mayor profundidad (think=on) segun el caso.
- Salida estructurada JSON para integracion en APIs: el subconjunto local-agent/RU/JSON (15 tareas) reporta 12-15 aciertos segun la variante, util para rellenar esquemas de API o formularios.
- Procesamiento de texto en ingles y ruso en entornos sin cobertura de GPU de datacenter: uso en 6-8 GB de VRAM con descarga de expertos a CPU mediante --n-cpu-moe.

## Benchmarks y rendimiento

Los benchmarks publicados por el autor se ejecutaron en un MacBook Pro 14 con M1 Pro (16 GB de memoria unificada), con bmoe-server y contexto de 32.768 tokens, sobre una bateria de 50 tareas (15 de BFCL tool calling, 5 sin herramientas, 15 de HumanEval en Python y 15 de agente local/ruso/JSON). Los resultados comparan la variante podada 160E, la 192E y el modelo completo 256E, con think=off y think=on.

| Metrica | Stock 256E (off) | 160E (off, media de 2) | 192E (off) | Stock 256E (on) | 160E (on, media de 2) | 192E (on) |
|---|---|---|---|---|---|---|
| Shard 1 | 16,61 GB | 11,49 GB | 13,20 GB | 16,61 GB | 11,49 GB | 13,20 GB |
| Total 50 tareas | 43/50 (86,0 %) | 42,5/50 (85,0 %) | 43/50 (86,0 %) | 42/50 (84,0 %) | 41,0/50 (82,0 %) | 39/50 (78,0 %) |
| BFCL v4 Tool (15) | 13/15 | 13,0/15 | 14/15 | 13/15 | 13,0/15 | 13/15 |
| BFCL v4 No-Tool (5) | 4/5 | 4,0/5 | 4/5 | 4/5 | 4,0/5 | 4/5 |
| HumanEval Python (15) | 11/15 | 13,5/15 | 12/15 | 13/15 | 12,5/15 | 13/15 |
| Local Agent / RU / JSON (15) | 15/15 | 12,0/15 | 13/15 | 12/15 | 11,5/15 | 9/15 |
| Velocidad (M1 Pro 16 GB) | 22,4 tok/s | 21,3 tok/s | 12,8 tok/s (16,0 en HTML) | 22,5 tok/s | 24,7 tok/s | no disponible |

Notas del autor: la 192E iguala al modelo stock en think=off (43/50) y alcanza 14/15 en tool calling, pero baja a 9/15 en la bateria local-agent con think=on por fallos de formato estricto y una fallo aritmetico persistente en sanity_math_ru. La 160E es la mas rapida y la mas ligera, con la variante think=on reportando 24,7 tok/s frente a 22,5 tok/s del stock. No se han publicado resultados de MMLU, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria necesaria: el shard 1 ocupa 11,49 GB (160E) o 13,20 GB (192E); el shard 2 n-gram de 11,52 GB se carga en RAM o mmap, no en VRAM. Total en disco, unos 23 GB por variante.
- Equipos objetivo declarados por el autor: 16 GB de RAM en Apple Silicon (MacBook Pro M1 Pro, ejecutado con bmoe-server) y 12 GB de VRAM en GPU, con reducciones adicionales a 6-8 GB de VRAM junto a 16-32 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-server, con el PR #33626 o posterior), bmoe-server del proyecto BigMoeOnEdge y llama.cpp como libreria declarada en el repositorio; no se mencionan vLLM, Ollama ni TGI.
- Flags de ejemplo: en Apple Silicon, bmoe-server -c 32768 --mtp --draft 2; en GPU, llama-server -ngl 99 -ot per_layer_token_embd=CPU -fa on -c 32768 -ctk q8_0 -ctv q8_0 --jinja; para 6-8 GB de VRAM se anade --n-cpu-moe N.
- Throughput reportado en M1 Pro de 16 GB: 21,3 tok/s con 160E en think=off, 24,7 tok/s con 160E en think=on, 12,8 tok/s con 192E en think=off (16,0 tok/s en generacion de HTML) y 22,4-22,5 tok/s en el stock 256E. Latencia no reportada.
- Consumo de memoria: 0 MB de crecimiento de swap reportado en el M1 Pro de 16 GB para ambas variantes podadas y para el stock.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion y tamano shard 1 | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v3-Guillotine 160E (esta ficha) | 35B (poda a 160 expertos de 256 por capa) | ~3B (A3B) | 32.768 en configuracion de ejemplo | GSQ-RCO-IQ3_S, 11,49 GB | apache-2.0 | 42,5/50 (off), 41,0/50 (on), 21,3-24,7 tok/s (M1 Pro) |
| Qwen4-35B-A3B-Uncensored-Heretic-v3-Guillotine 192E | 35B (192 expertos de 256) | ~3B (A3B) | 32.768 en configuracion de ejemplo | GSQ-RCO-IQ3_S, 13,20 GB | apache-2.0 | 43/50 (off), 39/50 (on), 12,8-16,0 tok/s |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF (stock 256E) | 35B (256 expertos de 256) | ~3B (A3B) | 32.768 en configuracion de ejemplo | GSQ-RCO-IQ3_S, 16,61 GB; tambien UD-Q4_K_XL | apache-2.0 (heredado por el repo base) | 43/50 (off), 42/50 (on), 22,4 tok/s |
| Alternativa estandar en la misma categoria (Qwen4 sin desensibilizar) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite comparar frente a otros modelos de tamano similar fuera de la propia cadena de derivados; para el resto de alternativas, los datos no estan disponibles.

## Limitaciones y advertencias

- El modelo ha sido desensibilizado (etiquetas abliterated, uncensored, heretic): no incorpora los mecanismos de rechazo de la version original, lo que aumenta el riesgo de generar contenido inapropiado y traslada al usuario la responsabilidad de filtrado y moderacion.
- La poda de expertos degrada capacidades de forma medible: la 160E pierde el 65,42 % de masa de router para CJK, arabe y tailandes y rinde peor en CSS; la 192E pierde el 54,91 % de foreign_cjk y baja a 9/15 en local_agent con think=on.
- Riesgo de alucinacion no cuantificado en la model card; el autor reporta un fallo aritmetico persistente en sanity_math_ru para la 192E, lo que indica fragilidad en tareas de calculo.
- La salida estricta en JSON y los formatos de tool calling fallan en una fraccion no despreciable de tareas con think=on (9/15 en la bateria local-agent).
- El modelo se distribuye en dos shards y necesita una descarga manual adicional del shard 2 desde el repositorio base OS-Software; la correspondencia de nombres de archivo debe respetarse o el shard 2 no se carga. No es un GGUF autocontenido.
- Contexto de trabajo documentado en 32.768 tokens; no se proporciona el maximo oficial ni pruebas de longitud extendida.
- Los benchmarks son internos del autor, sobre un unico equipo (M1 Pro, 16 GB), con una bateria de 50 tareas no equivalente a MMLU, GSM8K o HumanEval completo; no son comparables a resultados publicados de terceros.
- La licencia apache-2.0 permite uso comercial, pero los avisos sobre contenido desensibilizado y la ausencia de evaluaciones de seguridad externas desaconsejan el uso en produccion con usuarios finales sin una capa de moderacion propia.
- La puntuacion de la variante 160E es la media de dos ejecuciones y la model card no detalla varianza ni protocolo de evaluacion (temperatura, muestreo, semillas).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GrinDeValt/Qwen4-35B-A3B-Uncensored-Heretic-v3-Guillotine-IQ3_S
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Herramienta gguf-guillotine: https://github.com/disneyyensid6-cmyk/gguf-guillotine
- BigMoeOnEdge (bmoe-server): https://github.com/Helldez/BigMoeOnEdge
- llama.cpp, pull request #33626: https://github.com/ggml-org/llama.cpp/pull/33626
