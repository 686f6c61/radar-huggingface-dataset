# icelord-rus/arrakis

## Resumen

Arrakis es una familia de modelos pequenos especializados en explicar entradas del journal de systemd: que ha ocurrido, cual es la causa probable y que hacer al respecto. Lo desarrolla el usuario icelord-rus y esta pensado como motor del plugin Arrakis de TurboJedi (a partir de la version 0.19), que envia al modelo las entradas del journal alrededor de la elegida y muestra la respuesta. Todo el procesamiento ocurre en la CPU del propio servidor, de modo que ningun contenido del journal sale de la maquina.

La familia se compone de cuatro variantes nombradas por el tamano de servidor para el que estan pensadas (XS, S, M y L), cada una un fine-tune de una base distinta: Qwen3.5-0.8B, Qwen3.5-2B, Gemma 4 E2B y Gemma 4 E4B. Los pesos se distribuyen unicamente en GGUF Q4_K_M para llama.cpp, con tamanos de fichero que van de 0,53 GB a 5,30 GB. Segun los datos del repositorio, el modelo suma 7.463.013.674 parametros en safetensors y el repo ocupa 26,3 GB.

El interes practico esta en el nicho: no es un modelo de proposito general, sino un asistente de diagnostico de logs entrenado sobre episodios reales de journald y sobre el corpus publico Loghub, con instrucciones y formato de prompt especificos del plugin. La licencia Apache 2.0 y la posibilidad de ejecucion en CPU lo hacen desplegable en nodos modestos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen3.5-0.8B, Qwen3.5-2B, Gemma 4 E2B y Gemma 4 E4B) |
| Parametros totales | 7.463.013.674 (dato de safetensors del repo; cada variante individual tiene el tamano de su base) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configuracion de llama-server en la model card) |
| Tipos de cuantizacion | Q4_K_M (unico formato distribuido) |
| Idiomas soportados | Ruso e ingles (medidos); el modelo responde en el idioma que pide el plugin |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp; el repo incluye safetensors (26,3 GB) |

Variantes publicadas segun la model card:

| Variante | Servidor objetivo | Base | Fichero | Memoria | RAM libre | Nota del juez | Tokens/s | Primera palabra |
|---|---|---|---|---|---|---|---|---|
| arrakis-xs-20261124-d0bb15 | 2 GB | Qwen3.5-0.8B | 0,53 GB | 1201 MB | 1,6 GB | 8,64 | 56 | 0,4 s |
| arrakis-s-20261124-d0bb15 | 4 GB | Qwen3.5-2B | 1,29 GB | 2291 MB | 3,0 GB | 9,35 | 33 | 0,9 s |
| arrakis-m-20261124-d0bb15 | 8 GB | Gemma 4 E2B | 3,42 GB | 4451 MB | 5,8 GB | 9,36 | 26 | 0,5 s |
| arrakis-l-20261124-e97d9b | 16 GB | Gemma 4 E4B | 5,30 GB | 7416 MB | 9,7 GB | 9,48 | 15 | 1,5 s |

## Arquitectura y entrenamiento

Cada variante es un fine-tune LoRA (mediante Unsloth, dos epocas) de su modelo base, posteriormente fusionado y cuantizado a Q4_K_M con llama.cpp. No se introduce una arquitectura nueva: se hereda la del transformer base correspondiente (Qwen3.5 o Gemma 4). La model card no detalla la composicion exacta de las bases ni innovaciones de atencion, por lo que esos detalles deben consultarse en las fichas de Qwen y Google.

El entrenamiento se realizo sobre episodios de journals de varias maquinas (nodos Proxmox, servidores, un escritorio y placas SBC) y sobre logs publicos de Loghub, formateados tal como los envia el plugin y con los secretos eliminados: 8962 episodios para ensenanza. Las respuestas provienen de un profesor (Gemma 4 26B-A4B) y se filtraron descartando las demasiado largas, las que contenian Markdown y las que citaban entradas inexistentes en el episodio. Una variante se publica solo cuando el juez la puntua igual o mejor que la anterior. El juez empleado es Qwen3-30B-A3B-Instruct-2507, que evalua de 1 a 5 la causa y el consejo sobre 300 episodios reservados.

## Capacidades

- Explicacion de entradas del journal de systemd: que ha ocurrido, causa probable y accion recomendada.
- Diagnostico de logs de sistema en formato journald, con contexto de las entradas circundantes.
- Generacion de texto conversacional orientada a un unico turno de diagnostico por episodio.
- Respuesta en ruso e ingles segun el idioma solicitado por el plugin (locale del sistema por defecto).
- Integracion mediante API compatible con OpenAI (`/v1/chat/completions`) servida por llama-server.
- Ejecucion en CPU sin GPU, con requisitos de memoria declarados por variante.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.
- Modo thinking desactivado en la configuracion recomendada (`enable_thinking: false`).

## Casos de uso

