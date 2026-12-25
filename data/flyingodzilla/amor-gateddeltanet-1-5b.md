# FlyinGodzilla/AMOR-GatedDeltaNet-1.5B

## Resumen
AMOR-GatedDeltaNet-1.5B es un modelo de lenguaje de 1.524.025.472 parámetros publicado por el usuario FlyinGodzilla en Hugging Face, con arquitectura AMOR (*Adaptive Metacognitive Output Router*). Combina un backbone recurrente Gated DeltaNet de 24 capas con tres bloques de atención apilados al final que se activan mediante una compuerta de entropía: el modelo evalúa su incertidumbre predictiva y solo aplica la actualización de atención donde la entropía supera un umbral congelado en inferencia.

Se trata de un modelo base preentrenado desde cero (no ajustado a instrucciones) sobre FineWeb-Edu, con 30.748.520.448 tokens de entrenamiento y una ventana de contexto de 3.072 tokens. Su relevancia es fundamentalmente de investigación: propone una ruta híbrida entre modelos recurrentes puros y transformers con atención completa, aplicando atención de forma condicional y selectiva para reducir coste computacional en las posiciones donde el backbone ya es suficientemente seguro.

El modelo se distribuye en safetensors con código PyTorch propio (no es una integración de `AutoModel.from_pretrained` de Transformers, ni dispone de GGUF). Su tamaño (12,2 GB en el repositorio) y su naturaleza de modelo base sin alineación lo orientan a experimentación y fine-tuning, no a uso directo en producción conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone recurrente Gated DeltaNet (24 capas mixer-MLP, anchura 2048) + 3 bloques de atención apilados con compuerta de entropía (AMOR) |
| Parametros totales | 1.524.025.472 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 3.072 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en precisión original; no se publican checkpoints cuantizados) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch, código personalizado) |

Otros datos de configuración publicados: vocabulario del tokenizador 128.256, paso final de entrenamiento 62.558, semilla 42, corpus FineWeb-Edu, cálculo de inferencia con FP32 para los predictores del router bajo autocast.

## Arquitectura y entrenamiento
AMOR combina un backbone recurrente Gated DeltaNet completo con tres bloques de atención situados *después* del backbone (el término "post-hoc" describe su posición, no el entrenamiento: backtracking recurrente y bloques de atención se preentrenan conjuntamente desde cero). El bloque 0 recibe la salida normalizada final del backbone y los bloques 1 y 2 aplican su propia pre-normalización; una LM head compartida y atada a los embeddings proporciona las tres evaluaciones de entropía y la predicción final. Cada bloque lee la entropía normalizada de salida, la compara con un umbral congelado en inferencia y solo añade una actualización de atención cuando su compuerta se dispara. Las claves y valores se derivan de proyecciones del residual stream y se retienen en todas las posiciones para recuperación posterior.

El entrenamiento usa atención densa con máscara de salida, por lo que el gating no reduce los FLOPs de atención durante el entrenamiento. Se entrenó de forma conjunta y desde cero sobre FineWeb-Edu, con 30.748.520.448 tokens, contexto de 3.072 tokens, 62.558 pasos y semilla 42. El modelo emplea la compuerta de entropía nativa; el paquete incluye además tres predictores SiLU de anchura 512 con saltos lineales (router destilado) que estiman la entropía desde el mismo residual normalizado usando los umbrales congelados originales, activables con `--router` o `load_model(directory, device="cuda", use_router=True)`. El cargador verifica el checksum de los pesos base y la configuración del router. No se documentan fases de RLHF o DPO.

## Capacidades
- Generación de texto autoregresiva en inglés (modelo base, no instruido: no sigue instrucciones ni formatos de chat de forma fiable).
- Razonamiento de sentido común y comprensión de lectura evaluada en ocho tareas (LAMBADA, HellaSwag, PIQA, ARC-Easy, ARC-Challenge, WinoGrande, OpenBookQA, TruthfulQA-mc2).
- Recuperación de información en contexto y tareas de contexto largo (LongBench de 14 tareas, six-task retrieval, single-needle).
- Routing de atención adaptativo: activa bloques de atención solo donde la incertidumbre predictiva supera el umbral.
- Router destilado opcional para decodificación con caché y prefill de secuencia completa.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste a instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: compuerta de entropía nativa; no se documentan visión, audio ni modo de pensamiento explícito.

