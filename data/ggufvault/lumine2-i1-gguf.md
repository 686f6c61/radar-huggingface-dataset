# ggufvault/Lumine2-i1-GGUF

## Resumen
Lumine2-i1-GGUF es la coleccion de cuantizaciones GGUF con metodo importance matrix (imatrix) del modelo Lumine2, publicada por ggufvault a partir del checkpoint original de LumineResearch. El modelo base, Lumine2, es un modelo de lenguaje de 9.650 millones de parametros derivado de la estirpe Qwen/Qwen3.5-9B, orientado a generacion de texto, razonamiento de cadena de pensamiento, uso de herramientas y comportamiento de agente generalista, incluyendo control de teclado y raton en entornos interactivos. La publicacion de esta variante se produjo en diciembre de 2026 y esta pensada para ejecucion local con llama.cpp, Ollama, LM Studio y Jan.

El repositorio ofrece tres niveles cuantizados (IQ4_NL, IQ4_XS e IQ3_M) con un corpus de calibracion estratificado que combina conversacion multi-turno, llamadas a funciones, codigo y razonamiento matematico (bartowski_v6, 40 chunks de 512 tokens). Esta calibracion especifica convierte a esta coleccion en una opcion relevante para desarrolladores que necesitan reducir huella en memoria de un modelo de ~9,65B sin sacrificar rendimiento en tareas de agente y tool calling, con licencia Apache 2.0 y soporte de dos idiomas (ingles y chino).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-9B (no disponible el detalle interno exacto de atencion o capas) |
| Parametros totales | 9.650.000.000 (9,65B) segun model card; metadatos del Hub: 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (variantes estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M en ggufvault/Lumine2-GGUF) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan) |

## Arquitectura y entrenamiento
El modelo base Lumine2 procede de la linea Qwen/Qwen3.5-9B, segun declara la model card, con 9,65B parametros. No se detalla en la informacion disponible la arquitectura exacta (ratio de atencion, numero de capas, tipo de atencion o si incorpora componentes multimodales, aunque las etiquetas "multimodal" y la plantilla Jinja con `<|vision_start|>` sugieren soporte de imagen y video a nivel de plantilla). La plantilla de chat es ChatML de la familia Qwen y esta preparada para modo "thinking", con el aviso de que no se anade prefijo de pensamiento por defecto (`add_non_thinking_prefix=False`). Los datos de entrenamiento del modelo base (volumen de tokens, composicion, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

En lo que respecta a esta variante, el proceso de cuantizacion utiliza cuantizacion ponderada por matriz de importancia (imatrix) generada con llama.cpp sobre el corpus bartowski_v6 (40 chunks de 512 tokens, unos 20.480 tokens de calibracion) que mezcla Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se aplica un esquema de "tensor-locked sota_protect" segun la model card. El repositorio incluye el fichero `imatrix.dat` para permitir reproducir o ajustar cuantizaciones.

## Capacidades
- Generacion de texto conversacional multi-turno mediante plantilla ChatML.
- Razonamiento con cadena de pensamiento (el modo "thinking" se gestiona mediante etiquetas think en la plantilla, que no se activa por defecto).
- Llamadas a herramientas y funciones (tool calling) mediante el formato `<tool_call>` y seccion `# Tools` en el prompt de sistema.
- Comportamiento de agente generalista y agente de videojuegos con control de teclado y raton (etiquetas "generalist-agent", "game-agent", "keyboard-and-mouse").
- Soporte multimodal a nivel de plantilla (imagen y video con tokens `<|image_pad|>` y `<|video_pad|>`), si bien no se especifican detalles de encoder visual.
- Capacidad de codigo y razonamiento matematico (reflejado en el corpus de calibracion con codigo Python y GSM8K).
- Multilingue limitado a ingles y chino.

## Casos de uso
- Agente de automatizacion en escritorio o navegador: el modelo puede emitir acciones de teclado y raton en formato estructurado, lo que permite construir agentes que controlen aplicaciones o interfaces graficos, aprovechando su orientacion declarada como "generalist-agent" y "game-agent".
- Asistente conversacional local con tool calling: usando el formato `<tool_call>` y la plantilla ChatML se integra en flujos donde el asistente debe invocar APIs o funciones internas desde herramientas de escritorio como Ollama o LM Studio.
- Generacion de codigo en pipelines de desarrollo: la calibracion con instrucciones de codigo Python (Alpaca 18k) favorece respuestas en tareas de generacion y explicacion de codigo, util en editores locales o scripts de CI/CD.
- Razonamiento matematico asistido: el modo thinking y la calibracion con GSM8K lo hacen util para resolver problemas de matematica paso a paso en entornos educativos o de analisis.
- Chat de atencion al cliente en ingles y chino: el soporte bilingue y la conversacion multi-turno con ChatML permiten asistencia en entornos locales con datos sensibles sin salida a la nube.
- Prototipado de agentes multimodales: la plantilla soporta tokens de imagen y video, lo que permite experimentar con entradas audiovisuales en aplicaciones de accesibilidad o analisis de pantalla.
- Despliegue en estaciones de trabajo con recursos moderados: las cuantizaciones IQ4_XS o IQ3_M permiten ejecutar 9,65B en GPUs de consumo para pruebas de concepto fuera de entornos cloud.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente detalla el corpus de calibracion, no metricas cuantitativas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; como referencia generica para 9,65B con cuantizacion 4-bit se suele requerir en torno a 6-7 GB de VRAM para pesos, mas overhead, y algo menos con IQ3_M; con cuantizaciones Q8_0 o superiores puede superar los 10 GB.
- GPUs recomendadas: no especificadas por el autor. Es compatible con cualquier GPU que soporte llama.cpp y CUDA/Metal/ROCm; en terminos generales se espera ejecucion holgada en RTX 4080/4090 o superiores con IQ4_XS y en GPUs con 8 GB o mas con IQ3_M, siempre como estimacion basada en el tamano del modelo y no declarada por el autor.
- Cabe en consumer GPU: es plausible en tarjetas de 8-12 GB con cuantizaciones IQ4/IQ3, aunque no hay confirmacion oficial en la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas citadas por el autor). Se mencionan tambien variantes estaticas Q-x en el repo hermano ggufvault/Lumine2-GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lumine2-i1-GGUF (este) | 9,65B | no disponible | apache-2.0 | Hugging Face, GGUF para llama.cpp/Ollama/LM Studio | Cuantizaciones imatrix IQ4_NL/IQ4_XS/IQ3_M |
| LumineResearch/Lumine2 | 9,65B | no disponible | apache-2.0 | Hugging Face | Checkpoint base en pesos originales |
| Qwen/Qwen3.5-9B | ~9B | no disponible en la informacion | no disponible en la informacion | Hugging Face | Modelo upstream declarado en la model card |
| ggufvault/Lumine2-GGUF | 9,65B | no disponible | apache-2.0 | Hugging Face | Cuantizaciones estaticas Q8_0, Q6_K, Q5_K_M, Q4_K_M |