- Diagnostico de fallos en servidores Proxmox: el plugin envia las entradas del journal alrededor de un error y el modelo devuelve causa y remedio, sin sacar datos del nodo.
- Monitorizacion de servidores de 2 a 16 GB de RAM: la variante XS o S permite desplegar asistencia de logs en maquinas sin GPU ni recursos para modelos mayores.
- Analisis de logs de placas SBC y dispositivos embebidos: la variante XS (0,53 GB, 1201 MB de memoria) encaja en equipos con poca RAM.
- Triaje de incidencias en escritorios Linux: el modelo explica en lenguaje natural por que un servicio ha fallado y que comando o ajuste revisar.
- Soporte a administradores en entornos con requisitos de privacidad: al ejecutarse en local y no enviar el journal a terceros, cumple con politicas de confidencialidad estrictas.
- Analisis de corpus de logs publicos (Loghub) para investigacion: permite clasificar y explicar episodios de sistemas conocidos con un modelo pequeno y desplegable en CPU.
- Asistencia integrada en TurboJedi: el plugin selecciona automaticamente la variante segun la RAM del servidor leyendo `manifest.json` y configura llama-server.

## Benchmarks y rendimiento

La model card aporta notas de un juez (Qwen3-30B-A3B-Instruct-2507) sobre 300 episodios reservados, evaluando de 1 a 5 la causa y el consejo. Se comparan las variantes afinadas con sus bases sin ajustar:

| Variante | Base sin ajustar | Arrakis afinado | Idioma |
|---|---|---|---|
| XS (Qwen3.5-0.8B) | 3,56 | 8,64 | no especificado |
| S (Qwen3.5-2B) | 5,18 | 9,35 | no especificado |
| M (Gemma 4 E2B) | 7,79 | 9,36 | 9,51 en ingles / 9,29 en ruso |
| L (Gemma 4 E4B) | 8,94 | 9,48 | 9,52 en ingles / 9,28 en ruso |

Rendimiento medido en llama-server sobre un Xeon E5-2699 v3 de 16 hilos con AVX2:

| Variante | Tokens/s | Primera palabra |
|---|---|---|
| XS | 56 | 0,4 s |
| S | 33 | 0,9 s |
| M | 26 | 0,5 s |
| L | 15 | 1,5 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el diseno es para inferencia en CPU. La memoria indicada es de llama-server con `-c 8192`.
- Memoria por variante: XS 1201 MB, S 2291 MB, M 4451 MB, L 7416 MB; el instalador exige ademas un 30 % adicional de RAM libre (1,6 GB, 3,0 GB, 5,8 GB y 9,7 GB respectivamente).
- CPU de referencia: Xeon E5-2699 v3, 16 hilos, AVX2.
- GPU: no se documenta soporte ni requisitos de GPU; el modelo esta pensado para CPU.
- Despliegue: llama.cpp (llama-server) con `--jinja --cache-ram 0 --chat-template-kwargs '{"enable_thinking":false}'`; integracion con el plugin Arrakis de TurboJedi mediante `/v1/chat/completions` con presupuesto de 12000 bytes.
- Latencia: primera palabra entre 0,4 s (XS) y 1,5 s (L); throughput de 15 a 56 tokens/s segun variante en el hardware de referencia.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos especializados en explicacion de logs. Como referencia, se comparan las variantes entre si y con sus bases:

| Modelo | Parametros | Contexto | Nota del juez | Licencia | Formato |
|---|---|---|---|---|---|
| arrakis-xs | 0,8B (base) | 8192 | 8,64 | Apache 2.0 | GGUF Q4_K_M |
| arrakis-s | 2B (base) | 8192 | 9,35 | Apache 2.0 | GGUF Q4_K_M |
| arrakis-m | Gemma 4 E2B | 8192 | 9,36 | Apache 2.0 | GGUF Q4_K_M |
| arrakis-l | Gemma 4 E4B | 8192 | 9,48 | Apache 2.0 | GGUF Q4_K_M |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | 3,56 | Apache 2.0 | safetensors |
| Qwen3.5-2B (base) | 2B | no disponible | 5,18 | Apache 2.0 | safetensors |
| Gemma 4 E2B (base) | no disponible | no disponible | 7,79 | Apache 2.0 | safetensors |
| Gemma 4 E4B (base) | no disponible | no disponible | 8,94 | Apache 2.0 | safetensors |

## Limitaciones y advertencias

- El modelo esta entrenado para el prompt y el formato exactos del plugin Arrakis (instrucciones, entradas en su formato, hasta 12000 bytes); otro prompt u otro formato obtiene peores resultados.
- Solo se han medido ruso e ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: aunque se filtro al profesor por citar entradas inexistentes, no se garantiza que las respuestas no inventen causas o comandos.
- Se entreno en parte con logs privados; el autor verifico que no reprodujera nombres de hosts, usuarios o direcciones que sus bases tampoco nombran, pero no hay auditoria independiente.
- El contexto efectivo esta limitado a 8192 tokens y el plugin envia hasta 12000 bytes de entradas; episodios mas largos pueden truncarse.
- Orientado a CPU: el throughput (15-56 tokens/s) es bajo para cargas interactivas exigentes.
- Solo se distribuye Q4_K_M en GGUF; no hay variantes de mayor precision ni formatos alternativos.
- La licencia Apache 2.0 permite uso comercial, pero parte del entrenamiento usa Loghub (CC BY 4.0), cuya atribucion se incluye en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/icelord-rus/arrakis
- Repositorio del plugin TurboJedi: https://github.com/cyanide-burnout/TurboJedi
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Loghub: https://github.com/logpai/loghub
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Gemma 4 E2B: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B-it
