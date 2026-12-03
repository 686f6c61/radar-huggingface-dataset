# AtomicChat/MiniCPM5-15B-A2.5B

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura *mixture-of-experts* (MoE) desarrollado por OpenBMB, con aproximadamente 15.000 millones de parametros totales y unos 2.500 millones activos por token. La ficha que nos ocupa, publicada por AtomicChat, no contiene los pesos originales en formato nativo, sino un conjunto de cuantizaciones GGUF derivadas del checkpoint de OpenBMB, listas para ejecutarse con llama.cpp. El repositorio incluye builds desde IQ1 mixto (4,844 GB) hasta Q8_0 (15,972 GB), ademas de una variante "Uncensored" publicada en un repositorio aparte.

El interes practico de esta publicacion reside en que pone al alcance de hardware de consumo un modelo MoE de 15B con solo 2,5B de parametros activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. AtomicChat aporta, ademas de los ficheros, una evaluacion de fidelidad de las cuantizaciones frente al GGUF en BF16 (KLD medio, acuerdo top-1) y una bateria de tareas con 128 preguntas de GSM8K y 128 de ARC-Challenge.

La licencia es Apache 2.0, lo que facilita el uso comercial, y el modelo se distribuye bajo el tag `endpoints_compatible`, pensado para servir mediante llama.cpp (`llama-server`) con plantilla Jinja. No se dispone de informacion sobre la longitud de contexto nativa ni sobre los idiomas soportados en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer *mixture-of-experts* (MoE) |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | no disponible (los benchmarks usan ventanas de 2.048 tokens y `-c 2048` en el ejemplo de arranque) |
| Tipos de cuantizacion | IQ1 mixto, IQ3_XXS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 236,3 GB con todos los builds |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas MoE: de los ~15B parametros totales solo se activan ~2,5B por token, lo que permite un throughput alto con un coste de memoria dominado por el peso total (los expertos no activados siguen ocupando VRAM o RAM). La model card de AtomicChat no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo etapas de RLHF, DPO o similar; esa informacion corresponde al checkpoint original de OpenBMB y no se incluye en la documentacion proporcionada.

La innovacion destacable en esta publicacion es el proceso de cuantizacion: AtomicChat aplica *imatrix* a los builds de baja precision (IQ1 mixto, IQ3_XXS, Q4_K_M, Q5_K_M) y cuantizacion estandar a Q6_K y Q8_0. El build IQ1 mixto usa precision mixta con un 50,32% de los parametros en IQ1. La evaluacion se hizo contra un GGUF en BF16 generado por el propio equipo, con llama.cpp en la revision `e18d1b2`, y se reporta tambien una comprobacion de conversion en la que el GGUF BF16 coincide con el checkpoint nativo en 387 de 589 posiciones (65,70%).

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla Jinja compatible con `llama-server --jinja`.
- Razonamiento matematico basico y de varios pasos: el conjunto de evaluacion incluye 128 problemas de GSM8K resueltos con decodificacion greedy y *thinking* desactivado.
- Razonamiento cientifico de opcion multiple: 128 preguntas de ARC-Challenge en la misma bateria.
- Modo *thinking* conmutable: los benchmarks se ejecutaron con el modo de razonamiento desactivado, lo que implica que el modelo expone ese control.
- Ejecucion local y offline mediante llama.cpp, sin dependencia de API externa.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita exponerlo como servicio HTTP.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: con `AD-Q4_K_M` (9,301 GB) el modelo cabe en una GPU de consumo de 12-16 GB y permite conversaciones multi-turno sin salir a la nube, util para entornos con requisitos de privacidad.
- Razonamiento matematico asistido en herramientas educativas: el modelo resuelve problemas de tipo GSM8K con decodificacion greedy y respuesta numerica final, un formato que encaja en correctores automaticos y tutoria paso a paso.
- Clasificacion y respuesta de preguntas cientificas de opcion multiple: el rendimiento medido en ARC-Challenge (233/256 aciertos con `AD-Q4_K_M`) lo hace apto para pipelines de evaluacion y generacion de examenes con verificacion estricta.
- Despliegue en portatiles con GPU modesta: el build `AD-IQ3_XXS` (6,192 GB) permite ejecutar el modelo en GPUs de 8 GB, manteniendo 229/256 aciertos en la bateria de tareas, adecuado para prototipado y demos.
- Servicio HTTP interno con `llama-server`: el ejemplo de la model card (`--host 127.0.0.1 --port 8080 --jinja -c 2048 --parallel 1 -ngl 99`) sirve como base para montar un endpoint compatible con clientes tipo OpenAI en una maquina unica.
- Generacion de texto en lote sobre CPU o GPU mixta: al ser MoE con 2,5B activos, el coste por token es bajo comparado con un denso de 15B, lo que resulta util para tareas de resumen o reescritura a gran escala donde la latencia no es critica.
- Experimentacion con cuantizaciones de baja precision: la tabla de KLD y acuerdo top-1 del repositorio permite elegir el build segun el compromiso memoria/calidad, por ejemplo IQ1 mixto (4,844 GB, 77,273% de acuerdo top-1) para entornos muy restringidos.

