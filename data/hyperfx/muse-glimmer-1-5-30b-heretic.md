# HyperFX/Muse-Glimmer-1.5-30B-Heretic

## Resumen

Muse-Glimmer-1.5-30B-Heretic es una variante "abliterated" (decensored) del modelo multimodal Muse-Glimmer 1.5-30B de Meta Superintelligence Labs, publicada por el usuario HyperFX. El modelo base es un transformer causal denso de aproximadamente 29,6 mil millones de parametros con un encoder de percepcion ViT-G/14 de unos 1,8B, disenado para flujos de trabajo agenticos y generacion de codigo, con soporte nativo de entradas de texto, imagen y video y una ventana de contexto de mas de 1 millon de tokens.

La modificacion "Heretic" (v2.1.0) aplica una tecnica de ablacion de rango arbitrario (ARA) sobre las capas 24 a 28 para reducir los comportamientos de rechazo del modelo original: segun la model card, los rechazos bajan de 34/100 a 8/100, con una divergencia KL de 0,0950 respecto al modelo base. El resultado es un modelo que genera contenido sin filtros de seguridad, lo que lo hace relevante para investigacion sobre alineacion y seguridad, pero inadecuado para despliegues en produccion orientados al publico general.

El modelo se distribuye en BF16 con licencia Apache 2.0, pesa 59,6 GB en el repositorio y esta etiquetado como `not-for-all-audiences`. La model card incluye un aviso explicito de que el modelo puede generar contenido ofensivo, sensible o inexacto y que se proporciona "tal cual" para uso en investigacion y personal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (29.776.626.688 segun metadatos del Hub, incluyendo encoder de vision) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos publicados); el modelo base ofrece esquemas NVFP4 e INT4 (INT4w/INT8a) via QAD, no confirmados en esta variante |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales de arquitectura del modelo base:

| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido |
| Tamano de ventana deslizante | 2048 |
| Atencion con compuerta | Si |
| Cabezas de atencion (Q / KV) | 32 / 2 (GQA ratio 16:1) |
| Dimension de cabeza | 128 |
| Tipo de FFN | SwiGLU |
| Dimension intermedia FFN | 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Encoder de percepcion | ~1,8B, ViT-G/14, 50 capas, ancho 1536, patch 14 |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + video; salida: texto |
| Corte de conocimiento | 2026-02-28 |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 52 capas con un patron de atencion hibrido que alterna tres capas locales de ventana deslizante (2048 tokens) por cada capa global, con atencion con compuerta y GQA 16:1 (32 cabezas de query, 2 de key/value). La codificacion posicional RoPE con theta 500.000 se aplica solo en las capas locales, lo que junto con el entrenamiento extendido de contexto permite alcanzar mas de 1 millon de tokens de ventana. El encoder de percepcion es un ViT-G/14 de 50 capas y unos 1,8B de parametros que procesa hasta 4.096 tokens visuales por imagen.

Los datos de entrenamiento son contenido multimodal de fuentes publicas, datos de terceros e informacion de productos de Meta, curados por redes de proveedores externos y personal de Meta. El modelo base incorpora destilacion con conciencia de cuantizacion (QAD) para producir esquemas NVFP4 e INT4, acompanados de drafters DFlash-2 para decodificacion especulativa, lo que acelera la inferencia local en hardware compatible. La variante Heretic aplica ablacion de rango arbitrario (ARA) sobre las capas 24-28 con los parametros: start_layer_index 24, end_layer_index 28, preserve_good_behavior_weight 0,2481, steer_bad_behavior_weight 0,0001, overcorrect_relative_weight 1,0716 y neighbor_count 8. El proceso es reproducible y el repositorio incluye un directorio `reproduce` con instrucciones.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con trazas de razonamiento mas concisas que la version 1.0 segun la model card.
- Generacion y edicion de codigo, con enfasis declarado en tareas de programacion complejas.
- Capacidades agenticas: uso de herramientas y secuencias de llamadas a funciones mas breves y eficientes.
- Procesamiento multimodal: comprension de imagen y video como entrada (hasta 4.096 tokens visuales por imagen), salida en texto.
- Manejo de contexto largo de mas de 1M de tokens, orientado a flujos de trabajo de codigo y agentes de larga duracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible como etiqueta explicita; la model card menciona "trazas de razonamiento" pero no un modo thinking con etiquetas dedicadas.
- Comportamiento sin filtros de rechazo (abliterated): reduce las negativas del modelo original de 34/100 a 8/100.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como la ablacion de rangos de capas concretos (24-28) afecta a los comportamientos de rechazo y a la calidad general, con metricas reproducibles (rechazos y divergencia KL) y un pipeline de reproduccion incluido.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion de contenido frente a un modelo que genera respuestas sin guardrails, midiendo la tasa de deteccion de contenido sensible en pipelines propios.
- Asistencia de codigo en entornos locales: con 29,6B parametros y cuantizacion INT4 o NVFP4 del modelo base, puede desplegarse en estaciones de trabajo con GPU consumer de gama alta para autocompletado y refactorizacion de codigo sin enviar datos a la nube.
- Agentes de larga duracion: la ventana de 1M+ tokens y el entrenamiento extendido de contexto permiten mantener el estado de tareas de codigo o agentes que operan sobre repositorios completos durante sesiones prolongadas.
- Analisis de imagen y video en flujos de investigacion: el encoder ViT-G/14 permite describir, resumir o extraer informacion de imagenes y videos en pipelines de analisis de datos multimodales, siempre que el contenido no requiera filtrado de seguridad.
- Generacion de documentacion tecnica a partir de capturas o diagramas: el modelo puede recibir una imagen de arquitectura o interfaz y producir texto descriptivo, aprovechando la entrada multimodal y el contexto largo para mantener coherencia con documentos extensos.
- Experimentos de destilacion y cuantizacion: al ser una variante BF16 de un modelo con esquemas QAD publicados, sirve como referencia para comparar el impacto de la cuantizacion en modelos abliterated.

