# ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-BF16-GGUF es la version cuantizada en formato GGUF del modelo multimodal Ministral-3-3B-Instruct-2512-BF16 de Mistral AI, publicada por el usuario ggufvault. Este repositorio empaqueta el modelo original en cuatro cuantizaciones estaticas de tipo K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, ademas de ofrecer compatibilidad con vLLM.

El modelo base es un modelo de 3,85 mil millones de parametros con arquitectura Mistral3ForConditionalGeneration (clase de transformers de Mistral 3) que acepta entrada de imagen y texto, por lo que se trata de un modelo multimodal compacto orientado a tareas de vision-lenguaje. El promedio de pesos completos en el Hub es de 3.429.006.336 parametros. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo convierte en una opcion atractiva para desarrolladores que necesitan capacidad multimodal local sin depender de servicios en la nube.

La relevancia actual del repositorio radica en combinar un modelo multimodal de Mistral AI con cuantizaciones ligeras listas para consumir en hardware de consumo; el repo ocupa 11,9 GB e incluye el proyector mmproj necesario para el procesamiento de imagenes, con el chat template Mistral embebido y soporte de tool calling. El modelo se publico el 22 de diciembre de 2026 y se actualizo el 29 de diciembre de 2026, lo que lo convierte en una version reciente con 2.970 descargas acumuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 3,85 B (3.429.006.336 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Mistral3ForConditionalGeneration de Mistral AI, un modelo multimodal que combina un transformer de lenguaje con un codificador de vision y un proyector multimodal (mmproj) que alinea las representaciones visuales con el espacio de embeddings del texto. El repositorio GGUF mantiene ese proyector como archivo separado, requisito para que llama.cpp y Ollama puedan procesar imagenes junto con texto de entrada. Los archivos cuantizados se generan con llama.cpp mediante cuantizacion estatica K-Quant.

El proceso de cuantizacion usa como corpus de calibracion el denominado "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", que combina la calibration_datav5.txt de Bartowski con teknium/OpenHermes-2.5 (conversacion), openai/gsm8k (matematicas y razonamiento en cadena) e iamtarun/python_code_instructions_18k_alpaca (codigo). Esta mezcla estratificada busca preservar el comportamiento en chat multiturno, tool calling, razonamiento y generacion de codigo tras la cuantizacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset de entrenamiento original ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Mistral.
- Comprension de imagenes (pipeline image-text-to-text), con entrada de texto e imagen combinadas.
- Razonamiento y matematicas, reforzados por la inclusion de gsm8k en la calibracion.
- Generacion de codigo, con instrucciones de codigo Python en la calibracion.
- Soporte de tool calling y function calling mediante el formato `[AVAILABLE_TOOLS]` / `[TOOL_CALLS]` del template Mistral.
- Compatibilidad con agentes y razonamiento multi-paso, segun las etiquetas del repo y el soporte de herramientas.
- Capacidad multilingue en ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Modo conversacional con system prompt configurable y fecha dinamica en el template Jinja2.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el sufijo `--jinja` de llama.cpp para aplicar el chat template.

## Casos de uso

- Asistente local multimodal: el modelo puede procesar capturas de pantalla, fotos de documentos o diagramas junto a una pregunta en texto, y ejecutarse en hardware de consumo gracias a las cuantizaciones Q4_K_M y Q5_K_M.
- Atencion al cliente con imagenes: integrado en un chat de asistencia tecnica, el modelo puede analizar una foto de un error de pantalla o de una etiqueta de producto y responder en el idioma del cliente (soporta espanol, frances, aleman, italiano, portugues y chino).
- Generacion y revision de codigo en local: la calibracion incluye instrucciones de codigo Python, de modo que el modelo puede usarse en un IDE o CLI con llama.cpp para completar y explicar fragmentos de codigo sin enviar datos a la nube.
- Agente con tool calling en entornos de escritorio: el formato `[AVAILABLE_TOOLS]`/`[TOOL_CALLS]` permite conectar el modelo a APIs locales (calendario, correo, busqueda de ficheros) en aplicaciones como Open WebUI o LM Studio con function calling.
- Extraccion de informacion de imagenes: para digitalizar tickets, facturas o fotos de pizarras, el modelo multimodal con mmproj puede transcribir y estructurar el contenido en texto sin depender de un OCR externo.
- Educacion y resolucion de problemas matematicos: la calibracion con gsm8k y OpenHermes sugiere buen comportamiento en explicaciones paso a paso, util para tutores locales sin conexion.
- Procesamiento multilingue de imagenes en ecommerce: clasificar productos a partir de fotos y redactar descripciones en varios idiomas europeos, tarea en la que el soporte de 8 idiomas resulta adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye tabla de evaluaciones (MMLU, HumanEval, GSM8K, etc.) ni comparativas numericas frente a modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje, sin contar KV cache ni mmproj): ~3,9 GB en Q8_0, ~2,9 GB en Q6_K, ~2,5 GB en Q5_K_M y ~2,1 GB en Q4_K_M, calculados a partir de los 3,85 B de parametros y las tasas de compresion tipicas de K-Quant; el archivo mmproj anade unos cientos de MB adicionales para vision.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues con concurrencia y vLLM; RTX 4090 o RTX 3090 para inferencia local con margen amplio de contexto; RTX 4070, RTX 3080 o incluso RTX 3060 (12 GB) para cuantizaciones Q4_K_M/Q5_K_M.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM para Q4_K_M; con 4-6 GB solo en cuantizaciones muy bajas no incluidas en este repo (las iQuants IQ se encuentran en el repositorio i1-GGUF).
- Opciones de despliegue: Ollama, llama.cpp, LM Studio, Jan, Open WebUI y vLLM (el repo incluye la etiqueta `vllm` y `mistral-common`).
- Latencia y throughput estimados: no disponibles; la model card no aporta mediciones. En la practica, un modelo de 3,85 B en Q4_K_M suele ejecutarse en tiempo real sobre GPU de consumo, pero sin datos publicados no se puede cuantificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512 (este repo, GGUF) | 3,85 B | no disponible | Si (texto + imagen) | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| Ministral-3-3B-Instruct-2512-BF16 (original) | 3,85 B | no disponible | Si | Apache 2.0 | Hugging Face (formato transformers BF16) |
| Ministral-3-3B-Instruct-2512-i1-GGUF (iQuants) | 3,85 B | no disponible | Si | Apache 2.0 | Hugging Face |
| Otros modelos de ~3-4 B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base disponibles en el Hub, ya que la informacion proporcionada no incluye datos de modelos competidores de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de 3,85 B entrenado por Mistral AI, cabe esperar sesgos propios de los datos web en los idiomas soportados.
- Riesgo de alucinacion: el system prompt por defecto del modelo instruye a usar herramientas cuando no este seguro y a no inventar informacion, lo que refleja que el modelo base puede alucinar sin ese contexto; en despliegues propios conviene mantener instrucciones equivalentes.
- Limitaciones de contexto e idioma: la longitud de contexto no se indica en la informacion disponible; el soporte se limita a 8 idiomas (en, fr, es, de, it, pt, nl, zh), sin garantia de calidad en el resto.
- Licencia: Apache 2.0 permite uso comercial y modificacion sin restricciones adicionales; no obstante, deben respetarse las condiciones de atribucion habituales.
- Caveats de produccion: las cuantizaciones Q4_K_M y Q5_K_M reducen precision numerica y pueden degradar tareas de vision o tool calling; para produccion con requisitos altos se recomienda Q8_0 o el modelo BF16 original. Para vision es imprescindible cargar el archivo mmproj junto al GGUF. El repositorio incluye un chat template Mistral con logica de fecha dinamica (resta un dia a la fecha actual); debe revisarse si se usa con `--jinja` en versiones antiguas de llama.cpp.
- El modelo fue cuantizado por un tercero (ggufvault) y no por Mistral AI; la reproducibilidad de la cuantizacion depende de las herramientas y del corpus de calibracion declarados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Modelo base upstream: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Variante i1-GGUF (iQuants): https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
