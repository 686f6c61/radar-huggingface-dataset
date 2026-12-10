# KrynexLabs/KrynexAI-1.5-250M-Instruct-Mobile

## Resumen

KrynexAI-1.5-250M-Instruct-Mobile es un modelo de lenguaje causal de tipo Llama, con 229.688.064 parámetros reales (etiquetado comercialmente como "250M"), publicado por KrynexLabs. Según la model card, el repositorio no contiene un modelo entrenado desde cero por KrynexLabs, sino una versión cuantizada y espejo del modelo SupraLabs/Supra2.1-Ultra, que fue entrenado por SupraLabs sobre una única GPU A100 SXM con aproximadamente 40.400 millones de tokens. La relevancia actual del modelo radica en su orientación a despliegue en dispositivo (on-device) y edge, con pesos en bfloat16 y ficheros GGUF para inferencia local en hardware modesto.

La arquitectura es un transformer decoder-only clásico de estilo Llama: 32 capas, dimensión oculta de 768, MLP SwiGLU con tamaño intermedio de 1920, 12 cabezas de atención con dimensión de cabeza 64 y 4 cabezas KV mediante GQA. Emplea embeddings atados (tied embeddings), RoPE con theta 10.000 y una longitud de contexto de 2.048 tokens. El vocabulario es de 49.152 entradas y los idiomas declarados son inglés, francés y chino.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificación con atribución. Su tamaño reducido y su ventana de contexto corta lo sitúan en la categoría de SLM (small language model) para tareas de chat ligero, clasificación, extracción y generación asistida en entornos con recursos limitados, no para razonamiento complejo ni contextos largos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (causal LM) |
| Parámetros totales | 229.688.064 (etiquetado como 250M) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | GGUF (disponible en el repo); ONNX anunciado como "próximamente"; pesos originales en bfloat16 |
| Idiomas soportados | Inglés (en), francés (fr), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) y GGUF |

Detalles adicionales de configuración: 32 capas, hidden size 768, intermediate size 1920, 12 cabezas de atención (head dim 64), 4 cabezas KV (GQA), vocabulario de 49.152, RoPE theta 10.000, activación SiLU con MLP SwiGLU, embeddings atados, precisión bfloat16. Tamaño del repositorio: 2,4 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama estándar: un transformer decoder-only con normalización previa, atención multi-cabeza con GQA (4 cabezas KV frente a 12 cabezas de consulta, lo que reduce el coste de caché KV en inferencia), MLP SwiGLU con activación SiLU y embeddings atados entre entrada y salida. El contexto máximo es de 2.048 tokens y la posición se codifica con RoPE de theta 10.000.

Según la model card, el entrenamiento original (realizado por SupraLabs, no por KrynexLabs) consumió aproximadamente 40.400 millones de tokens sobre una única A100 SXM, con datasets declarados: HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0 y HuggingFaceTB/finemath. No se documentan en la información disponible detalles sobre fases de alineación (RLHF, DPO o SFT), composición exacta del dataset ni innovaciones técnicas adicionales. El repositorio de KrynexLabs es explícitamente una cuantización y espejo del modelo original, con los safetensors originales intactos y ficheros GGUF generados para facilitar el despliegue.

## Capacidades

- Generación de texto causal y conversación multi-turno (pipeline text-generation, tag conversational).
- Instrucción y chat: el nombre incluye "Instruct", aunque la model card no detalla el formato de prompt ni plantilla de chat.
- Razonamiento básico y respuesta a preguntas simples, limitado por su tamaño de 229M parámetros.
- Capacidades matemáticas elementales, con dataset finemath en el entrenamiento; el benchmark Arithmark-v3 reporta 38,00 de precisión.
- Multilingüe limitado a inglés, francés y chino.
- Despliegue en dispositivo y edge: pesos ligeros, GGUF disponible y compatibilidad con text-generation-inference y endpoints.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistentes de chat ligeros en móvil y dispositivos empotrados: con 229M parámetros y pesos GGUF, el modelo puede ejecutarse en CPU o GPU integrada para conversaciones cortas de hasta 2.048 tokens, sin depender de la nube.
- Autocompletado y generación de texto en editores locales: su baja latencia y reducido consumo de memoria permiten integrarlo en aplicaciones de escritorio para sugerencias de redacción en inglés, francés o chino.
- Clasificación y extracción de información: puede usarse como generador de etiquetas o respuestas cortas en pipelines de procesamiento de documentos, aprovechando su tamaño para procesar lotes grandes en hardware modesto.
- Prototipado rápido y pruebas de concepto: sirve como modelo de referencia para validar pipelines de transformers, TGI o llama.cpp antes de escalar a modelos mayores, gracias a su licencia Apache 2.0 y formato estándar.
- Filtrado y moderación de contenido en edge: al poder ejecutarse localmente, es adecuado para preclasificar texto en dispositivos sin enviar datos a servidores externos.
- Educación y experimentación: su tamaño permite fine-tuning y experimentos de investigación en una sola GPU consumer, útil para estudiar comportamiento de SLM y técnicas de cuantización.
- Traducción asistida simple entre inglés, francés y chino en entornos con recursos limitados, aunque sin garantías de calidad frente a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación de 0 shots):

