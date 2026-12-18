# bespokelabs/nimble-gemma-v4.05

## Resumen

nimble-gemma-v4.05 es un modelo de decisión desarrollado por Bespoke Labs, obtenido mediante fine-tuning de google/gemma-4-31B-it (licencia Apache-2.0). A diferencia de un modelo generativo convencional, no produce texto: recibe un estado (texto libre o JSON) junto con preguntas tipadas sobre ese estado (sí/no, elección entre opciones o puntuación en una escala ordenada) y devuelve una distribución de probabilidad sobre las opciones de cada pregunta. Cada pregunta se resuelve en un único forward pass.

El modelo está orientado a tareas de clasificación, enrutamiento y toma de decisiones estructuradas, con resultados destacados en herramientas y llamadas a funciones (BFCL 97,3; API-Bank 86,8) y en comprensión de lenguaje (HellaSwag 95,0; WinoGrande 85,8). Su relevancia actual radica en que ofrece una alternativa determinista y barata en cómputo frente a la generación de texto para pipelines de agentes, moderación y evaluación automática, con latencia media de 406 ms por petición en una RTX PRO 6000.

El modelo se distribuye en BF16 (62,6 GB) y requiere una GPU de al menos 80 GB de memoria para inferencia. Está entrenado exclusivamente en inglés y su licencia cc-by-nc-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basado en google/gemma-4-31B-it con fine-tuning LoRA |
| Parametros totales | No disponible (el recuento de parametros de la model card no esta verificado; el repo pesa 62,6 GB en BF16) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (limite de prompt) |
| Tipos de cuantizacion | No disponible (solo se publican pesos BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-nc-4.0 (modelo base: Apache-2.0) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it en la revision 842da3794eaa y aplica cuatro ejecuciones de LoRA con rango 64 y alpha 128 sobre las proyecciones de atención y MLP de todas las capas del modelo de lenguaje. Cada ejecución entrena durante una época sobre aproximadamente 500 millones de tokens con AdamW y un schedule coseno. La función de pérdida combina entropía cruzada sobre los logits de los códigos de opción con 0,3 veces el Brier score de las probabilidades de opción. La torre de visión no se entrena.

Los cuatro deltas de pesos resultantes se promedian, se escalan por 0,75 y se suman al modelo base, con la suma en FP32 y un único redondeo a BF16. La selección del merge y de su escala se realizó sobre conjuntos de evaluación que incluyen hasta unos 11.000 requests del conjunto público del Decision Index; ningún ítem del Decision Index se usó para entrenamiento. Los datos de entrenamiento provienen de 148 componentes: código propio de Bespoke Labs, datasets públicos (CLINC150, BANKING77, When2Call, ContractNLI, entre otros), anotación humana, ejecución de programas y dos modelos profesor: Qwen3.8-27B (Apache-2.0) para familias sintéticas y gemma-4-31B-it con modo thinking para objetivos suaves en preguntas de conocimiento.

El mecanismo de inferencia es específico: el prompt contiene la petición completa en texto plano con las opciones codificadas como A, B, C, etc., y termina con el nombre de la pregunta. El modelo responde con el código de la mejor opción y las probabilidades se obtienen mediante softmax sobre los logits de esos códigos en la siguiente posición. Las peticiones de hasta 3.500 caracteres se escriben dos veces para que cada token de la segunda copia vea las preguntas. Las preguntas de elección única con 2 a 4 opciones en prompts de hasta 2.000 tokens se leen una segunda vez con las opciones invertidas y se promedian ambas lecturas.

## Capacidades

- Decisión estructurada: preguntas de tipo `noul` (sí/no, devuelve P(yes)), `choice` (hasta 26 opciones) y `score` (escala ordenada), cada una con probabilidades por opción.
- Clasificación de texto con etiquetas personalizadas y criterios descriptivos por opción.
- Enrutamiento de herramientas y llamadas a funciones (BFCL 97,3; API-Bank 86,8; When2Call 82,3).
- Razonamiento de sentido común y elección entre alternativas (HellaSwag 95,0; WinoGrande 85,8).
- Razonamiento matemático y de código en formato de opción múltiple (GSM8K 91,5; CRUXEval 88,9).
- Recuperación y verificación de información (Retrieval 71,58 en el Decision Index; HoVer 70,8; ContractNLI 76,5).
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque la torre de visión no fue entrenada en el fine-tuning.
- No genera texto libre: cada pregunta se resuelve con un único forward pass y devuelve probabilidades.

## Casos de uso

- Enrutamiento de agentes: dado el estado de una conversación en JSON, el modelo decide a qué herramienta o subagente derivar con una probabilidad calibrada, gracias a su rendimiento en BFCL (97,3) y When2Call (82,3).
- Atención al cliente automatizada: clasificar la intención del usuario (BANKING77 84,0; CLINC150+OOS 92,7) y decidir acciones como ofrecer reembolso o escalar, con probabilidades que permiten umbrales de confianza.
- Moderación y detección de fraude: evaluar si un mensaje es phishing o discurso de odio (PhishNChips 86,6) devolviendo P(clase) sin generar texto.
- Verificación de contratos y documentos: comprobar si un contrato cumple una cláusula (ContractNLI 76,5) o si una afirmación está respaldada por el contexto (RAGTruth 55,2) en pipelines de RAG.
- Evaluación automática de calidad: puntuar respuestas de otros modelos en escalas ordenadas (`score`) para construir jueces ligeros con latencia de 406 ms por petición.
- Clasificación de entidades financieras y comerciales: extraer y clasificar entidades (FinEntity 92,4) o relevancia de productos (Amazon ESCI 51,8) en sistemas de búsqueda y catálogo.
- Toma de decisiones multi-pregunta: lanzar varias preguntas tipadas sobre el mismo estado (como en el ejemplo de la model card con `refund` y `tone`) reutilizando el contexto codificado.

## Benchmarks y rendimiento

Jev Decision Index 0.3, conjunto público: 68,66 sobre 140.178 requests, medido por el autor con el kit oficial (apolinario/decision-index @ 25c6ec7b). No es una submission a leaderboard. Hasta unos 11.000 requests se usaron para seleccionar el merge.

| Area | Score |
|---|---:|
| Knowledge | 58,47 |
| Language | 69,70 |
| Retrieval | 71,58 |
| Tools | 84,51 |
| Arts | 57,54 |

| Benchmark | Score | Benchmark | Score | Benchmark | Score |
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

Los scores usan promediado por orden de opciones, reproducible con `decide.py`. Con el motor de serving del autor en una RTX PRO 6000 (96 GB), la latencia media es de 406 ms por petición (mediana 352 ms); `decide.py` es más simple y más lento.

## Requisitos de hardware

- VRAM estimada: al menos 80 GB para los pesos BF16 (62,6 GB) más overhead de activaciones y KV cache.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000 (96 GB, usada por el autor con 406 ms de latencia media).
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en BF16; no se publican cuantizaciones alternativas.
- Opciones de despliegue: `decide.py` del repositorio (solo requiere torch y transformers, probado con transformers 5.17.0 y torch 2.8.0); el autor menciona un motor de serving propio no publicado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 406 ms de media y 352 ms de mediana por petición en RTX PRO 6000 con el motor del autor.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos de decisión equivalentes en la información proporcionada. Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nimble-gemma-v4.05 | No disponible (repo 62,6 GB BF16) | 65.536 tokens | cc-by-nc-4.0 | Hugging Face (38 descargas) |
| google/gemma-4-31B-it | No disponible en la informacion | No disponible | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | No disponible en la informacion | No disponible | Apache-2.0 | Usado como profesor en el entrenamiento |

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohibido el uso comercial sin autorización; el modelo base es Apache-2.0 pero el fine-tuning cambia la licencia.
- Solo inglés: no hay soporte multilingüe documentado.
- No genera texto: no sirve para tareas generativas; solo responde preguntas tipadas con probabilidades.
- Riesgo de alucinación en preguntas de conocimiento: Knowledge 58,47 y HLE 0,0; GPQA Diamond 39,5 y MMLU-Pro 73,3 indican fiabilidad limitada en conocimiento experto.
- Rendimiento bajo en tareas artísticas y de razonamiento complejo (Arts 57,54; Habermas Machine 25,6; ChessBench 18,3).
- Sesgos: entrenado con datasets públicos y anotación humana; no se documentan análisis de sesgo.
- Contaminación potencial: hasta unos 11.000 requests del conjunto público del Decision Index se usaron para seleccionar el merge, por lo que las métricas pueden estar ligeramente optimistas.
- La torre de visión no se entrenó: las capacidades multimodales heredadas no están validadas.
- Requiere GPU de 80 GB o más en BF16; no hay cuantizaciones publicadas para reducir el requisito.
- Prompts limitados a 65.536 tokens; las peticiones de más de 3.500 caracteres no se duplican, lo que puede afectar la visibilidad de las preguntas.

## Enlaces

- Hugging Face: https://huggingface.co/bespokelabs/nimble-gemma-v4.05
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Kit de evaluación Decision Index: https://github.com/apolinario/decision-index
- Bespoke Labs: https://bespokelabs.ai
