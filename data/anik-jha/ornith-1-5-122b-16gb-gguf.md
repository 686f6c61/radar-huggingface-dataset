# anik-jha/Ornith-1.5-122B-16GB-GGUF

## Resumen

Ornith-1.5-122B-16GB-GGUF es una cuantizacion GGUF podada del modelo Ornith-1.5-122B, publicado por el usuario anik-jha sobre el modelo base ornith-ai/Ornith-1.5-122B. El objetivo declarado es ejecutar un modelo de mezcla de expertos (MoE) de 122.000 millones de parametros en una GPU de 16 GB de memoria, algo imposible con los GGUF convencionales: el UD-IQ1_M de unsloth ocupa 37,6 GB y el UD-Q4_K_XL de referencia alcanza 74,2 GB. Para lograrlo se combinan tres piezas: un GGUF podado a 2 bits con 66 expertos por capa, un adaptador LoRA de recuperacion de bajo rango y un cliente de inferencia con parada y reintento.

La tecnica de poda es REAP (expert pruning por puntuacion), que conserva el 25 % de los expertos enrutados de cada capa (64 de 256) y restaura dos adicionales por capa, retrenados junto al adaptador. El resultado son 11,9 GB de pesos mas 1,2 GB de adaptador, con un consumo medido de 13,6 GB de VRAM a 32K de contexto y cache KV de 8 bits, y 15,1 GB a 128K. La licencia es MIT y el formato es exclusivamente GGUF para llama.cpp con soporte de Qwen3.5-MoE.

La relevancia del artefacto es practica: demuestra que un MoE grande puede degradarse de forma controlada hasta caber en hardware de consumo, midiendo el coste en calidad. El autor documenta HumanEval+ y MBPP+ con y sin reintento, y un experimento controlado en LiveCodeBench que aísla la contribucion del adaptador (+9,2 puntos, IC 95 % +3,1 a +15,4, McNemar p = 0,0075). Es un caso de estudio util para quien evalua tecnicas de poda de expertos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5-MoE, `qwen35moe` en llama.cpp) |
| Parametros totales | 122B (nominales del modelo base; el alcance del recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K probado por defecto; hasta 128K medido (15,1 GB de VRAM con cache KV de 8 bits) |
| Tipos de cuantizacion | GGUF IQ2_XXS (UD-IQ2_XXS podado) + adaptador LoRA GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen3.5-MoE, con 256 expertos enrutados por capa segun la model card. Sobre ese modelo, este repositorio aplica una poda REAP que conserva 64 expertos por capa (25 % de los 256) segun la puntuacion REAP, y despues restaura dos expertos adicionales por capa que se retrenan junto con un adaptador de recuperacion de bajo rango. El archivo final contiene 66 expertos por capa. El GGUF se podo a partir del UD-IQ2_XXS de unsloth (39,1 GB).

El adaptador LoRA introduce correcciones de bajo rango sobre los 64 expertos conservados en cada capa y debe cargarse obligatoriamente con `--lora-scaled`; el GGUF por si solo no fue evaluado. No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es el propio pipeline de poda mas recuperacion: reducir un MoE de 122B a un tamano manejable en 16 GB manteniendo una fraccion alta de la calidad original en tareas de codigo, con un coste medido y documentado.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activable (las puntuaciones de HumanEval+ y MBPP+ se midieron con razonamiento activado).
- Generacion de codigo en Python y otros lenguajes, evaluada en HumanEval+, MBPP+ y LiveCodeBench.
- Razonamiento multi-paso para problemas de programacion de dificultad easy y medium (LiveCodeBench v1 a v3).
- Conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: no disponibles; los idiomas no estan declarados en la model card.

## Casos de uso

- Asistencia de codigo en estaciones de trabajo con GPU de 16 GB: el modelo cabe entero en una RTX 4090 o similar con 32K de contexto, lo que permite autocompletado y generacion de funciones sin depender de la nube.
- Generacion de tests y parches en pipelines de CI: con HumanEval+ de 0,884 tras reintento, es viable como generador de candidatos que luego se validan con la suite de tests del proyecto.
- Prototipado de agentes de codigo en local: el contexto de 32K y el modo de razonamiento permiten cadenas de varios pasos sobre un repositorio pequeno, con la advertencia de usar el cliente de parada y reintento.
- Educacion y experimentacion con tecnicas de poda: el repositorio incluye `selections/ornith-reap25-plus2.json` y `redraw.py`, lo que lo convierte en una referencia reproducible para estudiar el impacto de REAP y de los adaptadores de recuperacion.
- Evaluacion comparativa de cuantizaciones: sirve como punto de medida del suelo de calidad de un MoE de 122B a 2 bits, util para decidir si merece la pena bajar de 4 bits en un despliegue concreto.
- Generacion de codigo por lotes en servidores con varias GPU pequenas: el consumo de 13,6 GB a 32K permite ejecutar varias instancias en paralelo en un nodo con varias tarjetas de 16 GB, con la penalizacion de velocidad documentada.
- Despliegue en entornos con requisitos de privacidad: al ser MIT y ejecutarse en local con llama.cpp, los datos no salen de la maquina, lo que encaja en entornos con restricciones de confidencialidad.

## Benchmarks y rendimiento

Resultados publicados en la model card. La comparacion de HumanEval+ y MBPP+ no es homogenea: la referencia uso una sola tirada sin penalizaciones, mientras que esta build usa el recetario completo (adaptador, flags de penalizacion y reintento).

| Benchmark | Referencia UD-Q4_K_XL | Esta build (primera tirada) | Esta build (con reintento) |
|---|---|---|---|
| HumanEval+ (fraccion resuelta) | 0,945 | 0,860 (141/164) | 0,884 (145/164) |
| MBPP+ (fraccion resuelta) | 0,810 | 0,693 (262/378) | 0,712 (269/378) |

LiveCodeBench (130 problemas easy y medium, v1 a v3, reservados antes de generar):

| Configuracion | Resueltos de 130 | Primera tirada |
|---|---|---|
| Poda simple al 25 % (64 expertos, sin adaptador) | 104 | 89 |
| Esta build (66 expertos + adaptador) | 116 | 100 |

Ganancia del adaptador: +9,2 puntos (IC 95 % +3,1 a +15,4; 15 ganados, 3 perdidos; McNemar p = 0,0075). En primera tirada, +8,5 puntos (IC 95 % +0,8 a +16,2). Por dificultad: easy 62 de 63, medium 54 de 67 (poda simple: 60 de 63 y 44 de 67). El modelo sin podar no se ejecuto sobre estos problemas y los problemas dificiles no se probaron.

## Requisitos de hardware

- VRAM medida al arrancar el servidor: 13,6 GB a 32K de contexto con cache KV de 8 bits; 13,9 GB a 32K con cache KV de 16 bits; 15,1 GB a 128K con cache KV de 8 bits.
- Archivos: 11,9 GB de GGUF podado mas 1,2 GB de adaptador (12,76 GB y 1,25 GB en la lista de archivos de Hugging Face, que cuenta en decimal).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) al limite, A100 y H100 sin problema. Cabe en tarjetas de 16 GB con el recetario documentado.
- Despliegue: exclusivamente llama.cpp con soporte de Qwen3.5-MoE (`qwen35moe`); evaluado con el commit `36cbf415` mas un parche local menor. No hay soporte declarado para vLLM, TGI u Ollama en la informacion disponible.
- Parametros de ejecucion obligatorios: `-ngl 99 -c 32768 -ctk q8_0 -ctv q8_0 -fa on --temp 0.6 --top-p 0.95 --top-k 20 --min-p 0 --presence-penalty 1.5 --repeat-last-n 20480` y `--lora-scaled` con el adaptador a escala 1.
- Latencia y throughput: el adaptador no se fusiona en los pesos, por lo que llama.cpp calcula la correccion en tiempo de ejecucion. En la prueba de LiveCodeBench, 1,7 veces el tiempo de pared de la poda simple (16.655 s frente a 9.815 s con 32 slots en paralelo) para 1,12 veces mas tokens. La velocidad con un solo usuario no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | VRAM a 32K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-122B-16GB-GGUF (esta build) | 122B MoE, 66 expertos por capa | 32K probado, 128K medido | GGUF 2 bits + LoRA | 13,6 GB (KV 8 bits) | MIT | Hugging Face, 1.316 descargas |
| Ornith UD-Q4_K_XL (unsloth, referencia) | 122B MoE | no disponible | GGUF 4 bits, 74,2 GB | 71,9 GB (KV 8 bits) | MIT (heredada del base) | Hugging Face |
| Ornith UD-IQ2_XXS (unsloth, sin podar) | 122B MoE | no disponible | GGUF 2 bits, 39,1 GB | no disponible | MIT (heredada del base) | Hugging Face |

