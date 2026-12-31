# ggufvault/OmniCoder-9B-i1-GGUF

## Resumen

OmniCoder-9B i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal Tesslate/OmniCoder-9B, publicada por ggufvault con el metodo de cuantizacion iMatrix (perfiles IQ4_NL, IQ4_XS e IQ3_M). El modelo original es un fine-tuning con SFT (supervised fine-tuning) sobre Qwen/Qwen3.5-9B, orientado a generacion de codigo, flujos de agente y entrada image-text-to-text. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con 8.953.803.264 parametros segun los metadatos del Hub (la model card indica 9.41B).

La relevancia de esta publicacion es practica: permite ejecutar localmente un modelo de casi 9B con capacidades de vision y codigo en llama.cpp, Ollama, LM Studio, Jan u Open WebUI, usando cuantizaciones de 4 y 3 bits calibradas con un corpus mixto de chat, tool calling, matematicas y codigo. El repositorio incluye tambien el fichero `mmproj` para el proyector de vision, necesario para el pipeline image-text-to-text.

Frente a otras distribuciones del mismo modelo base, este repo se distingue por usar cuantizacion iMatrix con proteccion de tensores (`sota_protect`) y por mantener la plantilla de chat ChatML compartida, lista para `--jinja`. La licencia es Apache 2.0, lo que facilita su integracion en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 8.953.803.264 (metadatos Hub); 9.41B segun model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix, perfil `sota_protect`); Q8_0, Q6_K, Q5_K_M y Q4_K_M en ggufvault/OmniCoder-9B-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5 y se sirve como `Qwen3_5ForConditionalGeneration`, lo que indica un modelo de lenguaje causal con modulos multimodales: tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>` para imagenes, y `<|vision_start|>`, `<|video_pad|>`, `<|vision_end|>` para video, segun la plantilla Jinja embebida. No se dispone de informacion publicada sobre dimensiones de capas, numero de cabezas, tipo de atencion ni si se emplea decodificacion especulativa.

Tesslate/OmniCoder-9B se presenta como un SFT sobre el base Qwen3.5, sin detalle de numero de tokens de entrenamiento ni de composicion del dataset. La cuantizacion iMatrix de ggufvault usa como corpus de calibracion `bartowski_v6`, una mezcla de `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). No se menciona el uso de RLHF ni de DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y tokens EOS `<|im_start|>` / `<|im_end|>`.
- Capacidad multimodal image-text-to-text: procesa imagenes mediante tokens `image_pad` y el fichero `mmproj`; la plantilla tambien contempla `video_pad`.
- Soporte de tool calling / function calling con bloque `<tool_call>{"name": ..., "arguments": {...}}</tool_call>` y seccion `# Tools` en el mensaje de sistema.
- Flujos de agente: el nombre del modelo y los tags (`agent`, `code`) apuntan a este uso, aunque no se detallan benchmarks de agentes.
- Generacion de codigo, reforzada por el dataset de calibracion de instrucciones Python y por la etiqueta `code`.
- Razonamiento matematico: calibrado con GSM8K y con benchmarks AIME 2025 reportados en el modelo base.
- Plantilla "thinking-ready" segun la model card (etiquetas think); no se detalla si el modo thinking esta activado por defecto.
- Multilingue: solo ingles (`en`).

## Casos de uso

