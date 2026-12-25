# ggufvault/VGR-Searcher-9B-i1-GGUF

## Resumen

VGR-Searcher-9B-i1-GGUF es la versión cuantizada en formato GGUF del modelo multimodal VGR-Searcher-9B, desarrollado por meituan-longcat y redistribuido por ggufvault. El repositorio ofrece ficheros IQ4_XS pensados para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con una plantilla de chat ChatML lista para tool calling y modo de razonamiento.

El modelo base pertenece a la arquitectura Qwen3_5ForConditionalGeneration y cuenta con 8.953.803.264 parámetros (el creador indica 9,41B). El pipeline declarado en el Hub es text-generation, aunque las etiquetas incluyen image-text-to-text y la plantilla Jinja contempla imágenes y vídeo.

Su relevancia radica en que permite desplegar un modelo de casi 9B orientado a búsqueda y recuperación (searcher) en hardware consumer, manteniendo licencia Apache 2.0 y compatibilidad con ecosistemas de inferencia local.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration |
| Parametros totales | 8.953.803.264 (9,41B indicados por el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (método imatrix i1); los k-quants estándar Q8_0, Q6_K, Q5_K_M y Q4_K_M están en el repo ggufvault/VGR-Searcher-9B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (quantized), con librería transformers declarada |

## Arquitectura y entrenamiento

La arquitectura base es Qwen3_5ForConditionalGeneration, un transformer de tipo decoder con capacidades de visión (soporte de tokens de imagen y vídeo en la plantilla de chat). El modelo base se denomina meituan-longcat/VGR-Searcher-9B y parece derivar de una versión SFT (meituan-longcat/VGR-Searcher-9B-SFT). No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La cuantización se realizó con llama.cpp mediante el método imatrix (perfil tensor-protected denominado kaggle_27b_q8), usando el corpus de calibración bartowski_v6 con una mezcla híbrida de chat, tool calling, código y chain-of-thought (Bartowski calibration_datav5, OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca). Se protegen los tensores de salida y embedding con Q8_0.

## Capacidades

- Generación de texto conversacional multi-turno.
- Soporte de tool / function calling mediante plantilla ChatML y etiqueta tool_call.
- Capacidades multimodales declaradas (image-text-to-text) en la plantilla Jinja, con tokens de imagen y vídeo.
- Modo de razonamiento (thinking-ready) soportado por la plantilla.
- Razonamiento matemático y código (el modelo está orientado a tareas de búsqueda y Q&A).
- No disponible información sobre idiomas soportados.

## Casos de uso

- Búsqueda aumentada en local: el modelo puede usarse como componente de un pipeline RAG ejecutado con llama.cpp u Ollama en un portátil o estación de trabajo, evitando enviar consultas a la nube.
- Atención al cliente con tool calling: integrar el chat template con function calling para consultar bases de datos o APIs internas desde el propio flujo conversacional.
- Análisis de documentos con imágenes: aprovechando la plantilla multimodal, procesar capturas o diagramas junto a texto en entornos de escritorio (Jan, Open WebUI).
- Prototipado de agentes multi-paso: usar el modo thinking y la salida en formato tool_call para construir agentes con razonamiento intermedio.
- Generación asistida de código con llamadas a herramientas: el corpus de calibración incluye ejemplos de código, lo que permite usar el modelo en tareas de consulta y autocompletado con tools.
- Despliegue en entornos sin GPU dedicada: al ser IQ4_XS, el modelo puede ejecutarse en CPU (llama.cpp) para pruebas o flujos offline.
- Asistente de soporte técnico embebido: alojar el modelo en LM Studio o Jan para consultas locales en equipos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 6,1 GB en total, por lo que la inferencia IQ4_XS se sitúa aproximadamente en 5-6 GB de peso.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100; también posible en GPUs de 8 GB con IQ4_XS si la ventana de contexto es moderada.
- Cabe en GPU consumer: sí, en GPUs con 8 GB o más de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también con librería transformers si se convierte a safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/VGR-Searcher-9B-i1-GGUF | ~8,95B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| ggufvault/VGR-Searcher-9B-GGUF (k-quants) | ~8,95B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| meituan-longcat/VGR-Searcher-9B (base) | ~8,95B | no disponible | Apache 2.0 | safetensors (presumible) | Hugging Face |
| meituan-longcat/VGR-Searcher-9B-SFT | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No hay información publicada sobre sesgos del modelo base.
- Riesgo de alucinación inherente a modelos generativos; la cuantización IQ4_XS puede introducir degradación adicional frente al modelo original.
- Los idiomas soportados no están documentados; no se garantiza calidad en castellano sin pruebas empíricas.
- No se especifica la longitud máxima de contexto; el uso multimodal de vídeo puede requerir ventanas muy amplias no confirmadas.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la cadena de licencias del modelo base (meituan-longcat) antes de producción.
- El repo declara pipeline text-generation pero incluye etiquetas image-text-to-text; conviene validar el soporte multimodal real en el entorno de despliegue (llama.cpp/Ollama pueden no soportar todas las entradas de imagen).

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/VGR-Searcher-9B-i1-GGUF
- Repo de cuantizaciones k-quants: https://huggingface.co/ggufvault/VGR-Searcher-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B
- Versión SFT: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- llama.cpp: https://github.com/ggml-org/llama.cpp
