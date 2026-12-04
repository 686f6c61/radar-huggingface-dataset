# mxxm-t/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). Con 35.000 millones de parámetros totales y solo 3.000 millones activos por token, está disenado para inferencia eficiente en entornos autoalojados. La arquitectura Qwen4 combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una ventana de contexto nativa de 1.000.000 de tokens, lo que lo hace especialmente adecuado para tareas agénticas de horizonte largo y procesamiento de secuencias extensas.

Esta ficha describe la conversión a GGUF publicada por el usuario mxxm-t, pensada para el runtime de inferencia llmx (sin dependencias, compatible con CPU, Vulkan y ROCm). La conversión parte del checkpoint BF16 original y ofrece tres variantes: BF16, Q8_0 y Q4_K_M. No se incluyen el codificador de visión ni las capas de predicción multi-token (MTP) en estos ficheros.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de la familia Qwen4 con contexto de un millón de tokens en hardware de consumo o servidores sin GPU de gama alta, gracias a la cuantizacion Q4_K_M (40,30 GiB) y al bajo numero de parametros activos. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention (atención dispersa), con MoE |
| Parametros totales | 35B (más 20B de n-gram embedding y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 40 capas con un layout de 10 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, todas intercaladas con capas MoE. La dimensión oculta es de 2048. Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256 y dimensión de RoPE de 64. El vocabulario tiene 248.320 tokens (con padding) y se añaden 10 millones de n-gram embeddings (bigramas y trigramas) en la capa 2, lo que mejora la calidad sin coste computacional adicional.

El entrenamiento combina pre-entrenamiento y post-entrenamiento. La model card original menciona mejoras en eficiencia de tokens y capacidades agénticas de horizonte largo, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La conversión a GGUF se realizó directamente desde los safetensors BF16 sin reentrenar ni modificar pesos; las normas, las proyecciones del indexador de atención y los pesos del router se mantienen en F32 o BF16 según el caso.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables.
- Codificación y desarrollo de software, incluyendo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de horizonte largo: ejecución sostenida de tareas con múltiples rondas de interacción y menor coste por tarea.
- Soporte de tool calling y function calling (integrado en la API oficial de Qwen Cloud; en local dependerá del runtime).
- Procesamiento de secuencias extremadamente largas gracias a la ventana de 1.000.000 de tokens y a la reducción de la huella de caché.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión: el modelo base incluye codificador de visión, pero esta conversión GGUF no lo incluye.

## Casos de uso

- Análisis de repositorios completos: con 1.000.000 de tokens de contexto, el modelo puede ingerir un proyecto entero y responder preguntas sobre arquitectura, dependencias o deuda técnica sin fragmentar el código.
- Agentes autónomos de larga duración: tareas que requieren decenas de pasos (investigación, generación de informes, refactorización) se benefician del bajo coste por ronda y de la eficiencia de tokens del modelo.
- Asistencia en desarrollo frontend: generación de componentes, maquetación y corrección de estilos en pipelines de integración continua, con soporte de tool calling para invocar linters o compiladores.
- Despliegue en servidores sin GPU dedicada: la variante Q4_K_M (40,30 GiB) puede ejecutarse en CPU con llmx usando Vulkan o ROCm, lo que permite servir el modelo en infraestructura existente.
- Procesamiento de documentación técnica extensa: contratos, manuales o expedientes de cientos de miles de tokens se pueden analizar en una sola pasada sin técnicas de recuperación externa.
- Generación de código en producción: integración en pipelines de CI/CD para revisión automática de parches, generación de tests o migración de código legacy, gracias a la licencia Apache 2.0 y a la ausencia de restricciones comerciales.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo y capacidad de invocar herramientas internas (consultas a bases de datos, gestión de pedidos) mediante function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere aproximadamente 103,48 GiB; Q8_0 unos 55,04 GiB; Q4_K_M unos 40,30 GiB. Estas cifras corresponden al tamano de los ficheros y no incluyen la caché KV, que se reduce notablemente gracias a la atención lineal y dispersa.
- GPU recomendadas: para BF16, múltiples A100 80 GB o H100 80 GB; para Q8_0, una A100 80 GB o dos RTX 4090 (24 GB cada una) con reparto de capas; para Q4_K_M, una RTX 4090 o RTX 3090 no es suficiente por sí sola (40,30 GiB), pero puede ejecutarse en CPU con RAM suficiente o en configuraciones multi-GPU.
- Cabe en GPU de consumo: Q4_K_M no cabe en una sola GPU de 24 GB; requiere al menos 48 GB de VRAM agregada o ejecución en CPU. Q8_0 y BF16 quedan fuera del alcance de GPU de consumo individuales.
- Opciones de despliegue: llmx (runtime objetivo de esta conversión, con soporte CPU, Vulkan y ROCm); el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, aunque estas herramientas requieren los safetensors originales, no los GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha) | 35B / 3B | 1.000.000 | Apache 2.0 | GGUF (BF16, Q8_0, Q4_K_M) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible (solo API) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- La conversión GGUF no incluye el codificador de visión ni las capas de predicción multi-token (MTP), por lo que las capacidades multimodales y de decodificación especulativa del modelo base no están disponibles en estos ficheros.
- No se han publicado datos sobre sesgos, idiomas soportados ni evaluación de alucinación en la información disponible; se recomienda validar en el dominio de aplicación antes de producción.
- El modelo está pensado para el runtime llmx; otros motores de inferencia GGUF (llama.cpp, Ollama) pueden no soportar la arquitectura híbrida Qwen4 (Gated DeltaNet + Sparse Attention) y fallar al cargar los ficheros.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base podría tener términos adicionales no reflejados en esta conversión; se recomienda revisar la licencia del repositorio original Qwen/Qwen4-35B-A3B.
- El contexto de 1.000.000 de tokens es nativo, pero el rendimiento real con secuencias extremas dependerá de la implementación del runtime y de la memoria disponible para la caché.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que la conversión no ha sido validada por la comunidad.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/mxxm-t/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime llmx: https://github.com/mxxm-t/llmx
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
