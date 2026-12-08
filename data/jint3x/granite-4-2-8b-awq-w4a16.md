# Jint3x/granite-4.2-8b-AWQ-W4A16

## Resumen

`Jint3x/granite-4.2-8b-AWQ-W4A16` es una cuantizacion AWQ de 4 bits del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por el usuario Jint3x como parte de un trabajo de curso universitario. El objetivo concreto es comparar tres variantes del mismo modelo base: el original en BF16/FP16, esta cuantizacion AWQ W4A16 y una cuantizacion GGUF Q4_K_M. El modelo base es un transformer decoder-only de 8.791.592.960 parametros (aproximadamente 8,8 mil millones) orientado a generacion de texto y razonamiento.

La relevancia de esta ficha es doble. Por un lado, demuestra que un modelo de ~8,8B puede comprimirse a 5,79 GB (32,9 % del checkpoint BF16 original) manteniendo una calidad cercana al original en tareas de conocimiento general y comprension lectora, con una perdida mas acusada en razonamiento matematico. Por otro, documenta de forma transparente la metodologia de cuantizacion (calibracion, kernel, hardware, coste) y los resultados, algo poco habitual en cuantizaciones de terceros.

El modelo base Granite 4.2 es un modelo de razonamiento con modo thinking activado por defecto en su chat template. Esta cuantizacion preserva ese comportamiento y anade la posibilidad de desactivarlo con `enable_thinking=False`. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 4.2); 40 capas decoder |
| Parametros totales | 8.791.592.960 (~8,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso configura `max_model_len=4096`) |
| Tipos de cuantizacion | AWQ 4-bit, esquema W4A16 asimetrico, group size 128, duo_scaling=True; formato pack-quantized de compressed-tensors |
| Idiomas soportados | No disponible en la informacion proporcionada (la calibracion incluye web en 6 idiomas, pero no se enumeran) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, 4-bit empaquetado); repo de 5,8 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 40 capas con capas `Linear` en q, k, v, o, gate, up y down. Esta cuantizacion aplica AWQ (activation-aware weight scaling) con redondeo a 4 bits sobre todas las capas `Linear` de las 40 capas decoder, manteniendo en FP16 `embed_tokens`, `lm_head` y todos los pesos RMSNorm. El esquema es W4A16 asimetrico con escala FP16 y punto cero de 4 bits, group size 128. En terminos efectivos, las capas lineales quedan a 4,16 bits por peso y el modelo completo a 5,26 bits por peso.

La calibracion uso 256 muestras de como maximo 1024 tokens cada una (161.606 tokens en total) con mezcla de chat (UltraChat), matematicas (NuminaMath-CoT sin GSM8K), codigo (self-oss-instruct-sc2), web en ingles (FineWeb-Edu) y web en 6 idiomas (FineWeb-2), sin solapamiento de n-gramas de 13 palabras con WikiText-2, MMLU, HellaSwag ni GSM8K. Se aplico un parche para acumular la perdida de busqueda de escalas de AWQ en FP32, porque en FP16 desbordaba (por encima de 65.504) en las ultimas capas, con activaciones de hasta unos 12.400. El proceso se ejecuto en 2× T4 de Kaggle, con 1,90 h de busqueda AWQ y 23 GiB de RAM maxima. Herramientas: llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21 y torch 2.13. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento, heredadas del modelo base Granite 4.2.
- Modo thinking (etiquetas think) activado por defecto en el chat template; desactivable con `enable_thinking=False`.
- Razonamiento matematico con cadena de pensamiento (evaluado en GSM8K en modo 8-shot CoT).
- Conocimiento general y comprension lectora (evaluado en MMLU y HellaSwag).
- Generacion de codigo: la calibracion incluye datos de codigo y el modelo base esta orientado a tareas de programacion, aunque no se aportan benchmarks de codigo en la informacion disponible.
- Soporte multilingue: la calibracion incluye web en 6 idiomas, pero no se detallan los idiomas ni se aportan evaluaciones multilingues.
- Compatibilidad con vLLM (probado con 0.34.0, usando kernels Marlin W4A16 en T4) y con transformers instalando compressed-tensors.
- No se dispone de informacion sobre tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo o en una unica GPU de 16 GB: al ocupar 5,79 GB en disco y caber en una T4 de 16 GB con vLLM, permite servir un modelo de ~8,8B en hardware modesto para prototipos y demos.
- Comparativa de tecnicas de cuantizacion en docencia e investigacion: el repositorio incluye codigo, logs y resultados crudos, por lo que sirve como caso de estudio reproducible de AWQ frente a GGUF Q4_K_M.
- Asistente conversacional multi-turno: el modelo base es conversacional y acepta plantilla de chat; con `enable_thinking=False` se obtienen respuestas directas con menor coste de tokens.
- Razonamiento matematico asistido: util para resolver problemas de aritmetica y algebra con cadena de pensamiento, asumiendo la perdida de precision observada en GSM8K (73,6 % estricto frente a 80,0 % del original).
- Generacion de codigo en pipelines ligeros: la calibracion incluye datos de codigo y el modelo base esta orientado a programacion, aunque conviene validar la calidad en el dominio concreto antes de produccion.
- Clasificacion y respuesta a preguntas sobre conocimiento general: con MMLU 5-shot al 67,81 %, es adecuado para tareas de QA y resumen donde no se exija maxima precision.
- Evaluacion de perdida de calidad por cuantizacion: la divergencia KL media (0,319 nats/token) y la coincidencia top-1 (81,7 %) permiten estimar el impacto de W4A16 antes de adoptarlo en produccion.
- Experimentacion con kernels Marlin en vLLM: sirve para medir throughput y latencia de W4A16 en GPUs sin soporte BF16.

