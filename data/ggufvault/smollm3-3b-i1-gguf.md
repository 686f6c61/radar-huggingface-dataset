# ggufvault/SmolLM3-3B-i1-GGUF

## Resumen

SmolLM3-3B-i1-GGUF es un repositorio de pesos cuantizados en formato GGUF del modelo SmolLM3-3B de Hugging Face, preparado por el usuario ggufvault para su ejecución local con llama.cpp, Ollama, LM Studio y entornos compatibles. El modelo base es un transformer causal de 3.075.098.624 parámetros (3,08 mil millones) con una ventana de contexto máxima de 65.536 tokens, entrenado y publicado originalmente bajo licencia Apache 2.0.

Esta edición emplea cuantizaciones no lineales de la familia IQ (IQ4_NL, IQ4_XS e IQ3_M) calibradas con un corpus híbrido denominado bartowski_v6, que mezcla conversación multiturno, llamadas a herramientas, razonamiento matemático y código. Los tensores de salida y de embeddings se mantienen en Q8_0 para limitar la degradación de calidad, y se conserva la plantilla de chat ChatML del modelo original, compatible con el modo de razonamiento por etiquetas think.

El interés práctico radica en que ofrece un modelo conversacional multilingüe de 3B con contexto de 64K, tool calling y modo de pensamiento, ejecutable en GPU de consumo y en CPU, sin salir de un entorno local y con una licencia permisiva para uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (SmolLM3ForCausalLM), denso |
| Parametros totales | 3.075.098.624 (3,08B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix, con tensores de salida y embeddings en Q8_0); la variante Q8_0/Q6_K/Q5_K_M/Q4_K_M se publica en otro repo |
| Idiomas soportados | Inglés, francés, español, italiano, portugués, chino, árabe y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería declarada: transformers; cuantizado con llama.cpp) |

Otros datos relevantes: el tamaño total del repositorio es de 5,3 GB, la plantilla de chat es ChatML (heredada de HuggingFaceTB/SmolLM3-3B, 5.472 caracteres, lista para `--jinja`) y los valores por defecto de muestreo del modelo base son temperature=0.6 y top_p=0.95.

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM3-3B, un transformer causal denso de 3,08B parámetros desarrollado por Hugging Face, bajo la clase SmolLM3ForCausalLM. La información disponible en esta ficha corresponde a la cuantización, no al entrenamiento original: no se detallan el número de tokens de preentrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La model card indica que el modelo admite modo de pensamiento mediante etiquetas think en la plantilla ChatML, lo que sugiere un ajuste posterior orientado a razonamiento, aunque los detalles de ese ajuste no están documentados en la información proporcionada.

El valor técnico añadido de este repositorio es el proceso de cuantización: se generan ficheros IQ4_NL, IQ4_XS e IQ3_M mediante llama.cpp con matrices de importancia (imatrix) calibradas sobre el corpus bartowski_v6 (GGUFVault v6 Hybrid). Ese corpus combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multiturno, llamadas a funciones, matemáticas con cadena de pensamiento y código Python. Además, se aplica protección de tensores en la capa de salida y en los embeddings, fijados en Q8_0, para reducir la pérdida de calidad típica en cuantizaciones agresivas de menos de 4 bits.

## Capacidades

- Generación de texto conversacional multiturno con plantilla ChatML.
- Razonamiento con modo de pensamiento opcional mediante etiquetas think en el prompt.
- Capacidad de código y matemáticas heredada del modelo base (instrucciones de Python y GSM8K presentes en la calibración).
- Soporte de llamadas a herramientas y funciones, respaldado por la plantilla ChatML lista para `--jinja` en llama.cpp.
- Flujos agénticos y razonamiento multi-paso, con contexto de hasta 65.536 tokens.
- Multilingüismo declarado en ocho idiomas: inglés, francés, español, italiano, portugués, chino, árabe y ruso.
- Compatibilidad con los principales runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de visión, audio ni generación multimodal en la información disponible.

