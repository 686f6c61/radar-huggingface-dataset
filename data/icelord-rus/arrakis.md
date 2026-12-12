# icelord-rus/arrakis

## Resumen

Arrakis es una familia de modelos de lenguaje de pequeno tamano especializados en explicar entradas del journal de systemd: que ha ocurrido, cual es la causa probable y que hacer al respecto. Lo desarrolla icelord-rus para el plugin Arrakis de TurboJedi (version 0.19 en adelante), que envia al modelo las entradas del journal alrededor de la seleccionada y muestra la respuesta. El modelo corre en la CPU del propio servidor cuyo journal lee, de modo que ninguna entrada del journal sale de la maquina.

La familia se compone de cuatro variantes nombradas por el tamano de servidor al que van destinadas, no por su modelo base: arrakis-xs (Qwen3.5-0.8B, para servidores de 2 GB), arrakis-s (Qwen3.5-2B, 4 GB), arrakis-m (Gemma 4 E2B, 8 GB) y arrakis-l (Gemma 4 E4B, 16 GB). Todas se distribuyen en formato GGUF para llama.cpp, con cuantizacion Q4_K_M y una variante XS en Q8_0. La variante con mas descargas y recomendada para la mayoria de servidores es arrakis-s, que obtiene una nota de 9,29 frente a 9,36 de M y 9,57 de L, con un tercio de la memoria de esta ultima.