## Benchmarks y rendimiento

Resultados publicados en la model card (Kaggle T4, decodificacion greedy, thinking desactivado, lm-eval `ad8737ae`, semilla 1234). MMLU: 57 asignaturas × 20 preguntas, 5-shot. HellaSwag: 1000 items, 0-shot. GSM8K: 250 problemas, 8-shot CoT con chat template, `enable_thinking=False`, maximo 500 tokens nuevos. El original se ejecuta en FP16 porque la T4 no soporta BF16.

| Metrica | Original (FP16) | Esta cuantizacion (AWQ W4A16) | Q4_K_M GGUF |
|---|---|---|---|
| MMLU 5-shot | 69,82 % | 67,81 % | 68,25 % |
| HellaSwag acc_norm | 74,6 % | 74,0 % | 73,9 % |
| GSM8K estricto / flexible | 80,0 / 79,6 % | 73,6 / 76,8 % | 75,6 / 77,6 % |
| WikiText-2 PPL (HF, 141 × 2048 tokens) | 20,754 | 21,355 (× 1,029) | no disponible |
| Divergencia KL media vs original (nats/token) | no aplica | 0,319 (mediana 0,062) | no disponible |
| Coincidencia top-1 con el original | no aplica | 81,7 % | no disponible |

El error estandar es de aproximadamente 1,4 puntos en MMLU y HellaSwag y de 2,7 en GSM8K. En pruebas pareadas, esta cuantizacion y Q4_K_M no difieren de forma significativa en ningun benchmark. Frente al original, la caida en GSM8K es significativa (McNemar p = 0,004). No se han publicado otros benchmarks (HumanEval, MT-Bench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 5,79 GB; con cache KV y overhead de runtime, el modelo cabe en una GPU de 16 GB (probado en T4 con vLLM y kernels Marlin W4A16).
- GPUs recomendadas: T4 (16 GB) validada; por capacidad, tambien A100, H100, L40S y RTX 4090/4080 de 16 GB o mas. No se han publicado mediciones en estas GPUs.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM (RTX 4080, 4090, 4060 Ti 16 GB), siempre que el contexto configurado no agote la memoria.
- Opciones de despliegue: vLLM 0.34.0 (probado) y transformers con compressed-tensors instalado. No se menciona soporte de llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste de cuantizacion fue de 1,90 h de busqueda AWQ en 2× T4 con 23 GiB de RAM maxima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU 5-shot | GSM8K estricto | Licencia | Formato |
|---|---|---|---|---|---|---|
| Esta cuantizacion (AWQ W4A16) | ~8,8B | no disponible | 67,81 % | 73,6 % | Apache 2.0 | safetensors 4-bit |
| Granite 4.2 8B original (FP16) | ~8,8B | no disponible | 69,82 % | 80,0 % | Apache 2.0 | safetensors BF16/FP16 |
| Granite 4.2 8B Q4_K_M GGUF | ~8,8B | no disponible | 68,25 % | 75,6 % | Apache 2.0 | GGUF |

Las tres variantes pertenecen al mismo modelo base y solo difieren en el esquema de cuantizacion. Esta cuantizacion y Q4_K_M no muestran diferencias significativas entre si en los benchmarks evaluados; ambas quedan ligeramente por debajo del original en MMLU y de forma mas marcada en GSM8K. No se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad en razonamiento matematico: la caida en GSM8K frente al original es estadisticamente significativa (McNemar p = 0,004), con 73,6 % frente a 80,0 % en modo estricto.
- Perdida moderada en conocimiento general: MMLU baja de 69,82 % a 67,81 %, dentro del margen de error pero consistente.
- Perdida de fluidez medible: la perplejidad en WikiText-2 sube un 2,9 % (21,355 frente a 20,754) y la divergencia KL media es de 0,319 nats/token.
- Muestras de benchmark pequenas: el error estandar es de ~1,4 puntos en MMLU y HellaSwag y de ~2,7 en GSM8K, por lo que las diferencias pequenas no deben sobreinterpretarse.
- Reproducibilidad: es una cuantizacion de terceros (no oficial de IBM), con solo 0 descargas y 0 likes en el momento de la consulta; conviene validar el checkpoint antes de usarlo en produccion.
- Modo thinking activado por defecto: si no se pasa `enable_thinking=False`, las respuestas incluyen razonamiento y consumen mas tokens de los esperados.
- Idiomas: no se detalla la lista de idiomas soportados ni se aportan evaluaciones multilingues; la calibracion incluye web en 6 idiomas, pero no se especifican.
- Contexto: no se indica la longitud maxima de contexto del modelo base ni de esta cuantizacion; el ejemplo de uso limita a 4096 tokens.
- Sesgos y alucinaciones: no se documentan sesgos especificos en la informacion proporcionada; como todo modelo generativo, existe riesgo de alucinacion, especialmente en dominios poco representados en la calibracion.
- Licencia: Apache 2.0 heredada del modelo base, lo que permite uso comercial; no obstante, deben respetarse las condiciones del modelo original de IBM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jint3x/granite-4.2-8b-AWQ-W4A16
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Variante GGUF Q4_K_M del mismo autor: https://huggingface.co/Jint3x/granite-4.2-8b-Q4_K_M-GGUF
- Repositorio del trabajo de curso (codigo, logs y resultados): https://github.com/Jint3x/Quantization_Coursework
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