## Casos de uso

- Asistente conversacional local en escritorio: los ficheros IQ4 permiten ejecutar el modelo en LM Studio u Ollama con una GPU de consumo, manteniendo conversaciones multiturno con la plantilla ChatML y 64K de contexto para documentos largos.
- Atención al cliente automatizada en castellano o francés: el modelo está evaluado en idiomas europeos y dispone de ventana de 65.536 tokens, lo que permite arrastrar el historial completo de una conversación sin truncar.
- Generación de código en pipelines de desarrollo: con soporte de llamadas a funciones y una calibración que incluye código Python, puede integrarse como asistente de autocompletado o revisión de cambios antes de un commit.
- Agente local con acceso a herramientas: la plantilla ChatML lista para `--jinja` permite definir funciones (búsqueda, cálculo, acceso a ficheros) y encadenar varios pasos de razonamiento en un bucle agéntico.
- Análisis de documentos extensos en local: el contexto de 64K y la cuantización IQ4_XS hacen viable resumir o extraer información de informes de decenas de miles de tokens en máquinas sin GPU dedicada.
- Prototipado de razonamiento matemático en entornos educativos: el modo de pensamiento con etiquetas think permite mostrar la cadena de razonamiento antes de la respuesta final en tutores automáticos.
- Despliegue offline en entornos sin conexión: al distribuirse como GGUF y bajo Apache 2.0, puede empaquetarse dentro de aplicaciones de escritorio o servidores internos sin dependencia de APIs externas.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base SmolLM3-3B antes de la cuantización, copiados por el autor del repositorio desde la model card de HuggingFaceTB/SmolLM3-3B. No se han publicado resultados de benchmarks sobre los ficheros GGUF cuantizados en la información disponible.

