# jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4

## Resumen

Qwen4-35B-A3B-Spark-UC-NVFP4 es una derivación cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario jnjn y orientada específicamente al hardware NVIDIA DGX Spark (arquitectura GB10, SM121a). Se trata de un modelo de mezcla de expertos (MoE) con capacidades de visión-lenguaje, razonamiento, tool calling y decodificación especulativa, empaquetado en formato NVFP4 de 4 bits para servir de forma nativa con vLLM en ese hardware concreto.

El modelo parte de la versión "uncensored" publicada por DealignAI (dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4) y añade una serie de modificaciones de cuantización: proyecciones de self-attention del mecanismo QSA en FP8 por canal, restauración de precisión en las capas de atención lineal GDN, cuantización NVFP4 de los expertos de la capa MTP de decodificación especulativa y correcciones de metadatos para permitir la carga nativa en vLLM. El checkpoint resultante ocupa aproximadamente 42 GB y está pensado para ejecutarse en los 128 GB de memoria unificada de un DGX Spark.

La relevancia de esta ficha radica en que documenta un caso de cuantización agresiva (W4A4 NVFP4) sobre un MoE de gran tamaño con soporte de contexto de 1M tokens, decodificación especulativa nativa y caché KV también en NVFP4, todo validado sobre un nodo de escritorio con GPU Blackwell. Es un ejemplo representativo de las técnicas de compresión y despliegue que están permitiendo llevar modelos de decenas de miles de millones de parámetros a hardware de consumo profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (QSA sparse attention + GDN linear attention), visión-lenguaje, capa MTP para decodificación especulativa |
| Parametros totales | 56.823.261.843 (≈56,8 B) |
| Parametros activos | ≈3 B (denominación A3B del modelo base) |
| Longitud de contexto | 1M tokens (soportado, con offload de la tabla PLE/Engram a disco) |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos principales y expertos MTP; FP8 E4M3 por canal en proyecciones QSA; BF16 en capas GDN, atención MTP, shared expert y normas; caché KV en NVFP4 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | layered-dealignai-v0.3-apache-2.0-jnjn-additions (licencia por capas: componentes DealignAI v0.3 + añadidos jnjn bajo Apache 2.0) |
| Formato de pesos | safetensors (compatible con carga nativa en vLLM y fastsafetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 56,8 mil millones de parámetros totales y unos 3 mil millones activos por token. Emplea una arquitectura de atención híbrida: 10 capas con QSA (atención dispersa con indexador) y 30 capas con GDN (atención lineal), lo que reduce el coste computacional en contextos largos. Incluye además una capa MTP (multi-token prediction) que actúa como borrador nativo para decodificación especulativa, y una tabla de embeddings n-gram PLE/Engram que puede residir en memoria o en disco.

Sobre el entrenamiento original no se dispone de detalles en la información proporcionada (número de tokens, composición del dataset, fases de RLHF/DPO): no disponible. La model card de esta derivación se centra exclusivamente en las modificaciones de cuantización aplicadas por jnjn sobre el checkpoint de DealignAI. Entre esas innovaciones técnicas destacan: cuantización FP8 por canal de las proyecciones q/k/v/o en las 10 capas QSA con escalas estáticas por canal de salida; cuantización NVFP4 (W4A16) del `out_proj` de las 30 capas GDN, manteniendo el resto del bloque GDN en BF16 bit-exacto respecto al upstream; cuantización NVFP4 de los 256 expertos enrutados de la capa MTP (con escalas de bloque FP8-E4M3 de grupo 16 y escalas globales/input FP32, usando `nvfp4_quantize` de flashinfer, con error relativo de ida y vuelta ≈9,4 %); y habilitación de caché KV en NVFP4. El checkpoint MTP pasa de 1610,6 MB a 453,0 MB (factor 3,55×).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento explícito (etiquetas think gestionadas por el reasoning parser de vLLM).
- Comprensión de imagen y vídeo (pipeline image-text-to-text, etiquetas vision-language y video).
- Generación de código y matemáticas.
- Tool calling / function calling nativo, con parser `qwen4` y `--enable-auto-tool-choice` en vLLM.
- Soporte de agentes y razonamiento multi-paso con descubrimiento automático en tool-eval-bench bajo el nombre servido `qwen4`.
- Capacidades multilingües en inglés, chino, japonés, coreano, alemán, francés y español.
- Decodificación especulativa mediante capa MTP nativa (aceptación media ≈2,1 con `num_speculative_tokens=2`) o mediante modelo borrador DFlash2 externo.
- Contexto largo de hasta 1M tokens, con offload de la tabla PLE/Engram a disco para liberar memoria.
- Variante "uncensored" (sin filtros de rechazo) heredada del checkpoint de DealignAI.

## Casos de uso

- Asistencia de código en producción: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD o IDE para autocompletado, revisión y generación de tests, con contexto de 1M tokens que permite cargar repositorios completos.
- Agentes autónomos multi-paso: la combinación de tool calling, reasoning parser y decodificación especulativa lo hace adecuado para orquestadores de agentes que encadenan llamadas a herramientas con latencia reducida.
- Análisis de documentos largos y multimodal: con 1M de contexto y visión, puede procesar informes extensos, contratos o manuales con figuras y tablas en una sola pasada.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo gracias a la ventana de 1M tokens y al soporte multilingüe en siete idiomas.
- Procesamiento de vídeo y subtitulado: el pipeline image-text-to-text y la etiqueta video permiten describir, resumir o extraer información de secuencias de vídeo.
- Despliegue en estación de trabajo DGX Spark: servir el modelo de forma nativa con vLLM en un nodo GB10 de 128 GB, usando `--gpu_memory_utilization 0.52` con DFlash2 o 0.49 con MTP.
- Investigación sobre cuantización extrema: sirve como referencia reproducible de cómo aplicar NVFP4 W4A4 a un MoE grande manteniendo paridad de benchmarks con el modelo upstream.
- Generación de contenido sin restricciones de filtrado: para casos donde se requiere una variante sin rechazos (con las advertencias legales correspondientes).

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible comparan esta derivación con el checkpoint upstream de DealignAI, mostrando paridad dentro del ruido estadístico:

| Benchmark | Esta derivación | Upstream | Diferencia |
|---|---|---|---|
| GSM8K | 96,21 % | 96,29 % | −0,08 pp |
| BoolQ | 93,18 % | 93,85 % | −0,67 pp |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa ≈42 GB en NVFP4; el repo completo pesa 50,9 GB. En DGX Spark (128 GB de memoria unificada) se sirve con `--gpu_memory_utilization 0.52` (DFlash2, que añade ≈0,66 GB de borrador) o 0.49 (MTP). Con offload de la tabla PLE/Engram a disco basta 0.33 para el contexto completo de 1M.
- GPU validadas: NVIDIA DGX Spark (GB10, SM121a) con vLLM `0.35.0rc1.dev438` compilado de forma nativa. No se documenta validación en otras GPU.
- GPU de consumo: no disponible confirmación; el formato NVFP4 y la arquitectura SM121a apuntan a GPUs Blackwell, por lo que no se espera compatibilidad con generaciones anteriores sin reconversión.
- Opciones de despliegue: vLLM (nativo, con `--load-format fastsafetensors` o `safetensors`), con soporte de `--async-scheduling`, prefix caching y chunked prefill. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas. Sí se documenta una longitud media de aceptación de ≈2,1 tokens con MTP y `num_speculative_tokens=2`, y la variante DFlash2 se recomienda como la más rápida.
- Requisito adicional para DFlash2: instalar el plugin `qwen4-dflash-plugin` del repositorio `sunshinejnjn/qwen4-sm121a-native`; sin él, vLLM falla con "arch not found".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Spark-UC-NVFP4 (este) | ≈56,8 B totales / ≈3 B activos | 1M | layered-dealignai-v0.3-apache-2.0-jnjn-additions | Hugging Face, optimizado para DGX Spark |
| Qwen/Qwen4-35B-A3B (base) | ≈56,8 B totales / ≈3 B activos | 1M (según modelo base) | no disponible en esta información | Hugging Face |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | ≈56,8 B totales / ≈3 B activos | 1M (según modelo base) | no disponible en esta información | Hugging Face |
| jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim | no disponible | no disponible | no disponible | Hugging Face (borrador para decodificación especulativa) |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La licencia es por capas y combina la licencia DealignAI v0.3 con añadidos Apache 2.0 de jnjn; es necesario revisar ambos textos antes de cualquier uso comercial, ya que la licencia del modelo base no está detallada en esta información.
- La variante "uncensored" elimina filtros de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o ilegal; requiere moderación externa en producción.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad para esta derivación.
- La cuantización NVFP4 introduce pérdida de precisión (error relativo ≈9,4 % en los expertos MTP); aunque los benchmarks muestran paridad, pueden aparecer degradaciones en tareas sensibles a la precisión numérica no cubiertas por GSM8K o BoolQ.
- La validación se limita a DGX Spark (GB10, SM121a) con una versión concreta de vLLM (`0.35.0rc1.dev438`); el comportamiento en otras GPU o versiones de vLLM no está documentado.
- El contexto de 1M tokens requiere offload de la tabla PLE/Engram a disco o una configuración de memoria específica; sin ella, la ventana efectiva puede ser menor.
- El soporte de idiomas se limita a los siete declarados (en, zh, ja, ko, de, fr, es); el rendimiento en otros idiomas no está evaluado.
- El número de descargas (3) y likes (1) es muy bajo, lo que sugiere escasa validación comunitaria independiente.
- La dependencia del plugin `qwen4-dflash-plugin` para la variante DFlash2 añade complejidad operativa y un punto de fallo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Repositorio GitHub (scripts, docs, recetas): https://github.com/sunshinejnjn/qwen4-sm121a-native
- Modelo borrador DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Modelo upstream (DealignAI): https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia upstream: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Registro de cambios de la derivación: LICENSE.derivative.md (en el repo del modelo)
- Benchmarks de la derivación: BENCHMARK.md (en el repo del modelo)
