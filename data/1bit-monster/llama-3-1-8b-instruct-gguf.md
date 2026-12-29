# 1bit-MONSTER/Llama-3.1-8B-Instruct-GGUF

## Resumen

Llama-3.1-8B-Instruct-GGUF es un rehost del paquete GGUF Q4_K_M de Meta-Llama-3.1-8B-Instruct publicado originalmente por bartowski, distribuido sin modificaciones por el usuario 1bit-MONSTER junto con mediciones de rendimiento del motor 1bit sobre hardware AMD Strix Halo. El modelo subyacente es un transformer denso de 8.030 millones de parámetros desarrollado por Meta, orientado a conversación, instrucciones y razonamiento general, con una longitud de contexto de 128.000 tokens (según la ficha oficial de Meta).

El repositorio aporta valor operativo más que técnico: incluye un único archivo `Meta-Llama-3.1-8B-Instruct-Q4_K_M.gguf` (tamaño total del repo: 4,9 GB) con benchmarks de inferencia medidos en una AMD Ryzen AI Max+ 395 (Radeon 8060S), un chasis de PC con memoria unificada. Se trata de una distribución adecuada para despliegue local en Consumer GPU o sistemas SoC, no de un modelo nuevo.

Es relevante ahora porque los usuarios que trabajan en stacks locales (llama.cpp, Ollama, o motores propietarios sobre GGUF) necesitan referencias verificables de rendimiento y trazabilidad de los pesos. Este repo documenta la revisión exacta de bartowski de la que proviene el archivo y la licencia exacta de Meta, lo que facilita la auditoría en entornos de producción con requisitos legales estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only) de la familia Llama 3.1; los archivos GGUF no llevan especificación de arquitectura más alla de la de Meta |
| Parametros totales | 8.030.261.312 (pesos completos según metadatos Hub) |
| Parametros activos | No aplica; modelo denso (no MoE) |
| Longitud de contexto | 128.000 tokens según la ficha de Meta; el archivo Q4_K_M no redefine este valor |
| Tipos de cuantizacion | Repo contiene un unico archivo Q4_K_M; no se ofrece PIQA, IQ, Q2, Q5, Q6 ni Q8 en esta copia |
| Idiomas soportados | No disponible en la información del repositorio; el modelo base Llama 3.1 soporta oficialmente 8 idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) según Meta |
| Licencia | Llama 3.1 Community License (texto incluido en `LICENSE`) |
| Formato de pesos | GGUF (contenedor único); `safetensors` no incluido en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es Meta-Llama-3.1-8B-Instruct, un transformer decoder-only de 8.000 millones de parámetros con 32 capas, atención multi-cabeza con GQA (grouped query attention), activación SwiGLU en el MLP y embeddings rotatorios (RoPE). La variante Instruct ha sido ajustada con RLHF y un pipeline de post-entrenamiento centrado en instrucciones, seguridad y uso de herramientas. Meta publicó en la ficha del modelo base 15 billones de tokens de entrenamiento para la serie Llama 3.1.

La innovación relevante de esta copia es de infraestructura, no de arquitectura: el archivo es un Q4_K_M GGUF quantizado por bartowski con método "imatrix" (importante según los tags del Hub), lo que implica una cuantización guiada por la matriz de importancia de las activaciones, más robusta que la quantización naïve en colas largas de razonamiento. Los benchmarks que el autor incluye son mediciones directas del motor 1bit (build `5776842df` de llama.cpp) sobre hardware Strix Halo, no resultados de entrenamiento ni de evaluación de calidad.

## Capacidades