| Benchmark | Shots | acc | acc_norm | Aleatorio |
|---|---|---|---|---|
| HellaSwag | 0 | 31,64 | 37,18 | 25,0 |
| PIQA | 0 | 65,78 | 64,91 | 50,0 |
| ARC-Easy | 0 | 57,11 | 50,46 | 25,0 |
| ARC-Challenge | 0 | 25,00 | 26,28 | 25,0 |
| Arithmark-v3 | 0 | 38,00 | 38,20 | no disponible |
| Open SLM leaderboard's II | no disponible | 20,64 | no disponible | no disponible |

Los resultados son coherentes con un modelo de 229M parámetros: cercanos al azar en ARC-Challenge (26,28 frente a 25,0) y moderados en PIQA y ARC-Easy. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 0,46 GB solo para pesos (229,7M × 2 bytes), más caché KV y overhead; en GGUF Q4, alrededor de 0,15-0,2 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo original se entrenó en una A100 SXM, pero para inferencia basta con hardware mucho menor.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1050 Ti en adelante, RTX 3050, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (código de ejemplo en la model card), llama.cpp y Ollama mediante los ficheros GGUF, text-generation-inference (tag text-generation-inference) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por tamaño, se espera inferencia en tiempo real en CPU moderna y muy rápida en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| KrynexAI-1.5-250M-Instruct-Mobile | 229,7M | 2.048 | Apache 2.0 | en, fr, zh | Cuantización de Supra2.1-Ultra; GGUF disponible |
| SupraLabs/Supra2.1-Ultra | 229,7M (según repo base) | 2.048 (según model card) | Apache 2.0 | no disponible | Modelo original del que deriva este repositorio |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 | Apache 2.0 | en (principalmente) | SLM de referencia para edge; datos no verificados en esta ficha |
| Qwen2.5-0.5B (Alibaba) | 494M | 32.768 | Apache 2.0 | multilingüe amplio | Mayor tamaño y contexto; datos no verificados en esta ficha |

La comparativa con SmolLM-135M y Qwen2.5-0.5B se ofrece como referencia de categoría; los datos de esos modelos no proceden de la información proporcionada y deben verificarse en sus respectivas model cards. Frente a Supra2.1-Ultra, este repositorio no aporta un modelo distinto, sino una distribución cuantizada del mismo.

## Limitaciones y advertencias

- No es un modelo nuevo: es una cuantización y espejo de SupraLabs/Supra2.1-Ultra; los safetensors originales pertenecen a SupraLabs y KrynexLabs solo añade ficheros GGUF.
- Riesgo elevado de alucinación y de respuestas incoherentes en tareas de razonamiento: con 229M parámetros y resultados cercanos al azar en ARC-Challenge, no es fiable para matemáticas complejas, código o razonamiento multi-paso.
- Contexto muy limitado (2.048 tokens): no apto para documentos largos, conversaciones extensas ni recuperación aumentada con muchos fragmentos.
- Cobertura idiomática restringida a inglés, francés y chino; el castellano no está declarado como idioma soportado.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con fineweb-edu, dclm-baseline y finemath, puede heredar sesgos de esas fuentes web y matemáticas.
- La model card no especifica plantilla de chat, formato de prompt de instrucción ni detalles de alineación, lo que dificulta reproducir el comportamiento "Instruct" en producción.
- La licencia Apache 2.0 permite uso comercial con atribución, pero debe conservarse la atribución a SupraLabs como autor original del modelo base.
- El repositorio mezcla pesos originales y cuantizaciones; conviene verificar la integridad de los ficheros GGUF antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.5-250M-Instruct-Mobile
- Modelo base original: https://huggingface.co/SupraLabs/Supra2.1-Ultra
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset dclm-baseline-1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
