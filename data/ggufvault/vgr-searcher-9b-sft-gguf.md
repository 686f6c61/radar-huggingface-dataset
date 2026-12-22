# ggufvault/VGR-Searcher-9B-SFT-GGUF

## Resumen

VGR-Searcher-9B-SFT-GGUF es la versión cuantizada en formato GGUF del modelo multimodal meituan-longcat/VGR-Searcher-9B-SFT, publicado por el usuario ggufvault. Se trata de un modelo de 9.410 millones de parámetros (8.953.803.264 en los metadatos del Hub) basado en la arquitectura Qwen3_5ForConditionalGeneration, que hereda de la línea Qwen3.5 y está orientado a tareas de búsqueda y razonamiento multimodal (image-text-to-text).

El modelo resuelve el problema de desplegar localmente un modelo de visión y lenguaje de casi 9.400 millones de parámetros sin necesidad de GPUs de centro de datos, ofreciendo cuantizaciones estáticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp. Es relevante porque permite ejecutar un modelo multimodal conversacional con capacidad de tool calling en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con licencia Apache 2.0.

El repositorio ocupa 22,0 GB e incluye los archivos GGUF junto con el proyector multimodal (mmproj) necesario para el procesamiento de imágenes y vídeo. La plantilla de chat es ChatML (Qwen / Thinking-Ready) copiada del modelo base, con soporte para etiquetas think y formato de herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, visión-lenguaje) |
| Parámetros totales | 9,41B (8.953.803.264 en metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en el repositorio i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para visión |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, una arquitectura transformer multimodal de la familia Qwen3.5 que procesa entradas de texto e imagen (y vídeo, según la plantilla de chat, que incluye tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`). El modelo base es meituan-longcat/VGR-Searcher-9B-SFT, un ajuste supervisado (SFT) del linaje Qwen/Qwen3.5-9B, orientado a tareas de búsqueda y razonamiento.

La cuantización se realizó mediante conversión estática K-Quant con llama.cpp (Q8_0, Q6_K, Q5_K_M, Q4_K_M). El corpus de calibración es bartowski_v6 (GGUFVault v6 Hybrid, combinando chat, tool calling, código y cadena de pensamiento), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj.
- Soporte de vídeo en la plantilla de chat (tokens de vídeo), aunque la información disponible no detalla su alcance.
- Soporte de tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el prompt de sistema.
- Modo de razonamiento con etiquetas think (plantilla "Thinking-Ready").
- Capacidad de búsqueda y razonamiento derivada de la línea VGR-Searcher.
- Multilingüismo: no disponible (los idiomas no están listados en la información proporcionada).

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas de pantalla, fotos de productos) gracias a su pipeline image-text-to-text y a la plantilla ChatML con soporte de visión.
- Asistente de búsqueda y recuperación de información: la línea VGR-Searcher está orientada a tareas de búsqueda, por lo que puede integrarse en flujos de consulta documental con imágenes y texto.
- Generación de código en producción: soporta tool calling con formato `<tool_call>`, lo que permite integrarlo en pipelines de CI/CD o agentes que invocan funciones externas.
- Despliegue local en estación de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en equipos con GPU de consumo mediante Ollama o LM Studio, sin depender de la nube.
- Análisis de documentos con imágenes: extracción de información de capturas, gráficos o diagramas combinada con razonamiento textual, usando el proyector mmproj.
- Agentes multi-paso: el modo thinking y el soporte de herramientas facilitan cadenas de razonamiento con invocación de funciones en tareas de automatización.
- Prototipado de aplicaciones de visión en local: útil para desarrolladores que necesitan validar flujos multimodal antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card referencia las figuras de benchmark de Qwen/Qwen3.5-9B (imagen `qwen3.5_small_size_score.png`) como referencia previa a la cuantización, pero no se incluyen valores numéricos en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 22,0 GB en total (incluyendo todas las cuantizaciones y el mmproj). Para un modelo de ~9,4B, las cuantizaciones Q4_K_M, Q5_K_M y Q6_K requieren aproximadamente entre 5 y 8 GB de VRAM, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, aunque el formato GGUF y las cuantizaciones K-Quant están diseñados para ejecución local.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VGR-Searcher-9B-SFT-GGUF | 9,41B | no disponible | apache-2.0 | GGUF (+ mmproj) | Cuantización de meituan-longcat/VGR-Searcher-9B-SFT |
| meituan-longcat/VGR-Searcher-9B-SFT | 9,41B | no disponible | apache-2.0 | safetensors (base) | Modelo base sin cuantizar |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible | Linaje upstream del modelo |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; debe asumirse el riesgo habitual de los modelos de lenguaje y validarse en producción.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del linaje Qwen3.5.
- La cuantización introduce pérdida de precisión respecto al modelo base; los benchmarks mostrados corresponden a Qwen3.5-9B pre-cuantización y no reflejan el rendimiento exacto de los GGUF.
- El repositorio incluye múltiples cuantizaciones y el mmproj; es necesario descargar el archivo mmproj correspondiente para el uso multimodal.
- La información sobre parámetros activos, contexto y benchmarks numéricos no está disponible y no debe inferirse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de benchmarks de Qwen3.5: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