El interes actual del modelo reside en su enfoque de despliegue en el borde: inferencia local en CPU sobre hardware modesto, sin enviar datos sensibles de logs a servicios externos, y con un ajuste fino orientado a una tarea muy concreta (diagnostico de entradas de journald) en lugar de capacidades generales. El repositorio declara 7.463.013.674 parametros en safetensors, aunque las variantes individuales son mucho mas pequenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen3.5 y Gemma 4, segun variante) |
| Parametros totales | 7.463.013.674 (dato del repo en safetensors); por variante: XS 0,8B, S 2B, M Gemma 4 E2B, L Gemma 4 E4B |
| Parametros activos | No disponible (los modelos base Gemma 4 son MoE; el dato de activos por variante no se especifica) |
| Longitud de contexto | 8192 tokens (configuracion de llama-server con `-c 8192`); presupuesto de peticion de 12000 bytes |
| Tipos de cuantizacion | Q4_K_M (todas las variantes); XS tambien en Q8_0 |
| Idiomas soportados | Ruso y ingles (ambos entrenados y medidos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

Cada variante es un fine-tune mediante LoRA (con Unsloth, dos epocas) de un modelo base distinto: Qwen3.5-0.8B y Qwen3.5-2B para XS y S, y Gemma 4 E2B y Gemma 4 E4B para M y L. Tras el entrenamiento, los adaptadores se fusionan y se cuantizan a Q4_K_M con llama.cpp. El autor indica que el modelo pierde mas calidad en 4 bits que en 8: la variante XS obtiene 8,87 en Q8_0 frente a 8,65 en Q4_K_M, con un 8 % de respuestas inventadas frente a un 12 %.

El conjunto de entrenamiento consta de 13.356 pares, construidos a partir de episodios de journals de varias maquinas (nodos Proxmox, servidores, un escritorio, placas de una sola placa) y de logs publicos de Loghub, con los secretos eliminados y la mitad de los propios en ingles. Las respuestas provienen de un profesor (Gemma 4 26B-A4B) y se filtran por longitud excesiva, formato Markdown o mencion de entradas que el episodio no contiene; la mitad de los episodios se reformulan en ingles. Los nombres de hosts, usuarios, dominios y direcciones se sustituyen por nombres ficticios (host1, user1, domain1.example) de forma coherente entre peticion y respuesta, para que el modelo aprenda a tomar los nombres de las entradas y no los de las maquinas de entrenamiento. Una variante se publica solo cuando el juez (Qwen3-30B-A3B-Instruct-2507) la califica igual o mejor que la anterior.

## Capacidades

- Diagnostico de entradas de systemd journal: explica que ha ocurrido, la causa probable y la accion recomendada.
- Analisis de contexto de logs: procesa las entradas alrededor de la seleccionada, en el formato exacto del plugin (hasta 12000 bytes).
- Sugerencia de ventanas del journal a revisar a continuacion (arrakis-s desde el 2026-12-10, TurboJedi 0.22 o posterior; acerto en los 54 episodios de 300 que lo piden).
- Multilingue en ruso e ingles, con la lengua de respuesta controlada por el parametro `language` de la configuracion del plugin.
- Integracion mediante API compatible con OpenAI (`/v1/chat/completions`) en llama-server.
- Modo de razonamiento desactivable mediante `--chat-template-kwargs '{"enable_thinking":false}'`.
- Ejecucion en CPU sin GPU, con memoria ajustada por variante (de 1262 MB a 7428 MB).

## Casos de uso

- Diagnostico de incidencias en servidores: el modelo recibe las entradas del journal alrededor de un fallo y devuelve causa probable y accion recomendada, adecuado porque esta entrenado especificamente sobre el formato del plugin y logs reales.
- Operacion de nodos Proxmox y servidores Linux: con arrakis-s o arrakis-m se puede desplegar en el propio nodo y consultar fallos de arranque, servicios caidos o errores de kernel sin salir de la maquina.
- Cumplimiento y privacidad de logs: al ejecutarse en la CPU del servidor, ninguna entrada del journal se transmite a terceros, lo que encaja en entornos con datos sensibles o requisitos de residencia de datos.
- Asistencia a administradores en placas de una sola placa y equipos de 2 GB: arrakis-xs (1262 MB, Q8_0 o Q4_K_M) permite diagnostico local en hardware muy limitado.
- Triage automatizado de logs publicos (Loghub y similares): el modelo se entreno en parte con estos datos y puede resumir causas en pipelines de analisis de logs.
- Integracion en herramientas de monitorizacion: mediante la API compatible con OpenAI de llama-server, se puede conectar a scripts o dashboards que envien entradas y reciban explicaciones.
- Analisis de logs en ruso e ingles: util para equipos que operan en cualquiera de los dos idiomas, con notas de 9,61 y 9,55 para arrakis-l.

## Benchmarks y rendimiento

Las notas provienen de un juez (Qwen3-30B-A3B-Instruct-2507) sobre 300 episodios reservados, evaluando causa y consejo de 1 a 5 cada uno. Los modelos base sin ajustar obtienen 3,56, 5,18, 7,79 y 8,94 en la misma prueba.

| Variante | Base | Nota global | Nota EN | Nota RU | Memoria (llama-server, -c 8192) | RAM libre requerida | Tokens/s | Primera palabra |
|---|---|---|---|---|---|---|---|---|
| arrakis-xs | Qwen3.5-0.8B | 9,10 | 9,13 | 9,08 | 1262 MB | 1,7 GB | 42 | 0,5 s |
| arrakis-s | Qwen3.5-2B | 9,29 | 9,51 | 9,39 | 2284 MB | 3,0 GB | 33 | 0,9 s |
| arrakis-m | Gemma 4 E2B | 9,36 | 9,51 | 9,29 | 4451 MB | 5,8 GB | 26 | 0,5 s |
| arrakis-l | Gemma 4 E4B | 9,57 | 9,61 | 9,55 | 7428 MB | 9,7 GB | 15 | 1,5 s |

Mediciones en un Xeon E5-2699 v3 de 16 hilos con AVX2. En un Intel i3-6100U de 2 nucleos, una peticion de 39 entradas (12 KB) tardo 97 s con XS, 162 s con S y 105 s con M; una sola entrada, 7, 12 y 13 s respectivamente. La calidad en Q8_0 para XS es 8,87 frente a 8,65 en Q4_K_M, con 8 % de respuestas inventadas frente a 12 %.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para inferencia en CPU. Memoria RAM necesaria segun variante: 1262 MB (XS), 2284 MB (S), 4451 MB (M) y 7428 MB (L) con llama-server a `-c 8192`.
- RAM libre recomendada por el instalador: 1,7 GB (XS), 3,0 GB (S), 5,8 GB (M) y 9,7 GB (L), que corresponde a la memoria mas un 30 %.
- GPU: no se mencionan GPU recomendadas; el diseno es CPU-first. No hay datos de rendimiento en A100, H100 o RTX 4090.
- Cabe en cualquier maquina con la RAM indicada, incluidas placas de una sola placa y servidores modestos; no requiere GPU de consumo.
- Despliegue: llama.cpp (llama-server) con `--jinja --cache-ram 0` y plantilla de chat con thinking desactivado; tambien distribuible mediante el instalador `arrakis.sh` de TurboJedi, que lee `manifest.json` y elige el modelo segun la RAM.
- Latencia y throughput: 42, 33, 26 y 15 tokens/s en Xeon E5-2699 v3 de 16 hilos; primera palabra en 0,5, 0,9, 0,5 y 1,5 s. En CPUs de pocos nucleos la lectura de peticiones largas domina el tiempo (hasta 162 s para 12 KB con S en un i3-6100U).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arrakis-xs / s / m / l | 0,8B / 2B / Gemma 4 E2B / E4B | 8192 | Diagnostico de journald en CPU | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-0.8B / 2B (base) | 0,8B / 2B | No disponible | Proposito general | Apache 2.0 | Hugging Face |
| Gemma 4 E2B / E4B (base) | E2B / E4B | No disponible | Proposito general | Licencia de Gemma 4 | Hugging Face |

No se dispone de datos de benchmarks de modelos de proposito general comparables en la informacion proporcionada; las unicas comparaciones publicadas son las notas del juez sobre los propios modelos base (3,56, 5,18, 7,79 y 8,94 frente a 9,10, 9,29, 9,36 y 9,57).

## Limitaciones y advertencias

- Entrenado para el prompt y el formato exactos del plugin Arrakis; otro prompt u otro formato obtiene resultados inferiores, segun el autor.
- Solo ruso e ingles; no se han medido otros idiomas.
- Riesgo de alucinacion: entre el 8 % y el 12 % de respuestas inventadas en la variante XS segun cuantizacion; el autor reporta que L inventa menos donde hay memoria abundante.
- La cuantizacion Q4_K_M penaliza mas a la variante XS (8,65 frente a 8,87 en Q8_0).
- En CPUs de pocos nucleos la latencia puede ser alta (hasta 162 s para una peticion de 12 KB con arrakis-s en un i3-6100U).
- El contexto practico esta limitado a 8192 tokens y a un presupuesto de 12000 bytes de entradas.
- Licencia Apache 2.0, pero parte del entrenamiento usa Loghub (CC BY 4.0), cuya atribucion debe conservarse.
- Los modelos anteriores, entrenados con nombres reales, se descartaron por riesgo de fuga de nombres de journals privados; las versiones actuales se entrenan solo con nombres ficticios.
- Las notas proceden de un juez automatico, no de evaluacion humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/icelord-rus/arrakis
- Plugin TurboJedi: https://github.com/cyanide-burnout/TurboJedi
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Loghub: https://github.com/logpai/loghub
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Gemma 4 E2B-it: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base Gemma 4 E4B-it: https://huggingface.co/google/gemma-4-E4B-it
