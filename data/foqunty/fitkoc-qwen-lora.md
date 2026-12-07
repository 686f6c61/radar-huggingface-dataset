# foqunty/fitkoc-qwen-lora

## Resumen

FitCoach es un adaptador LoRA sobre el modelo base Qwen3-4B-Instruct-2507, desarrollado por Sedat Çoban (usuario foqunty) y entrenado con Unsloth sobre una GPU T4 gratuita de Google Colab. El modelo está especializado en un dominio muy concreto: actuar como entrenador de gimnasio y nutrición en turco coloquial, decidiendo cuándo invocar una de cuatro herramientas reales (búsqueda de ejercicios, generación de programas de entrenamiento, cálculo de calorías y generación de planes de nutrición) y respondiendo con los resultados devueltos por esas herramientas.

La relevancia del proyecto no está en el tamaño del modelo ni en sus capacidades generales, sino en el enfoque de evaluación: el autor mide tanto la ganancia (mejora en la selección de herramienta y en la resolución de peticiones de extremo a extremo) como el coste (aumento de llamadas innecesarias a herramientas en turnos que no lo requieren). Según la model card, la versión v4 eleva la tasa de "petición satisfecha" de 2/11 a 7/11 frente al Qwen3-4B base, y reduce los números inventados en resúmenes del 43% al 1,3%. A cambio, las llamadas innecesarias suben de 5/79 a 26/79.

El adaptador se distribuye como pesos PEFT (safetensors, 0,4 GB) con licencia Apache 2.0, y el autor publica además una versión GGUF cuantizada q4_k_m que funciona en Ollama con latencias de 3 a 10 segundos por respuesta en un portátil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible en la informacion proporcionada (modelo base Qwen3-4B, aproximadamente 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF q4_k_m (version publicada aparte como fitkoc-qwen-v4-gguf); adaptador LoRA en safetensors |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en la version cuantizada |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (QLoRA segun la seccion de entrenamiento de la model card, con r truncado en la informacion disponible) aplicado sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parametros. El entrenamiento se realizo con Unsloth sobre una T4 de Colab. No se especifican en la informacion proporcionada el rango del adaptador, el alpha, la tasa de aprendizaje ni el numero de pasos.

Los datos de entrenamiento son sinteticos: 277 conversaciones generadas con Claude Opus 5.5 y resultados de herramientas obtenidos del codigo real de la aplicacion (217 de 217 llamadas reproducibles), mas 84 conversaciones adicionales de tipo "preguntar primero" anadidas en la version v4, hasta un total de 361. El conjunto se valido con un comprobador de esquema, argumentos, duplicados y caracteres turcos, y 50 conversaciones fueron revisadas a mano (28 correctas, 22 corregidas, 0 eliminadas). No se menciona en la informacion disponible el uso de RLHF o DPO.

La innovacion tecnica destacable es el diseno del conjunto de datos orientado a corregir un fallo concreto observado en versiones previas: solo 45 de 510 turnos de entrenamiento eran preguntas, lo que ensenaba al modelo a invocar herramientas demasiado pronto. La v4 anade conversaciones que piden aclaracion antes de actuar.

## Capacidades

- Generacion de texto conversacional en turco coloquial, con registro informal ("selam kral naber").
- Tool calling y function calling sobre cuatro herramientas: `egzersiz_ara` (busqueda de ejercicios por grupo muscular, equipamiento y nivel), `antrenman_programi_olustur` (programa semanal de 1 a 7 dias, gimnasio o casa), `kalori_hesapla` (calorias y macros diarios con formula Mifflin-St Jeor) y `beslenme_plani_olustur` (plan de comidas de 2 a 6 tomas, opciones vegana y vegetariana, alergias).
- Razonamiento multi-paso limitado al flujo de llamada a herramienta: decidir si llamar, construir argumentos, recibir el resultado y redactar la respuesta con los numeros devueltos.
- Peticion de informacion faltante antes de invocar una herramienta (capacidad reforzada en la v4).
- Copia fiel de los numeros devueltos por las herramientas en los resumenes, lo que reduce drasticamente las cifras inventadas.
- Capacidades multilingues: solo turco segun la model card.
- No se documentan en la informacion disponible capacidades de vision, audio ni modo de razonamiento extendido; la model card menciona ejecucion con `--think=false` en Ollama, lo que sugiere soporte de etiquetas think heredado del modelo base.

## Casos de uso

- Asistente de entrenamiento personal en una app movil: el modelo recibe los datos del usuario (sexo, edad, altura, peso, frecuencia de entrenamiento, objetivo) y llama a `antrenman_programi_olustur` para devolver un plan semanal real, con la ventaja de que los parametros del plan provienen del codigo de la aplicacion y no de la generacion libre.
- Calculo de calorias y macros en un bot de nutricion: el modelo extrae los datos antropometricos de la conversacion y llama a `kalori_hesapla`, que aplica Mifflin-St Jeor; el resumen final repite las cifras exactas de la herramienta, lo que reduce el riesgo de numeros inventados al 1,3% segun la evaluacion del autor.
- Generacion de planes de comidas con restricciones dieteticas: `beslenme_plani_olustur` admite de 2 a 6 comidas y opciones vegana, vegetariana y alergias, de modo que el modelo puede gestionar una conversacion multi-turno hasta reunir todas las restricciones antes de llamar.
- Busqueda de ejercicios por equipamiento disponible: en un contexto de entrenamiento en casa, el modelo consulta `egzersiz_ara` filtrando por grupo muscular, material y nivel, y presenta los resultados reales del catalogo.
- Despliegue local en portatil para demos o prototipos: la version GGUF q4_k_m funciona en Ollama con 3 a 10 segundos por respuesta, adecuada para pruebas de concepto sin infraestructura GPU.
- Filtro de peticiones incompletas en un chatbot de fitness: la v4 pide aclaracion en 6 de 8 escenarios con informacion faltante, lo que sirve para disenar flujos donde el bot no debe actuar con datos insuficientes.
- Base para experimentos de fine-tuning de tool calling en dominios verticales: el repositorio incluye notebook de Colab, scripts de construccion del dataset y documentacion de evaluacion, lo que lo convierte en una referencia reproducible para adaptar Qwen3-4B a otros dominios con herramientas.

## Benchmarks y rendimiento

Datos de la model card, ejecutados en Ollama con GGUF q4_k_m, temperatura 0 y el mismo formato de prompt para base y fine-tuned.

Conjunto de test escrito a mano (30 conversaciones, 100 turnos, nunca vistos en entrenamiento):

| Modelo | Herramienta correcta | Argumentos (estricto / laxo) | Llamadas omitidas | Llamadas innecesarias | Errores de formato |
|---|---|---|---|---|---|
| Qwen3-4B base | 71,4% | 0% / 42,9% | 6/21 | 5/79 | 0 |
| FitCoach v4 | 71,4% | 33,3% / 47,6% | 3/21 | 26/79 | 1 |
| FitCoach v3 | 57,1% | 28,6% / 42,9% | 4/21 | 32/79 | 2 |
| Llama-3.2-3B base | 4,8% | 0% / 4,8% | 8/21 | 37/79 | 38 |
| Llama-3.2-3B + LoRA | 52,4% | 9,5% / 38,1% | 3/21 | 28/79 | 11 |

25 escenarios equilibrados (evaluacion de extremo a extremo con la herramienta real):

| Modelo | Herramienta correcta (11 llamadas) | Llamadas innecesarias (14) | Pide informacion faltante (8) | Peticion satisfecha (11) |
|---|---|---|---|---|
| Qwen3-4B base | 27,3% | 0/14 | 8/8 | 2/11 |
| FitCoach v4 | 81,8% | 2/14 | 6/8 | 7/11 |
| FitCoach v3 | 90,9% | 2/14 | 6/8 | 6/11 |
| Llama-3.2-3B base | 36,4% | 11/14 | 0/8 | 1/11 |
| Llama-3.2-3B + LoRA | 81,8% | 5/14 | 3/8 | 4/11 |

Benchmark de la semana 4 (resumenes en turco, 150 preguntas):

| Modelo | Precision | Numeros inventados |
|---|---|---|
| Qwen3-4B base | 2,0% | 43% |
| FitCoach v4 | 4,7% | 1,3% |
| FitCoach v3 | 15,3% | 3,3% |
| Llama-3.2-3B base -> + LoRA | 58,7% -> 51,3% | 0% -> 0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Para un modelo de aproximadamente 4.000 millones de parametros, la version GGUF q4_k_m ocupa del orden de 2,5 a 3 GB, aunque esta cifra es una estimacion general y no un dato publicado por el autor.
- El entrenamiento se realizo en una T4 gratuita de Colab con QLoRA, lo que indica que el fine-tuning cabe en 16 GB de VRAM.
- GPU recomendadas: no especificadas por el autor. El despliegue documentado es en portatil con Ollama, sin GPU dedicada mencionada.
- Cabe en GPU de consumo: si, segun la model card la version GGUF q4_k_m se ejecuta en Ollama en un portatil con 3 a 10 segundos por respuesta. No se detalla el hardware exacto del portatil.
- Opciones de despliegue documentadas: Ollama (con `ollama create fitkoc -f Modelfile` y `ollama run fitkoc --think=false`). El adaptador PEFT puede cargarse con la libreria `peft` sobre el modelo base, aunque no se documentan instrucciones para vLLM o TGI.
- Latencia: 3 a 10 segundos por respuesta en portatil con GGUF q4_k_m. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FitCoach v4 (este) | ~4B + LoRA | no disponible | Especializado en 4 herramientas de fitness en turco | Apache 2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | Generico | Apache 2.0 | Hugging Face |
| Llama-3.2-3B base | ~3B | no disponible | Generico, con 38 errores de formato en el test del autor | Licencia Llama | Hugging Face |
| Llama-3.2-3B + LoRA (mismo dataset) | ~3B + LoRA | no disponible | Peor seleccion de herramienta (52,4% frente a 71,4%) y mas errores de formato (11 frente a 1) | Licencia Llama | No disponible como publicacion independiente |

La comparativa se limita a los modelos evaluados por el autor en su propio conjunto de test; no hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo solo esta entrenado para el dominio de fitness y nutricion en turco; su rendimiento fuera de ese dominio no esta evaluado y probablemente degrade las capacidades generales del Qwen3-4B base.
- Aumento de llamadas innecesarias: 26/79 frente a 5/79 del base en el conjunto de test. El propio autor lo reconoce como coste del fine-tuning y senala que sigue por encima del base pese a la mejora de la v4 (32 -> 26).
- Caida en el benchmark de resumenes: la v4 obtiene 4,7% de precision frente al 15,3% de la v3, atribuido por el autor a que la v4 se ejecuta con el prompt de la aplicacion con el que fue entrenada.
- Numeros inventados: aunque bajan al 1,3% en resumenes, no desaparecen; sigue existiendo riesgo de alucinacion de cifras en contextos distintos al de entrenamiento.
- Datos de entrenamiento sinteticos: las 277 conversaciones originales fueron generadas con Claude Opus 5.5, lo que puede introducir sesgos de estilo y de contenido del modelo generador.
- Idioma: solo turco segun la model card; no hay soporte documentado de castellano ni de otros idiomas.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide garantizar conversaciones largas.
- Licencia: Apache 2.0 en el adaptador, pero el uso comercial debe verificar tambien la licencia del modelo base Qwen3-4B-Instruct-2507.
- Dependencia de las herramientas: la calidad de las respuestas depende del codigo de las cuatro herramientas; errores en estas se propagan a la respuesta final.
- Sin likes ni adopcion significativa (0 likes, 224 descargas en el momento de la consulta), lo que implica poca validacion externa independiente del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foqunty/fitkoc-qwen-lora
- Version GGUF: https://huggingface.co/foqunty/fitkoc-qwen-v4-gguf
- Dataset de tool calling en turco: https://huggingface.co/datasets/foqunty/fitkoc-tool-calling-tr
- Repositorio de fine-tuning: https://github.com/foqunty/fitkoc-finetune
- Notebook de Colab: https://colab.research.google.com/github/foqunty/fitkoc-finetune/blob/main/notebooks/fitkoc_finetune_unsloth.ipynb
- Detalles de evaluacion: https://github.com/foqunty/fitkoc-finetune/blob/main/docs/evaluation_details.md
- Aplicacion: https://github.com/foqunty/fitkoc-app
- Demo en vivo (portfolio): https://foqunty.github.io/#/fine-tune
- Prompt de generacion sintetica: https://github.com/foqunty/fitkoc-finetune/blob/main/data/sentetik_src/PROMPT.md
- Script de construccion de la v4: https://github.com/foqunty/fitkoc-finetune/blob/main/scripts/build_v4.py
- Informe de revision del dataset: https://github.com/foqunty/fitkoc-finetune/blob/main/data/inceleme/RAPOR.md
