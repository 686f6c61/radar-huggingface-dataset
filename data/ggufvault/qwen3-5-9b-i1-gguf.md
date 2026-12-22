# ggufvault/Qwen3.5-9B-i1-GGUF

## Resumen

`ggufvault/Qwen3.5-9B-i1-GGUF` es una recopilación de cuantizaciones GGUF del modelo Qwen3.5-9B, publicada por el usuario ggufvault y construida con llama.cpp. No es un modelo entrenado desde cero: es una reedición cuantizada del checkpoint oficial `Qwen/Qwen3.5-9B` de Alibaba (Qwen), orientada a despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La particularidad de esta edición es el uso de cuantización ponderada por matriz de importancia (imatrix) con protección selectiva de tensores, en lugar de los K-quants estáticos habituales.

El modelo base pertenece a la familia Qwen3.5, con 9.650 millones de parámetros según la model card (9.197.093.888 en los metadatos del Hub) y arquitectura `Qwen3_5ForConditionalGeneration`. La etiqueta `image-text-to-text` y la plantilla Jinja embebida, que contempla `image_pad` y `video_pad`, indican que el checkpoint base es multimodal (texto e imagen), aunque esta reedición se publica bajo el pipeline `text-generation`. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia ahora es práctica: ofrece una vía reproducible para ejecutar un modelo de 9B con plantilla de chat ChatML, soporte de tool calling y modo de razonamiento en hardware de consumo, con el archivo `imatrix.dat` publicado en el propio repositorio para auditar el proceso de calibración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer; multimodal en el modelo base) |
| Parametros totales | 9,65B (model card) / 9.197.093.888 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (imatrix); los K-quants Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en el repo hermano `ggufvault/Qwen3.5-9B-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 13,0 GB con varios ficheros) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `Qwen3_5ForConditionalGeneration`, una familia transformer con plantilla de chat ChatML y modo de razonamiento ("Thinking-Ready", según la model card). La plantilla Jinja2 embebida en el GGUF gestiona contenido multimodal con marcadores `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>` y `<|video_pad|>`, además de bloques `<tools>` para definiciones de herramientas y `<tool_call>` para invocaciones. Los tokens de parada son `<|im_end|>` y `<|im_start|>`. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

El proceso de cuantización sí está documentado. Se emplea cuantización ponderada por matriz de importancia (`imatrix`) con bloqueo de tensores bajo la etiqueta `sota_protect`. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, código y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración son `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens. El fichero `imatrix.dat` se publica en el repositorio. La plantilla de chat embebida tiene 7.756 caracteres y se copió de `Qwen/Qwen3.5-9B`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento (thinking), según la etiqueta "Thinking-Ready" de la plantilla.
- Soporte de tool calling / function calling mediante bloques `<tools>` y `<tool_call>` en la plantilla.
- Capacidad multimodal heredada del modelo base: la plantilla contempla imágenes y vídeo, aunque el pipeline declarado es `text-generation`.
- Capacidades multilingües: no disponible en la información proporcionada.
- Razonamiento matemático y generación de código: el corpus de calibración incluye GSM8K y Python, lo que indica que el modelo base está orientado a estas tareas, pero no hay resultados propios del cuantizado.
- Compatibilidad con endpoints y con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local de desarrollo en estación de trabajo: con cuantización IQ4_XS o IQ4_NL, el modelo cabe en GPUs de consumo de 8-12 GB y permite autocompletado, explicación de código y refactorizaciones sin salida a la nube.
- Agente con tool calling en pipelines internos: la plantilla ChatML con bloques `<tools>` permite exponer funciones (consulta a bases de datos, ejecución de scripts) y parsear respuestas `<tool_call>` de forma estructurada.
- Chatbot de atención al cliente autoalojado: el formato ChatML con tokens de parada `<|im_end|>` y `<|im_start|>` simplifica la integración en backends tipo vLLM u Ollama; la licencia Apache 2.0 elimina fricción comercial.
- Análisis de documentos con imágenes: aunque el pipeline declarado es texto, la plantilla del modelo base admite imágenes, por lo que puede usarse para extracción de información de capturas o escaneos si el runtime soporta la ruta multimodal.
- Evaluación de cuantizaciones en investigación: al publicar `imatrix.dat` y los parámetros de calibración, el repositorio sirve para reproducir y comparar el impacto de IQ4_NL frente a IQ4_XS en tareas de código y matemáticas.
- Despliegue en portátiles con LM Studio o Jan: los ficheros GGUF con plantilla embebida permiten cargar el modelo sin configuración manual de chat template, útil para demos y prototipos.
- Razonamiento paso a paso en entornos sin conectividad: el modo thinking y el tamaño de 9B lo hacen viable en máquinas con 16 GB de RAM y GPU integrada o dedicada de gama media.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks copiada de `Qwen/Qwen3.5-9B` (figura `qwen3.5_small_size_score.png`), pero no se proporcionan cifras numéricas en el texto. No se han publicado resultados de benchmarks en la información disponible para esta cuantización concreta.

## Requisitos de hardware

- VRAM estimada: con IQ4_NL o IQ4_XS, aproximadamente 5-6 GB de pesos para 9,65B parámetros, más overhead de contexto (KV cache) que depende de la longitud de contexto no especificada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 si se sirve con vLLM en producción.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con cuantización IQ4_XS y contexto moderado; 12 GB o más ofrece margen.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo declara compatibilidad con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-i1-GGUF | 9,65B | no disponible | apache-2.0 | GGUF (IQ4_NL, IQ4_XS) | Cuantización imatrix con `sota_protect` |
| ggufvault/Qwen3.5-9B-GGUF | 9,65B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estáticos del mismo base |
| Qwen/Qwen3.5-9B | 9,65B | no disponible | apache-2.0 | safetensors (presumible) | Checkpoint oficial sin cuantizar |
| Qwen/Qwen3.5-9B-Base | no disponible | no disponible | apache-2.0 | no disponible | Modelo base previo al ajuste conversacional |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits (IQ4_NL, IQ4_XS) introduce pérdida de precisión frente al checkpoint original; el impacto exacto no está cuantificado en la model card.
- No hay resultados de benchmarks propios de esta cuantización, solo la figura heredada del modelo base.
- La longitud de contexto no está especificada; planificar despliegues con contexto largo requiere consultar la model card de `Qwen/Qwen3.5-9B`.
- Los idiomas soportados no están documentados en esta ficha; el modelo base es de Qwen, pero no se confirma cobertura multilingüe.
- Aunque la plantilla contempla imágenes y vídeo, el pipeline declarado es `text-generation`; el soporte multimodal efectivo depende del runtime y no está verificado aquí.
- Riesgo de alucinación: inherente a modelos de 9B; no hay evaluación publicada para esta variante.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base por si hubiera condiciones adicionales no reflejadas en esta ficha.
- El repositorio tiene 13,0 GB y contiene varios ficheros; verificar el fichero concreto antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base previo: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repo hermano con K-quants: https://huggingface.co/ggufvault/Qwen3.5-9B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero de calibración: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de benchmarks del modelo base: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
