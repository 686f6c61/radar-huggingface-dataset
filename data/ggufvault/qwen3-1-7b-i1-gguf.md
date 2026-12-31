# ggufvault/Qwen3-1.7B-i1-GGUF

## Resumen

`ggufvault/Qwen3-1.7B-i1-GGUF` es una reedición cuantizada en formato GGUF del modelo Qwen3-1.7B de Alibaba Qwen, publicada por el usuario ggufvault el 22 de diciembre de 2026. No es un modelo nuevo: es una conversión a llama.cpp con cuantización no lineal de tipo `IQ*` (perfil `i1-GGUF`, construido con iMatrix y protección de tensores de salida y embeddings en `Q8_0`) pensada para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base es un transformer causal denso (`Qwen3ForCausalLM`) de 2.031.739.904 parámetros (sin parámetros activos, al no ser MoE), con una ventana de contexto máxima de 40.960 tokens y plantilla de chat ChatML compatible con modo razonamiento (etiquetas think) y con tool calling mediante bloques XML `<tool_call>`. Su relevancia práctica es que permite desplegar un modelo conversacional de la familia Qwen3 en hardware de consumo, reduciendo el espacio en disco a unos 1,4 GB para el conjunto del repositorio.

La licencia es Apache 2.0, lo que habilita uso comercial sin restricciones de atribución más allá de las habituales. La información disponible no incluye resultados de benchmarks ni la lista de idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`Qwen3ForCausalLM`) |
| Parámetros totales | 2.031.739.904 (2,03 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantización | IQ4_XS con iMatrix; tensores de salida/embeddings en Q8_0; perfil de tensor `kaggle_27b_q8` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1,4 GB; también en librería `transformers`) |

Datos adicionales: plantilla de chat ChatML (copiada de Qwen/Qwen3-1.7B, 4.168 caracteres, compatible con `--jinja`), tokens de parada `<|im_end|>` y `<|im_start|>`, y parámetros de muestreo por defecto `temperature=0.6`, `top_p=0.95`, `top_k=20`. Descargas registradas: 664; likes: 0.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-1.7B original: un transformer causal denso con atención multi-cabeza y alimentación hacia delante estándar, implementado en la clase `Qwen3ForCausalLM`. El modelo base procede de la línea Qwen3 de Alibaba, con la variante instructiva `Qwen/Qwen3-1.7B` derivada a su vez de `Qwen/Qwen3-1.7B-Base`. El repositorio de ggufvault no aporta datos sobre el número de tokens de entrenamiento, la composición del dataset original ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica de esta publicación no está en el modelo sino en el proceso de cuantización. Se emplea iMatrix (estimación de importancia por tensor) para calcular cuantizaciones no lineales `IQ*`, concretamente `IQ4_XS`, que asignan más bits a los tensores más sensibles y protegen las capas de salida y los embeddings con cuantización `Q8_0`. El corpus de calibración es `bartowski_v6` (denominado GGUFVault v6 Hybrid), compuesto por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, lo que introduce en la calibración una mezcla de chat multi-turno, tool calling, razonamiento matemático en cadena de pensamiento y código Python.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML y tokens de parada propios.
- Modo razonamiento (thinking) con etiquetas think, activado desde la plantilla de chat.
- Tool calling / function calling nativo: el formato de plantilla admite declaración de herramientas en XML y respuestas en bloques `<tool_call>` con argumentos JSON.
- Razonamiento en varios pasos encadenando llamadas a herramientas, con gestión de `<tool_response>` en la plantilla Jinja2.
- Generación de código y matemáticas básicas; el modelo base Qwen3-1.7B se entrenó y calibró con ejemplos de código Python y de GSM8K.
- Ejecución local en entornos sin GPU mediante cuantización GGUF de 4 bits con tensores críticos en 8 bits.
- Compatible con `endpoints_compatible` en el Hub, es decir, con la inferencia alojada de Hugging Face.
- Capacidades multimodales (visión, audio): no disponibles en esta publicación, que es exclusivamente de texto.

## Casos de uso

- **Asistente conversacional local en escritorio**: con 40.960 tokens de contexto y una huella de aproximadamente 1 GB en IQ4_XS, el modelo puede mantener conversaciones largas sobre documentos extensos sin salir del equipo del usuario, usando Ollama o LM Studio como runtime.
- **Automatización de flujos con herramientas**: la plantilla ChatML con `<tools>` y `<tool_call>` permite definir funciones como consulta a bases de datos, envío de correos o acceso a APIs y dejar que el modelo decida qué invocar y con qué argumentos JSON.
- **Generación de código asistida en editores locales**: integrable como backend de extensiones que consumen un endpoint compatible con OpenAI (llama.cpp server, Ollama o LM Studio) para autocompletado y explicación de fragmentos de Python, aprovechando la calibración con `python_code_instructions_18k_alpaca`.
- **Tutores o helpers de matemáticas paso a paso**: el modo razonamiento con etiquetas think permite mostrar el desarrollo intermedio de problemas, útil en aplicaciones educativas donde interesa separar el borrador de razonamiento de la respuesta final.
- **Clasificación y resumen de documentos en pipelines de datos**: la ventana de 40K tokens permite resumir o etiquetar informes y contratos largos en lotes nocturnos sobre una única GPU de consumo, en lugar de acudir a una API externa.
- **Prototipado de agentes multi-paso**: la plantilla admite respuestas `<tool_response>`, de modo que se puede encadenar un agente simple que consulte una API, interprete la respuesta y emita una segunda llamada sin intervención humana.
- **Despliegue en entornos aislados sin conexión**: al ser GGUF bajo Apache 2.0, se puede distribuir con la aplicación en máquinas sin acceso a internet ni salida a servicios en la nube, algo relevante en sanidad, administración o desarrollo con datos confidenciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente describe el corpus de calibración (`bartowski_v6`), sin métricas cuantitativas de MMLU, HumanEval, GSM8K ni de degradación por cuantización.

