# CompiwerAI/Mtrini-Izem-12B

## Resumen

Mtrini Izem 12B es un adaptador LoRA publicado por CompiwerAI sobre el modelo base google/gemma-4-12B-it-qat-q4_0-unquantized, orientado a mejorar el rendimiento en dariya marroquí (código de idioma `ary`) manteniendo el comportamiento en inglés, francés y árabe estándar. El objetivo declarado es corregir dos carencias del modelo base: que responda en dariya cuando se le pregunta en dariya (sube del 86,7 % al 97,0 % según su propia métrica) y que traduzca mejor del inglés al dariya (chrF++ de 37,7 a 40,4 en FLORES+).

El entrenamiento se realizó con una metodología propia denominada "gated self-training": generación de múltiples respuestas por problema, verificación automática (programas para matemáticas, ciencia y código; listas de palabras para la variante lingüística; chrF++ frente a traducciones humanas para traducción), construcción de pares preferido/rechazado y ajuste con DPO más un término de verosimilitud sobre una copia cuantizada en NF4 de 4 bits del modelo base. Se ejecutaron 7 rondas y se conservaron 6, con una puerta de control que descarta rondas si alguna métrica cae más allá de un margen prefijado.

Es relevante porque documenta de forma inusualmente transparente el coste de especializar un modelo multilingüe en una variedad dialectal de bajos recursos: las ganancias en dariya vienen acompañadas de caídas pequeñas en matemáticas (MATH-500: 92,7 → 90,0) y en Global-MMLU francés (74,0 → 72,0), y el propio autor advierte de que las traducciones resultantes usan menos vocabulario dariya y más árabe formal que las del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 4 12B) con adaptador LoRA (PEFT) |
| Parametros totales | 12B en el modelo base; tamaño del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (4-bit, usado en las evaluaciones publicadas); NF4 (4-bit) durante el entrenamiento; GGUF del adaptador |
| Idiomas soportados | en, fr, ar, ary (dariya marroquí) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (`adapter/adapter.gguf`) |

## Arquitectura y entrenamiento

El modelo no introduce una arquitectura nueva: es un adaptador LoRA acoplado a Gemma 4 12B en su variante instruct con cuantización consciente del entrenamiento (QAT) y pesos Q4_0 sin cuantizar. El adaptador se entrenó sobre una copia del base en NF4 de 4 bits, con DPO más un término adicional de verosimilitud.

El pipeline de datos, denominado "gated self-training", consta de cinco fuentes de pares de preferencia: (1) matemáticas, ciencia y código, donde el modelo responde varias veces a cada problema y un programa verifica la respuesta final (números exactos en matemáticas, tolerancia del 2 % en ciencia, 0,05 en pH, pruebas unitarias en código), descartando como fallidas las respuestas que agotan el límite de longitud (1.100 tokens, 1.400 para código); (2) dariya, cuando el modelo responde a una pregunta en dariya usando otra variedad de árabe, con una instrucción oculta para forzar dariya y una lista de palabras que comprueba solo el idioma; (3) traducción inglés→dariya, con 6 muestras por frase y selección de la más cercana a la traducción humana por chrF++, descartando pares con menos de 8 puntos de diferencia; (4) un puñado de respuestas cortas de identidad escritas a mano; y (5) ajuste DPO.

La puerta de control compara las mismas preguntas antes y después de cada ronda y solo conserva la ronda si ninguna puntuación cae más allá de su margen, el total no queda más de 1,5 márgenes por debajo del base, la media no es claramente negativa (al menos -0,10 de los márgenes), al menos 3 de 4 preguntas en modo razonamiento obtienen respuesta y el modelo no escribe su propio nombre en respuestas no relacionadas. Tras la ronda 4 el test final rechazó el modelo, por lo que se redujo al 50 % la fuerza de todo el entrenamiento acumulado y se eligió la mejor de 4 intensidades sobre preguntas fuera del test final; a partir de ahí el umbral de descarte pasó de 1,5 a 1 margen. Se ejecutaron 7 rondas y se conservaron 6.

## Capacidades

- Generación de texto en inglés, francés, árabe estándar y dariya marroquí.
- Razonamiento matemático y de conocimiento general, con modo de razonamiento (thinking) heredado del modelo base; el autor informa de que las evaluaciones se hicieron con el razonamiento desactivado.
- Generación de código Python, evaluada ejecutando el código contra sus pruebas unitarias (HumanEval).
- Traducción inglés→dariya, con mejora medida en chrF++ frente al base.
- Respuesta en dariya a preguntas formuladas en dariya, con control explícito de la variedad lingüística.
- Identidad de modelo propia ("Mtrini Izem") en respuestas breves de presentación, con una comprobación en la puerta para evitar que aparezca en respuestas no relacionadas.
- Soporte de tool calling, function calling, agentes y multimodalidad: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en Marruecos: el modelo responde en dariya cuando el usuario escribe en dariya, lo que permite conversaciones en registro coloquial sin forzar árabe estándar; útil en soporte de telecomunicaciones, banca o comercio electrónico dirigido a público marroquí.
- Traducción automática inglés→dariya para subtitulado, redes sociales o contenido de producto: el adaptador mejora el chrF++ de 37,7 a 40,4 frente al base, aunque conviene revisar el registro porque produce más árabe formal del esperado.
- Asistentes de voz o chat para administraciones y ONG que atienden población marroquí, donde el idioma de entrada puede ser dariya escrito en caracteres árabes o latinos.
- Generación de código en pipelines de desarrollo: HumanEval sube de 95,0 a 97,0, por lo que el adaptador no degrada la capacidad de código del base y puede usarse como modelo de autocompletado o generación de funciones en Python.
- Tutoría educativa bilingüe árabe/francés para el sistema escolar marroquí: Global-MMLU árabe se mantiene en 67,5 y dariyaMMLU en 67,2, suficiente para preguntas de cultura general y escolares en formato de opción múltiple.
- Evaluación de modelos dialectales en investigación: el repositorio documenta el pipeline completo de verificación programática y puerta de control, y sirve como referencia reproducible para especializar modelos multilingües en variedades de bajos recursos.
- Despliegue en local con llama.cpp: el par base Q4_0 más adaptador GGUF ocupa unos 7 GB, lo que permite ejecutarlo en estaciones de trabajo con GPU de consumo para prototipos y pruebas internas.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con pesos Q4_0 en llama.cpp, razonamiento desactivado, temperatura 0 y una respuesta por pregunta. El autor advierte de que las cifras no son comparables con leaderboards porque usan sus propios prompts y un subconjunto aleatorio de cada test.

