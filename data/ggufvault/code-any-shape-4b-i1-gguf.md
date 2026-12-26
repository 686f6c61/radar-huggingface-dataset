# ggufvault/code-any-shape-4b-i1-GGUF

## Resumen

`ggufvault/code-any-shape-4b-i1-GGUF` es la edición cuantizada en formato GGUF del modelo `Dyfcalid/code-any-shape-4b`, un modelo de 4,54 mil millones de parámetros derivado de la familia Qwen3.5 y especializado en generación de código, síntesis de programas y modelado procedimental 3D (incluyendo CAD y Blender). Lo publica el usuario ggufvault, que actúa como cuantizador, no como autor del modelo base; la licencia declarada es Apache 2.0 y el idioma soportado según los metadatos es únicamente inglés.

El repositorio ofrece pesos en formato IQ4_XS generados con llama.cpp mediante calibración iMatrix (perfil `kaggle_27b_q8` sobre el corpus `bartowski_v6`), con protección de tensores de salida y embeddings en Q8_0. El objetivo es permitir el despliegue local del modelo en herramientas como Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin necesidad de GPU de datacenter. El repositorio ocupa 2,7 GB y acumula 1229 descargas en el momento de la consulta.

Es relevante ahora porque combina dos nichos poco cubiertos por modelos generalistas de ese tamaño: la generación de código orientada a geometría y modelado 3D procedimental, y la cuantización agresiva de 4 bits con calibración específica para chat, tool calling y código, lo que reduce el coste de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only con soporte multimodal) |
| Parametros totales | 4.205.751.296 (~4,2B según metadatos del Hub; la model card indica 4,54B) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (edición i1-GGUF con calibración iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repositorio hermano `ggufvault/code-any-shape-4b-GGUF` |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer decoder-only de la familia Qwen3.5 con plantilla de chat ChatML y soporte declarado para contenido de imagen y vídeo en la plantilla Jinja2 (etiquetas `vision_start`/`image_pad`/`vision_end`). El repositorio GGUF no documenta el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si hubo etapas de RLHF o DPO; el dataset asociado en los metadatos es `Dyfcalid/CAS-600K`, que sugiere un corpus de 600.000 ejemplos orientado a código y formas, aunque no se detalla su contenido.

La innovación técnica destacable de esta edición es la cuantización IQ4_XS con iMatrix: se calibró con el corpus `bartowski_v6` (mezcla de `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), es decir, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático con cadena de pensamiento y fragmentos de código. Además, se protegen los tensores de salida y de embedding en Q8_0 para limitar la degradación de precisión típica de las cuantizaciones no lineales de 4 bits. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y código en inglés, con especialización declarada en síntesis de programas, CAD y modelado procedimental (Blender).
- Capacidad multimodal de visión declarada en la plantilla de chat (imágenes y vídeos), coherente con el tag `vision-language` y la tarea `image-to-3d`.
- Soporte de tool calling y function calling mediante el formato `<tool_call>` con argumentos JSON, documentado en la model card.
- Plantilla de chat ChatML con soporte de modo de razonamiento (etiquetas think), según la descripción "Thinking-Ready".
- Conversaciones multi-turno con rol de sistema, usuario y asistente.
- Generación de geometría y formas a partir de descripciones, orientada a pipelines de modelado 3D.
- Capacidad matemática y de razonamiento paso a paso, reforzada por la inclusión de GSM8K en el corpus de calibración.
- No se declara soporte de audio ni de otros idiomas distintos del inglés.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para autocompletar o sintetizar funciones Python, con tool calling para invocar utilidades externas y plantilla ChatML lista para servir con `--jinja`.
- Modelado 3D procedimental en Blender: a partir de una descripción textual, el modelo genera scripts o instrucciones de modelado procedimental, lo que encaja con los tags `blender` y `procedural-modeling`.
- Conversión de imagen a geometría 3D: el soporte de visión de la plantilla permite alimentar imágenes y obtener descripciones o código para reconstruir formas, alineado con la tarea `image-to-3d`.
- Asistente de CAD en escritorio: al ejecutarse en Ollama o LM Studio con cuantización IQ4_XS, cabe en equipos de consumo y puede asistir en la generación de piezas y parámetros CAD sin conexión a la nube.
- Atención al cliente técnica con tool calling: la plantilla incluye un bloque `<tools>` con JSON, de modo que el modelo puede decidir invocar funciones (consultas de estado, creación de tickets) en conversaciones multi-turno.
- Resolución de problemas matemáticos y razonamiento encadenado: el modo de razonamiento (etiquetas think) y la calibración con GSM8K lo hacen adecuado para asistencia educativa o verificación de cálculos.
- Prototipado rápido de scripts de geometría en investigación: investigadores pueden desplegarlo localmente para generar y validar código de formas antes de llevarlo a un pipeline mayor, con coste de hardware reducido.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks copiada de `Qwen/Qwen3.5-4B` (figura `qwen3.5_small_size_score.png`), pero no se proporcionan valores numéricos en texto en la información disponible. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 2,7 GB en IQ4_XS, por lo que la inferencia requiere aproximadamente 3-4 GB de VRAM o memoria unificada, más el espacio para la caché KV según la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; para mayor throughput, GPU de gama alta como RTX 4090, A100 o H100, aunque el tamaño del modelo no las aprovecha de forma óptima.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 o superiores; también en Apple Silicon con memoria unificada de 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según los tags del repositorio; también es compatible con `transformers` como librería declarada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/code-any-shape-4b-i1-GGUF | ~4,2B (4,54B según model card) | no disponible | Apache 2.0 | GGUF en HF | Cuantización IQ4_XS con iMatrix, especializada en código y 3D |
| Dyfcalid/code-any-shape-4b | ~4,2B | no disponible | Apache 2.0 | Pesos originales en HF | Modelo base sin cuantizar del que deriva esta edición |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | HF | Linaje upstream; modelo generalista sin especialización 3D declarada |
| ggufvault/code-any-shape-4b-GGUF | ~4,2B | no disponible | Apache 2.0 | GGUF en HF | Misma base con cuantizaciones estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M |

## Limitaciones y advertencias

- El modelo solo declara inglés; no hay evidencia de soporte multilingüe, por lo que su uso en castellano puede degradar la calidad.
- No se documenta la longitud de contexto, lo que impide planificar con precisión casos de uso con ventanas largas.
- Riesgo de alucinación en generación de código y geometría: al ser un modelo de 4B cuantizado a 4 bits, la precisión en tareas de síntesis de programas puede verse afectada respecto al modelo base.
- La cuantización IQ4_XS introduce pérdida de precisión no lineal; aunque se protegen embeddings y salida en Q8_0, no hay benchmarks que cuantifiquen la degradación.
- El autor del modelo base es `Dyfcalid`, no ggufvault; la responsabilidad sobre el entrenamiento y los datos de `CAS-600K` recae en el autor original.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset asociado deben verificarse por separado antes de producción.
- La plantilla Jinja2 menciona soporte de imagen y vídeo, pero no se detalla el codificador visual ni la resolución soportada; el soporte multimodal real debe validarse empíricamente.
- Al ser una cuantización de un modelo derivado de Qwen3.5, la fecha de creación (2026-12-20) y el linaje deben confirmarse contra el repositorio upstream antes de citarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/code-any-shape-4b-i1-GGUF
- Modelo base: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Repositorio hermano con cuantizaciones estáticas: https://huggingface.co/ggufvault/code-any-shape-4b-GGUF
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset asociado: https://huggingface.co/datasets/Dyfcalid/CAS-600K
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
