# Anivashisht/ft-gpt-oss-fastjudge

## Resumen

FastJudge es un adaptador LoRA de rango 16 sobre el modelo `unsloth/gpt-oss-20b-BF16`, desarrollado por el usuario Anivashisht para la pista `ft-gpt-oss` de la White Circle Halo Competition. Su funcion no es la conversacion general, sino actuar como juez generativo: recibe un prompt y dos respuestas candidatas, y devuelve una breve critica junto con una eleccion en formato JSON. El problema que aborda es el de la evaluacion automatica de respuestas de modelos, un componente critico en pipelines de RLHF, filtrado de datos y evaluacion de calidad.

El modelo parte de la arquitectura gpt-oss-20b de OpenAI (familia abierta gpt-oss), con 20 mil millones de parametros, y anade un adaptador PEFT que se carga junto a los pesos base congelados. La innovacion principal no esta en el modelo en si, sino en el protocolo de entrenamiento y evaluacion: pares revisados por dos docentes independientes via OpenRouter, presentados en ambos ordenes, y una evaluacion sobre RewardBench 2 con criterios estrictos de formato y deteccion de bucles.

El resultado mas relevante es la mejora en la tasa de acierto de tres comparaciones consecutivas sobre RewardBench 2, que pasa del 46,21 % en el modelo base al 68,10 % con el adaptador, con un aumento simultaneo del cumplimiento estricto de JSON (del 61,31 % al 99,65 %) y una reduccion de la longitud media de salida (de 211,4 a 84,7 tokens). Es, por tanto, un modelo especializado y de nicho, no un asistente de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia gpt-oss de OpenAI) con adaptador LoRA sobre `unsloth/gpt-oss-20b-BF16` |
| Parametros totales | 20 mil millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con secuencias de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 (modelo base y adaptador); Halo tiene su propia licencia |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gpt-oss-20b-BF16` congelado en el commit `cc89b3e7fd423253264883a80a4fa5abc619649f`. Se trata de un LoRA de rango 16 con alpha 32 y dropout 0,05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`. El entrenamiento uso el SFT estandar de Halo, con tasa de aprendizaje 0,0001, programacion coseno, secuencias de 4.096 tokens y semilla 17, durante dos epocas hasta el checkpoint final (paso 264). El entrenamiento completo duro 803,7 segundos en una unica RTX PRO 6000.

Los datos de entrenamiento consisten en 1.112 pares retenidos, presentados en ambos ordenes para dar 2.224 filas. Cada par fue revisado de forma independiente por dos docentes (`deepseek/deepseek-v4.1-flash-1017` y `openai/gpt-6-luna` via OpenRouter), y su acuerdo constituye la etiqueta. Halo dividio las filas en 2.112 de entrenamiento y 112 de validacion interna; al reconstruir la particion con semilla 42 se detecto que 104 de las 112 filas de validacion tenian una copia invertida en entrenamiento, lo que supone una fuga de datos relevante que el autor documenta explicitamente. El fichero de validacion separado de 248 filas quedaba fuera de esa particion.

## Capacidades

- Evaluacion comparativa de pares de respuestas: dado un prompt y dos candidatas, emite una critica breve y una eleccion en JSON.
- Cumplimiento estricto de formato JSON: 99,65 % en la primera pasada, frente al 61,31 % del base.
- Salidas concisas: media de 84,7 tokens por llamada, frente a 211,4 del base, lo que reduce coste y latencia.
- Deteccion de bucles degenerados: solo 5 casos de bucle de 10.578 llamadas, frente a 194 del base.
- Juicio en ambos ordenes de presentacion de los pares (entrenado con pares invertidos).
- Capacidad de razonamiento del modelo base gpt-oss-20b (puede activarse o desactivarse; el adaptador funciona con razonamiento desactivado, segun la evaluacion).
- Sin soporte declarado de tool calling, agentes multi-paso, vision ni audio en la informacion proporcionada.
- Multilingue: solo ingles declarado.

## Casos de uso

