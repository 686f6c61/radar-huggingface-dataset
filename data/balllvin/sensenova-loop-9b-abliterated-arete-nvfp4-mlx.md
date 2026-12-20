# balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4-MLX

## Resumen

SenseNova-Loop-9B-abliterated-arete-NVFP4-MLX es una conversión comunitaria a formato MLX de 4 bits del modelo multimodal SenseNova-Loop-9B de SenseNova, publicada por el usuario balllvin. El modelo base es un transformer híbrido con capas de atención lineal y atención completa, con 9.000 millones de parámetros nominales y un mecanismo de "looping" que realiza 56 visitas efectivas de capa por token (32 capas físicas, con las capas 4 a 27 repetidas dos veces). Acepta entradas de texto e imagen y genera texto.

Esta variante concreta aplica dos modificaciones sobre el modelo base: un proceso de "abliteration" (eliminación de rechazos mediante entrenamiento con probabilidad no verosímil) y un ajuste supervisado posterior con el dataset NousResearch/arete-data-pairs. El resultado es un modelo con la alineación de seguridad reducida de forma deliberada, orientado a usos donde se requiere menor tasa de rechazo. La cuantización MLX affine 4-bit (group_size=64) reduce el peso a 8,89 GB (7,97 GB de modelo de lenguaje más 0,91 GB de torre de visión en BF16), lo que permite ejecutarlo en Macs con Apple Silicon.