## Benchmarks y rendimiento

La model card solo publica metricas del proceso de ablacion, no benchmarks estandar de capacidad:

| Metrica | Este modelo | Modelo original (Muse-Glimmer-1.5-30B) |
|---|---|---|
| Rechazos | 8/100 | 34/100 |
| Divergencia KL | 0,0950 | 0 (por definicion) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,6B parametros x 2 bytes), mas KV cache y activaciones; se recomienda al menos 80 GB para contexto moderado.
- En cuantizacion INT4 (esquema del modelo base): aproximadamente 15-16 GB para pesos, viable en GPU consumer de 24 GB como la RTX 4090, con margen limitado para contexto largo.
- En NVFP4: requiere GPU NVIDIA Blackwell con Tensor Cores NVFP4 nativos; el esquema no esta confirmado en esta variante abliterated.
- GPU recomendadas: A100 80GB o H100 para BF16; RTX 4090 (24 GB) para INT4; hardware con operaciones INT8 nativas (Apple M5+, NVIDIA pre-Blackwell, AMD/Intel) segun el esquema INT4 del modelo base.
- Opciones de despliegue: transformers (libreria declarada); la model card del base remite a una guia de inicio temporal hasta que los motores upstream soporten Muse Glimmer 1.5 de forma nativa. No se confirma soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo base incluye drafters DFlash-2 para decodificacion especulativa y QAD para acelerar la inferencia local, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic (este) | ~29,6B | 1M+ | Texto, imagen, video | Apache 2.0 | Abliterated, rechazos 8/100, KL 0,0950 |
| Muse-Glimmer-1.5-30B (base) | ~29,6B | 1M+ | Texto, imagen, video | Apache 2.0 | Rechazos 34/100, esquemas NVFP4 e INT4 con QAD |
| Muse-Glimmer-1.0 | No disponible | No disponible | No disponible | No disponible | Arquitectura predecesora; la model card indica mejoras en agentica y codigo en 1.5 sin aumentar tamano |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Modelo abliterated: los guardrails de seguridad han sido alterados deliberadamente; puede generar contenido ofensivo, sensible o inexacto sin filtros.
- Etiquetado como `not-for-all-audiences`; no apto para aplicaciones orientadas al publico general ni para produccion sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el proceso de ablacion puede degradar la calidad general (KL 0,0950 respecto al original).
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara el modelo "tal cual" sin garantias y responsabiliza al usuario del cumplimiento legal y de los terminos del modelo base.
- Soporte de motores limitado: la guia de inicio del modelo base es temporal hasta que los motores upstream integren Muse Glimmer 1.5; el despliegue en vLLM, llama.cpp u Ollama no esta confirmado.
- Corte de conocimiento en 2026-02-28: informacion posterior no estara reflejada.
- El proceso de ablacion se aplica solo en las capas 24-28; efectos secundarios en otras capacidades no estan documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperFX/Muse-Glimmer-1.5-30B-Heretic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Proyecto Heretic: https://heretic-project.org
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper adicional referenciado en tags: https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre quantizacion aware training (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