- Generación de texto y diálogo multi-turno en modo chat/instrucciones, con plantilla de chat de Llama 3.1.
- Razonamiento y matemáticas básicas a intermedias propias de un 8B (nivel MMLU/MATH moderado; sin cifras ofrecidas en este repo).
- Generación y edición de código, con soporte de lenguajes habituales (Python, JS, Go, Rust, C, etc. — no restringido por idioma).
- Ejecución de instructivos con etiquetas `think`-style permitidas en la variante Instruct 3.1 (la ficha oficial de Meta admite thinking opcional).
- Tool calling y function calling: Llama 3.1 añade soporte nativo de llamadas a herramientas con un formato JSON estructurado documentado por Meta.
- Capacidades multilingües en 8 idiomas oficiales del modelo base.
- Capacidad de adherencia a plantilla de chat Llama 3.1 con roles `system`, `user`, `assistant`, `ipython` y marcadores especiales.
- No incorpora visión, audio, ni módulos multimodales.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con un historial largo gracias a la ventana de 128.000 tokens, y su plantilla de chat con `system` permite fijar políticas y respuestas de la empresa sin reentrenar.
- Asistente de código en IDE local: la cuantización Q4_K_M (~4,9 GB) permite cargar el modelo en una GPU de 24 GB (RTX 4090, RTX 3090) o en un portátil con 16 GB de VRAM a través de llama.cpp, Ollama o LM Studio, ofreciendo autocompletado y explicación de código con latencia baja.
- Agente con herramientas ligeras: el soporte de function calling de Llama 3.1 permite construir agentes que invoquen APIs (búsqueda, calendario, CRM) con salida JSON estructurada, ideal para prototipos de automatización.
- Razonamiento documental sobre corpus extenso: el contexto de 128K permite introducir un manual técnico o normativa completa y hacer preguntas de resumen sin fragmentación, siempre que la GPU soporte la ventana llena (KV cache significativa).
- Evaluación y benchmarking de hardware local: el repo publica cifras de pp512 y tg128 en Strix Halo (ver sección de rendimiento), por lo que es útil como modelo de referencia para comparar rendimiento real en máquinas AMD o sistemas con memoria unificada.
- Inferencia en entornos aislados o air-gapped: el peso del modelo (4,9 GB) y la licencia de Meta permiten empaquetar la ventana de chat y el modelo en un contenedor/OS de clonado sin dependencias externas.
- Prototipado académico de agentes multi-herramienta: su coste de ejecución reducido y su capacidad de 128K lo hacen adecuado para experimentos de "ReAct" y similares con presupuestos limitados de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada. El repo sí publica mediciones de velocidad de inferencia sobre una AMD Ryzen AI Max+ 395 (Radeon 8060S) con el motor 1bit:

| Métrica | Valor | Fecha / notas |
|---|---|---|
| pp512 (prefill, 512 tokens) | 1.748 ± 307 tok/s | Medido 2026-11-27, `llama-bench -p 512 -n 128 -r 3`, 1bit engine build `5776842df`, `--device HRX0 -ngl 99` |
| tg128 (generación, 128 tokens) | 45 ± 0,3 tok/s | Mismas condiciones que la anterior |
| pp512 (backend Vulkan anterior) | 1.200 tok/s | Septiembre de 2026, backend Vulkan del engine (ya retirado) |
| tg128 (backend Vulkan anterior) | 33,1 tok/s | Septiembre de 2026, backend Vulkan del engine (ya retirado) |

Nota: los valores son específicos de una máquina compartida y de una build concreta del motor 1bit; no son comparables directamente con mediciones en GPU NVIDIA (donde llama.cpp suele ofrecer tasas notablemente superiores para Q4_K_M). No se han reportado números de perplejidad (perplexity) ni benchmarks de calidad en esta copia.

## Requisitos de hardware

