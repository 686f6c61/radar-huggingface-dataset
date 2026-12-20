# ggufvault/Affine-I-9B-i1-GGUF

## Resumen

Affine-I-9B-i1-GGUF es una cuantización en formato GGUF del modelo Affine-I-9B, publicada por el usuario ggufvault. Se trata de una versión optimizada para inferencia local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con cuantización de tipo IQ4_XS generada con el método de calibración iMatrix (corpus bartowski_v6). El modelo base es affine-sn120/Affine-I-9B, cuya línea de ascendencia se remonta a XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, lo que sitúa al modelo en la familia arquitectónica Qwen3_5ForConditionalGeneration.

El modelo cuenta con 9.410 millones de parámetros (8.953.803.264 según los metadatos del Hub) y está orientado a tareas de agente, generación de código, razonamiento y contexto largo, además de soportar entrada de imagen y texto según las etiquetas declaradas (image-text-to-text). La licencia es MIT, lo que facilita su uso comercial y su integración en productos y pipelines.

Su relevancia actual radica en que ofrece una alternativa cuantizada de bajo peso (el repositorio ocupa 6,1 GB) para desplegar un modelo de casi 9B parámetros con capacidades de razonamiento y tool calling en hardware de consumo, manteniendo la plantilla de chat ChatML con soporte para modo thinking. Aunque el modelo tiene pocas descargas y likes en el momento de la consulta, su linaje (distilado de Qwen 9B con mejoras en benchmarks de código y agentes) lo hace interesante para evaluación local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer) |
| Parámetros totales | 9,41B (8.953.803.264 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (iMatrix); existen también Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio ggufvault/Affine-I-9B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer decoder-only con soporte para entradas multimodales (imagen y texto, según la plantilla Jinja que incluye tokens de visión, audio y vídeo). El modelo Affine-I-9B deriva de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, que a su vez es un destilado de Qwen3.5-9B con ajuste supervisado (SFT) orientado a código, agentes y razonamiento.

La cuantización IQ4_XS se ha generado con el método iMatrix de llama.cpp, usando un corpus de calibración híbrido denominado bartowski_v6 que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este corpus estratifica conversaciones multi-turno, tool calling, razonamiento matemático con cadena de pensamiento y fragmentos de código. La cuantización protege los tensores de salida y de embedding con Q8_0 y aplica cuantización no lineal compacta IQ* al resto. La plantilla de chat es ChatML (Qwen / Thinking-Ready), con tokens de parada `<|im_end|>` y `<|im_start|>`, y valores por defecto de muestreo temperature=0.6, top_p=0.95 y top_k=20.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla ChatML y modo thinking listo para usar.
- Razonamiento y cadena de pensamiento (etiquetas think) heredado del ajuste de MiMo-V2.6.
- Generación de código y tareas de ingeniería de software (SWE Verified, SWE Pro, MiMo Code).
- Soporte de tool calling / function calling mediante formato `<tool_call>` con argumentos en JSON.
- Capacidades de agente y razonamiento multi-paso, orientadas a Terminal Bench, Toolathlon, AutomationBench y JobBench.
- Entrada multimodal imagen-texto (tokens de visión y vídeo en la plantilla Jinja), así como audio según los tokens `mimo_audio` presentes en la plantilla.
- Capacidades ciberseguridad (MiMo Cyber) y automatización de oficina (OfficeQA).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o terminales mediante llama.cpp u Ollama para autocompletar y refactorizar código, aprovechando su entrenamiento en SWE Verified y SWE Pro y su soporte de tool calling.
- Agente de automatización de terminal: con Terminal Bench 2.1 y Toolathlon-Verified como referencia, puede ejecutar comandos y encadenar pasos en pipelines de CI/CD o scripts de administración de sistemas.
- Atención al cliente automatizada: la plantilla ChatML con tokens `<|im_start|>` y `<|im_end|>` permite gestionar conversaciones multi-turno; el modo thinking facilita respuestas razonadas antes de contestar.
- Automatización de oficina y procesamiento documental: con OfficeQA y AutomationBench como referencias, puede extraer y razonar sobre documentos y hojas de cálculo en flujos internos.
- Análisis multimodal básico: la plantilla admite tokens de imagen, vídeo y audio, por lo que puede recibir capturas o diagramas junto a texto para tareas de descripción o extracción de información.
- Evaluación de seguridad y ciberseguridad: con MiMo Cyber como referencia, puede usarse en entornos controlados para análisis de configuraciones y detección de riesgos en scripts.
- Despliegue en estaciones de trabajo sin GPU dedicada: el archivo IQ4_XS de 6,1 GB cabe en memoria RAM de un portátil moderno y se ejecuta con llama.cpp u Ollama en CPU.

## Benchmarks y rendimiento

Los datos proceden de la model card del modelo base (XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B) y son cifras previas a la cuantización:

| Dominio | Benchmark | Métrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---|
| Código | SWE Verified | avg@3 | 60,0 | 61,1 |
| Código | SWE Pro | avg@3 | 32,0 | 44,6 |
| Código | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Ciber | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

No se han publicado resultados de benchmarks específicos para la versión cuantizada IQ4_XS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo IQ4_XS ocupa aproximadamente 6,1 GB en disco; en ejecución con llama.cpp se requiere alrededor de 6-7 GB de VRAM/RAM para el modelo más el contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4080, RTX 4090, A100, H100. En GPUs con menos de 8 GB de VRAM habrá que reducir el contexto o hacer offload parcial a CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más de VRAM usando IQ4_XS; también en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio es compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Affine-I-9B-i1-GGUF (este) | 9,41B | no disponible | MIT | GGUF IQ4_XS | Cuantización iMatrix de Affine-I-9B |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | no disponible | Pesos originales | Modelo base del linaje, referencia de benchmarks |
| Qwen3.5-9B | ~9B | no disponible | no disponible | Pesos originales | Modelo original del que deriva el destilado |

No se dispone de datos de contexto ni de licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización IQ4_XS introduce pérdida de precisión respecto al modelo original en BF16/FP16; los benchmarks mostrados corresponden al modelo base sin cuantizar, no a esta versión.
- No se han publicado evaluaciones específicas de sesgo, alucinación o seguridad para esta cuantización.
- La longitud de contexto no está documentada en la información disponible, por lo que no puede garantizarse el soporte de contexto largo anunciado en las etiquetas.
- Los idiomas soportados no están documentados; no se garantiza un rendimiento multilingüe uniforme.
- El modelo está orientado a agentes y tool calling; en producción conviene validar el formato de las llamadas a herramientas y añadir salvaguardas ante acciones irreversibles.
- La licencia MIT permite uso comercial, pero el modelo base y su linaje pueden tener condiciones adicionales no reflejadas en esta ficha; conviene revisar las licencias de affine-sn120/Affine-I-9B y XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria de la calidad de la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Affine-I-9B-i1-GGUF
- Modelo base: https://huggingface.co/affine-sn120/Affine-I-9B
- Linaje upstream: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Cuantizaciones K-Quants alternativas: https://huggingface.co/ggufvault/Affine-I-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
