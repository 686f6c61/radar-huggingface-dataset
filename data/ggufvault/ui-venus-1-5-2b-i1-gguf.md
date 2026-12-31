# ggufvault/UI-Venus-1.5-2B-i1-GGUF

## Resumen

UI-Venus-1.5-2B-i1-GGUF es una distribución de pesos cuantizados en formato GGUF del modelo multimodal inclusionAI/UI-Venus-1.5-2B, preparada por el usuario ggufvault para su ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base está especializado en tareas de interfaz gráfica de usuario (GUI) y agentes, y emplea la arquitectura Qwen3VLForConditionalGeneration (familia qwen3_vl), orientada a entradas de texto e imagen.

La cuantización utiliza el método iMatrix (i1-GGUF), con variantes no lineales compactas IQ4_NL, IQ4_XS e IQ3_M y protección de tensores de salida y embeddings en Q8_0. El corpus de calibración es bartowski_v6, una mezcla estratificada de chat multiturno, llamadas a funciones, razonamiento matemático y código.

Es relevante porque permite desplegar un modelo de visión-lenguaje de aproximadamente 2.000 millones de parámetros en hardware de consumo, con soporte de plantilla ChatML y tool calling en formato XML, lo que facilita integrarlo en agentes que interpretan capturas de pantalla de aplicaciones. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (qwen3_vl), transformer multimodal texto-imagen |
| Parametros totales | 2.031.739.904 en metadatos del Hub; la model card indica 2,44B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix, con tensores de salida y embeddings en Q8_0); los K-Quants estandar Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en el repositorio ggufvault/UI-Venus-1.5-2B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp); el modelo base usa safetensors |
| Tamano del repositorio | 4,3 GB |
| Plantilla de chat | ChatML, copiada del modelo base (5.291 caracteres, compatible con --jinja) |
| Tokens de parada | `<|im_end|>` y `<|im_start|>` |
| Configuracion de muestreo por defecto | temperature=0.7, top_p=0.8, top_k=20, repetition_penalty=1.0 |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3VLForConditionalGeneration (qwen3_vl), un transformer de tipo visión-lenguaje que procesa texto e imágenes mediante tokens especiales de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y también admite entradas de vídeo (`<|video_pad|>`). La plantilla de chat ChatML delega la inserción de estos tokens al pipeline de procesamiento y soporta además tool calling mediante bloques `<tools>`, `<tool_call>` y `</tool_call>`.

Esta ficha corresponde a la cuantización i1-GGUF realizada por ggufvault con llama.cpp. Se emplea calibración iMatrix y un perfil de protección de tensores (sota_protect) con corpus de referencia bartowski_v6, que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo declarado es una mezcla estratificada de chat multiturno, llamada a funciones, razonamiento matemático con cadena de pensamiento y fragmentos de código. La información sobre los datos de entrenamiento del modelo original (número de tokens, composición, uso de RLHF o DPO) no está disponible en la información proporcionada.

## Capacidades