## Casos de uso
- Investigación en arquitecturas híbridas recurrente-atención: el modelo sirve como referencia reproducible (semilla 42, configuración y resumen de entrenamiento publicados) para estudiar si el enrutado por entropía mejora la recuperación frente a backbones recurrentes puros, comparando las tablas de retrieval y LongBench publicadas.
- Desarrollo de routers de despliegue: los tres predictores SiLU incluidos permiten experimentar con estimación de entropía a bajo coste y comparar la inferencia con compuerta nativa frente a router destilado en decodificación con caché.
- Base para fine-tuning supervisado (SFT): al ser un modelo preentrenado de 1,5B con licencia MIT, es apto como punto de partida para ajuste en tareas inglesas concretas de clasificación, extracción o resumen siguiendo la metodología estándar de modelos base.
- Experimentación con grafos de cómputo personalizados: al requerir cargador y script propios, encaja en proyectos que necesitan modificar el gating, los umbrales o la retención de claves/valores en cada posición.
- Reproducción de benchmarks: los archivos `benchmark_results.json`, `training_config.json` y `training_summary.json` permiten repetir la evaluación de ocho tareas de sentido común, seis de retrieval y LongBench bajo el protocolo del autor.
- Estudio de estabilidad de evaluación: el model card reporta la dispersión entre cinco reevaluaciones de cada modelo fijo, lo que permite analizar la repetibilidad de medidas en modelos recurrentes pequeños.
- Prototipado de texto corto en inglés: con 3.072 tokens de contexto, puede usarse en generación y evaluación puntual de prompts de audio o documentos breves en entornos de laboratorio, no en producto.

## Benchmarks y rendimiento

| Tarea | Precisión (%) |
|---|---:|
| LAMBADA | 39,1 |
| HellaSwag | 39,2 |
| PIQA | 70,6 |
| ARC-Easy | 66,4 |
| ARC-Challenge | 30,5 |
| WinoGrande | 53,7 |
| OpenBookQA | 24,8 |
| TruthfulQA-mc2 | 36,9 |
| **Media de ocho tareas** | **45,1** |

Retrieval (porcentaje de salidas que contienen la respuesta):

| Tarea | Respuesta contenida (%) |
|---|---:|
| SWDE | 47,4 |
| SQuAD-completion | 36,8 |
| FDA | 24,9 |
| TriviaQA | 43,1 |
| Natural Questions | 10,5 |
| DROP | 17,4 |
| **Media de seis tareas** | **30,0** |

LongBench (escala 0-100, error estándar del benchmark):

| Tarea | Puntuación ± SE |
|---|---:|
| NarrativeQA | 1,7 ± 0,17 |
| Qasper | 4,0 ± 0,35 |
| MultiFieldQA-en | 11,4 ± 0,87 |
| HotpotQA | 3,6 ± 0,49 |
| 2WikiMultihopQA | 7,0 ± 0,74 |
| MuSiQue | 1,9 ± 0,32 |
| GovReport | 8,1 ± 0,30 |
| QMSum | 15,1 ± 0,50 |
| MultiNews | 10,8 ± 0,43 |
| TREC | 11,0 ± 2,22 |
| TriviaQA | 11,8 ± 1,22 |
| SAMSum | 11,4 ± 0,68 |
| LCC | 10,1 ± 0,38 |
| RepoBench-P | 10,3 ± 0,41 |
| **Media de 14 tareas** | **8,4 ± 0,22** |

