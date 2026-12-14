# bespokelabs/nimble-gemma-v4.05

## Resumen

nimble-gemma-v4.05 es un modelo de toma de decisiones desarrollado por Bespoke Labs mediante ajuste fino supervisado de google/gemma-4-31B-it. A diferencia de un modelo generativo convencional, su funcion es recibir un estado (texto libre o JSON) junto con preguntas tipadas (si/no, eleccion multiple o escala ordenada) y devolver una distribucion de probabilidad sobre todas las opciones de cada pregunta, sin generar texto en ningun momento.

El modelo se presenta como una alternativa especializada para tareas de clasificacion, enrutamiento y decision estructurada donde se requiere una probabilidad calibrada por opcion en lugar de una respuesta en lenguaje natural. Cada pregunta se resuelve en un unico forward pass, lo que permite un rendimiento por peticion bajo (406 ms de media en una RTX PRO 6000).

Con 31B parametros en BF16 (62,6 GB de pesos), el modelo esta orientado a despliegues en GPU de 80 GB o superiores. Su licencia Apache-2.0 y su base Gemma-4 lo hacen relevante para equipos que necesitan un componente de decision fiable y auditable dentro de pipelines de agentes o sistemas de atencion al cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma-4, vision tower no reentrenado) |
| Parametros totales | 31B (heredados de google/gemma-4-31B-it; no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (limite de prompt indicado por el autor) |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it (revision 842da3794eaa) y aplica cuatro ejecuciones de LoRA con rango 64 y alpha 128 sobre las proyecciones de atencion y MLP de todas las capas del modelo de lenguaje. Cada ejecucion entrena una epoca sobre aproximadamente 500M de tokens con AdamW y un schedule coseno. La torre de vision no se entrena.

La funcion de perdida combina entropia cruzada sobre los logits de los codigos de opcion con 0,3 veces el Brier score de las probabilidades de opcion. Tras el entrenamiento, los deltas de los cuatro LoRA se promedian, se escalan por 0,75 y se suman a la base en FP32, redondeando una sola vez a BF16. La seleccion del merge y su escala se realizo sobre conjuntos de evaluacion que incluyen hasta unos 11.000 items del conjunto publico del Decision Index; ninguno de esos items se utilizo para entrenamiento.

El mecanismo de inferencia es particular: el prompt contiene toda la peticion en texto plano con las opciones codificadas como A, B, C, etc., y termina con el nombre de la pregunta. El modelo fue entrenado para responder con el codigo de la mejor opcion, y las probabilidades resultan del softmax sobre los logits de esos codigos en la siguiente posicion. Las peticiones de hasta 3.500 caracteres se escriben dos veces para que cada token de la segunda copia vea las preguntas. Las preguntas de eleccion unica con 2 a 4 opciones en prompts de hasta 2.000 tokens se leen una segunda vez con las opciones invertidas y ambas lecturas se promedian.

Los datos de entrenamiento provienen de 148 componentes, con etiquetas generadas por codigo, datasets publicos, anotacion humana, ejecucion de programas y dos modelos profesor: Qwen3.8-27B (Apache-2.0) para familias sinteticas y google/gemma-4-31B-it con modo thinking activado para objetivos suaves en preguntas de conocimiento. No se emplearon datos no comerciales, texto escrito por modelos cerrados ni items de test del Decision Index (verificado con solapamiento de 13-gramas y coincidencia exacta).

## Capacidades

- Decision estructurada con probabilidades calibradas por opcion: preguntas si/no (`noul`), eleccion multiple de hasta 26 opciones (`choice`) y escalas ordenadas (`score`).
- Clasificacion de texto y de estados JSON con multiples preguntas simultaneas en una sola peticion.
- Enrutamiento de herramientas y function calling: el benchmark BFCL alcanza 97,3 y API-Bank 86,8.
- Razonamiento y matematicas evaluado en formato de decision: GSM8K 91,5, BBH 89,5, MMLU-Pro 73,3.
- Comprension lectora y recuperacion: Retrieval 71,58 en el indice agregado, con HellaSwag 95,0 y WinoGrande 85,8.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad multimodal heredada de Gemma-4 (pipeline image-text-to-text), aunque la torre de vision no se reentreno en el ajuste.
- No genera texto libre: siempre devuelve distribuciones de probabilidad sobre opciones.
- Soporte de prompts de hasta 65.536 tokens.

## Casos de uso

- Atencion al cliente automatizada: el modelo recibe el mensaje del cliente y devuelve probabilidades para preguntas como "¿debe ofrecerse reembolso?" (`noul`) y "tono del cliente" (`choice` con opciones angry/neutral/happy). El ejemplo de la model card muestra `refund: 0.990` y `tone: angry` con 0,592 de probabilidad, lo que permite enrutar la conversacion con umbrales configurables.
- Enrutamiento de herramientas en agentes: con BFCL en 97,3, el modelo puede decidir que funcion invocar y con que parametros antes de ejecutar la llamada, reduciendo latencia frente a un LLM generativo que escribe la llamada en texto.
- Clasificacion de intenciones en produccion: CLINC150+OOS 92,7 y BANKING77 84,0 lo hacen adecuado para clasificar consultas bancarias o de soporte en categorias predefinidas con probabilidad asociada.
- Deteccion de phishing y analisis de seguridad: PhishNChips 86,6 permite puntuar correos o URLs sospechosas como pregunta si/no con umbral ajustable.
- Evaluacion de contratos y documentos legales: ContractNLI 76,5 y NLI4CT 74,7 sirven para decidir si una clausula implica una condicion dada, devolviendo probabilidad en lugar de una respuesta binaria rigida.
- Verificacion de hechos y consistencia de respuestas RAG: RAGTruth 55,2 y HoVer 70,8 permiten puntuar si una respuesta generada esta respaldada por el contexto recuperado, util como filtro en pipelines de generacion aumentada.
- Clasificacion de entidades financieras y sentimiento: FinEntity 92,4 y analisis de sarcasmo (iSarcasmEval 51,5) para moderacion o analisis de opinion con probabilidades calibradas.
- Puntuacion de relevancia en busqueda y comercio electronico: Amazon ESCI 51,8 y ToolRet 65,7 para ordenar resultados o decidir si una consulta requiere recuperacion adicional.

## Benchmarks y rendimiento

Jev Decision Index 0.3, conjunto publico: 68,66 sobre 140.178 peticiones, medido por el autor con el kit oficial (apolinario/decision-index @ 25c6ec7b). No es un envio a leaderboard. Hasta unos 11.000 items se usaron para seleccionar el merge.

| Area | Puntuacion |
|---|---:|
| Knowledge | 58,47 |
| Language | 69,70 |
| Retrieval | 71,58 |
| Tools | 84,51 |
| Arts | 57,54 |

| Benchmark | Puntuacion | Benchmark | Puntuacion | Benchmark | Puntuacion |
|---|---:|---|---:|---|---:|
| BFCL | 97,3 | API-Bank | 86,8 | VAST | 66,8 |
| BPoMP | 96,1 | PhishNChips | 86,6 | ToolRet | 65,7 |
| HellaSwag | 95,0 | WinoGrande | 85,8 | RAGTruth | 55,2 |
| CLINC150+OOS | 92,7 | New Yorker | 85,3 | Amazon ESCI | 51,8 |
| FinEntity | 92,4 | BANKING77 | 84,0 | iSarcasmEval | 51,5 |
| GSM8K | 91,5 | When2Call | 82,3 | MuSR | 46,5 |
| BBH | 89,5 | CLadder | 78,3 | BRIGHT | 42,7 |
| CRUXEval | 88,9 | ContractNLI | 76,5 | GPQA Diamond | 39,5 |
| Home appliance simulator | 87,5 | NLI4CT | 74,7 | ACOS | 39,4 |
| | | MMLU-Pro | 73,3 | Humicroedit | 33,7 |
| | | POP909-CL | 72,5 | SATA-Bench | 32,5 |
| | | HoVer | 70,8 | cfcolor | 31,9 |
| | | ANLI | 70,6 | Habermas Machine | 25,6 |
| | | | | ChessBench | 18,3 |
| | | | | HLE | 0,0 |

Latencia con el motor de servicio del autor en una RTX PRO 6000 (96 GB): 406 ms de media por peticion, mediana 352 ms. El script `decide.py` incluido en el repositorio es mas sencillo y mas lento que ese motor.

## Requisitos de hardware

- VRAM para inferencia en BF16: al menos 80 GB (pesos de 62,6 GB mas overhead de activaciones y KV cache).
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000 96 GB (usada por el autor con 406 ms de media por peticion).
- No cabe en GPU de consumo (RTX 4090 24 GB, RTX 5090 32 GB) en BF16 sin cuantizacion adicional no documentada por el autor.
- Opciones de despliegue: transformers 5.17.0 con torch 2.8.0 y el script `decide.py` del repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: no disponible; solo se publica la latencia media y mediana por peticion en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nimble-gemma-v4.05 | 31B | 65.536 tokens | Decision con probabilidades | Apache-2.0 | Hugging Face (bespokelabs) |
| google/gemma-4-31B-it | 31B | no disponible | Generacion multimodal | Apache-2.0 | Hugging Face (google) |
| Qwen3.8-27B | 27B | no disponible | Generacion de proposito general | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de benchmarks entre estos modelos en la informacion proporcionada. La diferencia principal frente a los modelos base es el formato de salida: nimble-gemma devuelve probabilidades sobre opciones en un forward pass en lugar de texto generado.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta rendimiento en otros idiomas.
- No genera texto libre: cualquier caso de uso que requiera respuesta en lenguaje natural necesita un modelo generativo adicional.
- Riesgo de alucinacion inherente a la base Gemma-4, aunque el formato de probabilidades permite aplicar umbrales de confianza. HLE 0,0 y GPQA Diamond 39,5 indican un rendimiento bajo en tareas de conocimiento de alta dificultad.
- La seleccion del merge se realizo sobre conjuntos que incluyen hasta unos 11.000 items del conjunto publico del Decision Index, por lo que las puntuaciones de ese indice pueden estar parcialmente optimistas.
- Los resultados de benchmarks son mediciones del autor, no verificadas en leaderboard.
- La torre de vision no se reentreno, por lo que el rendimiento en tareas visuales no esta garantizado pese al pipeline image-text-to-text.
- Requiere GPU de 80 GB o superior en BF16; no hay cuantizaciones publicadas para reducir requisitos.
- El script `decide.py` es mas lento que el motor de servicio del autor; en produccion habria que implementar un motor equivalente.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma-4 debe cumplir asimismo su propia licencia y terminos de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bespokelabs/nimble-gemma-v4.05
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Bespoke Labs: https://bespokelabs.ai
- Kit de evaluacion Decision Index: https://github.com/apolinario/decision-index (commit 25c6ec7b)