No hay datos publicados en la informacion disponible sobre rendimiento comparado entre estos modelos.

## Limitaciones y advertencias
- No se han publicado metricas de benchmarks, por lo que el rendimiento real en tareas concretas no esta validado por el autor.
- El soporte multilingue se limita a ingles y chino; el castellano no figura entre los idiomas declarados, lo que puede afectar la calidad en ese idioma.
- El modo thinking no se activa por defecto en la plantilla ChatML (aviso explicito de la model card), por lo que las respuestas pueden carecer de cadena de razonamiento salvo que se configure expresamente.
- El soporte multimodal aparece a nivel de plantilla (tokens de imagen y video), pero no se documentan los componentes de vision ni sus capacidades reales; debe tratarse con cautela en produccion.
- Las cuantizaciones IQ4_XS e IQ3_M pueden degradar sutilmente la precision del modelo en tareas de codigo y matemematicas; conviene validar con evaluaciones propias.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B por si impone requisitos adicionales no reflejados aqui.
- Como cualquier LLM, hay riesgo de alucinacion, especialmente en ausencia de datos sobre fine-tuning con RLHF/DPO o evaluaciones de fidelidad.
- No se ofrecen datos sobre sesgos conocidos, longitud de contexto maxima ni ventana efectiva, lo que limita el diseno de aplicaciones que dependan de contexto largo.
- La plantilla Jinja incluida en el GGUF requiere soporte de `--jinja` en llama.cpp o en el runtime elegido; sin ello, el tool calling y el manejo de imagenes pueden no funcionar correctamente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Lumine2-i1-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de cuantizaciones estaticas: https://huggingface.co/ggufvault/Lumine2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero imatrix de calibracion: https://huggingface.co/ggufvault/Lumine2-i1-GGUF/resolve/main/imatrix.dat
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de Lumine2: https://huggingface.co/datasets/LumineResearch/Lumine2-data (referenciado en las etiquetas)