Notas del autor: las variantes AMOR de 1,5B mejoran la recuperación media frente a sus backbones recurrentes, mientras que los híbridos seriales mantienen medias de sextuTarea de retrieval más fuertes; los resultados de LongBench se mantienen cercanos a los backbones recurrentes, con puntuaciones más bajas para los híbridos seriales en este entorno experimental. El model card indica que las tablas de benchmarks describen los modelos con compuerta de entropía nativa. No se publican comparativas numéricas detalladas frente a modelos de terceros.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: alrededor de 3 GB solo para pesos (1,52B × 2 bytes), más la caché de claves/valores de los bloques de atención y el estado recurrente; no se publica una medición oficial de VRAM.
- En cuantización de 8 bits los pesos rondarían 1,5 GB y en 4 bits unos 0,8 GB, aunque el autor no distribuye checkpoints cuantizados ni da soporte GGUF, por lo que la cuantización requeriría herramientas externas o reimplementación.
- GPU recomendadas: el tamaño cabe en GPUs de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para inferencia y entrenamiento a pequeña escala; no hay cifras oficiales de throughput ni latencia.
- Opciones de despliegue: únicamente el cargador y el script de generación personalizados del repositorio (PyTorch). No es compatible con `AutoModel.from_pretrained`, no hay GGUF (llama.cpp, Ollama no aplicables) y no se documenta integración con vLLM o TGI.
- Los predictores del router destilado se ejecutan en FP32 bajo autocast, un sobrecoste adicional pequeño (tres MLP de anchura 512) pero no cuantificado en el model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMOR-GatedDeltaNet-1.5B | 1.524.025.472 | 3.072 tokens | Base, código PyTorch propio, híbrido recurrente + atención con gating de entropía | MIT | Hugging Face, 33 descargas, 1 like |
| AMOR 180M | no disponible en la información | no disponible | Misma familia AMOR (versión pequeña) | no disponible | Mencionado como modelo de la familia |
| AMOR 440M | no disponible en la información | no disponible | Misma familia AMOR (versión intermedia) | no disponible | Mencionado como modelo de la familia |
| Backbone Gated DeltaNet 1.5B | no disponible | no disponible | Recurrente puro sin bloques de atención | no disponible | Referencia comparativa usada por el autor |
| Híbridos seriales 1.5B del estudio | no disponible | no disponible | Híbridos recurrente + atención en serie | no disponible | Referencia comparativa usada por el autor |

El model card únicamente compara este modelo con los backbones recurrentes y los híbridos seriales del mismo estudio; no incluye comparaciones con modelos de terceros de tamaño similar.

## Limitaciones y advertencias
- Modelo base no ajustado a instrucciones: no es fiable para chat, seguimiento de instrucciones complejas ni uso conversacional sin fine-tuning previo.
- Solo inglés: el vocabulario y el corpus (FineWeb-Edu) no garantizan calidad en otros idiomas.
- Riesgo de alucinación alto en tareas de conocimiento factual (TruthfulQA-mc2 de 36,9) y en preguntas abiertas.
- Contexto limitado a 3.072 tokens frente a modelos contemporáneos de ventana mucho mayor.
- Evaluaciones LongBench con puntuaciones muy bajas en varias tareas (NarrativeQA 1,7; Qasper 4,0; MuSiQue 1,9), lo que indica poca capacidad de razonamiento multi-salto en documentos largos.
- Restricciones de integración: no funciona con APIs estándar (Transformers, GGUF, vLLM, TGI); requiere ejecutar el código personalizado del repositorio (etiquetas `custom-code`), lo que implica revisar y auditar el código antes de ejecutarlo.
- Licencia MIT: permite uso comercial, pero al ser un modelo de investigación sin alineación de seguridad, cualquier despliegue comercial requiere evaluación y ajustes propios.
- Los números de benchmark son estimaciones puntuales con dispersión de reevaluaciones; las barras de error miden repetibilidad, no variación entre entrenamientos, y la media de LongBench propaga errores bajo supuesto de independencia entre tareas.
- El gating de entropía no reduce FLOPs de atención durante el entrenamiento (se usa atención densa con máscara), por lo que el ahorro se obtiene en inferencia y depende de cómo se distribución la compuerta para el prompt concreto.
- No se publican datos de cuantización, latencia, throughput ni tamaño mínimo de VRAM medido.
- Repositorio grande (12,2 GB) frente al tamaño de un modelo de 1,5B en FP16 (~3 GB), lo que sugiere artefactos adicionales o pesos en mayor precisión; conviene revisar el contenido antes de descargar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/FlyinGodzilla/AMOR-GatedDeltaNet-1.5B
- Archivos del repositorio: https://huggingface.co/FlyinGodzilla/AMOR-GatedDeltaNet-1.5B/tree/main
- Paper (arXiv:2602.13215): https://arxiv.org/abs/2602.13215
- Código (GitHub): https://github.com/HaoranZhengRaul/AMOR
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