- Comprensión de imágenes de interfaz gráfica de usuario y generación de texto para tareas de agente GUI, según los etiquetados del repositorio (gui, agent).
- Generación de texto conversacional multiturno con plantilla ChatML.
- Entrada de imagen y vídeo según la plantilla incrustada (tokens `<|vision_start|>`, `<|vision_end|>`, `<|image_pad|>` y `<|video_pad|>`).
- Tool calling y function calling en formato XML/JSON (`<tool_call>{"name": ..., "arguments": ...}</tool_call>`), habilitado a través de la plantilla Jinja con `--jinja`.
- Razonamiento matemático y generación de código, según las fuentes del corpus de calibración (gsm8k y python_code_instructions_18k_alpaca).
- Compatibilidad con endpoints y runtimes de inferencia locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de automatización GUI: el modelo procesa capturas de pantalla y propone acciones (clic, escritura, scroll) como parte de un pipeline agente. Su tamaño de 2B permite desplegarlo en estaciones de trabajo o portátiles con GPU moderada.
- Asistentes de escritorio integrados: con ChatML y tool calling, puede recibir el contexto de la aplicación y emitir llamadas a herramientas locales mediante `<tool_call>`, integrado en Open WebUI o LM Studio.
- Automatización de pruebas de interfaz: análisis de capturas para detectar estados de error o verificar la aparición de elementos esperados en un flujo de regresión visual.
- Chat multiturno local con contexto de imagen: atención al usuario con adjuntos gráficos en entornos sin conexión a internet, usando las cuantizaciones IQ4 para caber en VRAM reducida.
- Clasificación y extracción de información a partir de capturas: extraer texto, campos o coordenadas de componentes de la interfaz mediante preguntas estructuradas.
- Prototipado rápido de aplicaciones de agentes: al ser un GGUF de 2B con licencia Apache 2.0, sirve como base para validar flujos de llamada a herramientas antes de escalar a modelos mayores.
- Inferencia en CPU/GPU integrada: las variantes IQ3_M e IQ4_XS reducen la huella de memoria para ejecutar en portátiles con 8-12 GB de VRAM mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye la etiqueta `eval-results` pero los valores concretos no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: con IQ3_M, aproximadamente 1,5-2 GB para los pesos; con IQ4_XS, aproximadamente 1,8-2,5 GB; con IQ4_NL, aproximadamente 2-2,5 GB. A esto hay que sumar la memoria del contexto KV y del procesador de visión, que no se documenta en la información disponible.
- GPU recomendadas: GPU de consumo con 4-6 GB de VRAM como mínimo (RTX 3060, RTX 4060, RTX 4060 Ti, RTX 4070); GPU de datacenter no son necesarias. Para procesamiento de imágenes de alta resolución, son preferibles 8 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas de 4-8 GB de VRAM, en cuantizaciones IQ3_M o IQ4_XS. También en Apple Silicon y en CPU con memoria suficiente mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y cualquier runtime compatible con GGUF y Qwen3-VL (por ejemplo, las versiones recientes de llama.cpp con soporte de visión). vLLM y TGI no están mencionados en la información disponible para la versión GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UI-Venus-1.5-2B-i1-GGUF | 2,03B en metadatos (2,44B en la model card) | no disponible | Si (Qwen3-VL) | Apache 2.0 | Hugging Face, GGUF |
| inclusionAI/UI-Venus-1.5-2B (base) | 2,03B | no disponible | Si | Apache 2.0 | Hugging Face, safetensors |
| ggufvault/UI-Venus-1.5-2B-GGUF (K-Quants) | 2,03B | no disponible | Si | Apache 2.0 | Hugging Face, GGUF |
| Qwen3-VL-2B Instruct (original) | no disponible | no disponible | Si | no disponible | no disponible |

Las comparaciones con modelos de la misma categoría (visión-lenguaje de 2B orientados a GUI) no están disponibles en los datos proporcionados más allá de las variantes del propio UI-Venus-1.5-2B. No se ha dispuesto de cifras de benchmarks para comparar el rendimiento entre ellas.

## Limitaciones y advertencias

- Al ser una cuantización IQ3_M o IQ4, se introduce pérdida de precisión frente al modelo base en safetensors; conviene validar tareas de GUI en las que las coordenadas o los textos finos sean críticos.
- Riesgo de alucinación en descripciones de imágenes y generación de llamadas a herramientas; la configuración de muestreo recomendada por el autor (temperature=0.7) no está optimizada para tareas deterministas.
- La model card no detalla sesgos conocidos, cobertura de idiomas ni longitud de contexto; sin esa información, no se recomienda asumir un rendimiento multilingüe consistente.
- La etiqueta `multimodel` (error tipográfico por `multimodal`) y la discrepancia entre parámetros totales (2,03B en metadatos del Hub frente a 2,44B en la model card) deben verificarse antes de integrar el modelo en producción.
- La variante i1-GGUF no es un sustituto automático de los K-Quants estándar; el autor indica que los Q8_0, Q6_K, Q5_K_M y Q4_K_M viven en otro repositorio.
- Licencia Apache 2.0: permite uso comercial y modificación, siempre que se mantengan las cláusulas de aviso y atribución; revisar también la licencia del modelo base por si hubiera condiciones adicionales no reflejadas en los datos disponibles.
- El soporte de vídeo depende de la plantilla de chat y del runtime; llama.cpp puede no gestionar vídeo en todos sus backends.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/UI-Venus-1.5-2B-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/UI-Venus-1.5-2B
- Repositorio de cuantizaciones K-Quants: https://huggingface.co/ggufvault/UI-Venus-1.5-2B-GGUF
- Organización ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
