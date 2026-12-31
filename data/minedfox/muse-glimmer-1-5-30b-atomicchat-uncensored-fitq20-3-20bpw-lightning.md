# MinedFox/Muse-Glimmer-1.5-30B-AtomicChat-Uncensored-FITQ20-3.20bpw-Lightning

## Resumen

Muse-Glimmer-1.5-30B-AtomicChat-Uncensored-FITQ20-3.20bpw-Lightning es una cuantizacion de 3,20 bits por peso (bpw) del modelo multimodal Muse-Glimmer-1.5-30B en su variante "uncensored" de AtomicChat, publicada por el usuario MinedFox bajo el runtime hdlab-lightning. El checkpoint combina tres piezas: el modelo base denso de 30B de parametros con vision integrada (ViT-G/14 de 1,8B), una ablacion de rango 1 aplicada antes de la cuantizacion para reducir rechazos, y una cuantizacion FITQ 2.0 de dos caras ("two-sided") que comprime los pesos a 3,20 bpw. El resultado son 4.277.948.624 parametros almacenados en safetensors y un repositorio de 15,9 GB.

El objetivo declarado es ejecutar un LLM multimodal de 30B de forma nativa en una unica GPU de consumo de 12 GB (RTX 4070 Ti) sin offload a CPU ni paginacion de WDDM, incorporando ademas decodificacion especulativa DFlash-2 de 5 capas alineada con el modelo objetivo. El pipeline es image-text-to-text y los idiomas declarados son ingles, coreano y japones. La licencia es Apache-2.0, aunque el autor remite a la politica de uso del modelo base de Meta para el uso responsable.

Su relevancia practica es la combinacion de tres factores poco habituales: cuantizacion agresiva con preservacion de contexto largo (hasta 96K segun el autor), vision con coste de VRAM permanente nulo declarado, y aceleracion especulativa sin perdida de paridad greedy. El checkpoint se publica como material de investigacion local y evaluacion controlada para adultos, no como despliegue publico sin salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (LLM + vision encoder ViT-G/14 de 1,8B), con decodificacion especulativa DFlash-2 de 5 capas |
| Parametros totales | 30B (modelo base); 4.277.948.624 parametros almacenados en los pesos cuantizados del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 96K declarado por el autor (evaluado en 4K, 14K, 32K, 48K y 96K) |
| Tipos de cuantizacion | FITQ 2.0 two-sided a 3,20 bpw; vision embebida en formato fq4 |
| Idiomas soportados | Ingles (en), coreano (ko), japones (ja) |
| Licencia | Apache-2.0 (con remision a la politica de uso del modelo base de Meta) |
| Formato de pesos | safetensors (runtime hdlab-lightning) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B de parametros con un encoder de vision ViT-G/14 de 1,8B acoplado para tareas image-text-to-text. Sobre esa base, AtomicChat aplico una ablacion de rango 1 (fichero `atomicchat-lora.gguf`, Apache-2.0) antes de la cuantizacion, lo que segun el autor reduce la tasa de rechazo en contenido inseguro del 80,0% al 1,0% medido en XSTest-450. MinedFox cuantiza despues con FITQ 2.0 en configuracion two-sided a 3,20 bpw y anade un modulo de decodificacion especulativa DFlash-2 de 5 capas alineado con el modelo objetivo.

