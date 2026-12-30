# 3MPER0RR/Ornith1.5-9B-BF16-GGUF-Q8_0-Q4_K_M-3MPER0RR-abliterated-DeepSeek-V4.1-Flash

## Resumen
Ornith1.5-9B-BF16-GGUF-Q8_0-Q4_K_M-3MPER0RR-abliterated-DeepSeek-V4.1-Flash es un fine-tune de investigación del modelo Ornith 1.5 9B, publicado por el usuario 3MPER0RR. Sobre el checkpoint abliterado del autor, se aplicó un ajuste QLoRA de una época con datos destilados de DeepSeek V4 y DeepSeek V4.1 Flash, orientados a razonamiento general e instrucciones, además de programación competitiva y razonamiento algorítmico. El resultado se fusionó en los pesos base en BF16 y se distribuye también como archivos GGUF listos para inferencia local.

El modelo hereda la base de 9 mil millones de parámetros, con etiquetas que lo asocian a la arquitectura Qwen 3.5 y a una mezcla de atención completa, Gated DeltaNet y proyecciones MLP como objetivos del fine-tuning. El paquete incluye cuantizaciones BF16, Q8_0 y Q4_K_M, y un proyector de visión separado en formato GGUF, por lo que la variante multimodal puede emplearse con el pipeline image-text-to-text. La licencia declarada es Apache 2.0 y el idioma soportado se limita al inglés según los metadatos.

Su relevancia es acotada pero interesante para quien experimenta con modelos locales: combina un modelo pequeño con un proyector visual y cuantizaciones listas para consumidores, además de una propuesta explícita de eliminación de rechazos (abliteración) y de razonamiento de cadena de pensamiento. No obstante, el volumen de descargas es bajo y la información publicada es escasa, por lo que debe tratarse como un artefacto de investigación y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; etiquetas indican qwen3_5, con atención completa, Gated DeltaNet y proyecciones MLP mencionadas en el entrenamiento |
| Parametros totales | No disponible; el nombre indica "9B" pero no hay confirmación verificable |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; longitud máxima de secuencia usada en el ajuste: 4.096 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M en GGUF; BF16 en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) y GGUF (BF16, Q8_0, Q4_K_M); proyector de visión GGUF aparte |

Detalle de archivos GGUF publicados en la model card:

| Archivo | Cuantizacion | Tamano |
|---|---|---:|
| `Ornith1.5-9B-3MPER0RR-BF16.gguf` | BF16 | 16,690 GiB |
| `Ornith1.5-9B-3MPER0RR-Q4_K_M.gguf` | Q4_K_M | 5,291 GiB |
| `Ornith1.5-9B-3MPER0RR-Q8_0.gguf` | Q8_0 | 8,873 GiB |
| `mmproj-Ornith1.5-9B-BF16.gguf` | BF16 (proyector de visión) | 0,858 GiB |

El tamaño total del repositorio es de 52,9 GB.

## Arquitectura y entrenamiento
El modelo parte del checkpoint base `3MPER0RR/Ornith1.5-9B-3MPER0RR-abliterated`, a su vez derivado de Ornith 1.5 9B. La model card cita arquitectura Qwen 3.5 y una configuración de atención híbrida: atención completa, mecanismo Gated DeltaNet y proyecciones MLP. No se detallan capas, cabezas, vocabulario ni dimensiones internas. Existe además un proyector de visión en GGUF, aunque el detalle del componente visual no se especifica.

El ajuste supervisado se realizó con QLoRA de una sola época, rango 16, alpha 32, tasa de aprendizaje 1e-4 y batch efectivo de 8, con longitud máxima de secuencia de 4.096 tokens. Se usaron 13.721 muestras (13.035 de entrenamiento y 686 de validación) provenientes de dos sitios: DeepSeek-V4-Distill-8000x (razonamiento general) y DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill (programación competitiva). Los conjuntos destilan respectivamente de DeepSeek-V4-Flash y DeepSeek-V4.1-Flash-1017. El adaptador se fusionó en los pesos BF16 base, produciendo un checkpoint autónomo. No se informa de RLHF, DPO ni de técnicas como decodificación especulativa, attention linear o variantes de thinking mode, salvo las etiquetas de razonamiento y chain-of-thought.

## Capacidades
- Generación de texto conversacional en inglés con plantilla de chat compatible con Hugging Face.
- Razonamiento general y seguimiento de instrucciones a partir del conjunto DeepSeek-V4-Distill-8000x.
- Programación competitiva y resolución de problemas algorítmicos, con razonamiento de cadena de pensamiento por fines de ajuste.
- Capacidad multimodal declarada por las etiquetas image-text-to-text y el proyector de visión GGUF, aunque no se detallan tareas concretas ni se muestran ejemplos de uso.
- Fine-tuning orientado a comportamiento sin rechazos (abliterado), lo que modifica la política de negativa habitual del modelo base.
- Soporte de tool calling y agentes multi-paso: no confirmado en la model card.
- Idiomas: únicamente inglés en los metadatos.

