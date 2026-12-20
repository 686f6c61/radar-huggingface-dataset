# lly0571/Muse-Glimmer-1.5-30B-NVFP4-ViT-FP16

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de Meta Superintelligence Labs (publicado en diciembre de 2026) que combina un transformer causal denso de unos 29,6B parámetros con un codificador de percepción dedicado para entradas de imagen y vídeo. La arquitectura deriva de Muse Glimmer 1.0 y está orientada a flujos agénticos, generación de código y despliegue local eficiente, con soporte de contexto superior a 1M de tokens y atención con patrón mixto local/global.

La ficha corresponde a `lly0571/Muse-Glimmer-1.5-30B-NVFP4-ViT-FP16`, una conversión comunitaria del checkpoint NVFP4 oficial de Meta. El autor sustituye el codificador visual cuantizado (MXFP8/NVFP4) por una versión en FP16 mediante reescalado residual sin entrenamiento, de modo que el modelo pueda ejecutarse en GPUs Turing (SM75) como la Tesla T10, manteniendo intactos los pesos NVFP4 del modelo de lenguaje.

Su relevancia radica en que demuestra que es posible adaptar un checkpoint cuantizado de última generación a hardware más antiguo sin reentrenar ni perder apenas precisión en la tarea evaluada, lo que amplía el parque de GPUs capaces de servir un modelo multimodal de 30B con contexto de un millón de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (patrón de atención [Local, Local, Local, Global] repetido, ventana deslizante de 2048, gated attention, GQA 32/2) |
| Parametros totales | ~29,6B (incluye codificador visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Más de 1M de tokens (según model card de Meta) |
| Tipos de cuantizacion | NVFP4 para el modelo de lenguaje; FP16 para el codificador visual en esta conversión (el checkpoint original usa MXFP8/NVFP4 en el codificador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint ModelOpt con `hf_quant_config.json`; el repo ocupa 23,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con dimensión oculta de 6656, 32 cabezas de consulta y 2 de clave/valor (ratio GQA 16:1), atención con compuertas y un patrón que alterna tres capas locales por cada capa global con ventana deslizante de 2048 tokens. A esto se añade un codificador de percepción independiente que habilita la entrada nativa de imagen y vídeo. El checkpoint original fue entrenado con cuantización consciente (QAT) en NVFP4 mediante ModelOpt para GPUs NVIDIA Blackwell, e incorpora destilación con cuantización consciente y decodificación especulativa para acelerar la inferencia local.

La conversión de esta ficha aplica un reescalado residual sin entrenamiento: tras deconvertir los pesos del codificador visual a FP16, multiplica por 1/8 los pesos y sesgos de `ln_pre`, `attn.proj` y `mlp.fc2` en las 50 bloques del codificador. El motivo es que una conversión directa desbordaba en FP16 en el `mlp.fc2` del último bloque (magnitud máxima medida de 194.560 frente al límite FP16 de 65.504). El reescalado común se cancela en gran medida en la LayerNorm final. No se requiere datos de entrenamiento ni recorte de activaciones. Los pesos NVFP4 del modelo de lenguaje no se modifican.

## Capacidades

- Generación de texto y razonamiento con trazas más concisas que la versión 1.0.
- Generación y edición de código, con foco en tareas de programación complejas.
- Comprensión multimodal nativa de imagen y vídeo (pipeline `image-text-to-text`).
- Soporte de tool calling y uso de herramientas con secuencias de llamadas más breves.
- Flujos agénticos multi-paso y tareas de larga duración.
- Manejo de contexto muy largo (más de 1M de tokens) para sesiones de código y agentes prolongadas.
- Razonamiento extendido (modo `xhigh` citado en la evaluación de Screenspot pro).
- Decodificación especulativa para acelerar inferencia en hardware de consumo compatible.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes de programación de larga duración: el contexto de más de 1M de tokens permite mantener en memoria repositorios completos y trazas de múltiples pasos sin truncar, algo crítico en tareas de refactorización o depuración iterativa.
- Asistentes de visión por computador en local: al ejecutar el codificador visual en FP16 sobre GPUs Turing, se pueden desplegar tareas de grounding visual (detección de puntos en pantalla, lectura de interfaces) en estaciones de trabajo con Tesla T10.
- Automatización de atención al cliente multimodal: el modelo acepta capturas de pantalla o imágenes junto con texto, lo que permite resolver incidencias que requieren interpretar la pantalla del usuario.
- Análisis de vídeo para vigilancia o inspección: la entrada nativa de vídeo facilita la generación de resúmenes y alertas sobre secuencias, con la ventaja de un contexto amplio para mantener el hilo de eventos.
- Pipelines de CI/CD con tool calling: las llamadas a herramientas concisas reducen el coste por paso en flujos automáticos de revisión de código, ejecución de tests y propuesta de parches.
- Despliegue en hardware de consumo: con pesos NVFP4 del modelo de lenguaje y codificador FP16, el checkpoint de 23,4 GB cabe en GPUs de 24-32 GB (el autor cita una RTX 4080 SUPER de 32 GB para el decodificador), lo que permite prototipado local sin clúster.
- Evaluación de modelos cuantizados: la conversión sirve como referencia para estudiar el impacto del reescalado residual en la precisión visual, con métricas publicadas de similitud coseno frente a la deconversión BF16.

## Benchmarks y rendimiento

| Benchmark | Este checkpoint | Checkpoint de Meta |
|---|---:|---:|
| Screenspot pro (Original) | 71,66% | 72,6% |

Ambas puntuaciones miden precisión punto-en-caja de extremo a extremo con razonamiento `xhigh` y sin herramientas, un intento por captura con un prompt personalizado, usando codificador en Tesla T10 y decodificador en RTX 4080 SUPER de 32 GB. En 24 imágenes reservadas, el codificador alcanzó una similitud coseno media de 0,984770 frente a la deconversión BF16 del mismo checkpoint (mínimo por imagen de 0,961700). Los 53.712 tokens visuales de salida en 156 imágenes fueron finitos, con magnitud máxima de activación monitorizada de 24.944. Estas comprobaciones cubren solo imágenes fijas y no establecen precisión aguas abajo.

## Requisitos de hardware

- El repo ocupa 23,4 GB en safetensors; el checkpoint original de Meta está diseñado para GPUs NVIDIA Blackwell con NVFP4.
- El modelo de lenguaje requiere soporte NVFP4 (Blackwell) para ejecutarse en su formato nativo; el codificador visual en FP16 puede correr en Turing (SM75) como la Tesla T10.
- Configuración validada por el autor: codificador en Tesla T10 + decodificador en RTX 4080 SUPER de 32 GB.
- Opciones de despliegue: vLLM (etiqueta `vllm` en el repo); el resto de motores no se menciona en la información disponible.
- Latencia y throughput: no disponibles.
- Para reutilizar la conversión, el autor indica conservar los shards 1-4 del modelo original y sustituir el shard 5, `model.safetensors.index.json`, `config.json` y `hf_quant_config.json` de forma conjunta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B NVFP4 (Meta) | ~29,6B | >1M | Apache 2.0 | Checkpoint oficial con codificador visual cuantizado MXFP8/NVFP4; requiere Blackwell |
| Muse Glimmer 1.5 30B NVFP4 ViT-FP16 (esta ficha) | ~29,6B | >1M | Apache 2.0 | Mismo modelo de lenguaje; codificador visual en FP16 ejecutable en Turing |
| Muse Glimmer 1.0 | No disponible | No disponible | Apache 2.0 (según model card) | Arquitectura base; la 1.5 mejora razonamiento, código y contexto |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las verificaciones del autor (similitud coseno, finitud de activaciones) cubren solo imágenes fijas y no garantizan precisión aguas abajo en vídeo ni en otras tareas.
- La evaluación de Screenspot pro se hizo con un intento por captura y prompt personalizado, lo que limita la comparabilidad con otras mediciones.
- El reescalado residual por 1/8 es una técnica empírica; no se documenta su efecto sobre dominios distintos al evaluado.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Riesgo de alucinación estándar en modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte de que la guía de inicio es temporal hasta que los motores upstream soporten Muse Glimmer 1.5 de forma nativa.
- El checkpoint depende de soporte NVFP4 en el motor de inferencia; fuera de Blackwell el modelo de lenguaje no puede ejecutarse en su formato nativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lly0571/Muse-Glimmer-1.5-30B-NVFP4-ViT-FP16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Benchmarks del modelo de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B#benchmarks
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper referenciado (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
