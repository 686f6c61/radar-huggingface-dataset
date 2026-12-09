# haithem-rtibi/gemma-4-e4b-tunisian-lora

## Resumen

`gemma-4-e4b-tunisian-lora` es un adaptador LoRA de tipo QLoRA (r=8) desarrollado por haithem-rtibi sobre el modelo base `unsloth/gemma-4-e4b-it-unsloth-bnb-4bit`, una versión cuantizada a 4 bits de Gemma 4 E4B IT de Google. El adaptador está orientado a mejorar el comportamiento del modelo en árabe tunecino (derja), arabizi tunecino (árabe escrito en caracteres latinos con dígitos como 3, 7, 9) y en situaciones de code-switching técnico entre tunecino, francés e inglés. Resuelve un problema concreto: los LLM generalistas tienden a generar arabizi corrupto o a derivar hacia el dariya marroquí cuando se les pide hablar en tunecino.

El adaptador es extremadamente ligero: 84,9 MB en formato PEFT (21,2M parámetros) en GPU, y 34,9 MB en formato GGUF para despliegue en CPU. Preserva el modo de razonamiento híbrido nativo de Gemma 4 (etiquetas think). Se trata de un experimento personal de I+D publicado de forma abierta, no de un producto comercial, según declara el propio autor.

Por su tamaño reducido y su enfoque en una variante dialectal concreta, resulta relevante para desarrolladores que necesiten asistentes conversacionales o herramientas de procesamiento de lenguaje natural para el mercado tunecino sin disponer de infraestructura de GPU de gama alta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA r=8) sobre transformer Gemma 4 E4B IT |
| Parámetros totales | 21,2M (adaptador LoRA); modelo base no disponible en la información |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit bnb (GPU); Q4_K_M GGUF (CPU); LoRA en F16 GGUF |
| Idiomas soportados | aeb (árabe tunecino), ar (árabe estándar), en (inglés), fr (francés) |
| Licencia | gemma (términos de Google: https://ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors (PEFT), GGUF (adaptador y modelo base) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT (supervised fine-tuning) con QLoRA de rango 8 sobre el modelo base cuantizado a 4 bits. Utiliza las librerías Unsloth, TRL y Transformers. El adaptador resultante tiene 21,2M parámetros y ocupa 84,9 MB en formato PEFT (safetensors) y 34,9 MB en formato GGUF F16 para llama.cpp. El entrenamiento se realizó el 4 de mayo de 2026 según la model card.

La innovación principal no reside en la arquitectura sino en la preservación del modo de razonamiento híbrido de Gemma 4 (etiquetas think) durante el fine-tuning, de forma que el adaptador mantiene la capacidad de razonamiento paso a paso en prompts matemáticos y lógicos en arabizi tunecino. El autor reporta que el adaptador elimina el pseudo-arabizi roto y la deriva hacia el dariya marroquí que muestra el modelo base en modo zero-shot, sin necesidad de system prompt. No se detalla en la información disponible la composición exacta del dataset de entrenamiento ni el número de tokens utilizados.

## Capacidades

- Generación de texto conversacional en árabe tunecino (derja) y arabizi tunecino.
- Comprensión y generación de arabizi limpio sin corrupción de tokens (evita formas como "mteharriss" o "5ayefou" del modelo base).
- Code-switching entre tunecino, francés e inglés en contextos técnicos.
- Modo de razonamiento híbrido (thinking mode) preservado, con razonamiento paso a paso en prompts de matemáticas y lógica expresados en arabizi.
- Comprensión de árabe estándar (ar), inglés (en) y francés (fr) heredada del modelo base.
- Generación conversacional multi-turno (pipeline text-generation, conversational).
- No se documenta soporte explícito de tool calling, function calling ni capacidades de agente multi-paso en la información disponible.
- No se documenta soporte de visión ni audio en el adaptador.

## Casos de uso

- Atención al cliente en tunecino: el adaptador puede gestionar conversaciones multi-turno en derja y arabizi sin derivar al dariya marroquí, lo que lo hace adecuado para chatbots de soporte dirigidos a usuarios tunecinos que escriben en dialecto.
- Procesamiento de reseñas y redes sociales: normalización y comprensión de texto en arabizi (frecuente en comentarios y publicaciones tunecinas) para análisis de sentimiento o extracción de opiniones.
- Asistentes educativos bilingües: explicaciones de conceptos técnicos con code-switching tunecino-francés-inglés, útil en el sistema educativo tunecino donde el francés es habitual en materias científicas.
- Traducción y adaptación dialectal: conversión de contenido entre árabe estándar y tunecino, o entre arabizi y árabe tunecino en escritura árabe, para localización de contenidos.
- Razonamiento matemático en arabizi: gracias al modo thinking preservado, puede resolver problemas paso a paso cuando el usuario plantea el enunciado en arabizi, escenario habitual en tutorías informales.
- Despliegue en entornos sin GPU: con el adaptador GGUF de 34,9 MB sobre el modelo base Q4_K_M, puede ejecutarse en CPU con 7,53 GB de RAM y sin VRAM, adecuado para prototipos en portátiles o servidores modestos.
- Investigación lingüística sobre dialectos tunecinos: el adaptador sirve como herramienta de generación controlada de texto en derja y arabizi para creación de corpus o evaluación de modelos.

## Benchmarks y rendimiento

La model card incluye una comparativa de hardware y throughput entre GPU (Tesla T4) y CPU pura, así como una calibración empírica de temperatura y una comparación cualitativa. No se publican resultados en benchmarks estándar (MMLU, HumanEval, GSM8K).

| Perfil de despliegue | Hardware | Formato / motor | Memoria | Carga en frío | Velocidad media | Sobre coste LoRA |
|---|---|---|---|---|---|---|
| Modelo base (GPU) | NVIDIA Tesla T4 | Unsloth 4-bit (bnb) | ~11,0 GB VRAM | ~210 s | 20,94 tok/s | referencia |
| LoRA tunecino (GPU) | NVIDIA Tesla T4 | Unsloth 4-bit + PEFT 84,9 MB | 11,10 GB VRAM | 210,9 s | 19,58 tok/s | ~6,5% |
| Thinking mode (GPU) | NVIDIA Tesla T4 | Unsloth 4-bit (1024 tok) | 11,10 GB VRAM | 210,9 s | 20,22 tok/s | ~5,9% |
| Modelo base (solo CPU) | Intel Xeon (2 vCPU, 0 GPU) | Unsloth Q4_K_M GGUF (4,98 GB) | 7,50 GB RAM | 6,62 s | 1,99 tok/s | referencia |
| LoRA tunecino (solo CPU) | Intel Xeon (2 vCPU, 0 GPU) | Q4_K_M + LoRA GGUF 34,9 MB | 7,53 GB RAM | 4,90 s | 2,12 tok/s | ~0% |

Calibración de temperatura reportada por el autor:

| Temperatura | Calidad observada en derja tunecina | Veredicto |
|---|---|---|
| 0,4 | Coherente pero rígido y repetitivo | Demasiado conservador |
| 0,7 | Cadencia tunecina natural, alta fluidez | Recomendado |
| 1,0 | Alucinación léxica e idiomática | Demasiado ruidoso |

## Requisitos de hardware

- VRAM para inferencia en GPU: aproximadamente 11,1 GB con el modelo base en 4-bit bnb más el adaptador PEFT, medido en Tesla T4.
- RAM para inferencia en CPU: 7,53 GB con el modelo base Q4_K_M GGUF (4,98 GB) más el adaptador GGUF (34,9 MB), sin uso de GPU.
- GPU recomendadas: NVIDIA Tesla T4 (validada por el autor); por el perfil de memoria, cabría en GPUs consumer con 12 GB o más de VRAM, aunque no se han publicado pruebas en RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, en tarjetas con al menos 12 GB de VRAM según las mediciones en T4; el adaptador en sí ocupa menos de 100 MB.
- Opciones de despliegue: Unsloth con bnb 4-bit en GPU; llama.cpp con GGUF en CPU (`-ngl 0`); PEFT con Transformers y TRL. No se documenta despliegue con vLLM, TGI u Ollama.
- Latencia y throughput: 19,58 tok/s en T4 con el adaptador (20,94 tok/s el base); 2,12 tok/s en CPU de 2 vCPU con GGUF (1,99 tok/s el base). Carga en frío de ~210 s en T4 y ~4,9 s en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar que permitan una comparación cuantitativa con otros adaptadores o modelos. La model card solo compara el adaptador con su propio modelo base en pruebas cualitativas y de throughput.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-e4b-tunisian-lora | LoRA QLoRA sobre Gemma 4 E4B IT | 21,2M (adaptador) | no disponible | gemma | Hugging Face, 35 descargas |
| Gemma 4 E4B IT (base) | Transformer instruct | no disponible | no disponible | gemma | Hugging Face (unsloth) |
| Alternativas de adaptadores dialectales tunecinos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara explícitamente que es un experimento personal de I+D y no un producto comercial; no debe asumirse estabilidad de producción.
- Riesgo de alucinación léxica e idiomática con temperaturas altas; el autor recomienda 0,7 y advierte de degradación a 1,0.
- La licencia es la de Gemma (license: other, license_name: gemma), con términos de Google que imponen restricciones al uso comercial; es necesario revisar https://ai.google.dev/gemma/terms antes de cualquier despliegue comercial.
- El adaptador solo cubre cuatro idiomas (aeb, ar, en, fr); no se documenta comportamiento en otros idiomas ni en otras variantes dialectales.
- No se documenta la longitud de contexto soportada ni el dataset de entrenamiento, lo que limita la evaluación de sesgos y cobertura.
- El rendimiento en CPU es bajo (2,12 tok/s), adecuado solo para prototipos o uso no interactivo.
- No se documentan capacidades de tool calling, agentes o multimodalidad; no deben asumirse.
- Solo 35 descargas y 1 like en el momento de la ficha, lo que implica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/haithem-rtibi/gemma-4-e4b-tunisian-lora
- Repositorio GitHub (código, UI Gradio, suite de evaluación): https://github.com/haithem-rtibi/gemma-4-e4b-tunisian-lora
- Notebook Colab con GPU: https://colab.research.google.com/github/haithem-rtibi/gemma-4-e4b-tunisian-lora/blob/main/notebooks/gemma_4_e4b_tunisian_lora.ipynb
- Notebook Colab solo CPU (benchmark GGUF): https://colab.research.google.com/github/haithem-rtibi/gemma-4-e4b-tunisian-lora/blob/main/notebooks/gemma_4_e4b_tunisian_cpu_benchmark.ipynb
- Modelo base: https://huggingface.co/unsloth/gemma-4-e4b-it-unsloth-bnb-4bit
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