No se dispone de datos de benchmarks de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente el adaptador LoRA: el GGUF podado por si solo no fue evaluado y su calidad se degrada.
- Requiere los dos flags de penalizacion (`--presence-penalty 1.5 --repeat-last-n 20480`) y el cliente `redraw.py` o una regla equivalente; sin ellos el modelo entra en bucles de repeticion con frecuencia.
- Aun con el recetario completo, 22 de 130 primeras tiradas en LiveCodeBench se detuvieron por repeticion; tras tres tiradas, 4 problemas seguian en bucle y 2 agotaron el limite de tokens.
- MBPP+ baja ligeramente con el adaptador: 269 de 378 frente a 276 de la poda simple (−1,9 puntos, IC 95 % −5,6 a +1,6; McNemar p = 0,382). La diferencia no es estadisticamente significativa, lo que no demuestra que sean equivalentes.
- La comparacion de HumanEval+ y MBPP+ con la referencia de 4 bits no es homogenea: la brecha incluye tanto la poda como el paso de 4 a 2 bits.
- El adaptador penaliza la velocidad: 1,7 veces el tiempo de pared en la prueba por lotes. La velocidad con un solo usuario no esta medida.
- La cuantizacion a 2 bits y la poda al 25 % implican un riesgo de alucinacion y de perdida de cobertura en lenguajes y dominios poco representados; no hay evaluaciones fuera de codigo.
- Idiomas soportados no declarados: no hay garantia de calidad multilingue.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero conviene verificar las condiciones del modelo base ornith-ai/Ornith-1.5-122B.
- Dependencia de una version concreta de llama.cpp con soporte de `qwen35moe`; otras versiones pueden no cargar el modelo o el adaptador.
- El alcance del recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Ornith-1.5-122B-16GB-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Paper de referencia 1: arXiv:2611.20419
- Paper de referencia 2: arXiv:2607.16721
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF de referencia de unsloth (UD-Q4_K_XL y UD-IQ2_XXS): no disponible en la informacion proporcionada
