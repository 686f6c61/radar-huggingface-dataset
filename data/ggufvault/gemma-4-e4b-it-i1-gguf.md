# ggufvault/gemma-4-E4B-it-i1-GGUF

## Resumen

`ggufvault/gemma-4-E4B-it-i1-GGUF` es una cuantización GGUF del modelo multimodal `google/gemma-4-E4B-it`, publicada por el usuario ggufvault. Se trata de una reedición del modelo base de Google orientada a despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con cuantizaciones IQ4_NL, IQ4_XS e IQ3_M generadas con el método iMatrix (protección selectiva de tensores) y un proyector multimodal (`mmproj`) para entrada de imágenes.

El modelo base pertenece a la familia Gemma 4, con arquitectura `Gemma4ForConditionalGeneration`, aproximadamente 8.000 millones de parámetros (7.518.069.290 según los metadatos del Hub) y capacidad `image-text-to-text` / `any-to-any`. La cuantización permite ejecutar un modelo multimodal de este tamaño en hardware de consumo, manteniendo el formato de chat oficial de Gemma 4 (plantilla Jinja2 embebida en el GGUF, con soporte de tool calling y etiquetas think).

Es relevante ahora porque ofrece una alternativa práctica para quien quiera inferencia local multimodal sin depender de servicios en la nube, con licencia Apache 2.0 y pesos ya empaquetados para los principales runtimes de inferencia en CPU/GPU. El repositorio ocupa 17,5 GB e incluye varios archivos GGUF con distintos niveles de compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 7.518.069.290 (~8,00B según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix / i1-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, de arquitectura `Gemma4ForConditionalGeneration`, una familia multimodal de tipo vision-language que acepta texto e imágenes y produce texto. La model card de esta reedición no detalla la composición del dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base de Google y no están disponibles en la información proporcionada.

La cuantización sí está documentada: se generó con llama.cpp mediante el método iMatrix (perfil `sota_protect`, corpus de referencia `bartowski_v6`). El corpus de calibración es un híbrido de chat, tool calling, código y razonamiento (cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). El repositorio incluye además un archivo `mmproj` para el proyector de visión y una plantilla de chat Jinja2 embebida (18.566 caracteres, compatible con `--jinja`).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat oficial de Gemma 4 (`<bos><|turn>system ... <turn|>`, tokens de parada `<turn|>` y `<eos>`).
- Comprensión de imágenes (pipeline `image-text-to-text`, archivo `mmproj` incluido), con soporte `any-to-any` según los tags del repositorio.
- Tool calling / function calling: la plantilla Jinja2 incluye macros de formateo de parámetros y el corpus de calibración cubre llamadas a herramientas.
- Razonamiento con modo de pensamiento (etiquetas think) y cadenas de pensamiento, según la plantilla de chat y el corpus de calibración.
- Generación de código y matemáticas, reforzadas en la calibración con GSM8K y código Python.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Asistente multimodal local: el modelo puede recibir una imagen y una pregunta en un mismo turno y responder en texto, lo que permite construir un asistente de escritorio que describa capturas, diagramas o documentos escaneados sin salir del equipo.
- Atención al cliente con tool calling: la plantilla de chat soporta formateo de funciones y parámetros, de modo que el modelo puede invocar APIs de consulta de pedidos o tickets dentro de un flujo conversacional multi-turno.
- Generación de código asistida en local: el corpus de calibración incluye instrucciones de código Python, y el GGUF es compatible con llama.cpp y Ollama, por lo que puede integrarse como autocompletado o generador de scripts en entornos sin conexión.
- Extracción de información de imágenes: al ser un modelo image-text-to-text, se puede usar para transcribir texto de capturas, resumir gráficas o extraer campos de documentos fotografiados.
- Razonamiento matemático paso a paso: el modo de pensamiento y la calibración con GSM8K lo hacen adecuado para resolver problemas aritméticos con explicación intermedia en un cuaderno de estudio o un pipeline de tutoría.
- Prototipado de agentes multi-paso: la combinación de tool calling y razonamiento permite construir agentes que planifiquen, invoquen herramientas y reflexionen sobre resultados, ejecutándose en un portátil con GPU de consumo.
- Evaluación y benchmarking local: el repositorio incluye el tag `eval-results`, y las cuantizaciones IQ permiten comparar calidad frente a los K-quants estándar en un mismo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag `eval-results` y documenta el corpus de calibración, pero no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, un modelo de ~8B en IQ4_XS/IQ4_NL suele ocupar del orden de 4,5-5,5 GB de pesos, más el proyector `mmproj` y la caché KV.
- GPU recomendadas: no disponibles en la información proporcionada; el repositorio está orientado a llama.cpp, Ollama, LM Studio, Jan y Open WebUI, que funcionan tanto en CPU como en GPU.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más de VRAM en cuantizaciones IQ4, y en 6 GB con IQ3_M, aunque no hay confirmación oficial en la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados explícitamente); también es compatible con el ecosistema `transformers` según los metadatos del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-it-i1-GGUF | ~8,00B | no disponible | GGUF (IQ4_NL, IQ4_XS, IQ3_M) + mmproj | apache-2.0 | Cuantización iMatrix de Gemma 4 E4B-it |
| ggufvault/gemma-4-E4B-it-GGUF | ~8,00B | no disponible | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | apache-2.0 | K-quants estáticos del mismo modelo base |
| google/gemma-4-E4B-it | ~8,00B | no disponible | safetensors (original) | apache-2.0 | Modelo base sin cuantizar |
| google/gemma-4-E4B | ~8,00B | no disponible | safetensors | apache-2.0 | Variante base (pre-it) del linaje |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser una cuantización del modelo base de Google, hereda los sesgos de este.
- Riesgo de alucinación: no cuantificado; como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en tareas de visión o matemáticas complejas.
- Limitaciones de contexto o idioma: la longitud de contexto y la lista de idiomas no están disponibles en la model card; conviene verificar la documentación del modelo base antes de usarlo en producción multilingüe.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero se recomienda revisar los términos del modelo base de Google por si añaden condiciones adicionales.
- Cuantización IQ3_M: la compresión más agresiva puede degradar la calidad en tareas de razonamiento y código; para producción se recomienda IQ4_XS o IQ4_NL.
- Dependencia de `mmproj`: el uso de imágenes requiere cargar el archivo proyector multimodal junto con el GGUF; sin él, el modelo funciona solo como text-to-text.
- Plantilla de chat: es necesario usar la plantilla Jinja2 embebida (`--jinja`) para que el tool calling y las etiquetas think funcionen correctamente.
- Repositorio de terceros: la cuantización la mantiene ggufvault, no Google; la calidad de la calibración y el soporte dependen del autor de la reedición.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Linaje upstream: https://huggingface.co/google/gemma-4-E4B
- K-quants estándar del mismo modelo: https://huggingface.co/ggufvault/gemma-4-E4B-it-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