| Categoría | Métrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento y sentido común | HellaSwag | 76,15 | 74,19 | 75,52 | 60,52 | 74,37 |
| Razonamiento y sentido común | ARC-CF (media) | 65,61 | 59,81 | 58,58 | 55,88 | 62,11 |
| Razonamiento y sentido común | Winogrande | 58,88 | 61,41 | 58,72 | 57,06 | 59,59 |
| Razonamiento y sentido común | CommonsenseQA | 55,28 | 49,14 | 60,60 | 48,98 | 52,99 |
| Conocimiento | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | 47,65 |
| Conocimiento | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | 24,92 |
| Conocimiento | MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | 41,07 |
| Conocimiento | PIQA | 78,89 | 78,35 | 78,51 | 75,35 | 77,58 |
| Conocimiento | OpenBookQA | 40,60 | 40,20 | 42,00 | 36,40 | 42,40 |
| Conocimiento | BoolQ | 78,99 | 73,61 | 75,33 | 74,46 | 74,28 |
| Código | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | 54,87 |
| Código | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | 63,75 |
| Matemáticas | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | 51,20 |
| Matemáticas | GSM8K (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | 74,14 |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | 83,98 |
| Contexto largo | Ruler 64k | 67,85 | 64,90 | 72,93 | 57,18 | 60,29 |
| Contexto largo | Ruler 128k | 61,03 | 62,23 | 71,30 | 43,03 | 47,23 |

En español, la model card del modelo base reporta para SmolLM3-3B los valores MLMM HellaSwag 65,85, Belebele 47,00, Global MMLU (CF) 38,51 y Flores-200 (5-shot) 48,25. En francés: 63,94, 51,00, 38,37 y 62,85, respectivamente. En italiano: MLMM HellaSwag 62,49 y Belebele 46,44 (el resto de la tabla multilingüe aparece truncado en la información disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: con IQ4_NL o IQ4_XS (≈4 bits por peso) el modelo ocupa aproximadamente 1,7–2,0 GB de pesos; con IQ3_M (≈3 bits) baja a unos 1,3–1,6 GB. A ello hay que sumar la caché KV, que crece de forma lineal con el contexto y puede ser de varios GB si se usan los 65.536 tokens completos.
- GPU recomendadas: para contexto corto basta una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB; con contexto de 32K–64K convienen RTX 4090 (24 GB), RTX 5090, L40S, A100 o H100. En hardware profesional el modelo queda infrautilizado y solo la caché KV aprovecha la VRAM.
- GPU de consumo: sí cabe en cualquier GPU con 4 GB o más de VRAM en cuantizaciones IQ4/IQ3 y contexto moderado; también funciona en Apple Silicon vía Metal y en CPU en los modos de menor cuantización, aunque con latencia más alta.
- Opciones de despliegue: llama.cpp (arXiv `llama-cli`/`llama-server`), Ollama, LM Studio, Jan, Open WebUI y cualquier servidor compatible con GGUF. El repositorio indica `endpoints_compatible`, por lo que también admite endpoints estándar de la Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor no publica cifras de tokens por segundo ni de primera respuesta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| SmolLM3-3B (este repo, GGUF IQ) | 3,08B | 65.536 | Apache 2.0 | Hugging Face, llama.cpp, Ollama, LM Studio | Cuantización imatrix con protección Q8_0 en salida y embeddings |
| Qwen2.5-3B | ≈3B | No disponible en la información | No disponible | Oficial y cuantizaciones comunitarias | Superior en GSM8K y HumanEval+, inferior en HellaSwag y BoolQ |
| Llama 3.2 3B | ≈3B | No disponible en la información | Licencia Llama (no Apache) | Oficial y cuantizaciones comunitarias | Mejor en CommonsenseQA y Ruler 64k; mucho peor en GSM8K y MATH |
| Qwen3-4B-Base | ≈4B | No disponible en la información | No disponible | Oficial y cuantizaciones comunitarias | Mejor en casi todos los benchmarks, pero con más parámetros y mayor requisito de VRAM |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible; al ser un modelo entrenado principalmente en inglés, el comportamiento en español, árabe, chino o ruso puede ser menos fiable.
- Riesgo de alucinación: inherente a un modelo de 3B parámetros; sus resultados en MMLU-CF (44,13) y MMLU Pro CF (19,61) indican conocimiento factual limitado y probabilidad alta de respuestas plausibles pero incorrectas en dominios especializados.
- Rendimiento en código y matemáticas moderado: HumanEval+ de 30,48 y MATH 4-shot de 46,10 en el modelo base; para tareas exigentes de programación conviene un modelo mayor o verificación posterior.
- Efecto de la cuantización: las cifras de benchmarks son del modelo sin cuantizar; los ficheros IQ3_M e IQ4_XS pueden degradar calidad de forma apreciable, especialmente en código y matemáticas. No se han publicado evaluaciones de los GGUF.
- Contexto largo real: aunque la ventana declarada es de 65.536 tokens, los resultados Ruler caen al 67,85 en 64k en el modelo base, por lo que la recuperación de información lejana es imperfecta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación de avisos; no impone restricciones de uso más allá de las de la propia licencia. Debe conservarse la atribución a HuggingFaceTB/SmolLM3-3B y al proceso de cuantización.
- Caveat de producción: la ficha no garantiza la disponibilidad de ficheros Q4_K_M o Q5_K_M en este repositorio; si se necesita una cuantización estándar hay que acudir a ggufvault/SmolLM3-3B-GGUF.
- Tamaño de repo: 5,3 GB en total, lo que obliga a descargar ficheros individuales en lugar del repositorio completo si el almacenamiento es limitado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SmolLM3-3B-i1-GGUF
- Repositorio de cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/SmolLM3-3B-GGUF
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Modelo base preentrenado (lineage): https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración bartowski: https://huggingface.co/datasets/bartowski/calibration_datav5
- Dataset teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