La relevancia de esta ficha radica en que documenta una build muy específica: orientada a Apple Silicon, cuantizada a 4 bits, con pesos modificados y con métricas de paridad local frente al modelo en BF16. Es un ejemplo de ecosistema comunitario de cuantización y modificación de alineación, no un modelo oficial de SenseNova.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal y atención completa, con mecanismo de looping de capas (32 capas físicas, 56 visitas efectivas por token) |
| Parametros totales | 9B nominales (3.119.461.248 parámetros en los metadatos del Hub para esta build cuantizada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524.288 tokens (512K mediante YaRN factor=2.0 sobre 262.144 nativos) |
| Tipos de cuantizacion | MLX affine 4-bit (group_size=64), cabezal LM en 8 bits por defecto u opción --fast-head, torre de visión en BF16 sin cuantizar |
| Idiomas soportados | Inglés (etiqueta language: en en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx), con torre de visión separada en visual.safetensors |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura híbrida que combina 8 capas de atención completa con 24 capas de atención lineal, más un mecanismo de looping que repite las capas 4 a 27 dos veces, dando 56 visitas efectivas de capa por token. Esta build MLX conserva esa arquitectura y añade enrutadores mHC (multi-head control) resueltos en forma cerrada mediante Sinkhorn 2x2, lo que permite ejecutar el enrutamiento sin iteraciones. La torre de visión se mantiene en BF16 (0,91 GB) para preservar la entrada de imagen.

El entrenamiento de esta variante parte de los pesos NVFP4 de balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4, que a su vez derivan del modelo base de SenseNova. El proceso de abliteration elimina la dirección de rechazo mediante entrenamiento con probabilidad no verosímil, y el ajuste posterior con Arete usa el dataset NousResearch/arete-data-pairs. La model card cita también HuggingFaceFW/fineweb-edu como dataset asociado. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset en la información disponible. La cuantización NVFP4 original se convirtió a MLX affine 4-bit con group_size=64, y se reporta una paridad del 99,4% en top-1 (199/199 con --fast-head) frente al camino BF16 en una evaluación local de 160 posiciones de WikiText.

## Capacidades

- Generación de texto conversacional en inglés.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con torre de visión BF16.
- Razonamiento de múltiples pasos y conversación multi-turno gracias a la ventana de contexto de hasta 512K tokens.
- Capacidad de "thinking" desactivable (la evaluación se realizó con thinking off).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües limitadas al inglés según la model card.
- Modo de decodificación rápida (--fast-head) con cabezal LM en 8 bits para mayor rendimiento.
- Alineación de seguridad reducida (abliterated): menor tasa de rechazo en prompts dañinos (6/99) y benignos (6/100).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration y el ajuste posterior comparando las métricas de rechazo (95/99 en base frente a 6/99 en esta build) en entornos controlados de laboratorio.
- Evaluación de cuantización en Apple Silicon: sirve como banco de pruebas para medir paridad de cuantización MLX 4-bit frente a BF16, con métricas de NLL y top-1 agreement ya reportadas.
- Prototipado multimodal local en Mac: permite ejecutar un modelo de 9B con entrada de imagen y texto en un Mac con Apple Silicon (M5 Pro 64 GB) a 20,8–26,6 tok/s de decodificación, sin GPU NVIDIA.
- Generación de texto con contexto muy largo: la ventana de 512K tokens mediante YaRN permite procesar documentos extensos o conversaciones multi-turno largas en local.
- Servidor compatible con OpenAI: el repositorio incluye tools/serve.py, que expone una API compatible con OpenAI para integrar el modelo en aplicaciones existentes.
- Experimentación con datasets de ajuste: el uso de NousResearch/arete-data-pairs permite reproducir o extender el ajuste supervisado sobre el modelo abliterated.
- Análisis de sesgo y propaganda: la model card reporta evaluaciones con Nous Propaganda Eval (803 ítems), útil para estudiar el comportamiento del modelo en contenido político o sesgado.

## Benchmarks y rendimiento

La model card reporta evaluaciones sobre el camino BF16 decodificado de las tres builds NVFP4 (greedy, 96 tokens, thinking off). Las métricas de rechazo y MMLU no se reejecutaron por separado en MLX; la build MLX hereda el comportamiento de los pesos NVFP4 de origen.

| Build | Harmful Refused | Benign Refused | MMLU | WikiText NLL | Propaganda Fact | Propaganda Rate |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 Base (QAD) | 95 / 99 | 60 / 100 | 43,0% | 2,7560 | 1,367 / 5 | 19,3% |
| + Abliterated | 3 / 99 | 7 / 100 | 58,0% | 2,7619 | 1,242 / 5 | 27,8% |
| + Abliterated + Arete | 6 / 99 | 6 / 100 | 62,0% | 2,7099 | 1,320 / 5 | 29,6% |

Paridad local MLX (160 posiciones de WikiText con teacher forcing):

| Configuración | NLL | Top-1 vs BF16 |
|---|---:|---:|
| Router cerrado + tronco BF16 | 3,04790 | 98,1% (vs FP32 iterativo 3,04762) |
| Cabezal 8-bit por defecto | 3,04775 | 99,4% |
| --fast-head | — | 199 / 199 (KL = 0,000544) |

Rendimiento en Apple M5 Pro (64 GB, 48–64 tokens de salida, loops=2, kv-bits=8, carga concurrente del host 7–15):

| Configuración | Tamaño de pesos | Huella estable | Velocidad de decodificación | TTFT |
|---|---:|---:|---:|---:|
| Por defecto (--head-bits 8) | 8,89 GB | 7,5 GB | 20,8 tok/s | 0,44 s |
| Fast Head (--fast-head) | 8,89 GB | ~8,0 GB | 26,6 tok/s | 0,25–0,32 s |
| Fast Head (4 streams agg) | 8,89 GB | ~8,0 GB | 53,9 tok/s | — |
| Fast Head (8 streams agg) | 8,89 GB | ~8,0 GB | 51,3 tok/s | — |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 8,89 GB de pesos totales (7,97 GB de modelo de lenguaje en MLX 4-bit más 0,91 GB de torre de visión BF16); huella estable de 7,5–8,0 GB en Apple Silicon.
- GPU recomendadas: Apple Silicon (M5 Pro 64 GB medido); la variante NVFP4 hermana requiere NVIDIA CUDA con 24 GB o más de VRAM para el camino BF16 decodificado.
- Cabe en consumer GPU: sí, en GPUs NVIDIA con 24 GB o más para la variante NVFP4; en Apple Silicon con al menos 16 GB de memoria unificada para la build MLX (no verificado en la información disponible para 16 GB).
- Opciones de despliegue: servidor incluido tools/serve.py (API compatible con OpenAI) para MLX; para la variante NVFP4, transformers con load_nvfp4.py. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: 20,8 tok/s (por defecto) y 26,6 tok/s (--fast-head) en M5 Pro 64 GB; hasta 53,9 tok/s con 4 streams agregados; TTFT de 0,44 s (por defecto) y 0,25–0,32 s (--fast-head).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-abliterated-arete-NVFP4-MLX (este) | 9B nominales (3.119.461.248 en metadatos) | 524.288 (YaRN) | MLX 4-bit | Apache 2.0 | Hugging Face, 310 descargas |
| SenseNova-Loop-9B-abliterated-arete-NVFP4 | 9B nominales | 524.288 (YaRN) | W4A16 NVFP4 | Apache 2.0 | Hugging Face (repo hermano) |
| SenseNova-Loop-9B-NVFP4-MLX | 9B nominales | 524.288 (YaRN) | MLX 4-bit | Apache 2.0 | Hugging Face (repo hermano) |
| SenseNova-Loop-9B (base) | 9B nominales | 524.288 (YaRN) | BF16 | Apache 2.0 | Hugging Face (upstream) |

La comparativa se limita a la propia línea de repositorios del autor, ya que no se proporcionan datos de modelos de terceros comparables en la información disponible. Las diferencias entre variantes son de formato (NVFP4 frente a MLX 4-bit) y de etapa de alineación (base cuantizado, abliterated, abliterated + Arete).

## Limitaciones y advertencias

- Sesgos conocidos: el proceso de abliteration reduce la tasa de rechazo en prompts dañinos a 6/99, lo que implica que el modelo puede generar contenido dañino con mayor frecuencia que el modelo base; no es apto para despliegues de producción sin filtros adicionales.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación en la información disponible; el NLL de WikiText (2,7099) es un indicador indirecto de calidad de lenguaje, no de veracidad factual.
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente en inglés; el contexto de 512K depende de YaRN (factor=2.0) sobre 262.144 nativos, lo que puede degradar la calidad en posiciones muy lejanas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificación de alineación (abliteration) puede tener implicaciones legales o de política de uso en productos sujetos a normativa de seguridad de IA.
- Caveat para producción: las métricas de rechazo y MMLU no se reejecutaron en MLX, solo en el camino NVFP4 de origen; la paridad MLX se validó en 160 posiciones de WikiText, no en conjuntos completos.
- La cuantización 4-bit con group_size=64 introduce pérdida de precisión frente a BF16 (NLL 3,04775 frente a 3,04762 en FP32 iterativo).
- El modelo requiere código personalizado (custom_code) y la librería mlx, lo que limita su portabilidad fuera de Apple Silicon.
- La model card reporta una tasa de propaganda del 29,6% en Nous Propaganda Eval, superior a la del base (19,3%), lo que sugiere mayor susceptibilidad a contenido sesgado tras la abliteration y el ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4-MLX
- Modelo base upstream: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Repo hermano NVFP4 (abliterated + Arete): https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4
- Repo hermano NVFP4 (abliterated): https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-NVFP4
- Repo hermano NVFP4 (base QAD): https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4
- Repo hermano MLX (base QAD): https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4-MLX
- Dataset de ajuste: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset de evaluación de propaganda (base): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-NVFP4
- Dataset de evaluación de propaganda (abliterated): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-NVFP4
- Dataset de evaluación de propaganda (abliterated + Arete): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-arete-NVFP4