| Test | Preguntas | Gemma 4 12B | Mtrini Izem 12B | Cambio | Rango 95 % | Caida permitida |
|---|---:|---:|---:|---:|---:|---:|
| DarijaMMLU (conocimiento escolar y general en dariya) | 3000 | 68,1 | 67,2 | -0,8 | -1,6 a +0,0 | 3,0 |
| Global-MMLU-Lite, árabe | 200 | 67,5 | 67,5 | +0,0 | -3,0 a +2,5 | 5,0 |
| Global-MMLU-Lite, francés | 200 | 74,0 | 72,0 | -2,0 | -5,0 a +0,5 | 5,0 |
| SuperGPQA (preguntas de posgrado, respuesta directa) | 1500 | 27,9 | 28,3 | +0,5 | -0,8 a +1,7 | 5,0 |
| MATH-500 (respuestas enteras) | 150 | 92,7 | 90,0 | -2,7 | -7,3 a +1,3 | 7,0 |
| HumanEval (Python, contra sus pruebas) | 100 | 95,0 | 97,0 | +2,0 | -2,0 a +6,0 | 9,0 |
| Preguntas en dariya respondidas en dariya (solo idioma) | 300 | 86,7 | 97,0 | +10,3 | +6,3 a +14,3 | 5,0 |
| Preguntas en árabe respondidas en árabe formal | 200 | 100,0 | 100,0 | +0,0 | +0,0 a +0,0 | 10,0 |
| FLORES+ inglés→dariya (chrF++) | 400 | 37,7 | 40,4 | +2,7 | +1,8 a +3,6 | 1,5 |

## Requisitos de hardware

- VRAM estimada: unos 7 GB para el par base Q4_0 más adaptador GGUF en llama.cpp, según indica el autor ("about 7 GB").
- Descarga en formato Transformers con PEFT: 24 GB, según la model card.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de pesos, el despliegue en Q4_0 es viable en GPU de consumo con 8 GB o más de VRAM, aunque el autor no publica configuraciones de referencia.
- Opciones de despliegue documentadas: llama.cpp (`llama-server -m gemma-4-12b-it-qat-q4_0.gguf --lora adapter/adapter.gguf --reasoning off`) y Transformers con PEFT. vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mtrini Izem 12B (adaptador sobre Gemma 4 12B) | 12B (base) + LoRA | no disponible | Darija 97,0 %; FLORES+ en→dariya 40,4 chrF++; HumanEval 97,0 | apache-2.0 | Hugging Face, repo de 0,4 GB, 0 descargas |
| Gemma 4 12B QAT Q4_0 (modelo base) | 12B | no disponible | Darija 86,7 %; FLORES+ en→dariya 37,7 chrF++; HumanEval 95,0 | licencia del base no disponible en la información | Hugging Face |
| Otros modelos especializados en dariya | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más sólida es frente al propio modelo base, ya que los tests son idénticos y se ejecutaron con los mismos ajustes. No se dispone de datos sobre alternativas de la misma categoría (modelos de 12B especializados en dialectos árabes) en la información proporcionada.

## Limitaciones y advertencias

- Las ganancias en dariya están medidas con la misma lista de palabras que seleccionó los datos de entrenamiento, por lo que no demuestran por sí solas una mejor calidad de dariya.
- Las traducciones generadas usan menos vocabulario dariya y más árabe formal que las del base: el 61 % de las palabras cuentan como dariya frente al 79 % del base y el 54 % de las traducciones humanas de referencia. Para registro coloquial cotidiano el modelo base puede ser preferible.
- chrF++ también seleccionó los pares de traducción, de modo que la mejora indica mayor cercanía a traducciones humanas según esa métrica, no una valoración humana directa; además, parte de las traducciones humanas están próximas al árabe formal.
- Caídas pequeñas en otras tareas: MATH-500 -2,7 puntos y Global-MMLU francés -2,0 puntos, ambas dentro de los márgenes permitidos pero no nulas.
- El autor reconoce que con 9 tests mostrados alguna ganancia puede deberse al azar, y que las preguntas finales no eran completamente nuevas: una versión anterior del modelo pasó el mismo test final y las decisiones de ajuste se tomaron conociendo ese resultado.
- El modelo base pudo haber visto tests públicos durante su entrenamiento previo.
- El adaptador se entrenó sobre una copia NF4 del base, mientras que las evaluaciones se hicieron con pesos Q4_0, lo que introduce una discrepancia de cuantización entre entrenamiento e inferencia.
- Licencia apache-2.0 declarada en el repositorio del adaptador; conviene verificar que los términos del modelo base Gemma 4 12B son compatibles con el uso comercial previsto, ya que la información disponible no detalla la licencia del base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CompiwerAI/Mtrini-Izem-12B
- Blog del autor: https://huggingface.co/spaces/CompiwerAI/Mtrini-Izem-12B-blog
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Pesos GGUF del base (usados en el comando de llama.cpp): https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf
