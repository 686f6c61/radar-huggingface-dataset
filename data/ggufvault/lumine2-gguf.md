# ggufvault/Lumine2-GGUF

## Resumen

Lumine2-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Lumine2, desarrollado por LumineResearch y publicada por ggufvault. El modelo base es un derivado de Qwen/Qwen3.5-9B orientado a tareas de agente generalista, con enfasis declarado en control de videojuegos mediante teclado y raton en tiempo real, y entrada imagen-texto. Esta ficha cubre la variante GGUF, pensada para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La variante ocupa 31,7 GB en el repositorio e incluye pesos en cuantizaciones estaticas K (Q8_0, Q6_K, Q5_K_M y Q4_K_M) junto con el proyector multimodal `mmproj` necesario para el procesamiento de imagen. Segun los metadatos del Hub, el modelo tiene 9.197.093.888 parametros en pesos completos, aunque la model card declara 9,65B; ambas cifras se recogen en la ficha. Se distribuye bajo licencia Apache 2.0 y soporta ingles y chino.

Su relevancia practica reside en que permite ejecutar localmente un modelo de ~9B con vision, plantilla de chat ChatML lista para razonamiento y llamada a herramientas, a partir de cuantizaciones generadas con una calibracion estratificada de chat, tool calling, matematicas con cadena de pensamiento y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformers) |
| Parametros totales | 9.197.093.888 segun metadatos del Hub; 9,65B segun la model card |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K); versiones iQuant en repo aparte |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Otros datos relevantes: pipeline `image-text-to-text`, libreria `transformers`, plantilla de chat ChatML (Qwen / thinking-ready) de 8.106 caracteres, tokens EOS/stop `<|im_end|>` y `<|im_start|>`, tamano del repositorio 31,7 GB, 3.247 descargas y 1 like en el momento de la consulta. Modelo base: LumineResearch/Lumine2. Dataset declarado: LumineResearch/Lumine2-data.

## Arquitectura y entrenamiento

La arquitectura corresponde a la clase `Qwen3_5ForConditionalGeneration`, es decir, un modelo multimodal de la familia Qwen3.5 de ~9B de parametros que acepta entradas de texto e imagen. La plantilla Jinja2 incluida en el GGUF confirma el soporte de bloques de vision con tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, asi como de video con `<|video_pad|>`, y contempla el formato de llamada a herramientas con etiquetas `<tool_call>`. La plantilla incluye una nota de训练的imiento que indica que no se anade prefijo de pensamiento implicito (`add_non_thinking_prefix=False`).

No hay informacion publicada en la ficha sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se detalla es el proceso de cuantizacion: cuantizacion estatica GGUF generada con llama.cpp mas el proyector multimodalg `mmproj`, calibrada con el corpus `bartowski_v6` (mezcla hibrida de chat, herramientas, codigo y cadena de pensamiento) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, con los parametros `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibracion. Existe ademas una version con iQuant ponderados (IQ4_NL, IQ4_XS, IQ3_M, etc.) en el repositorio ggufvault/Lumine2-i1-GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagen (image-text-to-text) mediante tokens de vision y el proyector `mmproj`; la plantilla tambien contempla entradas de video.
- Llamada a funciones y herramientas en formato `<tool_call>` con definiciones en `# Tools`.
- Modo de razonamiento o thinking, con plantilla preparada para no anteponer prefijo de pensamiento de forma implicita.
- Orientacion declarada a agentes generalistas y a agentes de videojuego con control de teclado y raton en tiempo real.
- Soporte multilingue limitado a ingles y chino.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante cuantizaciones GGUF.

## Casos de uso

- Agentes de juego en tiempo real: el modelo recibe capturas de pantalla y emite acciones de teclado y raton; su etiquetado como `game-agent` y `real-time` apunta a este uso como escenario previsto.
- Automatizacion de escritorio asistida por vision: interpretar capturas y decidir la siguiente accion de interfaz mediante tool calling.
- Asistente multimodal local para soporte tecnico: analizar capturas de errores enviadas por el usuario y proponer diagnosticos, ejecutandose en local con Ollama o LM Studio para no enviar datos fuera.
- Analisis de documentos con imagenes y texto (en: solo en y zh): extraccion y resumen de contenido visual en flujos que requieran privacidad de datos.
- Chatbot con herramientas internas: el formato ChatML con `<tool_call>` permite enlazar APIs internas y ejecutar varios pasos por turno.
- Prototipado de agentes automaticos de bajo coste: al ser cuantizaciones de 9B, caben en GPUs de consumo o en estaciones de trabajo sin aceleradores de datacenter.
- Evaluacion de modelos multimodales en investigacion: al publicar cuantizaciones K estaticas e iQuant por separado, permite comparar degradacion de calidad segun el metodo de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion y los parametros de cuantizacion, sin metricas de MMLU, HumanEval, GSM8K ni de evaluacion de vision.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (calculada a partir del tamano de parametros de ~9,2-9,65B): Q4_K_M en torno a 5,5-6 GB de pesos, Q5_K_M alrededor de 6,5-7 GB, Q6_K cerca de 7,5-8 GB y Q8_0 entre 9,5 y 10 GB, sin contar la cache KV ni el proyector `mmproj`.
- GPU recomendadas: A100 de 40/80 GB, H100 o L40S para despliegues con contexto largo y lotes concurrentes; RTX 4090 (24 GB) ejecuta sin problemas cualquier cuantizacion de la lista con margen amplio.
- GPU de consumo: las cuantizaciones Q4_K_M y Q5_K_M deberian caber en GPUs de 8-12 GB (por ejemplo RTX 3060 Ti 8 GB con margen ajustado en Q4_K_M, RTX 4070 12 GB o RTX 3080 10 GB).
- Opciones de despliegue: llama.cpp (origen de las cuantizaciones), Ollama, LM Studio, Jan y Open WebUI; la etiqueta `endpoints_compatible` indica compatibilidad con endpoints tipo API.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-GGUF (este repo) | ~9,2-9,65B | no disponible | Si (mmproj) | apache-2.0 | GGUF, 31,7 GB |
| Qwen/Qwen3.5-9B (linea upstream) | ~9B | no disponible | no disponible en la informacion | no disponible | safetensors (modelo base) |
| LumineResearch/Lumine2 (base) | ~9,2-9,65B | no disponible | Si | apache-2.0 | safetensors (segun metadatos) |

No hay datos de benchmarks ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino: no hay soporte declarado de espanol.
- No se publican datos de contexto ni benchmarks; la calidad real del modelo fine-tuneado frente a su base Qwen3.5-9B no esta verificada en la informacion disponible.
- Riesgo de alucinacion inherente a un modelo de 9B, agravado en tareas de vision por la dependencia del `mmproj` y de la resolucion efectiva de la imagen.
- Las cuantizaciones Q4_K_M y menores pueden degradar el control preciso de acciones (teclado y raton) en tareas de agente; para control fino conviene Q6_K o Q8_0.
- La calibracion se realizo con ~20.480 tokens, una cantidad modesta que puede afectar a la fidelidad de las cuantizaciones bajas.
- La disparidad entre parametros reportados (9.197.093.888 en el Hub frente a 9,65B en la model card) conviene verificarla antes de dimensionar hardware.
- Licencia Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base Qwen3.5, cuyas clausulas no se detallan en esta ficha.
- Varios detalles de la model card estan escritos en mezcla de ingles y castellano y con fragmentos truncados; la informacion sobre el formato de system prompt con herramientas esta incompleta en el material disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Lumine2-GGUF
- Repositorio autor (ggufvault): https://huggingface.co/ggufvault
- Version iQuant: https://huggingface.co/ggufvault/Lumine2-i1-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- llama.cpp: https://github.com/ggml-org/llama.cpp
