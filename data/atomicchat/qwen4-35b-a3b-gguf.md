# AtomicChat/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por Qwen (Alibaba). Con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, está diseñado para ofrecer un rendimiento cercano a modelos densos de mayor tamaño con un coste computacional de inferencia mucho menor. El modelo acepta entradas de imagen y texto (pipeline image-text-to-text) y está orientado a conversación, razonamiento y tareas agénticas.

AtomicChat publica esta versión cuantizada en formato GGUF, optimizada para llama.cpp y con tablas de búsqueda n-gram (PLE) integradas en un único archivo. La release del 15 de diciembre de 2026 elimina la cabeza de predicción multi-token (MTP) especulativa para reducir el tamaño de descarga y, según el autor, mantiene una fidelidad al modelo BF16 comparable o superior a cuantizaciones de otros autores del mismo tamaño. La licencia Apache 2.0 facilita el uso comercial y la integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, transformer; no se detalla el número de capas ni el ratio de atención |
| Parametros totales | 55.518.065.792 según metadatos del Hub (el nombre del modelo indica 35B-A3B; el dato del Hub es el disponible) |
| Parametros activos | Aproximadamente 3.000 millones según la nomenclatura A3B (no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1, IQ2, IQ3, Q4, Q5, Q6 (builds NoMTP); builds anteriores con MTP también disponibles; además release MLX 4-bit y variante Uncensored |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); también MLX 4-bit en repo separado |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna (número de capas, configuración de expertos, mecanismo de atención) ni sobre el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). La información disponible confirma que se trata de un modelo MoE multimodal con capacidad de procesamiento de imagen y texto, y que el modelo base es Qwen/Qwen4-35B-A3B. Los builds anteriores incluían una cabeza de predicción multi-token (MTP) para decodificación especulativa; los builds NoMTP del 15 de diciembre de 2026 la omiten y en su lugar integran una tabla de búsqueda n-gram (PLE) en un único archivo GGUF. El autor reporta que estos builds NoMTP obtienen un KLD medio inferior al modelo BF16 en 87 ventanas de texto multilingüe en comparación con cuantizaciones de referencia ligeramente más grandes de otros autores.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento y tareas de conocimiento general (capacidades inferidas por la categoría del modelo; no se detallan benchmarks).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades agénticas y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Capacidades multilingües: el autor menciona pruebas en 87 ventanas de texto multilingüe, lo que sugiere soporte multilingüe, aunque no se especifican los idiomas.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Compatible con endpoints (tag endpoints_compatible) y con el backend de llama.cpp que reconoce el pre-tokenizador `qwen4`.

## Casos de uso

- Asistente conversacional local con entrada de imagen: el modelo puede recibir una imagen y texto en el mismo turno, lo que permite construir asistentes de escritorio o aplicaciones de chat que describan, analicen o respondan preguntas sobre capturas, fotos o diagramas sin depender de APIs externas.
- Generación de código asistida en IDE: con un GGUF Q4 o Q5 de 35-42 GB, puede ejecutarse en estaciones de trabajo con GPU de 48 GB o en configuraciones con offload parcial, ofreciendo autocompletado y explicación de código en entornos con requisitos de privacidad.
- Procesamiento de documentos con imágenes: extracción de información de facturas, formularios o capturas de pantalla combinando OCR implícito con razonamiento textual, aprovechando la ventana de contexto (longitud no confirmada).
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad de mantener el hilo de la conversación; la licencia Apache 2.0 permite desplegarlo en producción comercial sin restricciones de uso.
- Análisis de imágenes en pipelines de control de calidad: clasificación y descripción de imágenes industriales o de producto en entornos locales donde no se puede enviar datos a servicios en la nube.
- Investigación en cuantización y evaluación de fidelidad: los ocho builds NoMTP con distintos niveles de cuantización (de IQ1 a Q6) permiten estudiar el compromiso entre tamaño, KLD y calidad de generación en un mismo modelo base.
- Despliegue en Apple Silicon: la release MLX 4-bit y el backend b13171 de Atomic Chat 2.6.15 permiten ejecutar el modelo en Macs con memoria unificada, útil para desarrolladores que trabajan en local sin GPU dedicada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento disponible es la fidelidad de cuantización medida como KLD medio respecto al modelo BF16 en 87 ventanas de texto multilingüe:

| Build | Tamano (GB) | KLD medio ↓ | Referencia emparejada | Δ KLD |
|---|---:|---:|---|---:|
| AD-IQ1-NoMTP | 20,355 | 0,216158 | KarLexAI KLX-IQ1_M | -4,66 % |
| AD-IQ2-NoMTP | 23,307 | 0,149704 | unbloat-ai UB-IQ2_XXS | -1,88 % |
| AD-25.49GB-NoMTP | 25,493 | 0,120067 | Unsloth UD-IQ2_S | -25,78 % |
| AD-27.64GB-NoMTP | 27,639 | 0,103276 | Unsloth UD-Q2_K_XL | -10,71 % |
| AD-IQ3-NoMTP | 30,832 | 0,064084 | Xylolabs Q3_K_M | -3,90 % |
| AD-Q4-NoMTP | 35,148 | 0,041574 | Xylolabs Q4_K_M | -2,27 % |
| AD-Q5-NoMTP | 42,365 | 0,030941 | Xylolabs Q5_K_M | -0,29 % |
| AD-Q6-NoMTP | 48,949 | 0,026685 | ggml-org Q8_0 | -2,84 % |

El autor indica que probó 45 GGUFs de 16 autores distintos y que, en cada uno de los ocho tamaños de descarga, ningún archivo externo de igual o menor tamaño obtuvo un KLD medio inferior. No se han publicado resultados de benchmarks de capacidades (razonamiento, código, matemáticas, visión) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del build. Los archivos van de 20,355 GB (IQ1) a 48,949 GB (Q6). El autor advierte que el tamaño del archivo no predice el pico de RAM, por lo que conviene reservar margen adicional para el contexto y los buffers de llama.cpp.
- GPU recomendadas: el autor validó los ocho builds en Linux con una H100 (80 GB) usando llama.cpp commit 88405c1; también probó offload parcial a GPU. Para builds Q4-Q6 se recomienda una GPU de 48-80 GB (A6000, A100 80 GB, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: los builds IQ1 (20,4 GB) e IQ2 (23,3 GB) pueden caber en GPUs de 24 GB (RTX 3090, RTX 4090) con offload parcial o contexto reducido; los builds de 25-35 GB requieren GPUs de 32-48 GB o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-server) con un build reciente que reconozca el pre-tokenizador `qwen4`; Atomic Chat 2.6.15 para Apple Silicon con backend b13171; release MLX 4-bit para macOS. El backend b12722 falla al cargar el vocabulario según el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Ejemplo de despliegue del autor: `llama-server -m Qwen4-35B-A3B-AD-IQ3-NoMTP.gguf --jinja -c 4096 -np 1 --host 127.0.0.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (AtomicChat GGUF) | 55,5 B totales (metadatos Hub), ~3 B activos | No disponible | GGUF, MLX 4-bit | Apache 2.0 | Multimodal, builds de 20,4 a 48,9 GB, KLD medido frente a BF16 |
| Cuantizaciones de referencia citadas por el autor (KarLexAI, unbloat-ai, Unsloth, Xylolabs, ggml-org) | Mismo modelo base | No disponible | GGUF | Apache 2.0 (heredada) | El autor reporta KLD medio superior en todos los pares de tamaño comparable |
| Qwen4-35B-A3B Uncensored (AtomicChat) | Mismo modelo base | No disponible | GGUF | Apache 2.0 | Variante sin censura, también disponible vía API en aimlapi.com |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de otras familias (Llama, Mistral, Gemma, etc.) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones de idioma; estos aspectos deben evaluarse empíricamente antes de usar el modelo en producción.
- La longitud de contexto no está confirmada; el ejemplo de despliegue usa `-c 4096`, pero no se especifica el máximo soportado.
- Los idiomas soportados no están listados; el autor solo menciona pruebas en ventanas de texto multilingüe sin detallar cuáles.
- El build IQ1 (20,4 GB) está etiquetado por el autor como opción de investigación ("IQ1 is a research option"), no recomendado para producción.
- El tamaño del archivo no predice el pico de RAM; hay que dimensionar la memoria en función del contexto y del offload.
- Los builds NoMTP omiten la cabeza de predicción multi-token especulativa; para decodificación especulativa integrada hay que usar las releases anteriores con MTP.
- El backend b12722 de llama.cpp falla al cargar el vocabulario; se requiere un build reciente que reconozca el pre-tokenizador `qwen4` (por ejemplo, commit 88405c1 o b13171 en macOS).
- Las pruebas en macOS se realizaron con modelos sintéticos reducidos, no con el modelo completo; la validación completa solo se reporta en Linux con H100.
- La discrepancia entre el nombre del modelo (35B-A3B) y los metadatos del Hub (55,5 B de parámetros totales) debe verificarse antes de planificar recursos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen/Qwen4-35B-A3B por si existen condiciones adicionales no reflejadas en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-MLX-AD-4bit
- Variante Uncensored GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Colección Qwen4 de AtomicChat: https://huggingface.co/collections/AtomicChat/qwen-4-35b-a3b-6b1266868eebb7a64cd95391
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Sitio de Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API de la variante Uncensored: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Commit de llama.cpp validado: https://github.com/ggml-org/llama.cpp/commit/88405c1afe4557e6e90e078650d94d61a3a568aa
- Resultados de fidelidad (JSON): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF/blob/main/benchmarks/neutral-nomtp-20261215/results.json