- VRAM/espacio de pesos para el archivo Q4_K_M: aproximadamente 4,9 GB en disco, ronda los 5-6 GB de VRAM al cargarse en GPU junto con KV cache ligera.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 4060 Ti 16 GB, RTX 4090, RTX 3090, A10G, A100, L40S); también funciona razonablemente en GPU de 6-8 GB si se usa ventana corta (4K-8K tokens), aunque el contexto completo de 128K requiere offloading de KV cache a RAM o quantización de KV cache tipo Q4/Q8 en llama.cpp.
- En Consumer GPU: sí, en RTX 3060 (12 GB), RTX 4070 (12 GB), RTX 4080/4090 (16/24 GB) y Apple Silicon con 16 GB de memoria unificada o más. La cuantización Q4_K_M está diseñada precisamente para ese rango.
- También se puede ejecutar en CPU (x86-64 con AVX-512 recomendado) o en sistemas SoC como el AMD Strix Halo (Ryzen AI Max+ 395) con 45 tok/s de generación según la medición del autor.
- Opciones de despliegue: llama.cpp (incluida la ruta HRX del motor 1bit), Ollama, LM Studio, llama-cpp-python, text-generation-webui, vLLM (compatible con GGUF en versiones recientes), TGI con soporte GGUF limitado. El comando documentado en la ficha del autor es `1bit serve -m Meta-Llama-3.1-8B-Instruct-Q4_K_M.gguf --device hrx`.
- Latencia y throughput estimados: prefill ~1.748 tok/s y decodificación ~45 tok/s en Ryzen AI Max+ 395 (Strix Halo) con el motor 1bit; en RTX 4090 se espera un prefill del orden de 5.000-10.000 tok/s y generación de 80-120 tok/s, aunque no se han publicado estas cifras en la ficha del repo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K | Base oficial; sin benchmarks publicados en este repo | Llama 3.1 Community License | Peso original safetensors + GGUF en HF |
| bartowski/Meta-Llama-3.1-8B-Instruct-GGUF | 8,03B | 128K | Fuente original de la quantización; múltiples Q_ (Q2 a Q8) | Llama 3.1 Community License | Repo completo de quantizaciones |
| 1bit-MONSTER/Llama-3.1-8B-Instruct-GGUF (este) | 8,03B | 128K | Solo Q4_K_M; benchmarks de velocidad en Strix Halo | Llama 3.1 Community License | Un único archivo Q4_K_M en HF |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32K | No disponible | Apache 2.0 | Amplia disponibilidad GGUF |
| Qwen2.5-7B-Instruct | 7,6B | 128K | No disponible | Apache 2.0 (según versión) | Amplia disponibilidad GGUF |

En cuanto a licencia, este modelo no añade nuevas restricciones sobre el base (la Licencia Llama 3.1 se mantiene tal cual), pero frente a Mistral o Qwen tiene la carga adicional de atribución "Built with Llama" y la cláusula de 700M MAU que exige licencia separada.

## Limitaciones y advertencias

- Sesgos: heredados del modelo base Llama 3.1, sin auditoría nueva por parte del autor del rehost. Riesgo de sesgo demográfico y geográfico documentado en la ficha de Meta.
- Alucinación: como cualquier modelo de 8B, propensa a inventar datos en tareas factuales; la ventana de 128K sin técnicas de grounding agrava el riesgo. No se han publicado evaluaciones de fiabilidad en este repo.
- Limitaciones de contexto: la ventana es de 128K según Meta, pero la calidad efectiva decae notablemente por debajo (en torno a 8K-16K en muchos 8B). El KV cache para 128K en Q4_K_M consume varios GB adicionales que no están reflejados en los 4,9 GB del archivo.
- Idiomas: los 8 idiomas oficiales de Meta (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) están soportados, pero el rendimiento fuera del ingles cae de forma drástica y el repo no incluye evaluación multilingüe.
- Licencia para uso comercial: la Llama 3.1 Community License permite uso comercial con atribución ("Built with Llama"); si tu producto supera 700M MAU necesitas una licencia comercial separada de Meta. También aplica la Acceptable Use Policy de Meta, cuyo texto no se incluye en el repo.
- Trazabilidad: el repo rehostea los bytes de bartowski sin modificarlos (revisión `bf5b95e96dac0462e2a09145ec66cae9a3f12067`); conviene verificar firmas de la fuente original antes de desplegarlo en producción.
- Rendimiento: las cifras de benchmarks son específicas de Strix Halo con el motor 1bit y no extrapolan a GPU NVIDIA; la build `5776842df` y el path del motor deben fijarse en producción.
- Sin vision ni audio: si necesitas multimodal hay que ir a Llama 3.2 Vision o alternatives como Qwen2-VL o Gemma 3.
- Cierre de marco: la licencia de Llama 3.1 permite fine-tuning y redistribución, pero es obligatorio mantener el aviso de atribución y la licencia en derivados.

## Enlaces

- Repositorio: https://huggingface.co/1bit-MONSTER/Llama-3.1-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
- Acceptable Use Policy de Meta: https://www.llama.com/llama3-1/use-policy/
- Quantización original de bartowski: https://huggingface.co/bartowski/Meta-Llama-3.1-8B-Instruct-GGUF
- Motor 1bit (código): https://github.com/1bit-MONSTER/engine
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Metodología de medición: https://1bit.gg/bench.html
- Modelos medidos: https://1bit.gg/models.html
- Notas semanales del lab: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familia 1bit-MONSTER (Llama, Mistral, TinyLlama): https://huggingface.co/1bit-MONSTER#families
- Punto de inicio del autor: https://huggingface.co/1bit-MONSTER#start-here
