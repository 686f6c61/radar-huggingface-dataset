# arsenii-stratiuk/hw4-gemma3-4b-math-uk-lora-v3all

## Resumen

hw4-gemma3-4b-math-uk-lora-v3all es un adaptador LoRA (PEFT) entrenado sobre el modelo base google/gemma-3-4b-it, desarrollado por arsenii-stratiuk en el contexto de la competicion academica UCU AI 2026 HW4. Su proposito es resolver problemas matematicos de enunciado verbal (math word problems) de nivel de quinto de primaria en ucraniano, con evaluacion mediante exact-match en formato canonico. No se trata de un modelo completo, sino de un delta de pesos que debe combinarse con Gemma 3 4B IT para su uso.

El adaptador se ha entrenado exclusivamente con el conjunto train.csv de la competicion (1526 filas, de las cuales 1490 tienen solucion verificada), aplicando rejection sampling sobre las propias soluciones del modelo base y un esquema STaR para habilidades debiles. La receta emplea Unsloth, rango LoRA 16, 2 epocas y una perdida final de entrenamiento de 0,125. El resultado reportado en la particion de validacion de su gemelo (misma receta, sin contaminacion) es de 0,9629 en exact-match canonico y 0,96629 en el leaderboard publico del test.

Es relevante porque demuestra como un adaptador de bajo rango sobre un modelo de 4B puede alcanzar precisiones superiores al 96 por ciento en una tarea de razonamiento matematico especializada y de bajo recurso linguistico como el ucraniano, con un coste de entrenamiento minimo y sin datos externos, lo que lo convierte en un caso de estudio util para pipelines de ajuste eficiente en dominios acotados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3) |
| Parametros totales | Adaptador LoRA: no disponible de forma explicita; modelo base Gemma 3 4B: 4 mil millones (aproximado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens usados en entrenamiento; contexto nativo del modelo base: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ucraniano (uk); el modelo base soporta multilingue, pero el adaptador esta especializado en ucraniano |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-4b-it, un transformer decoder-only de la familia Gemma 3. El LoRA se inserta en las proyecciones de atencion y MLP, con rango r=16, alpha=16, dropout 0, 2 epocas, learning rate 2e-4, batch por dispositivo 4 con acumulacion de gradiente 4, longitud maxima 1024, precision fp16 y semilla 3407. El entrenamiento se realizo con Unsloth y la perdida final de entrenamiento fue de 0,125.

Los datos de entrenamiento provienen unicamente del train.csv de la competicion (1526 filas, 1490 con solucion verificada). Cada ejemplo es una solucion generada por el propio modelo base que alcanzo la respuesta gold (rejection sampling), escrita como codigo Python (program of thought, 1001 filas) o como cadena de razonamiento (489 filas), seleccionada por habilidad segun las tasas de exito en train. Para habilidades debiles se generaron soluciones adicionales usando la columna "hints" del train.csv en el prompt de generacion (racionalizacion estilo STaR); las pistas nunca aparecen en el prompt de entrenamiento ni en inferencia. No se usaron datos externos ni pseudo-etiquetas sobre test. La inferencia es greedy con un prompt unificado "mix"; las respuestas en Python se ejecutan mediante un pequeno ejecutor y el valor se imprime como respuesta final.

## Capacidades

- Resolucion de problemas matematicos de enunciado verbal en ucraniano de nivel de quinto de primaria.
- Generacion de cadenas de razonamiento (chain of thought) y de programas Python (program of thought) como estrategia de solucion.
- Ejecucion implicita de codigo Python mediante un ejecutor externo para producir la respuesta final.
- Formato de respuesta canonico orientado a exact-match.
- Especializacion linguistica en ucraniano para la tarea matematica.
- No se documentan capacidades de tool calling, agentes, vision ni audio especificas del adaptador; las capacidades del modelo base no se detallan en la informacion proporcionada.

## Casos de uso

- Evaluacion academica de tecnicas de ajuste eficiente: el adaptador sirve como referencia reproducible para comparar rejection sampling, STaR y program-of-thought en tareas de matematicas con bajo recurso linguistico, dado que el pipeline y los ids de split estan publicados.
- Tutoria automatizada de matematicas en ucraniano: el modelo puede resolver problemas de quinto de primaria y mostrar el razonamiento paso a paso, util para generar explicaciones en plataformas educativas dirigidas a estudiantes ucranianohablantes.
- Generacion de datasets sinteticos verificables: al producir cadenas de razonamiento y programas Python ejecutables, el adaptador puede emplearse para crear corpus de entrenamiento matematico con verificacion automatica por ejecucion.
- Benchmarking de modelos pequenos en razonamiento: con 4B de parametros y un adaptador de 0,2 GB, permite medir el techo de precision alcanzable en exact-match sobre problemas verbales sin recurrir a modelos de mayor escala.
- Investigacion en robustez por habilidad: las tasas de validacion por habilidad (F-REDUCE 0,65, N-DIVREM 0,71, N-ROUND 0,83, U-MASS 0,88) permiten estudiar que tipos de operaciones resisten mejor el ajuste y disenar curricula especificos.
- Prototipado de asistentes matematicos en produccion de bajo coste: al requerir solo el modelo base Gemma 3 4B mas el adaptador, puede desplegarse en infraestructura modesta para tareas acotadas de resolucion de problemas con formato de respuesta fijo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exact-match canonico en validacion (gemelo entrenado solo con train part, 458 filas) | 0,9629 (441/458) |
| Exact-match estricto en validacion (mismo gemelo) | 0,9607 |
| Leaderboard publico del test (este adaptador) | 0,96629 |
| Perdida final de entrenamiento | 0,125 |
| F-REDUCE (validacion) | 0,65 |
| N-DIVREM (validacion) | 0,71 |
| N-ROUND (validacion) | 0,83 |
| U-MASS (validacion) | 0,88 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible. El adaptador no tiene puntuacion held-out propia porque se entreno con todas las filas de train; los datos de validacion corresponden a su gemelo entrenado solo con la particion de train de 1042 filas.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Gemma 3 4B. En fp16 se requieren aproximadamente 8-10 GB; en cuantizacion de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB. Estas cifras son estimaciones generales para un modelo de 4B y no se detallan en la informacion proporcionada.
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 con throughput alto; RTX 4090 o RTX 3090 para fp16 en una sola GPU; RTX 3060 12 GB o superiores para cuantizacion 4/8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en 12-16 GB en fp16.
- Opciones de despliegue: al ser un adaptador PEFT, puede cargarse con la libreria transformers + peft, y servirse con vLLM o TGI si soportan adaptadores LoRA; llama.cpp y Ollama requeririan fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hw4-gemma3-4b-math-uk-lora-v3all | Adaptador sobre 4B | 1024 en entrenamiento | 0,96629 en leaderboard publico (test) | Gemma | Hugging Face (0 descargas) |
| google/gemma-3-4b-it (base sin ajuste) | 4B | No disponible | No disponible en la informacion | Gemma | Hugging Face |
| Alternativas especializadas en matematicas en ucraniano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El adaptador se entreno con todas las filas de train, por lo que no tiene puntuacion held-out propia; la cifra de validacion corresponde a un gemelo entrenado con un subconjunto.
- Habilidades mas debiles en validacion: F-REDUCE (0,65), N-DIVREM (0,71), N-ROUND (0,83) y U-MASS (0,88), lo que indica menor fiabilidad en reduccion de fracciones, division con resto, redondeo y problemas de masa.
- Especializado exclusivamente en ucraniano y en problemas de nivel de quinto de primaria; no se debe esperar buen rendimiento en otros idiomas ni en matematicas de mayor nivel.
- Depende de un ejecutor externo de Python para las respuestas en formato program-of-thought; un fallo del ejecutor invalida la respuesta.
- Riesgo de alucinacion en la cadena de razonamiento y en la seleccion de operaciones, especialmente en las habilidades con menor exactitud.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google Gemma, que imponen restricciones y obligaciones de atribucion; debe revisarse antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion independiente por parte de la comunidad.
- No se documentan sesgos especificos, pero al entrenarse solo con datos de una competicion academica puede heredar sesgos de ese corpus.

## Enlaces

- Hugging Face: https://huggingface.co/arsenii-stratiuk/hw4-gemma3-4b-math-uk-lora-v3all
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Codigo del pipeline: https://github.com/ArseniiStratiuk/ukrainian-math-slm-hw4
- Informe del proyecto: https://arseniistratiuk.github.io/ukrainian-math-slm-hw4/