## Casos de uso
- Investigación de seguridad y alineación: comparar el comportamiento del checkpoint abliterado frente a la versión original para evaluar cómo cambia la propensión a rechazar peticiones en tareas sensibles.
- Asistencia de programación competitiva en local: generar soluciones y explicaciones algorítmicas para problemas tipo Codeforces o CodeContests, aprovechando el entrenamiento con datos Nemotron de programación competitiva.
- Entorno de estudio de fine-tuning QLoRA: usar la configuración publicada (rango 16, alpha 32, 4.096 tokens) como plantilla replicable en equipos con una sola GPU.
- Despliegue con llama.cpp o Ollama: distribuir Q4_K_M (5,291 GiB) en estaciones de trabajo con GPU de consumo para prototipos de texto sin necesidad de infraestructura en nube.
- Pruebas de pipelines multimodales: emplear el proyector `mmproj` con clientes GGUF que lo admitan para experimentar con entradas de imagen junto al LLM.
- Evaluación comparativa de destilados: medir cuánto aporta el ajuste con DeepSeek V4 frente al Ornith 1.5 9B base en razonamiento, ejecutando pruebas controladas en inglés.
- Aprendizaje en investigación educativa: analizar la calidad de destilados sintéticos en un modelo de 9B y su efecto sobre el seguimiento de instrucciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- A partir de los tamaños de archivo GGUF publicados: BF16 de 16,690 GiB; Q8_0 de 8,873 GiB; Q4_K_M de 5,291 GiB. La model card advierte que el recuento de parámetros no está verificado, por lo que no deben extrapolarse tamaños de VRAM de ahí.
- VRAM mínima práctica estimada según formato: Q4_K_M requiere alrededor de 5,3 GiB solo de pesos, más overhead de contexto y KV cache; Q8_0, unos 8,9 GiB; BF16, unos 16,7 GiB. El proyector de visión añade 0,858 GiB.
- GPUs recomendadas: BF16 en A100/H100 o GPUs consumer con al menos 24 GiB (RTX 4090); Q8_0 y Q4_K_M caben en tarjetas de 8-12 GiB según el contexto.
- Despliegue: llama.cpp y clientes GGUF (por ejemplo, Ollama) para los archivos GGUF; Transformers con `dtype=torch.bfloat16` y `attn_implementation="sdpa"` para los safetensors. No se documenta compatibilidad con vLLM ni TGI; conviene validarla antes de asumirla.
- Latencia y throughput: no disponibles.
- El repositorio incluye además un yolov5n legaloide listo para `ollama create` en flujo interno, aunque esto último puede variar según el cliente elegido. No es un dato del modelo.

## Comparativa con modelos similares

| Aspecto | Ornith1.5-9B-3MPER0RR (este) | Ornith 1.5 9B original | Modelos ~9B tipo Qwen 2.5 7B / 14B |
|---|---|---|---|
| Parametros | 9B (nombre) | 9B | 7B / 14B |
| Contexto | no disponible (ajuste sobre 4.096) | no disponible | 32K+, segun familia |
| Entrenamiento | QLoRA con destilados DeepSeek V4 / V4.1 | datos del autor original | preentrenamiento masivo + post-training |
| Licencia | Apache 2.0 | no disponible | variable (Apache 2.0 en algunas versiones) |
| Distribucion | safetensors + BF16 / Q8_0 / Q4_K_M GGUF | safetensors | amplia gama de GGUF |
| Forro multimodal | proyector separado | no disponible | algunas variantes con visión |

Faltan datos verificables de Ornith 1.5 9B (contexto, benchmarks, licencia) y de la mayoría de modelos de 9B comparables dentro de la información disponible; la comparativa se limita a lo declarado en la model card y las etiquetas. Las alternativas con mejor documentación y comunidad incluyen otros checkpoints de 9B abiertos, pero sus parámetros y resultados no forman parte de la información aportada.

## Limitaciones y advertencias
- La abliteración elimina o reduce el comportamiento de rechazo en temas sensibles; es esperable un aumento de respuestas problemáticas o sesgadas y un respeto menor de las políticas de contenido. Úselo con precaución en entornos compartidos.
- Riesgo de alucinación en razonamiento y código: no se ofrecen evaluaciones de fiabilidad y el volumen de descargas es cumplido al minimizar datos de uso.
- El idioma esperado es solo inglés; el comportamiento en castellano no está garantizado ni evaluado.
- La longitud de contexto real no se declara; aunque el entrenamiento usó 4.096 tokens, no debe asumirse una ventana mayor sin pruebas.
- Aviso de investigación: el autor incluye un `Disclaimer.md` y los resultados deben validarse antes de llevarse a producción.
- Licencia Apache 2.0 declarada; verifique las licencias de los datasets (MIT, CC-BY-SA-4.0, Apache 2.0) si redistribuye derivados o los usa comercialmente.
- La composición del dataset incluye material derivado de varias cadenas de destilación; la trazabilidad completa no está auditada en la información disponible.

## Enlaces
- Página del modelo en Hugging Face: https://huggingface.co/3MPER0RR/Ornith1.5-9B-BF16-GGUF-Q8_0-Q4_K_M-3MPER0RR-abliterated-DeepSeek-V4.1-Flash
- Modelo base en Hugging Face: https://huggingface.co/3MPER0RR/Ornith1.5-9B-3MPER0RR-abliterated
- Ornith 1.5 9B original: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset DeepSeek-V4-Distill-8000x: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Dataset DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill: https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- Fuente original de prompts GLM-5.1-Reasoning-1M-Cleaned: https://huggingface.co/datasets/Jackrong/GLM-5.1-Reasoning-1M-Cleaned
- Dataset GLM-5.1-1000000x: https://huggingface.co/datasets/Kassadin88/GLM-5.1-1000000x
- Dataset KIMI-K2.5-1000000x: https://huggingface.co/datasets/ianncity/KIMI-K2.5-1000000x
- Modelo deepseek-ai/DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Modelo deepseek-ai/DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Dataset NVIDIA Nemotron-RL-coding-competitive_coding: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
- Dataset DeepMind CodeContests: https://huggingface.co/datasets/deepmind/code_contests
- Dataset Open-R1 Codeforces: https://huggingface.co/datasets/open-r1/codeforces
- Aviso legal del modelo: https://huggingface.co/3MPER0RR/Ornith1.5-9B-BF16-GGUF-Q8_0-Q4_K_M-3MPER0RR-abliterated-DeepSeek-V4.1-Flash/blob/main/Disclaimer.md
