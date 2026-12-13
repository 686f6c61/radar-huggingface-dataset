# izaitova/Qwen3-4B-Instruct-2507-idiom-grpo

## Resumen

Qwen3-4B-Instruct-2507-idiom-grpo es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 orientado a la traduccion de aleman a ingles de frases que contienen expresiones idiomaticas. Lo desarrolla Iuliia Zaitova (usuario izaitova en Hugging Face) mediante un pipeline de post-entrenamiento en dos fases: primero un ajuste supervisado (SFT) con LoRA y despues un refinamiento con GRPO (Group Relative Policy Optimization) usando el framework Halo. El problema que aborda es concreto: los modelos de traduccion pequenos tienden a traducir los modismos alemanes de forma literal, produciendo calcos como "to have tomatoes on one's eyes" en lugar de una expresion idiomatica equivalente en ingles. Este modelo fue entrenado para traducir por significado.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros y licencia Apache 2.0. Los pesos se distribuyen en formato safetensors en bf16, con un tamano de repositorio de 8,1 GB. El ajuste se realizo con LoRA de rango 32 que posteriormente se fusiono en los pesos, de modo que el repositorio contiene un modelo completo convencional, no un adaptador separado.

La relevancia de esta ficha radica en que documenta un caso de uso muy especializado con una metodologia de evaluacion poco habitual: splits disjuntos de modismos (los idiomas de evaluacion nunca aparecen en entrenamiento), evaluacion con tres jueces LLM y multiples semillas de entrenamiento, y una auditoria de "hacking" del reward sobre las 13.472 completaciones muestreadas. Es un ejemplo util de como aplicar RLHF/GRPO a una tarea linguistica acotada con recompensas compuestas (reglas + juez LLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, modelo completo con LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507. El post-entrenamiento se realizo en dos etapas con el framework Halo (https://github.com/whitecircle/halo). La primera etapa fue un SFT con LoRA de rango 32 sobre 1.302 ejemplos de traduccion de modismos, 2 epocas y tasa de aprendizaje 1e-4; el adaptador se fusiono en los pesos. La segunda etapa aplico el GRPO asincrono de Halo con rollouts en vLLM, partiendo del modelo SFT: LoRA r=32 con alpha=64 en todas las capas lineales, tasa de aprendizaje 5e-6, 200 pasos, 8 prompts por paso con 8 completaciones muestreadas cada uno (temperatura 1.0, maximo 256 tokens nuevos), coeficiente KL 0 y semilla 13, sobre 1.039 prompts que cubren 410 modismos disjuntos de todos los usados en evaluacion. El entrenamiento completo consumio aproximadamente 32 minutos en una H100 para el entrenador mas otra GPU para el servidor de rollouts.

La innovacion principal esta en la funcion de recompensa, compuesta por dos terminos con peso 1 cada uno. La recompensa por reglas aplica compuertas duras (salida no vacia, una sola linea, sin meta-comentario, en ingles, longitud razonable, que no sea copia del original) multiplicadas por el chrF frente a la referencia y una penalizacion si la salida contiene una glosa literal listada para el modismo. La recompensa del juez la otorga el modelo de pesos abiertos deepseek-v4.1-flash, que puntua la traduccion con una rubrica: significado idiomatico (peso 2), fidelidad (peso 1) y fluidez (peso 0,5). Los datos de entrenamiento combinan el Wikcionario ingles via kaikki.org (CC BY-SA 4.0 / GFDL) para el inventario de modismos, Tatoeba (CC BY 2.0 FR) para frases de contexto y, en su mayoria (alrededor del 80% de los conjuntos de evaluacion y la mayoria de las filas de entrenamiento), frases y traducciones de referencia generadas con deepseek-v4.1-flash y filtradas por un segundo LLM. Los datos de entrenamiento no se publican.

## Capacidades

- Traduccion aleman-ingles de frases con modismos, priorizando la traduccion por significado sobre la glosa literal.
- Generacion de traduccion en una sola linea, sin comentarios ni explicaciones, cuando se usa el system prompt de entrenamiento.
- Conversacion multi-turno mediante la plantilla de chat de Qwen3 (heredada del modelo base).
- Capacidades generales de Qwen3-4B-Instruct-2507 (generacion de texto, razonamiento basico, codigo) potencialmente preservadas, aunque no evaluadas en esta ficha.
- Soporte de tool calling y function calling: no documentado para este ajuste concreto.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas a aleman e ingles segun los metadatos; el resto de idiomas del modelo base no se ha evaluado tras el ajuste.
- Modo thinking: no documentado.

## Casos de uso

- Traduccion editorial de contenido aleman con carga idiomatica: articulos, columnas de opinion o narrativa donde la traduccion literal de modismos degrada la calidad. El modelo rinde mejor en frases humanas reales (IMA 0,732 en filas de Tatoeba/Wiktionary frente a 0,686 en el conjunto completo).
- Localizacion de subtitulos y dialogos: el requisito de salida en una sola linea y sin meta-comentario encaja con pipelines de subtitulado que necesitan texto plano listo para insertar.
- Preprocesamiento en pipelines de traduccion mas grandes: usar este modelo como primera pasada especializada en segmentos detectados como idiomaticos, derivando el resto al traductor general.
- Evaluacion de sistemas de traduccion: sirve como referencia o modelo de comparacion para medir la tasa de literalidad de otros traductores en modismos alemanes.
- Investigacion en RLHF aplicado a linguistica: el repositorio documenta una receta reproducible de GRPO con recompensa compuesta (reglas + juez LLM) sobre una tarea acotada, util como plantilla para experimentos similares.
- Atencion al cliente bilingue aleman-ingles: en entornos donde los mensajes de usuarios contienen expresiones coloquiales o idiomaticas y se necesita una respuesta natural en ingles, aunque el modelo solo traduce y no genera respuestas conversacionales por si mismo.
- Procesamiento por lotes de corpus bilingues: con 4B parametros y pesos bf16, es viable ejecutarlo en una unica GPU para traducir grandes volumenes de frases alemanas a ingles.

## Benchmarks y rendimiento

Resultados en el conjunto `test_unseen` (651 frases, 142 modismos nunca vistos en entrenamiento). Metricas: IMA (idiom-meaning accuracy, mayor es mejor) y tasa de literalidad (menor es mejor), puntuadas por tres jueces sobre las mismas generaciones. Media ± desviacion estandar; en las filas GRPO la desviacion es sobre 3 semillas de entrenamiento independientes.

| Juez | Modelo | IMA (todas) | Literal (todas) | IMA (filas humanas) | Literal (filas humanas) |
|---|---|---|---|---|---|
| deepseek-v4.1-flash (juez de entrenamiento) | base Qwen3-4B-Instruct-2507 | 0,602 ± 0,011 | 0,219 | 0,581 ± 0,017 | 0,211 |
| | SFT | 0,565 ± 0,026 | 0,111 | 0,621 ± 0,055 | 0,057 |
| | SFT + GRPO (juez + reglas), 3 semillas | **0,686 ± 0,008** | 0,073 | **0,732 ± 0,011** | 0,030 |
| | SFT + GRPO (solo reglas), 3 semillas | 0,573 ± 0,011 | 0,097 | 0,665 ± 0,017 | 0,044 |
| gemma-4-31b-it | base | 0,651 ± 0,002 | 0,226 | 0,661 ± 0,010 | 0,179 |
| | SFT | 0,620 ± 0,022 | 0,102 | 0,661 ± 0,032 | 0,040 |
| | SFT + GRPO (juez + reglas), 3 semillas | **0,731 ± 0,006** | 0,067 | **0,749 ± 0,005** | 0,028 |
| | SFT + GRPO (solo reglas), 3 semillas | 0,632 ± 0,013 | 0,088 | 0,690 ± 0,012 | 0,034 |
| gpt-oss-120b | base | 0,623 ± 0,003 | 0,227 | 0,630 ± 0,013 | 0,179 |
| | SFT | 0,607 ± 0,014 | 0,119 | 0,632 ± 0,044 | 0,051 |
| | SFT + GRPO (juez + reglas), 3 semillas | **0,722 ± 0,005** | 0,080 | **0,753 ± 0,004** | 0,033 |

Nota: la tabla original incluye una fila adicional de gpt-oss-120b con solo reglas que aparece truncada en la informacion disponible; no se reproduce para no inventar valores.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB solo para los pesos (4,02B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda reservar 10-12 GB.
- Cuantizacion: no se publican variantes GGUF, AWQ ni GPTQ en el repositorio; habria que generarlas a partir de los pesos bf16.
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM para bf16 (RTX 4090, RTX 3090, L40S, A100, H100). En GPUs de 8 GB seria necesario cuantizar a 8 bits o 4 bits, algo no documentado por el autor.
- Cabe en GPU de consumo: si, en RTX 3090/4090 y en tarjetas con 12 GB o mas en bf16.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (tag `text-generation-inference` presente en el Hub) y endpoints compatibles. vLLM se uso para los rollouts de entrenamiento, por lo que es compatible, aunque no se documenta configuracion. llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles. Como referencia de coste de entrenamiento, el GRPO completo consumio unos 32 minutos en una H100 para el entrenador mas una GPU adicional para el servidor de rollouts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IMA (test_unseen, juez deepseek-v4.1-flash) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-idiom-grpo | 4,02B | no disponible | 0,686 (juez + reglas) | Apache 2.0 | Hugging Face, pesos safetensors |
| Gemma-4-31B-it + SFT + GRPO (misma receta) | 31B (estimado por nombre) | no disponible | 0,731 (juez + reglas) | no disponible en esta ficha | no disponible en esta ficha |
| gpt-oss-120b + SFT + GRPO (misma receta) | 120B (estimado por nombre) | no disponible | 0,722 (juez + reglas) | no disponible en esta ficha | no disponible en esta ficha |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 0,602 | Apache 2.0 | Hugging Face |

La comparativa muestra que el ajuste GRPO con recompensa de juez aporta una mejora sustancial sobre el base (0,602 a 0,686 en IMA) y sobre el SFT intermedio (0,565), y que la recompensa por reglas sola no basta (0,573). Los modelos mas grandes con la misma receta alcanzan valores algo superiores (0,722-0,731), lo que sugiere que el metodo escala con el tamano del modelo base.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado para la direccion aleman-ingles; otras direcciones o pares de idiomas no estan soportados de forma fiable.
- Depende de un system prompt concreto; el autor advierte que otros estilos de prompt no fueron probados y pueden degradar el comportamiento.
- La mayor parte de los datos de entrenamiento (alrededor del 80% de los conjuntos de evaluacion y la mayoria de las filas) fue generada sinteticamente con deepseek-v4.1-flash y filtrada por un segundo LLM, lo que puede introducir sesgos del generador en el estilo y las traducciones de referencia.
- La evaluacion usa tres jueces LLM, no evaluadores humanos; la IMA y la tasa de literalidad son medidas proxy y pueden no reflejar la calidad percibida por traductores profesionales.
- Riesgo de alucinacion: aunque la auditoria de hacking sobre 13.472 completaciones no detecto deriva (longitud de salida ~1,0x la fuente, copia de la fuente ~2%, modismos sin traducir <= 0,2%, sin aleman residual, sin texto adulador del juez), la auditoria es interna del autor y no se ha verificado de forma independiente.
- El modelo esta disenado para devolver solo la traduccion en una linea; no es adecuado como asistente conversacional general sin reajuste.
- Los datos de entrenamiento no se publican, lo que limita la reproducibilidad completa del ajuste.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion de las fuentes de datos subyacentes (Wikcionario CC BY-SA 4.0 / GFDL, Tatoeba CC BY 2.0 FR) si se redistribuyen derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad ni informes independientes de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/izaitova/Qwen3-4B-Instruct-2507-idiom-grpo
- Modelo hermano (SFT): https://huggingface.co/izaitova/Qwen3-4B-Instruct-2507-idiom-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework Halo: https://github.com/whitecircle/halo
- kaikki.org (Wikcionario): https://kaikki.org
- Tatoeba: https://tatoeba.org