## Requisitos de hardware

- **VRAM estimada**: el repo completo ocupa 1,4 GB, lo que incluye varios ficheros de cuantización; un único fichero IQ4_XS de este modelo de 2,03 B parámetros rondaría 1,1–1,3 GB. Con una ventana de contexto corta (2.048–4.096 tokens) la inferencia cabría en torno a 1,5–2 GB de VRAM, y con la ventana completa de 40.960 tokens la caché KV elevaría el consumo notablemente por encima de los 4 GB.
- **GPU recomendadas**: funciona en cualquier GPU con 4 GB o más de VRAM, incluidas GTX 1650, RTX 3060, RTX 4060 y RTX 4090; en A100 o H100 sería un caso de uso puramente de perfil bajo o pruebas, no de rendimiento.
- **Consumer GPU**: sí, cabe holgadamente en GPUs de gama media y de entrada, y también en Apple Silicon con memoria unificada.
- **Despliegue**: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, además de `transformers` en el Hub; la plantilla ChatML incrustada está lista para `--jinja`.
- **Latencia y throughput**: no disponibles en la información proporcionada. Por el tamaño del modelo (2,03 B parámetros en 4 bits), la generación debería ser de decenas de tokens por segundo en GPU de consumo y de unos pocos tokens por segundo en CPU, pero son estimaciones cualitativas, no datos publicados por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato y cuantización | Licencia | Rendimiento comparado |
|---|---|---|---|---|---|
| ggufvault/Qwen3-1.7B-i1-GGUF (este) | 2,03 B | 40.960 tokens | GGUF IQ4_XS con iMatrix | Apache 2.0 | No disponible |
| Qwen/Qwen3-1.7B (original) | 2,03 B | 40.960 tokens | safetensors en bf16/fp16 | Apache 2.0 | Referencia para medir la degradación de la cuantización; sin datos publicados aquí |
| ggufvault/Qwen3-1.7B-GGUF | 2,03 B | 40.960 tokens | GGUF K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | No disponible |
| Gemma 3 1B / Llama 3.2 1B | ~1–1,2 B | Depende de la versión | GGUF disponible en la comunidad | Términos propios de cada familia | No se dispone de comparación en esta información |

La diferencia entre este repositorio y la versión de K-Quants estándar del mismo autor es únicamente el método de cuantización: aquí se aplica iMatrix con `IQ4_XS` y protección `Q8_0` en salida y embeddings, lo que en general preserva mejor la perplejidad en el rango de 4 bits, aunque la información disponible no aporta mediciones que lo cuantifiquen.

## Limitaciones y advertencias

- **Sin benchmarks publicados**: el autor no reporta perplejidad ni degradación frente al modelo original tras la cuantización `IQ4_XS`, por lo que conviene validar la calidad en la tarea concreta antes de llevarlo a producción.
- **Riesgo de alucinación**: al tratarse de un modelo de 2,03 B parámetros, la fiabilidad factual y en tareas de razonamiento complejo es sensiblemente menor que la de modelos de mayor tamaño; el modo thinking no elimina ese riesgo.
- **Idiomas no documentados**: la información del Hub no lista idiomas soportados. Aunque la familia Qwen3 cubre múltiples idiomas, la calidad del castellano en esta cuantización específica no está verificada en la información disponible.
- **Contexto efectivo**: la ventana de 40.960 tokens es el máximo arquitectónico, pero la caché KV a esa longitud en un modelo cuantizado puede comprometer el rendimiento y consumir memoria significativa en equipos modestos; se recomienda trabajar con contextos más cortos de forma predeterminada.
- **Licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y conservación del aviso de licencia; la licencia del modelo base es también Apache 2.0.
- **Formato de prompt dependiente de la plantilla**: el tool calling depende de la plantilla Jinja2 embebida y de `<|im_end|>`/`<|im_start|>` como tokens de parada, por lo que los runtimes que no apliquen la plantilla correctamente degradarán la calidad de la conversación.
- **Popularidad mínima del repositorio**: 664 descargas y 0 likes en el momento de redactar esta ficha; no hay garantía de mantenimiento continuado por parte del autor de la cuantización.
- **Caveat de producción**: es un repackage de terceros, no una publicación oficial de Alibaba Qwen. Para entornos productivos conviene contrastar con `Qwen/Qwen3-1.7B` original o con los GGUF de referencia de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Cuantizaciones K-Quants estándar del mismo autor: https://huggingface.co/ggufvault/Qwen3-1.7B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración citado: https://huggingface.co/teknium/OpenHermes-2.5
- Dataset de entrenamiento citado: https://huggingface.co/openai/gsm8k
- Dataset de código citado: https://huggingface.co/iamtarun/python_code_instructions_18k_alpaca