- Asistente de programacion local en el IDE: el modelo genera codigo en Python y otros lenguajes y puede integrarse en un plugin que llame a llama.cpp u Ollama en la maquina del desarrollador, evitando enviar codigo propietario a servicios externos y con licencia Apache 2.0 compatible con redistribucion.
- Agente de automatizacion con tool calling: la plantilla admite definir herramientas en el mensaje de sistema y emitir bloque de llamada a funcion, por lo que ofrece la base para pipelines de agentes que consulten APIs o ejecuten comandos paso a paso.
- Reviso de capturas y diagramas de arquitectura: al ser image-text-to-text con proyector `mmproj`, puede analizar imagenes de errores, esquemas o UI y responder con texto o con sugerencias de codigo.
- Atencion tecnica interna sobre documentacion: con respuestas en ingles y ventana de contexto no especificada, encaja en bots que resuelvan dudas sobre bases de codigo y manuales cargados por RAG.
- Prototipado de math solving y ejercicios guiados: el modelo base reporta resultados en AIME 2025 y esta calibrado con GSM8K, util para demos de razonamiento paso a paso en local.
- Evaluacion comparativa y research: el repo publica cuantizaciones agresivas (IQ3_M) que permiten medir la degradacion de calidad frente a pesos completos en una misma maquina de consumo, algo relevante para investigar el efecto de la cuantizacion en tareas de codigo.
- Despliegue offline en estaciones de trabajo sin GPU dedicada: el formato GGUF y las cuantizaciones de 4 y 3 bits permiten ejecutar el modelo en CPU con llama.cpp para tareas de asistencia puntual.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al modelo base Tesslate/OmniCoder-9B, no a estas cuantizaciones concretas.

| Benchmark | Resultado |
|---|---|
| AIME 2025 (pass@5) | 90 |
| AIME 2025 (pass@1) | 83.8 |
| AIME 2025 (pass@3) | 86.4 |
| AIME 2025 (pass rate) | 28.1 |

No se han publicado resultados de benchmarks para las cuantizaciones IQ4_NL, IQ4_XS ni IQ3_M de este repositorio, ni tablas comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 18,4 GB, pero una sola cuantizacion IQ4_XS o IQ4_NL de un modelo de 9B suele situarse en torno a 5-6 GB de pesos, y IQ3_M alrededor de 4-5 GB; a esto hay que sumar el mmproj y la cache KV.
- GPU recomendadas: RTX 4090, RTX 3090 o A100/H100 para ejecucion holgada con contexto largo; RTX 4070 o superiores con 12 GB van sobradas para las variantes de 4 bits.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones IQ4 y en tarjetas de 6 GB con IQ3_M, siempre que el contexto no sea muy grande.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI segun la model card; el repo incluye mmproj para vision. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo API del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/OmniCoder-9B-i1-GGUF | 8,95B | no disponible | apache-2.0 | GGUF iMatrix | Este repo; cuantizaciones IQ4/IQ3 |
| ggufvault/OmniCoder-9B-GGUF | mismos | no disponible | apache-2.0 | GGUF estandar | Mismo base, Q4_K_M / Q5_K_M / Q6_K / Q8_0 |
| Tesslate/OmniCoder-9B | 8,95B | no disponible | apache-2.0 | Transformers | Modelo base sin cuantizar, referencia de calidad |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible en la informacion | Hugging Face | Linea ascendente, sin el SFT de OmniCoder |

## Limitaciones y advertencias

- Idioma: los metadatos solo listan ingles (`en`); el rendimiento fuera del ingles no esta garantizado.
- Longitud de contexto no documentada: no hay datos para dimensionar conversaciones largas o RAG con muchos fragmentos.
- Alucinacion: el modelo es un SFT sobre Qwen3.5, con probabilidad de inventar APIs, librerias o citas en codigo; requiere verificacion en produccion.
- Cuantizacion IQ3_M con degradacion documentada solo en cuanto a perfil, no a metricas; los resultados AIME reportados son del base sin cuantizar y no deben extrapolarse.
- No hay benchmarks propios de la cuantizacion, ni de tool calling, ni de vision, por lo que la calidad en esas tareas queda sin confirmar.
- Sesgos: no hay informacion sobre analisis de sesgos del base ni del SFT; hereda los del entrenamiento de Qwen3.5.
- Licencia Apache 2.0 permitida para uso comercial; conviene revisar los datos de calibracion de terceros (OpenHermes 2.5, GSM8K) para obligaciones adicionales, que la model card no detalla.
- El repo ocupa 18,4 GB en total; descargar solo la cuantizacion que se vaya a usar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/OmniCoder-9B-i1-GGUF
- Modelo base: https://huggingface.co/Tesslate/OmniCoder-9B
- Linea ascendente: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones estandar: https://huggingface.co/ggufvault/OmniCoder-9B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