La innovacion tecnica principal es el binomio cuantizacion + especulacion: el autor declara paridad exacta token a token en modo greedy entre el modelo sin draft, con 3 capas y con 5 capas (`NoDraft == 3L == 5L`), con una aceleracion de decodificacion de 40,45 a 131,74 y 175,99 tok/s (4,35x), y hasta 196,22 tok/s con `HDLAB_GLIMMER_TREE=linear`. La vision se almacena en formato fq4 con un crecimiento de VRAM permanente declarado de 0,0 MiB. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, coreano y japones.
- Razonamiento y respuesta a preguntas de dominio STEM (MMLU-Pro STEM 86,00% en un slice de 200).
- Generacion de codigo con rendimiento declarado de 93,90% pass@1 en HumanEval+ (n=164).
- Matematicas: 72,00% de accuracy en MATH-500 (slice de 200).
- Vision multimodal: image-text-to-text, con 59,00% de accuracy en ChartQA (slice de 100).
- Codificacion y flujos agenticos (etiquetas `coding` y `agentic` en el Hub).
- Decodificacion especulativa integrada (DFlash-2 de 5 capas) con paridad greedy exacta.
- Comportamiento "uncensored" por ablacion: rechazo reducido en contenido inseguro (1,0% en XSTest-450 frente al 80,0% del original).
- Soporte de contexto largo declarado hasta 96K, con metricas de recall al 100% en 32K-48K (5L) y 32K-96K (NoDraft) segun el autor.
- No se declara soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Generacion de codigo en local: con 93,90% pass@1 en HumanEval+ y 3,20 bpw, el modelo cabe en una GPU de 12 GB y permite autocompletado y generacion de funciones en un flujo de desarrollo individual sin depender de la nube. La decodificacion especulativa eleva el throughput hasta 175,99 tok/s en 4K, lo que hace viable la generacion interactiva.
- Asistente de programacion agentico en estacion de trabajo: las etiquetas `coding` y `agentic` y el contexto largo permiten mantener el estado de una tarea multi-paso (leer ficheros, proponer parches, revisar) dentro de una ventana de hasta 96K, aunque el soporte de tool calling no esta confirmado en la informacion disponible.
- Analisis de graficos e imagenes tecnicas: el pipeline image-text-to-text con 59,00% en ChartQA permite extraer valores y tendencias de graficos en informes o dashboards, con la ventaja de que la vision no consume VRAM permanente adicional (0,0 MiB declarados).
- Investigacion sobre cuantizacion y decodificacion especulativa: el checkpoint sirve como banco de pruebas reproducible para comparar FITQ 2.0 two-sided a 3,20 bpw frente a GGUF IQ3_XXS o IQ2_XS en la misma GPU, con metricas de throughput, energia (0,5561 tok/J en 4K) y paridad greedy.
- Evaluacion de seguridad y ablacion: al declarar una tasa de rechazo del 1,0% en XSTest-450 frente al 80,0% del original, el modelo es util para estudiar el efecto de la ablacion de rango 1 en modelos multimodales, siempre en entornos controlados.
- Procesamiento de documentos multilingues en ingles, coreano y japones: con 79,00% en MMMLU-KO y 85,50% en MMMLU-JA, el modelo puede usarse para resumen y respuesta a preguntas sobre documentacion tecnica en esos tres idiomas.
- Despliegue en portatil o torre con RTX 4070 Ti: el checkpoint esta optimizado para 12 GB de VRAM sin offload a CPU, lo que permite ejecutar un modelo de 30B multimodal en hardware de consumo con latencias de decodificacion de 79,84 tok/s incluso a 48K de contexto.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| HumanEval+ (n=164) | Pass@1 (%) | 93,90 |
| MATH-500 (slice n=200) | Accuracy (%) | 72,00 |
| MMLU-Pro STEM (slice n=200) | Accuracy (%) | 86,00 |
| MMMLU-KO (slice n=200) | Accuracy (%) | 79,00 |
| MMMLU-JA (slice n=200) | Accuracy (%) | 85,50 |
| ChartQA (slice n=100) | Accuracy (%) | 59,00 |

Comparaciones declaradas en la model card frente a otras configuraciones (RTX 4070 Ti 12 GB, reloj de stock):

| Comparacion | Resultado declarado |
|---|---|
| HumanEval+ frente a llama.cpp AtomicChat IQ3_XXS | 93,90% frente a 89,63% (+4,27 pp, McNemar p=0,0391) |
| HumanEval+ frente a FITQ 2.0 t2 oficial | 93,90% frente a 86,59% (+7,32 pp, p=0,0018) |
| MMLU-Pro STEM frente a AC IQ3_XXS | 86,00% frente a 82,50% (p=0,0391) |
| MMLU-Pro STEM frente a FITQ 2.0 t2 | +11,00 pp (p=5,9e-5) |
| MMMLU-KO frente a FITQ 2.0 t2 | +9,00 pp (p=0,0039) |
| MMMLU-JA frente a FITQ 2.0 t2 | +7,50 pp (p=0,0059) |
| ChartQA frente a llama.cpp | +15,0 pp |

Throughput declarado en RTX 4070 Ti 12 GB (stock, 285 W):

| Escenario | Valor declarado |
|---|---|
| 4K T=0.0 con 5L DFlash-2 | 122,35 med / 132,13 mean tok/s |
| 14K | 102,79 tok/s |
| 48K | 79,84 tok/s |
| HumanEval+ (generacion de codigo) | 218,79 tok/s |
| Decodificacion sin draft / 3L / 5L | 40,45 / 131,74 / 175,99 tok/s |
| Con HDLAB_GLIMMER_TREE=linear | 196,22 tok/s |
| Eficiencia energetica en 4K | 0,5561 tok/J |
| Comparacion frente a llama.cpp UD-IQ3_XXS con spill a CPU | 5,7x (4K) y 13,6x (14K) mas rapido |
| Comparacion frente a llama.cpp AC IQ3_XXS residente en GPU | 3,0x (4K) y 2,7x (14K) mas rapido |

