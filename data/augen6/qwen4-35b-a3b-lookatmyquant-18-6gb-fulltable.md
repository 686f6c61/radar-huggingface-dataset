# augen6/Qwen4-35B-A3B-LookAtMyQuant-18.6GB-FullTable

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-18.6GB-FullTable es una cuantización del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Qwen, distribuida por el usuario augen6 mediante el compilador de cuantización LookAtMyQuant v4. El objetivo es reducir el peso del modelo de 69,06 GB de pesos transformer (111,04 GB incluyendo la tabla n-gram de 160 millones de filas y el embedding de entrada) a 18,57 GB en memoria de GPU, manteniendo las tablas dispersas en BF16 de 16 bits sobre disco.

La innovación clave es la preservación íntegra de la tabla n-gram de hechos (40,96 GB en BF16) sin comprimir, lo que según el autor reduce la divergencia KL en recall factual de cola larga un 27,1% respecto a la variante Compact. El modelo está pensado para despliegue en Apple Silicon (MLX) y NVIDIA CUDA mediante la librería `lookatmyquant >= 0.6.2`.

La relevancia actual reside en hacer viable un modelo MoE de 35B parámetros totales en GPUs de gama alta con 20 GB de VRAM efectiva, con decodificación especulativa nativa (MTP) y un rendimiento en tareas de razonamiento largo (AIME 2025, GPQA Diamond, LiveCodeBench v6) cercano al modelo sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, con tabla n-gram de hechos y decodificación especulativa MTP |
| Parametros totales | 35B (según nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis homogéneo 4-bit en expertos + 8-bit en proyecciones densas; tablas n-gram en BF16 16-bit |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | Trellis (runtime `lookatmyquant`), no safetensors ni GGUF estándar |
| Tamano en disco | 60,57 GB total (18,57 GB pesos + 40,96 GB tabla n-gram BF16 compartida + 1,02 GB embedding) |
| Memoria GPU pico medida | 19,48 GB (H100 80 GB, CUDA) |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con aproximadamente 35B parámetros totales y unos 3B activos por token, según la nomenclatura del identificador. La cuantización LookAtMyQuant v4 aplica un esquema trellis homogéneo de 4 bits a los expertos y 8 bits a las proyecciones densas, mientras que las dos tablas dispersas (embedding de entrada de 1,02 GB y tabla n-gram de 160 millones de filas de 40,96 GB) se mantienen intactas en BF16 sobre disco, transmitiéndose la tabla n-gram con 0 MB de VRAM adicional.

La innovación técnica destacable es la decodificación especulativa nativa mediante MTP (Multi-Token Prediction), que emparejada con el drafter `Qwen4-35B-A3B-LookAtMyQuant-drafter` preserva paridad exacta de tokens greedy con 1,15 tokens por paso de verificación. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento matemático de nivel competición: evaluado en AIME 2025 con 93,00% de media.
- Razonamiento científico de posgrado: GPQA Diamond con 87,88% pass@1.
- Generación y razonamiento sobre código: LiveCodeBench v6 con 70,29% pass@1.
- Recall factual de cola larga: PopQA 42,50% y SimpleQA 3,00% en la evaluación del autor.
- Modo de razonamiento extendido (`thinking=True` en la API MLX) con hasta 128.000 tokens de generación.
- Decodificación especulativa nativa (MTP) para acelerar la inferencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible explícitamente, aunque el modo thinking sugiere razonamiento encadenado.
- Capacidades multilingües: solo inglés declarado (`language: en`).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Razonamiento matemático asistido: el modelo resuelve problemas de competición (AIME 2025 al 93,00%) con cadenas de razonamiento de hasta 128.000 tokens, adecuado para tutores matemáticos o verificación de demostraciones.
- Evaluación científica automatizada: con 87,88% en GPQA Diamond, puede emplearse en pipelines de revisión de preguntas de nivel posgrado o generación de material docente avanzado.
- Generación de código en producción: 70,29% en LiveCodeBench v6 permite integrarlo en asistentes de programación o generación de tests, aunque requiere validación humana por la tasa de error.
- Recuperación factual aumentada: la tabla n-gram BF16 intacta mejora el recall de entidades raras (26,67% en PopQA raro), útil en sistemas de Q&A sobre dominios con entidades poco frecuentes.
- Despliegue en estaciones Apple Silicon: la ruta MLX permite ejecutar el modelo en Macs de gama alta con memoria unificada, útil para desarrollo local y prototipado sin GPU dedicada.
- Servicio de inferencia en GPU única: con 19,48 GB de VRAM pico en H100, cabe en GPUs de 24 GB (RTX 4090) para despliegues de un solo stream con latencia de 68,2 tokens/s.
- Investigación en cuantización: sirve como referencia para comparar esquemas trellis frente a GGUF/Unsloth en tareas de razonamiento largo.

## Benchmarks y rendimiento

Recall factual de cola larga (300 items: 200 PopQA + 100 SimpleQA):

| Modelo | Tabla n-gram en disco | KL cola larga (nats/tok) | PopQA raro (90) | PopQA total (200) | SimpleQA (100) | Global (300) |
|---|---|---:|---:|---:|---:|---:|
| BF16 sin tocar | 40,96 GB BF16 | 0,0000 | 26,67% | 41,50% | 6,00% | 29,67% |
| **18.6 GB FullTable (este repo)** | **40,96 GB BF16 (compartida)** | **0,2605** | **26,67%** | **42,50%** | 3,00% | 29,33% |
| 18.6 GB Compact | 6,88 GB v2 (2,66 bits/peso) | 0,3572 | 25,56% | 42,00% | 5,00% | 29,67% |

Suite de razonamiento largo (`GSQ-RCO-eval` xhigh, 1.419 completions por pasada, límite 128.000 tokens):

| Modelo | VRAM (GB) | Disco total (GB) | AIME 2025 (% avg@10) | GPQA Diamond (% pass@1) | LiveCodeBench v6 (% pass@1) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 sin tocar | 69,06 | 111,04 | 96,67% | 87,37% | 71,81% | 85,28% |
| **18.6 GB FullTable (este repo)** | **18,57** | **60,57** | **93,00%** | **87,88%** | **70,29%** | **83,72%** |
| 18.6 GB Compact | 18,57 | 26,49 | 95,33% | 86,70% | 72,95% | 85,00% |
| LookAtMyQuant v2 19.1 GB | 19,03 | 26,13 | 94,67% | 86,70% | 71,43% | 84,27% |
| Unsloth Dynamic 2.0 UD-Q3_K_XL | 19,36 | 30,87 | 95,00% | 88,05% | 73,14% | 85,40% |

Memoria y velocidad medidas (H100 80 GB, CUDA, KV cache, drafter 51,9 MB, tabla BF16 compartida):

| Hardware | Backend | VRAM pico (GB) | Velocidad decode (tokens/s) |
|---|---|---:|---:|
| NVIDIA H100 80 GB | CUDA (`runtime_cuda`) | 19,48 | 68,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: 19,48 GB pico medidos en H100 80 GB con KV cache y drafter; la tabla n-gram de 40,96 GB se transmite con 0 MB de VRAM adicional.
- GPU recomendadas: NVIDIA H100 80 GB (medida oficial); por encaje de memoria, también viable en GPUs de 24 GB como RTX 4090 o A6000, aunque no se han publicado medidas en estas.
- Cabe en GPU consumer: sí, previsiblemente en RTX 4090 (24 GB) y GPUs con 24 GB o más, dado el pico de 19,48 GB; no confirmado por el autor en consumer.
- Opciones de despliegue: `lookatmyquant >= 0.6.2` con backend CUDA (`runtime_cuda`) o MLX en Apple Silicon (`runtime_mlx`); no compatible con vLLM, llama.cpp, Ollama ni TGI, ya que usa formato trellis propietario.
- Latencia y throughput: 68,2 tokens/s en H100 con decodificación especulativa MTP (1,15 tokens por paso de verificación).
- Almacenamiento: 60,57 GB en disco (o 26,49 GB si se usa la variante Compact con tabla de 6,88 GB).
- Requiere descarga y caché de la tabla compartida `ngram-bf16` de 40,96 GB una sola vez entre todas las variantes FullTable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Disco (GB) | Media 3 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Este modelo (FullTable)** | 35B totales / 3B activos | no disponible | 60,57 | 83,72% | no disponible | Hugging Face |
| LookAtMyQuant 18.6 GB Compact | 35B / 3B | no disponible | 26,49 | 85,00% | no disponible | Hugging Face |
| LookAtMyQuant v2 19.1 GB | 35B / 3B | no disponible | 26,13 | 84,27% | no disponible | Hugging Face |
| Unsloth Dynamic 2.0 UD-Q3_K_XL | 35B / 3B | no disponible | 30,87 | 85,40% | no disponible | Hugging Face |
| BF16 sin cuantizar | 35B / 3B | no disponible | 111,04 | 85,28% | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base Qwen4-35B-A3B; no se dispone de información sobre modelos de otros desarrolladores con los que comparar directamente.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; el modelo base Qwen4-35B-A3B tampoco declara licencia en esta información.
- Solo inglés declarado (`language: en`); el rendimiento en otros idiomas no está evaluado.
- SimpleQA cae del 6,00% (BF16) al 3,00% en esta variante, lo que indica mayor tasa de alucinación en preguntas factuales de respuesta corta y única.
- AIME 2025 baja del 96,67% al 93,00% respecto a BF16, una degradación de 3,67 puntos en razonamiento matemático de competición.
- LiveCodeBench v6 baja del 71,81% al 70,29%, con una diferencia pareada de -1,27 ± 0,98 puntos respecto a la variante Compact, dentro de la varianza de muestreo.
- Requiere la librería propietaria `lookatmyquant` y no es compatible con ecosistemas estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita su integración en producción.
- Necesita descargar 40,96 GB adicionales de tabla n-gram BF16, elevando el total en disco a 60,57 GB.
- Sin datos de sesgos conocidos ni de evaluación de seguridad en la información proporcionada.
- Longitud de contexto no declarada; el límite de 128.000 tokens es solo el máximo de generación usado en las evaluaciones, no necesariamente el contexto de entrada.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; sin validación comunitaria independiente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-18.6GB-FullTable
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram BF16 compartida: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16
- Variante Compact 26.49 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-18.6GB
- Drafter para decodificación especulativa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Repositorio LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