## Benchmarks y rendimiento

Resultados publicados por AtomicChat sobre 128 preguntas de GSM8K y 128 de ARC-Challenge (256 en total), decodificacion greedy, *thinking* desactivado y scorer estricto:

| GGUF | Receta | Tamano (GB) | KLD medio ↓ | Acuerdo top-1 | Aciertos / 256 |
|---|---|---:|---:|---:|---:|
| AD-IQ1 mixed | imatrix | 4,844 | 0,37014 | 77,273% | — |
| AD-IQ3_XXS | imatrix | 6,192 | 0,17485 | 84,779% | 229 |
| AD-Q4_K_M | imatrix | 9,301 | 0,03462 | 93,650% | 233 |
| Q5_K_M | imatrix | 10,679 | 0,02224 | 94,713% | 234 |
| Q6_K | estandar | 12,340 | 0,01869 | 95,133% | — |
| Q8_0 | estandar | 15,972 | 0,00700 | 97,108% | — |

El KLD medio mide la divergencia respecto a la distribucion del GGUF en BF16 sobre las mismas ventanas; el acuerdo top-1 cuenta posiciones donde la cuantizacion y el BF16 predicen el mismo siguiente token en 24 ventanas neutras de 2.048 tokens. El guion indica builds sin puntuacion de tareas. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~5 GB con `AD-IQ1 mixed` (4,844 GB de pesos) hasta ~16 GB con `Q8_0` (15,972 GB), mas KV cache, buffers de runtime y el propio sistema operativo.
- GPU recomendadas: RTX 4090 (24 GB) para `Q6_K` y `Q8_0` con contexto amplio; RTX 4080/4070 Ti (16 GB) para `Q5_K_M`; RTX 4060 Ti 16 GB o RTX 3060 12 GB para `AD-Q4_K_M`; GPUs de 8 GB para `AD-IQ3_XXS` e `IQ1 mixed`.
- Cabe en GPU de consumo: si, en toda la gama desde 8 GB (builds IQ3/IQ1) hasta 24 GB (Q8_0).
- Opciones de despliegue: llama.cpp con soporte MiniCPM5 MoE, usando `llama-server` con `--jinja -c 2048 --parallel 1 -ngl 99`. La model card no menciona vLLM, TGI ni Ollama; el tag `endpoints_compatible` sugiere compatibilidad con clientes de endpoints, pero no se detalla.
- Latencia y throughput: no disponibles. Solo se indica que el modelo activa ~2,5B parametros por token, lo que reduce el coste computacional frente a un denso de 15B.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, un modelo denso de ~15B activaria los 15B parametros en cada token, mientras que este MoE activa ~2,5B, lo que se traduce en un coste por token menor a igualdad de memoria ocupada por los pesos. La model card no incluye comparaciones con otros modelos de la misma categoria, y no se han publicado cifras de MMLU u otros benchmarks que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La model card de AtomicChat no documenta sesgos conocidos, composicion del dataset ni filtros de seguridad del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo se evalua con scorer estricto en matematicas y ciencia, pero no hay datos de factualidad general.
- La variante "Uncensored" se publica en un repositorio separado (`MiniCPM5-15B-A2.5B-Uncensored-GGUF`); conviene revisar sus caracteristicas antes de usarla en produccion.
- El contexto usado en los benchmarks y en el ejemplo de arranque es de 2.048 tokens (`-c 2048`); la longitud de contexto nativa del modelo no se especifica, por lo que no se debe asumir una ventana mayor sin verificarla.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles en la informacion proporcionada.
- Las cuantizaciones de baja precision degradan la fidelidad: `AD-IQ1 mixed` baja al 77,273% de acuerdo top-1 y su KLD medio (0,37014) es un orden de magnitud superior al de `AD-Q4_K_M` (0,03462).
- La comprobacion de conversion del GGUF BF16 frente al checkpoint nativo dio 65,70% de coincidencia, un dato a tener en cuenta al interpretar los benchmarks de fidelidad.
- Licencia Apache 2.0: permite uso comercial, pero los pesos derivan del checkpoint de OpenBMB y conviene revisar la licencia original enlazada en la model card.
- El repositorio ocupa 236,3 GB por incluir todos los builds; la descarga debe hacerse seleccionando un unico fichero GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/MiniCPM5-15B-A2.5B
- Variante Uncensored: https://huggingface.co/AtomicChat/MiniCPM5-15B-A2.5B-Uncensored-GGUF
- Modelo base de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Licencia del modelo base: https://github.com/OpenBMB/MiniCPM/blob/main/LICENSE
- Commit de llama.cpp usado en los benchmarks: https://github.com/ggml-org/llama.cpp/commit/e18d1b21505423004e48b85403e3c699407e97c1
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq
