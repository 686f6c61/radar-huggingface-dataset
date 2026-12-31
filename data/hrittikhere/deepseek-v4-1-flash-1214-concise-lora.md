# hrittikhere/DeepSeek-V4.1-Flash-1214-concise-lora

## Resumen

`hrittikhere/DeepSeek-V4.1-Flash-1214-concise-lora` es un repositorio de adaptadores LoRA y QLoRA para `deepseek-ai/DeepSeek-V4.1-Flash-1214`, no un modelo completo. Contiene dos adaptadores entrenados sobre las propias respuestas del modelo base a 667 problemas de matematicas de `open-r1/OpenR1-Math-220k`: uno conciso (`concise/`), entrenado con la respuesta correcta mas corta de cada problema, y uno de control (`control/`), entrenado con una respuesta correcta elegida al azar. Lo publica el usuario de Hugging Face `hrittikhere` con licencia MIT y ocupa 0,2 GB.

El objetivo experimental es comprobar si el aprendizaje por imitacion de soluciones breves reduce el numero de tokens generados al razonar sin degradar la precision en matematicas. El resultado principal es un efecto pequeno: sobre 600 problemas de competicion en test sellado, el adaptador conciso genera un 3,9 % menos de tokens que el adaptador de control (intervalo del 95 %: 2,2 % a 5,7 %) con una diferencia de precision de -0,5 puntos (de -1,6 a +0,6). El propio autor documenta que el adaptador no supera al ajuste nativo de esfuerzo de razonamiento del modelo base.

La relevancia ahora es metodologica mas que de rendimiento: publica un protocolo de evaluacion medido en tokens generados (razonamiento incluido), intervalos de confianza y una comparacion contra el control, util para quien investigue destilacion de razonamiento con LoRA en modelos MoE cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre un modelo base MoE; LoRA de rango 16 sobre 8 proyecciones de atencion y de expertos compartidos en 40 capas |
| Parametros totales | 60.129.280 parametros entrenables en el adaptador; parametros del modelo base: no disponible |
| Parametros activos | No aplica al adaptador (es MoE el modelo base; datos de activos no disponibles) |
| Longitud de contexto | Hasta 131.072 tokens nuevos por generacion en la evaluacion del autor; el servido de referencia usa `--max-model-len 140000` |
| Tipos de cuantizacion | Entrenamiento QLoRA con los pesos del base en su cuantizacion nativa de 4 bits (MXFP4, expertos enrutados empaquetados como los publico DeepSeek); KV cache en fp8 en la configuracion de vLLM |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El base es un modelo Mixture-of-Experts de DeepSeek y los adaptadores son LoRA de rango 16 con alpha 32 y dropout 0,05 aplicados sobre 8 proyecciones (`wq_a`, `wkv`, `wq_b`, `wo_a`, `wo_b`, `w1`, `w3`, `down_proj`) en 40 capas, con todos los pesos del base congelados. Se aplica el modulo objetivo a proyecciones de atencion y de expertos compartidos. El entrenamiento se hizo en QLoRA sobre la cuantizacion nativa de 4 bits del base (MXFP4 en los expertos enrutados), lo que permite afinar un modelo grande sin descomprimir los pesos.

Los datos son 667 problemas de matematicas de `open-r1/OpenR1-Math-220k`, respondidos cuatro veces cada uno por el propio modelo base. El adaptador `concise/` (D) se entreno con la respuesta correcta mas breve de cada problema y `control/` (C) con una respuesta correcta aleatoria de los mismos problemas; las dos colecciones comparten 155 de las 667 respuestas, por lo que la potencia estadistica de la comparacion es limitada. Las respuestas de entrenamiento del conjunto conciso son un 37 % mas cortas, un contraste que el adaptador solo reproduce parcialmente. No se reporta numero de tokens de entrenamiento, ni RLHF/DPO, ni la composicion completa del dataset del base. La unica innovacion tecnica documentada es de metodo: la comparacion pareada entre adaptador conciso y adaptador de control sobre el mismo base y con el mismo ajuste de esfuerzo.

## Capacidades

- Generacion de texto con modo de razonamiento (thinking) activado y ajuste de esfuerzo de razonamiento (`reasoning effort`).
- Resolucion de problemas de matematicas con respuesta final verificable en formato `\boxed{}`.
- Produccion de cadenas de razonamiento mas breves en tokens cuando se usa el adaptador `concise/` (3,9 % menos que el control en el test sellado).
- Evaluado con un unico turno de usuario: texto del problema, linea en blanco y la instruccion `Put your final answer within \boxed{}.`.
- Despliegue con carga en tiempo de ejecucion de LoRA en vLLM (hasta dos adaptadores simultaneos, rango maximo 16).
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingueismo: la evaluacion se restringe a matematicas en ingles con respuesta comprobable.

## Casos de uso

- Experimentos de destilacion de razonamiento: usar la metodologia publicada (adaptador conciso frente a adaptador de control sobre el mismo base) para medir si la imitacion de soluciones cortas reduce tokens sin perder precision.
- Reduccion de coste de inferencia en matematicas: aplicar el adaptador `concise/` sobre el base en produccion de resolucion de problemas, aprovechando el 3,9 % de ahorro de tokens medido a esfuerzo 1 sin caida de precision detectable dentro del intervalo (-1,6 a +0,6 puntos).
- Analisis de eficiencia en tokens de razonamiento: el informe `docs/ResultsB.md` y los ratios publicados sirven de referencia para comparar ajustes de esfuerzo (esfuerzo 25 frente a esfuerzo 1, etc.) frente a adaptadores en modelos MoE.
- Evaluacion de infraestructura vLLM con LoRA dinamico: el repositorio incluye los comandos exactos de `vllm serve` y `load_lora_adapter` con tensor parallelism 4 y KV cache fp8 para reproducir la configuracion.
- Investigacion sobre datos de preferencia estructural: comparar dos senales de datos (respuesta mas corta correcta frente a respuesta aleatoria correcta) permite estudiar que propiedades de la respuesta ensenada generalizan.
- Reutilizacion de LoRA de rango bajo en modelos cuantizados: el ejemplo ilustra Como aflorar un adaptador sobre pesos base congelados en MXFP4 de 4 bits sin descomprimir el modelo, patron aplicable a otros MoE grandes.

## Benchmarks y rendimiento

El autor no publica MMLU, HumanEval ni GSM8K; publica una evaluacion propia de matematicas medibles. Modelo base: `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision fijada `1589ebaad349c28fa53ee02584ff0b48c1728522`), temperatura 1,0, hasta 131.072 tokens nuevos, sin respuestas cortadas, contando todos los tokens generados (razonamiento incluido). N1 es el base a esfuerzo de razonamiento 1, el ajuste con el que se evaluan los dos adaptadores. Un ratio menor que 1 significa menos tokens.

| Problemas | Comparacion | Tokens por problema, ratio (IC 95 %) | Tokens medios, ratio (IC 95 %) | Diferencia de precision en puntos (IC 95 %) |
|---|---|---|---|---|
| 600 test sellado, dos intentos | D frente a C (principal) | 0,961 (0,943 a 0,978) | 0,953 (0,916 a 0,991) | -0,5 (-1,6 a +0,6) |
| 600 test sellado, dos intentos | D frente a N1 | 0,947 (0,930 a 0,965) | 0,925 (0,891 a 0,962) | -0,3 (-1,4 a +0,8) |
| 600 test sellado, dos intentos | C frente a N1 | 0,986 (0,968 a 1,004) | 0,971 (0,937 a 1,005) | +0,2 (-0,9 a +1,3) |
| 100 dificiles, dos intentos | D frente a C | 0,984 (0,943 a 1,029) | 0,992 (0,927 a 1,065) | 0,0 (-1,5 a +1,5) |
| 100 dificiles, dos intentos | D frente a N1 | 0,963 (0,922 a 1,007) | 0,969 (0,905 a 1,033) | +1,0 (-1,0 a +3,5) |
| 200 faciles, un intento | D frente a C | 0,924 (0,885 a 0,965) | 0,827 (0,714 a 0,944) | +1,0 (-1,5 a +3,5) |
| 200 faciles, un intento | D frente a N1 | 0,923 (0,887 a 0,959) | 0,856 (0,789 a 0,929) | +1,0 (-2,0 a +4,0) |

Valores absolutos por ajuste:

| Ajuste | Test: precision | Test: tokens medios | Dificiles: precision | Dificiles: tokens medios | Faciles: precision | Faciles: tokens medios |
|---|---|---|---|---|---|---|
| Base, razonamiento off | 68,7 % | 2.074 | 63,5 % | 2.512 | 96,0 % | 535 |
| Base, effort 1 (N1) | 96,9 % | 4.682 | 97,0 % | 3.958 | 92,0 % | 463 |
| Base, effort 10 | 99,1 % | 8.737 | 98,5 % | 7.238 | 91,5 % | 808 |
| Base, effort 25 | 94,8 % | 3.615 | 94,5 % | 3.392 | 94,0 % | 433 |
| Base, effort 50 | 97,8 % | 5.923 | 97,5 % | 4.889 | 93,5 % | 634 |
| Base, effort 75 | 98,8 % | 7.282 | 98,5 % | 6.157 | 92,0 % | 729 |
| Base, effort 100 | no ejecutado | no ejecutado | 97,5 % | 9.248 | 91,0 % | 960 |
| Adaptador conciso (D) | 96,6 % | 4.332 | 98,0 % | 3.836 | 93,0 % | 396 |
| Adaptador control (C) | 97,1 % | 4.546 | 98,0 % | 3.867 | 92,0 % | 479 |

Lectura del autor: a igual numero de tokens generados, el adaptador conciso empata con el control nativo de esfuerzo dentro de 4 puntos (-0,3 puntos, -1,9 a +1,2, primer intento); el adaptador no se distingue del de control contra esa curva (-0,35 puntos, -2,10 a +1,34). Con un limite de 4.096 u 8.192 tokens, el ajuste effort 25 fue mejor opcion que cualquier adaptador (ahorra un 23 % de tokens frente a effort 1 por 2,1 puntos de precision). En una comparacion previa con 100 problemas dificiles la diferencia fue de 1,6 % (de 5,7 % menos a 2,9 % mas). El 96,0 % del base sin razonamiento en los problemas faciles no es una ventaja real: muchas respuestas rechazadas con razonamiento activo fallan por formato, no por resultado.

## Requisitos de hardware

- Inferencia: el adaptador pesa 0,2 GB, pero el base `DeepSeek-V4.1-Flash-1214` debe cargarse completo; VRAM del base no disponible en la informacion.
- El autor solo probo vLLM 0.35.0 sobre 4 GPU GB300, con tensor parallelism 4, KV cache fp8, LoRA en tiempo de ejecucion (`--max-lora-rank 16 --max-loras 2`), max-model-len 140000 y hasta 131.072 tokens nuevos por generacion.
- No cabe en GPU de consumo por el tamano del base (sin datos de consumo de VRAM); no hay pruebas documentadas en RTX 4090, A100 ni H100.
- Despliegue: vLLM con carga dinamica de LoRA (`load_lora_adapter`); no se probo carga con Transformers y PEFT.
- Latencia y throughput: no disponibles; solo se informan tokens medios por problema en la evaluacion.
- Para el baseline de precision se requiere GPU con memoria suficiente para 4 shards de tensor parallelism y KV cache en fp8.

## Comparativa con modelos similares

| Modelo / variante | Parametros del adaptador | Contexto | Rendimiento (test sellado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaptador conciso (D) | 60.129.280 entrenables | Hasta 131.072 tokens nuevos | 96,6 % precision, 4.332 tokens medios | MIT | Hugging Face |
| Adaptador control (C) | Rango 16, alpha 32, 8 proyecciones, 40 capas | Hasta 131.072 tokens nuevos | 97,1 % precision, 4.546 tokens medios | MIT | Hugging Face |
| Base, effort 1 (N1) | No aplica (modelo completo) | Hasta 131.072 tokens nuevos | 96,9 % precision, 4.682 tokens medios | No disponible | Hugging Face |
| Base, effort 25 | No aplica (modelo completo) | Hasta 131.072 tokens nuevos | 94,8 % precision, 3.615 tokens medios | No disponible | Hugging Face |

Alternativas de terceros con la misma tarea (reduccion de tokens de razonamiento en matematicas): no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los datos del estudio son del proprio autor y se limitan a 667 problemas de entrenamiento y 900 problemas de evaluacion; las dos colecciones de datos comparten 155 de 667 respuestas, lo que reduce la potencia de la comparacion D frente a C.
- El adaptador conciso solo logra un efecto de ~4 % en tokens con un entrenamiento cuyas respuestas son un 37 % mas cortas: buena parte del contraste no se aprendio.
- El estudio no supera al ajuste de esfuerzo de razonamiento del modelo base; con limites de 4.096 u 8.192 tokens, effort 25 es la opcion recomendada por el autor.
- Evaluado solo con un turno de usuario, con el formato `Put your final answer within \boxed{}.`, thinking activado, effort 1 y en ingles; otros niveles de esfuerzo, otros prompts y tareas fuera de matematicas con respuesta comprobable no se probaron.
- Solo probado con vLLM 0.35.0 y carga dinamica de LoRA; no hay garantia en Transformers, PEFT, llama.cpp ni Ollama, y no hay pruebas en hardware distinto de 4 GB300.
- El numpy de referencia y el ajuste de esfuerzo del base requieren verificar que el modelo base se sirve en la revision fijada (`1589ebaad349c28fa53ee02584ff0b48c1728522`).
- Riesgo de alucinacion en respuestas no matematicas no evaluado; sesgos no evaluados.
- El identificador `deepseek-ai/DeepSeek-V4.1-Flash-1214` no se ha verificado como un modelo publico de DeepSeek en esta ficha; los datos de arquitectura base, parametros y licencia del base no estan disponibles.
- Licencia MIT del adaptador es permisiva para uso comercial, pero conviene revisar la licencia del modelo base antes de su uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hrittikhere/DeepSeek-V4.1-Flash-1214-concise-lora
- Modelo base referenciado: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Informe completo (referenciado en la model card): `docs/ResultsB.md` en el repositorio
- Scripts de servido y evaluacion (referenciados en la model card): `src/serve.sh` y `src/eval_client.py` en el repositorio