- Evaluacion automatica de respuestas en pipelines de RLHF: el modelo actua como juez de preferencia entre dos candidatas generadas por un modelo en entrenamiento, sustituyendo o complementando anotadores humanos en la fase de filtrado, gracias a su alta tasa de JSON valido y a su salida corta.
- Filtrado de datos sinteticos: en la generacion de datasets de instrucciones, FastJudge puede comparar dos versiones de una respuesta y descartar la peor, reduciendo el ruido antes del entrenamiento SFT.
- A/B testing de versiones de un modelo en produccion: dado un mismo prompt, se comparan las salidas de dos checkpoints y el juez emite una preferencia con justificacion breve, util para decidir promociones de version.
- Evaluacion de calidad en CI/CD de modelos: integrado como paso de validacion, compara la salida del modelo candidato contra una respuesta de referencia y bloquea el despliegue si la preferencia cae por debajo de un umbral, con formato JSON parseable de forma fiable.
- Investigacion en preferencias: el modelo esta pensado explicitamente para investigacion de preferencias (asi lo indica el autor), por lo que sirve para estudiar sesgos de orden, consistencia y calibracion de jueces generativos.
- Seleccion de respuestas en sistemas de retrieval-augmented generation: cuando se generan varias respuestas a partir de distintos contextos recuperados, el juez elige la mejor y justifica brevemente la decision.
- Benchmarking interno de modelos: su rendimiento medido en RewardBench 2 permite usarlo como referencia reproducible en evaluaciones propias, con el protocolo documentado en `scripts/competition/ft_gpt_oss_datadoctor/`.

## Benchmarks y rendimiento

Resultados sobre RewardBench 2 (1.763 items no empate, tres alternativas por item), comparando base frente a FastJudge:

| Medida | Base | FastJudge |
|---|---:|---:|
| Tres aciertos correctos, tres pasadas sobre los mismos items | 2.444 / 5.289 (46,21 %) | 3.602 / 5.289 (68,10 %) |
| Tres aciertos correctos, primera pasada | 812 / 1.763 (46,06 %) | 1.212 / 1.763 (68,74 %) |
| Seis aciertos correctos, primera pasada | 31,37 % | 57,68 % |
| Correcto en 9.348 llamadas con dos veredictos legibles | 81,18 % | 86,01 % |
| JSON estricto, primera pasada | 61,31 % | 99,65 % |
| Bucles degenerados, primera pasada | 194 / 10.578 | 5 / 10.578 |
| Tokens de salida medios, primera pasada | 211,4 | 84,7 |
| Tiempo de evaluacion tras arranque del servidor, primera pasada | 670,2 s | 351,8 s |

La ganancia principal es de 21,89 puntos porcentuales en tres pasadas. En la primera pasada, FastJudge resuelve en solitario 517 items y el base 117. En el subconjunto de 9.348 comparaciones con ambos veredictos legibles, la mejora es de 4,84 puntos (intervalo del 95 %: +3,85 a +5,82, agrupado por item), con retrocesos de 0,64 puntos en matematicas y 1,03 en seguimiento preciso de instrucciones. En una ejecucion separada con 300 items de RewardBench 2 y razonamiento activado en el base, FastJudge con razonamiento desactivado gano 199 items frente a 177 del base con razonamiento activado (+7,33 puntos, intervalo pareado del 95 %: +1,33 a +13,67), con 85,15 tokens medios frente a 246,39.

La evaluacion se realizo con vLLM 0.32.0 y hasta 128 peticiones concurrentes. El autor documenta cambios de protocolo: la prueba original en Hugging Face mejoraba 21,10 puntos, pero el base alcanzo el limite de tokens en el 2,22 % de las llamadas, por encima del umbral planificado del 1 %, por lo que se amplio a tres pasadas en vLLM. Tras excluir 36 items con solapamiento de RewardBench v1, la ganancia en primera pasada queda en 22,92 puntos; incluyendo criticas se marcan 37 items y la ganancia baja a 22,88 puntos.

## Requisitos de hardware

