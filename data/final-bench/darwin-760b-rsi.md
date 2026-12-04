# FINAL-Bench/Darwin-760B-RSI

## Resumen

Darwin-760B-RSI es un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) con 763.205.315.794 parametros totales, desarrollado por FINAL-Bench. Se construye sobre el linaje DeepSeek-V4.1-Flash: en concreto, toma como padre el checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1017` (revision `08c8657f0229`) y sustituye 7 de sus 40 capas del decodificador (capas 23, 26, 27, 28, 30, 31 y 32) por copias de pesos de otros checkpoints de la misma arquitectura, manteniendo el resto byte a byte identico. La propuesta del autor es una "evolucion de capas" medida contra el padre: solo se publica un hijo que conserva la precision del padre en las mismas pruebas y condiciones.

El modelo resuelve tareas de razonamiento de nivel avanzado (ciencia, matematicas, derecho) y razonamiento multimodal, con un modo de pensamiento explicito y etiquetas think. Su relevancia actual radica en que declara resultados de referencia en GPQA Diamond (92,93 en muestra unica), MMMU-Pro (86,71 con 4 opciones) y LEXam (71,84 por voto mayoritario), manteniendo la precision del padre con un 26 % menos de tokens de salida, lo que reduce coste de inferencia en produccion.

La arquitectura es MoE dispersa con 384 expertos, contexto declarado de 65.536 tokens en las evaluaciones, soporte multilingue de ingles, coreano y chino, licencia MIT y pesos en safetensors con expertos enrutados en MXFP4 (4,25 bits) y capas densas en FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE dispersa), linaje DeepSeek-V4.1 (deepseek_v41), vision-language |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (contexto usado en las evaluaciones declaradas) |
| Tipos de cuantizacion | Expertos enrutados MXFP4 (4,25 bits), capas densas FP8; tag 8-bit; sin re-cuantizacion respecto al padre |
| Idiomas soportados | Ingles (en), coreano (ko), chino (zh), multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM y endpoint OpenAI-compatible) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE disperso de 763B parametros con 384 expertos, derivado de DeepSeek-V4.1-Flash. No se entrena desde cero: la metodologia "Darwin" diagnostica las debilidades del padre y sustituye unicamente las capas seleccionadas por una busqueda de seleccion de capas sobre el rango 23-36. En esta version se reemplazan 7 de las 40 capas del decodificador (23, 26, 27, 28, 30, 31 y 32); el resto de componentes (las otras 33 capas, el router, las tablas engram, los embeddings, el tokenizer y la plantilla de chat) permanecen identicos al padre. El modelo hijo conserva exactamente los tensores, formas y recuento de parametros del padre, sin aritmetica de tensores ni re-cuantizacion.

Los pesos de cada capa sustituida son copias sin modificar de checkpoints con licencia MIT de la misma arquitectura, con atribucion recogida en el fichero `NOTICE`. El formato mantiene los expertos enrutados en MXFP4 (4,25 bits) y las capas densas en FP8. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles. La innovacion destacable es el propio proceso de evolucion por capas con validacion contra el padre en los mismos items y condiciones, ademas del modo de razonamiento eficiente que reduce un 26 % los tokens de salida manteniendo la precision.

## Capacidades

- Generacion de texto y razonamiento de nivel avanzado con modo de pensamiento explicito (etiquetas think) y cadena de razonamiento.
- Razonamiento cientifico y de posgrado (GPQA Diamond), matematicas y STEM.
- Razonamiento juridico: preguntas de opcion multiple (LEXam) y preguntas abiertas (LEXam-hard).
- Vision-language: entrada image-text-to-text con razonamiento multimodal (MMMU-Pro).
- Capacidades multilingues en ingles, coreano y chino.
- Razonamiento eficiente: misma precision que el padre con aproximadamente un 26 % menos de tokens de salida.
- Compatibilidad con vLLM y endpoints OpenAI-compatible, orientado a despliegue en H200.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte explicito de agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico asistido: el modelo puede resolver preguntas de nivel de posgrado en fisica, quimica y biologia (GPQA Diamond 92,93 en muestra unica con 65.536 tokens de contexto), adecuado para herramientas de apoyo a investigadores que necesitan justificar cadenas de razonamiento largas.
- Analisis juridico y preparacion de examenes: con 71,84 en LEXam (opcion multiple) y 45,28 en LEXam-hard (preguntas abiertas), sirve para sistemas de formacion juridica y borradores de dictamenes que requieren razonamiento estructurado sobre normativa.
- Razonamiento sobre documentos e imagenes: al ser image-text-to-text, permite responder preguntas sobre diagramas, tablas y figuras cientificas, util en revision de literatura y analisis de informes tecnicos escaneados.
- Generacion de codigo y matematicas en pipelines: el modo de pensamiento con 26 % menos tokens de salida reduce el coste por peticion en tareas de resolucion de problemas y verificacion, integrable via endpoint OpenAI-compatible o vLLM.
- Atencion multilingue en ingles, coreano y chino: adecuado para plataformas de soporte y documentacion en esos mercados, con conversaciones multi-turno dentro de la ventana de 65.536 tokens.
- Evaluacion y benchmarking interno: su condicion de modelo derivado con validacion contra el padre lo hace util como referencia en laboratorios que comparan estrategias de evolucion de capas y eficiencia de razonamiento.
- Despliegue en infraestructura de altas prestaciones: pensado para GPU H200 con vLLM, apropiado para servicios de inferencia que requieren razonamiento multimodal con latencia controlada.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Resultado | Configuracion |
|---|---|---|
| GPQA Diamond (198) | 92,93 (accuracy) | Muestra unica, temperatura 1.0, reasoning_effort 100, contexto 65.536 |
| MMMU-Pro (estandar, 4 opciones, 1.730) | 86,71 (accuracy) | Muestra unica, prompt oficial de cadena de razonamiento, temperatura 1.0, contexto 65.536 |
| MMMU-Pro (estandar, 10 opciones) | 80,52 (accuracy) | Muestra unica |
| LEXam (opcion multiple, 4 opciones) | 71,84 (accuracy) | Voto mayoritario, 4 a 8 muestras |
| LEXam-hard (preguntas abiertas) | 45,28 (judge score) | Muestra unica, juez DeepSeek-R1-0528 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 763B parametros totales y expertos en MXFP4 (4,25 bits) mas capas densas FP8, el peso completo ronda los 400-450 GB en el formato publicado; el repo ocupa 510,3 GB. No cabe en una GPU consumer.
- GPU recomendadas: el autor orienta el despliegue a NVIDIA H200; para servir el modelo completo se requiere un nodo multi-GPU de alta capacidad (varias H200 o A100 de 80 GB).
- Cabe en consumer GPU: no. Ni siquiera en RTX 4090 (24 GB) con cuantizaciones agresivas, dado el tamano del modelo.
- Opciones de despliegue: vLLM y endpoint OpenAI-compatible (segun los tags y la model card); transformers como libreria base. Soporte de llama.cpp u Ollama: no disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La reduccion del 26 % en tokens de salida frente al padre implica menor coste por respuesta a igual precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-760B-RSI | 763B (MoE, 384 expertos) | 65.536 | GPQA Diamond 92,93; MMMU-Pro 86,71; LEXam 71,84 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (padre) | 763B (MoE) | no disponible | Precision de referencia del padre; Darwin declara igualarla con 26 % menos tokens | MIT | Hugging Face |
| Darwin-180B-RSI (hermano) | 180B (MoE) | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada a los resultados declarados por el autor.

## Limitaciones y advertencias

- Resultados no verificados: todas las metricas son declaradas por el autor (`verified: false`) y no han sido reproducidas de forma independiente.
- Riesgo de alucinacion: inherente a los modelos de razonamiento generativo; las respuestas largas con cadena de pensamiento pueden contener justificaciones plausibles pero incorrectas.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de un modelo padre, hereda los sesgos de este.
- Limitaciones de idioma: cobertura declarada de ingles, coreano y chino; el rendimiento en castellano no esta evaluado ni garantizado.
- Datos de entrenamiento no disponibles: no se especifican tokens, composicion del dataset ni proceso de alineacion (RLHF/DPO), lo que dificulta auditar el comportamiento.
- Requisitos de infraestructura elevados: 763B parametros exigen hardware de centro de datos (H200/multi-GPU); no es viable en entornos de consumo.
- Licencia MIT: permite uso comercial, pero la atribucion de las capas sustituidas debe respetarse segun el fichero `NOTICE` del repositorio.
- Contexto declarado de 65.536 tokens en evaluacion; no se confirma si el modelo soporta ventanas mayores en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-760B-RSI
- Modelo padre (DeepSeek-V4.1-Flash-1017): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo hermano (Darwin-180B-RSI): https://huggingface.co/FINAL-Bench/Darwin-180B-RSI
- Coleccion Darwin Family: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Paper (arXiv 2605.14386, Darwin Family): https://huggingface.co/papers/2605.14386
- Dataset GPQA: https://huggingface.co/datasets/Idavidrein/gpqa
- Dataset MMMU-Pro: https://huggingface.co/datasets/MMMU/MMMU_Pro
- Dataset LEXam: https://huggingface.co/datasets/LEXam-Benchmark/LEXam
- Dataset LEXam-hard: https://huggingface.co/datasets/joelniklaus/LEXam-hard
- Sitio del autor: https://vidraft.net