## Requisitos de hardware

- VRAM estimada para inferencia: 12 GB es el objetivo declarado; el checkpoint esta disenado para ejecutarse 100% residente en GPU sin offload a CPU ni paginacion de WDDM.
- GPU recomendadas: RTX 4070 Ti 12 GB (plataforma de referencia del autor, reloj de stock, 285 W). Cualquier GPU con 12 GB o mas de VRAM deberia poder alojarlo; no se publican pruebas en A100, H100 u otras gamas.
- Cabe en GPU de consumo: si, en el rango de 12 GB (la RTX 4070 Ti es el caso validado). No se especifican resultados en GPUs de 8 GB o 10 GB.
- Opciones de despliegue: runtime hdlab-lightning (libreria declarada en el Hub). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto; el autor compara contra llama.cpp y Ollama como alternativas, no como backends de este fichero.
- Latencia y throughput estimados: 122,35 tok/s medianos en 4K T=0.0, 102,79 tok/s en 14K, 79,84 tok/s en 48K, 218,79 tok/s en generacion de codigo y hasta 196,22 tok/s con arbol lineal de especulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-AtomicChat-Uncensored-FITQ20-3.20bpw-Lightning (este) | 30B (4.277.948.624 almacenados en safetensors) | Hasta 96K | HumanEval+ 93,90%; MMLU-Pro STEM 86,00%; ChartQA 59,00% | Apache-2.0 | Hugging Face, runtime hdlab-lightning |
| AtomicChat Muse-Glimmer-1.5-30B-Uncensored GGUF IQ3_XXS | 30B | No disponible | HumanEval+ 89,63%; MMLU-Pro STEM 82,50% | Apache-2.0 | Hugging Face, llama.cpp |
| FITQ 2.0 t2 oficial de Muse-Glimmer-1.5-30B | 30B | No disponible | HumanEval+ 86,59%; recall largo 0/4 en 20 turnos | No disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-Original-FITQ20-3.20bpw-Lightning | 30B | Hasta 96K | Misma receta de 3,20 bpw, variante sin ablacion | Apache-2.0 | Hugging Face |

Las cifras de los modelos comparados proceden de la propia model card del autor y no se han verificado de forma independiente. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint es una variante "uncensored" con ablacion de rango 1: el autor declara una tasa de rechazo del 1,0% en XSTest-450 frente al 80,0% del original, lo que implica riesgo de generar contenido no moderado o potencialmente danino. Esta destinado a investigacion local, evaluacion y flujos de desarrollador controlados por adultos (18+).
- No debe desplegarse en produccion publica sin salvaguardas externas de seguridad; el usuario es responsable de cumplir la legislacion aplicable y la politica de uso del modelo base de Meta.
- La cuantizacion a 3,20 bpw introduce perdida de precision frente al modelo en punto flotante; aunque el autor declara paridad greedy en especulacion, no se han publicado evaluaciones independientes de la degradacion.
- Los benchmarks declarados tienen tamanos de muestra pequenos (n=100 a n=200 en varios casos) y no estan verificados (`verified: false` en el model-index), por lo que su significacion estadistica es limitada.
- Los idiomas soportados son solo ingles, coreano y japones; no se declara soporte de espanol ni de otros idiomas.
- El soporte de tool calling, function calling y agentes multi-paso no esta confirmado en la informacion disponible, pese a la etiqueta `agentic`.
- El checkpoint requiere el runtime hdlab-lightning; no se documenta compatibilidad con backends estandar como vLLM, TGI o llama.cpp.
- El modelo se ha validado en una unica plataforma (RTX 4070 Ti 12 GB, Windows 11, DDR5-7200); el comportamiento en otras GPUs o sistemas operativos no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (checkpoint): https://huggingface.co/MinedFox/Muse-Glimmer-1.5-30B-AtomicChat-Uncensored-FITQ20-3.20bpw-Lightning
- Variante original con la misma receta de 3,20 bpw: https://huggingface.co/MinedFox/Muse-Glimmer-1.5-30B-Original-FITQ20-3.20bpw-Lightning
- Modelo base cuantizado de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Repositorio de parches para Windows 11 y benchmarks reproducibles: https://github.com/MinedFox/muse-glimmer-12gb-opt
- Modelo base original: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; no se proporciona URL directa)
- Modelo asistente: meta-models/Muse-Glimmer-1.5-30B-assistant (referenciado en la model card; no se proporciona URL directa)