- VRAM estimada: el modelo base gpt-oss-20b en BF16 requiere aproximadamente 40 GB de VRAM; el adaptador LoRA anade una cantidad marginal (rango 16 sobre cuatro proyecciones). En cuantizacion de 8 bits o 4 bits el base puede reducirse sustancialmente, aunque el autor no publica cifras de cuantizacion.
- GPU recomendadas: el entrenamiento se realizo en una RTX PRO 6000. Para inferencia en BF16 se recomienda A100 40 GB, H100 80 GB o similar; en cuantizacion podria caber en RTX 4090 (24 GB) o RTX 3090, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: probablemente en RTX 4090/3090 con cuantizacion, no confirmado por el autor.
- Opciones de despliegue: vLLM 0.32.0 es el entorno validado por el autor, con el script `serve_vllm`. Al ser un adaptador PEFT, puede cargarse con la libreria `peft` sobre el base; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la primera pasada, la evaluacion completa tardo 351,8 s con FastJudge frente a 670,2 s con el base, con hasta 128 peticiones concurrentes en vLLM. No se publican cifras de latencia por token ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RewardBench 2 (tres pasadas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| FastJudge (este) | 20B (base) + LoRA r16 | no disponible | 68,10 % | Apache-2.0 | Hugging Face (adaptador PEFT) |
| gpt-oss-20b base | 20B | no disponible | 46,21 % | Apache-2.0 | Hugging Face |
| Jueces generativos de proposito general | no disponible | no disponible | no disponible | variable | variable |

No se dispone en la informacion proporcionada de resultados de otros jueces generativos comparables (por ejemplo, variantes de RewardBench o modelos juez comerciales) medidos con el mismo protocolo, por lo que la comparativa se limita al modelo base y a la categoria generica.

## Limitaciones y advertencias

- Fuga de datos en validacion: 104 de las 112 filas de validacion interna tenian una copia invertida en entrenamiento, lo que invalida esa validacion como medida independiente. El autor lo documenta, pero conviene tenerlo en cuenta al interpretar las cifras.
- Uso declarado para investigacion de preferencias unicamente; el autor no garantiza rendimiento en chat general ni en produccion.
- Solo ingles: no se declara soporte multilingue.
- Sesgo de orden mitigado pero no eliminado: se entreno con pares en ambos ordenes, pero la evaluacion usa un orden preseleccionado por par y luego el inverso.
- Retrocesos en subconjuntos: en el subconjunto de veredictos legibles, matematicas baja 0,64 puntos y seguimiento preciso de instrucciones 1,03 puntos respecto al base.
- Limites de entrada: se aplicaron limites de 1.600 caracteres para el prompt y 2.000 por respuesta, y un tope de salida de 1.024 tokens; estos limites afectaron a 1.040 de los 1.763 items, y en el subconjunto restante (723 items) la ganancia exploratoria baja a 15,58 puntos.
- Riesgo de alucinacion: como juez generativo, puede emitir criticas plausibles pero incorrectas; la evaluacion mide acierto de eleccion, no veracidad de la justificacion.
- Restricciones de licencia: el adaptador y el base son Apache-2.0, pero Halo tiene su propia licencia, que debe revisarse antes de uso comercial del pipeline de entrenamiento.
- Dependencia de docentes externos: las etiquetas provienen de dos modelos via OpenRouter, con los sesgos y errores que ello conlleva.
- Sin datos publicados de cuantizacion, contexto maximo efectivo ni soporte de tool calling; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anivashisht/ft-gpt-oss-fastjudge
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de entrenamiento: `ft/gpt-oss-datadoctor` en el commit `9b402a9fbf5b4a60fafafb44bf2b84952675665e` (referenciado en la model card)
- Scripts de evaluacion: `scripts/competition/ft_gpt_oss_datadoctor/` (referenciado en la model card)
- Plantilla Jinja: `jinja-templates/gpt-oss/gpt-oss-multiturn.jinja` (referenciado en la model card)
- Detalles de la competicion: `competition/SUBMISSION_DETAILS.md` (referenciado en la model card)
- RewardBench 2: no se proporciona enlace directo en la informacion disponible.
