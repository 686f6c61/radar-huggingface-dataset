# ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF

## Resumen

Qwen3.5-4B-SOMPOA-heresy-v2-GGUF es la version cuantizada a GGUF del modelo multimodal MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2, una variante "abliterated" (sin censura) derivada de Qwen/Qwen3.5-4B. El paquete lo publica el usuario ggufvault el 22 de diciembre de 2026 y ofrece conversiones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para Ollama, LM Studio, Jan y Open WebUI. Incluye proyeccion multimodal (mmproj) para entrada de imagen y video.

El modelo resuelve el problema de desplegar localmente un VLM de ~4,5B de parametros sin restricciones de filtrado de contenido, con 4.205.751.296 parametros segun los metadatos del Hub (la model card indica 4,54B) y arquitectura Qwen3_5ForConditionalGeneration. Su relevancia actual radica en que combina vision, tool calling y plantilla ChatML "thinking-ready" en un tamano que cabe en GPU de consumo.

Al tratarse de una cuantizacion de terceros, las cifras de rendimiento y contexto no se acreditan de forma independiente; la model card copia los graficos de benchmarks del modelo base pre-cuantizado sin tabular resultados numericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision + lenguaje) |
| Parametros totales | 4.205.751.296 (metadatos Hub); 4,54B segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |
| Pipeline | image-text-to-text (multimodal vision) |
| Tamano del repositorio | 10,1 GB |
| Modelo base | MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2 (lineaje: Qwen/Qwen3.5-4B) |
| Plantilla de chat | ChatML (Qwen, thinking-ready), 7.756 caracteres, compatible `--jinja` |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, la clase multimodal de la familia Qwen3.5, que combina un codificador visual con un modelo de lenguaje tipo transformer. Los archivos GGUF usan conversiones K-Quant estaticas generadas por llama.cpp, con un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca, orientado a mezclar chat multi-turno, tool calling, razonamiento matematico encadenado y codigo.

No se documenta el numero de tokens de entrenamiento, la composicion completa del dataset ni si el modelo base empleo RLHF o DPO. La variante "heresy-v2" procede de un proceso de abliteration/decensoring sobre Qwen3.5-4B: se modifican las direcciones de rechazo en los pesos del modelo para reducir negativas a peticiones, pero no se detalla la metodologia exacta ni los hiperparametros. La plantilla Jinja embebida gestiona imagenes y videos mediante las etiquetas vision_start, image_pad, video_pad y vision_end, y soporta tool calling con bloques tool_call y tools.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y modo thinking.
- Vision: entrada de imagenes (pipeline image-text-to-text) mediante proyeccion mmproj.
- Soporte declarado para video en la plantilla de chat (etiquetas video_pad).
- Tool calling / function calling con formato JSON en bloques tool_call.
- Capacidades de codigo y matematicas segun el dominio de calibracion (python_code_instructions, gsm8k).
- Modo razonamiento tipo chain-of-thought (mencionado como "thinking-ready").
- Modelo "abliterated"/uncensored: no aplica filtros de rechazo en las respuestas.

## Casos de uso

- Agente local con herramientas: el modelo puede gestionar llamadas a funciones en formato JSON, lo que permite integrarlo en asistentes que invocan APIs (busqueda, calculo, ejecucion de scripts) con llama.cpp u Ollama, y hacerlo sin enviar datos a la nube.
- Analisis de imagenes en escritorio: al ser un VLM con proyeccion mmproj, permite describir capturas, extraer texto de imagenes o revisar diagramas desde LM Studio o Jan en una maquina personal.
- Generacion y revision de codigo offline: el corpus de calibracion incluye instrucciones de codigo Python, por lo que sirve para autocompletado y refactor local en editores con backend llama.cpp, sin depender de servicios externos.
- Chat sin restricciones para investigacion de seguridad: la variante "abliterated" es util para estudiar el comportamiento de modelos sin filtros y comparar respuestas contra el Qwen3.5-4B original.
- Prototipado de asistentes con vision para documentos escaneados: el modelo acepta imagenes y texto combinados, lo que vale para extraer datos de facturas o formularios en entornos sin conexion.
- Evaluacion de cuantizaciones: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M en un mismo repo, permite medir el impacto de la precision sobre calidad y memoria en distintas GPUs.
- Base para ajuste fino local (LoRA) en el dominio multimodal, partiendo del cuantizado Q8_0 para des-cuantizar y re-entrenar con adaptadores pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye una representacion grafica (qwen3.5_small_size_score.png) heredada del modelo Qwen3.5-4B upstream, sin valores tabulados ni comparacion cuantitativa verificable.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Otros | no disponible (solo grafico del base) |

## Requisitos de hardware

- VRAM estimada para inferencia (4,2B-4,5B parametros): ~9 GB en Q8_0, ~7 GB en Q6_K, ~5,8 GB en Q5_K_M y ~4,8 GB en Q4_K_M, mas overhead de KV cache y proyeccion visual.
- GPU recomendadas: A100 o H100 para servidor; RTX 4090, RTX 3090 o RTX 4080 para workstation; cabe en GPU de consumo de 8 GB con Q4_K_M o Q5_K_M.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y Transformers (para los pesos originales). La plantilla chat requiere `--jinja` en llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repo completo con todas las cuantizaciones: 10,1 GB; conviene descargar solo el archivo requerido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF | ~4,2B | no disponible | Si (mmproj) | Apache 2.0 | GGUF en Hub |
| Qwen/Qwen3.5-4B | ~4B | no disponible | Si (base multimodal) | Apache 2.0 | Pesos originales |
| MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2 | ~4,5B | no disponible | Si | Apache 2.0 | Safetensors (presuntamente) |
| ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF | ~4,5B | no disponible | Si | Apache 2.0 | GGUF iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

La diferencia frente al Qwen3.5-4B oficial es la abliteracion y la cuantizacion; el contexto, los benchmarks y el soporte idiomatico no se detallan en ninguna fuente aqui.

## Limitaciones y advertencias

- Los datos de contexto, idiomas y benchmarks no se ofrecen de forma verificable; no se puede asumir el mismo rendimiento que Qwen3.5-4B sin evaluación propia.
- La abliteracion puede degradar la calidad en tareas de seguridad, razonamiento sensible y consistencia instruccional; ademas, anula filtros, por lo que no es apto para produccion sin moderacion externa.
- Riesgo de alucinacion propio de modelos de 4B, agravado por la perdida de precision en cuantizaciones Q4_K_M.
- Al ser una cuantizacion de terceros, la trazabilidad del proceso no esta auditada; verificar que la calibration_coverage y metadatos del GGUF coincidan con las intenciones del despliegue.
- La licencia Apache 2.0 del repo derivado se hereda del original, pero el autor de la abliteracion no acredita base legal adicional; confirmar cumplimiento de la licencia de Qwen antes de uso comercial.
- La multimodalidad requiere archivo mmproj compatible; usar solo el GGUF de texto sin proyeccion visual desactiva la capacidad de imagen.
- No hay garantia sobre el soporte de tool calling en todas las cuantizaciones, pues la plantilla chat es la misma pero el comportamiento puede variar con la precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Modelo base abliterado: https://huggingface.co/MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2
- Variante i1-GGUF: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF
- Upstream Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafico de benchmarks del base: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
