# exe0000/FRIDAY-v1-coder

## Resumen

FRIDAY-v1-coder es un ajuste fino mediante QLoRA de Qwen2.5-Coder-14B-Instruct, publicado por el usuario exe0000 en Hugging Face. El modelo está orientado a tareas de programación y al enrutamiento de comandos de voz mediante etiquetas en tiempo de ejecución (`/tts`, `/stt`, `/search`, `/check`), que el cliente intercepta para lanzar acciones externas como síntesis de voz, captura de micrófono o búsquedas web.

Se distribuye en dos formatos: un adaptador PEFT LoRA (entrenado desde la variante cuantizada a 4 bits de Unsloth) y una exportación GGUF fusionada en cuantización Q4_K_M lista para llama.cpp, Ollama o LM Studio. El repositorio ocupa 9,1 GB e incluye además un informe de evaluación con cuatro comprobaciones superadas.

Es relevante ahora por su enfoque poco habitual: en lugar de un asistente conversacional genérico, el modelo aprende a emitir etiquetas de comando en líneas propias para que un runtime de cliente (Web Speech API, speechSynthesis, faster-whisper) ejecute acciones, manteniendo separada la lógica del LLM de la del host. El entrenamiento fue muy corto (45 pasos), por lo que su utilidad práctica debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-14B-Instruct) con adaptador LoRA |
| Parametros totales | No verificado; el recuento de parametros del repo no esta verificado. Modelo base de 14B declarado por el autor |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (GGUF), 4-bit (entrenamiento QLoRA), adaptador LoRA en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (`FRIDAY-v1-coder.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-14B-Instruct, un transformer decoder-only denso de 14.000 millones de parámetros, y se ajusta con QLoRA en 4 bits a través de Unsloth. La configuración declarada es `r=8`, `lora_alpha=16`, `max_seq_length=1536`, `max_steps=45` y `optim=adamw_8bit`. El adaptador resultante se fusiona y se exporta a GGUF Q4_K_M en un único archivo.

El dataset de entrenamiento es sintético: `friday_commands_dataset.jsonl`, con ejemplos de programación, identidad del asistente y emisión de las etiquetas `/tts`, `/stt`, `/search` y `/check`. No se indica el número de tokens totales ni si hubo fases de RLHF o DPO; no hay datos sobre composición detallada del conjunto. La innovación técnica principal es el protocolo de etiquetas de comando en líneas propias para que el runtime del cliente las intercepte, sin que el modelo ejecute acciones por sí mismo.

## Capacidades

- Generación de código y tareas de programación heredadas de Qwen2.5-Coder-14B-Instruct.
- Enrutamiento de comandos de voz mediante etiquetas: `/tts` para texto de síntesis limpio sin Markdown, `/stt` para controlar el micrófono (`listen`, `stop`, `set_lang`), `/search` para solicitar búsqueda web externa y `/check` para marcadores de verificación aritmética o sintáctica.
- Identidad fija como asistente: responde a preguntas sobre sí mismo con la cadena configurada en el SYSTEM prompt.
- Conversación con el estilo indicado en el prompt del sistema: respuestas orales breves (1-3 frases) cuando el modo voz está activo.
- Formato compatible con rutas de chat de la API de OpenAI en llama-server.
- Soporte de tool calling: no declarado explícitamente; las etiquetas actúan como mecanismo alternativo.
- Capacidades de agentes y razonamiento multi-paso: limitadas por el entrenamiento corto (45 pasos) y la ventana de ejemplo de 4096 tokens.
- Capacidades multimodales (visión, audio nativo): no disponibles; STT y TTS los gestiona el cliente.

## Casos de uso

- Asistente de voz para desarrollo en local: el cliente, usando Web Speech API o faster-whisper, transcribe la orden, el modelo responde con código o explicación y emite `/tts` con el resumen hablado sin Markdown; la ventana de 4096 tokens del ejemplo cubre interacciones de una o dos vueltas.
- Automatización de comandos de micrófono en aplicaciones de escritorio o web: el modelo emite `/stt listen` o `/stt stop` y el runtime abre o cierra la captura, permitiendo un diálogo por turnos controlado por el LLM.
- Enrutamiento de búsquedas web desde un chat local: cuando el usuario pide información externa, el modelo emite `/search <consulta>` y el host ejecuta la búsqueda si está habilitada, separando la generación del acceso a red.
- Verificación asistida en pipelines de revisión de código: tras sugerir un fragmento, el modelo emite `/check` como marcador para que un script ejecute linters o pruebas y devuelva el resultado; requiere orquestación propia en el cliente.
- Prototipos de interfaz conversacional con identidad fija: el modelo responde de forma consistente a preguntas de identidad y mantiene respuestas concisas, útil para demos de producto con requisitos estrictos de tono.
- Generación de código dentro de un editor local con llama-server: al exponer rutas compatibles con OpenAI, puede conectarse a extensiones de IDE que consulten `127.0.0.1:9931`, aunque la cuantización Q4_K_M reduce la precisión frente al base en fp16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `eval_friday_v1.json`, con cuatro comprobaciones binarias superadas: `identity_exact`, `cmd_search`, `cmd_tts_and_check` y `coding_parser`. Son pruebas de comportamiento, no de rendimiento cuantitativo, y no se reportan métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como medición; como referencia, una cuantización Q4_K_M de un modelo de 14B suele ocupar del orden de 9-10 GB de pesos, pero el dato no esta publicado ni verificado.
- El repositorio tiene 9,1 GB, coherente con el GGUF Q4_K_M y el adaptador conjuntamente.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del modelo base, encajan A100, H100, L40S o una RTX 4090 de 24 GB para Q4_K_M; cualquier tarjeta de 12-16 GB requeriría comprobar el tamaño real del archivo GGUF.
- Cabe en consumer GPU: probablemente en tarjetas de 12 GB o más con Q4_K_M; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (`llama-server -m ./FRIDAY-v1-coder.Q4_K_M.gguf -c 4096 --fit off`), Ollama (`ollama create friday-v1 -f Modelfile`) y PEFT con el modelo base en fp16 (`dtype=torch.float16, device_map="auto"`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRIDAY-v1-coder | 14B (base Qwen2.5-Coder) + LoRA | No disponible (ejemplo con 4096) | Codigo y etiquetas de comandos de voz | Apache 2.0 | HF (0 descargas, 1 like) |
| Qwen2.5-Coder-14B-Instruct | 14B | 32K nativo en la familia Qwen2.5 (dato del base, no verificado aqui) | Codigo general e instrucciones | Apache 2.0 | HF, muy usado |
| Qwen2.5-Coder-7B-Instruct | 7B | 32K nativo en la familia Qwen2.5 (dato del base, no verificado aqui) | Codigo general, menor huella de memoria | Apache 2.0 | HF, muy usado |

La comparativa de rendimiento frente a esas alternativas no está disponible: no hay benchmarks publicados para FRIDAY-v1-coder. Frente al base sin ajustar, FRIDAY añade el protocolo de etiquetas de comando pero con un entrenamiento mínimo que puede degradar parcialmente las capacidades de código originales; esta hipótesis no está medida en el repositorio.

## Limitaciones y advertencias

- El entrenamiento consta de solo 45 pasos sobre un dataset sintético; el ajuste puede no generalizar y el modelo puede emitir etiquetas erróneas o fuera de contexto.
- Idiomas: solo inglés según la model card; el comportamiento en castellano no está documentado ni evaluado.
- Riesgo de alucinación heredado del base: la propia model card advierte de no inventar fuentes ni resultados de búsqueda; la etiqueta `/search` solo indica intención, no ejecuta nada.
- Las etiquetas de comando requieren un runtime cliente que las parsee; sin ese intérprete, quedan como texto residual en la salida.
- Verificar siempre código, comandos de shell y consultas `/search` antes de ejecutarlos.
- Licencia Apache 2.0 declarada, con la advertencia de respetar los términos y restricciones del modelo base Qwen junto con la licencia del adaptador.
- El repositorio muestra 0 descargas y 1 like; la comunidad y el mantenimiento son nulos, lo que aumenta el riesgo de dependencias y compatibilidad no validadas.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La ventana de contexto utilizable no está documentada; el ejemplo de llama.cpp usa 4096 tokens, por debajo del máximo típico del modelo base.
- STT y TTS no forman parte del modelo; su calidad y latencia dependen del cliente (Web Speech API, speechSynthesis, faster-whisper).

## Enlaces

- Hugging Face: https://huggingface.co/exe0000/FRIDAY-v1-coder
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Variante cuantizada usada en entrenamiento: https://huggingface.co/unsloth/Qwen2.5-Coder-14B-Instruct-bnb-4bit
- No se han identificado papers, blogs, demos ni repositorios adicionales en la información disponible.
