# ggufvault/Huihui-Qwen3.5-4B-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3.5-4B-abliterated-i1-GGUF es una cuantización en formato GGUF del modelo huihui-ai/Huihui-Qwen3.5-4B-abliterated, que a su vez deriva de Qwen/Qwen3.5-4B. Lo publica el usuario ggufvault bajo licencia Apache 2.0 y está pensado para inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base tiene 4.205.751.296 parámetros según los metadatos del Hub (4,54 B según la model card) y emplea la arquitectura Qwen3_5ForConditionalGeneration.

La variante "abliterated" de huihui-ai aplica una técnica de edición de pesos orientada a reducir los rechazos del modelo, de modo que responde a peticiones que el modelo original tendería a declinar. Esta reedición de ggufvault se centra en cuantizaciones no lineales IQ* con protección Q8_0 en tensores de salida y embeddings, calibradas con el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, código y razonamiento matemático).

Es relevante ahora porque permite ejecutar un modelo multimodal (image-text-to-text según las etiquetas) de ~4 B de parámetros en hardware de consumo, con plantilla ChatML lista para modo thinking y soporte de function calling. El repositorio acumula 785 descargas y 1 like desde su creación el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration |
| Parametros totales | 4.205.751.296 (metadatos Hub) / 4,54 B (model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (perfil i1-GGUF con iMatrix); los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en un repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 2,7 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, que en la plantilla Jinja embebida incluye marcadores de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de vídeo (`<|video_pad|>`), lo que confirma capacidad image-text-to-text. La etiqueta `qwen3_5` y la plantilla "Thinking-Ready" indican soporte de modo de razonamiento extendido, aunque la model card no detalla el mecanismo interno. El tamaño de 4,54 B parámetros corresponde a un modelo denso de la familia Qwen3.5 de tamaño pequeño.

La cuantización es de tipo i1-GGUF con protección de tensor en Q8_0 para salida y embeddings, calibrada con el corpus bartowski_v6 (composición: Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca), elegido para cubrir chat multi-turno, function calling, matemáticas y código. La variante abliterated proviene de huihui-ai y modifica los pesos del modelo original para reducir los mecanismos de rechazo; no se detallan datos de entrenamiento ni volúmenes de tokens en la información disponible.

## Capacidades

- Generación de texto conversacional con plantilla ChatML (Qwen / Thinking-Ready).
- Modo de razonamiento ("thinking") implicado en la etiqueta de plantilla "Thinking-Ready"; no se especifica la sintaxis exacta.
- Soporte de tool calling / function calling con formato `<tool_call>{"name": ..., "arguments": ...}</tool_call>`.
- Capacidad multimodal image-text-to-text, con marcadores de imagen y vídeo en la plantilla Jinja.
- Razonamiento matemático y generación de código (corpus de calibración orientado a CoT y Python).
- Respuestas menos filtradas que el modelo original gracias a la abliteración.
- Idiomas: no disponibles en la ficha.
- Compatible con endpoints y con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local de desarrollo: desplegado en LM Studio o llama.cpp sobre un portátil con GPU de consumo, permite consultas de código con formato ChatML y bajo consumo de VRAM (perfil IQ4_XS).
- Pipeline de generación de código en CI: integrado como servidor compatible con API de endpoints, el modelo puede generar snippets o documentación; su soporte de tool calling permite invocar linters o tests desde el propio flujo.
- Agente local con function calling: gracias a la plantilla de herramientas, puede encadenar llamadas a APIs locales (ficheros, bases de datos) en flujos multi-paso.
- Investigación sobre alineación y censura: la versión abliterated permite estudiar el comportamiento del modelo sin los mecanismos de rechazo del original en entornos de evaluación controlados.
- Despliegue en edge o sin conexión: con 2,7 GB de repo cabe en ordenadores de gama media y permite inferencia privada sin enviar datos a la nube.
- Prototipado multimodal: los marcadores de imagen del chat template permiten experimentar con entradas de imagen en pipelines experimentales, aunque la cuantización IQ4_XS puede degradar la rama visual.
- Generación de contenido creativo con menor tasa de rechazo, útil para guionización o tormenta de ideas en entornos donde el modelo base sería demasiado restrictivo.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de Qwen/Qwen3.5-4B (pre-cuantización), pero no transcribe cifras numéricas. No se han publicado resultados de benchmarks numéricos en la información disponible para esta cuantización ni para el modelo abliterated.

| Benchmark | Valor |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Otros | no disponible (solo figura enlazada del modelo base) |

## Requisitos de hardware

- VRAM estimada: alrededor de 2,3-2,8 GB para IQ4_XS (4,2 B parámetros a ~4,5 bits), con overhead adicional del contexto KV; no se especifica longitud de contexto para calcular el KV.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; tarjetas como RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 o A100/H100 son sobradas.
- Cabe en GPU de consumo: sí, en la mayoría de GPU con 4-6 GB o más; también puede ejecutarse en CPU con llama.cpp dado el tamaño.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-4B-abliterated-i1-GGUF | 4,54 B | no disponible | no publicado | apache-2.0 | Hugging Face (GGUF) |
| ggufvault/Huihui-Qwen3.5-4B-abliterated-GGUF (K-quants estándar) | 4,54 B | no disponible | no publicado | apache-2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen3.5-4B-abliterated (pesos originales) | 4,54 B | no disponible | no publicado | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4,54 B | no disponible | figura sin cifras | Apache 2.0 (según repo) | Hugging Face |

La ventaja de esta versión frente a los pesos originales es la cuantización IQ4_XS con iMatrix y protección Q8_0, que reduce el tamaño a 2,7 GB; los K-quants están en un repositorio hermano. No hay datos objetivos de rendimiento comparado disponibles.

## Limitaciones y advertencias

- La abliteración reduce los rechazos, lo que implica mayor riesgo de generar contenido sensible o inapropiado; no se recomienda en aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación estándar en modelos de ~4 B; no hay benchmarks que cuantifiquen la degradación tras la abliteración.
- La cuantización IQ4_XS puede degradar tareas multimodales (la rama visual es más sensible a la cuantización); no hay datos de evaluación de visión.
- No se dispone de información sobre idiomas soportados; el modelo base Qwen suele ser multilingüe, pero no se confirma aquí.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones abliterated no están auditadas por el autor original.
- La plantilla ChatML y los tokens EOS (`<|im_end|>`) deben respetarse para evitar respuestas truncadas; la plantilla Jinja tiene 7.756 caracteres y requiere `--jinja` en llama.cpp.
- No se documenta la longitud de contexto, lo que dificulta dimensionar el KV cache en producción.

## Enlaces

- Repositorio: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Repo hermano de K-quants: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-abliterated-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
