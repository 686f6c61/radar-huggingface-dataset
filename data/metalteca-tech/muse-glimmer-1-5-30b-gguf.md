# metalteca-tech/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29.600 millones de parámetros (27.854.794.240 pesos en los metadatos del Hub), desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. Incluye un codificador de percepción dedicado (ViT-G/14 de ~1.800 millones de parámetros) que le permite aceptar entradas de texto, imagen y vídeo y producir texto. Está orientado a flujos agénticos, programación y despliegue local eficiente, con una ventana de contexto de más de un millón de tokens.

El modelo se apoya en la arquitectura de Muse Glimmer 1.0 y añade capacidades agénticas y de código superiores, trazas de razonamiento y secuencias de llamadas a herramientas más concisas, mejor manejo de contexto largo y decodificación especulativa mediante el borrador DFlash-2 (~2.800 millones de parámetros, 5 capas, QAT W4A16). La ficha que nos ocupa, `metalteca-tech/Muse-Glimmer-1.5-30B-GGUF`, es una conversión a GGUF para llama.cpp publicada por un tercero (`metalteca-tech`), con el modelo INT4 en Q4_K, el proyector de visión (`mmproj`) y el borrador INT4 DFlash-2; ocupa 19,2 GB y no registra descargas ni "likes" en el momento de la consulta.

Su relevancia práctica reside en que combina contexto de 1M+ tokens, multimodalidad nativa y esquemas de cuantización entrenados específicamente (NVFP4 e INT4), lo que facilita ejecutar un modelo de casi 30B en GPU de consumo y en equipos con aceleradores INT8. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales reseñadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29.6B (29.6B incluyendo el codificador de vision); 27.854.794.240 pesos segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (Blackwell), INT4 (activaciones INT8 dinamicas), y en esta conversion GGUF: Q4_K para el LLM; proyector de vision Q4_1/Q8_0; borrador DFlash-2 W4A16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta conversion); el modelo base se distribuye tambien en BF16, NVFP4 e INT4 |
| Parametros de detalle | Hidden dim 6656, 52 capas, atencion [Local, Local, Local, Global], ventana deslizante 2048, GQA 32 cabezas Q / 2 KV (16:1), head dim 128, FFN SwiGLU con dimension intermedia 19.968, RoPE theta 500.000 en capas locales |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Modalidades | Entrada: texto + imagen + video; salida: texto |
| Maximo de tokens visuales por imagen | 4.096 |
| Fecha de corte de conocimiento | 2026-02-28 |
| Tamano del repositorio | 19.2 GB |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 1.5 es un transformer causal denso de 52 capas con dimensionality oculta de 6656 y FFN de tipo SwiGLU de dimension intermedia 19.968. El patrón de atención alterna tres capas locales por cada capa global ([Local, Local, Local, Global]) con ventana deslizante de 2048 tokens, atención con compuerta (gated attention) y GQA con 32 cabezas de consulta y 2 de clave/valor (ratio 16:1, dimensión de cabeza 128). El codificador posicional es RoPE con theta 500.000, aplicado solo en las capas locales. La ventana de 1M+ tokens se sostiene mediante entrenamiento con contexto extendido sobre este patrón híbrido.

La parte perceptiva es un ViT-G/14 de ~1.800 millones de parámetros, 50 capas, anchura 1536 y tamaño de parche 14 (referenciado en el paper arXiv:2504.13181), con un máximo de 4.096 tokens visuales por imagen. Los datos de entrenamiento son contenido multimodal de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta; no se detalla el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. Sí se indica que las variantes cuantizadas se entrenaron mediante *quantization-aware distillation* (QAD) a partir del modelo BF16, con borradores DFlash-2 para decodificación especulativa y codificadores de percepción con PTQ de precisión mixta. La precisión media reportada respecto al modelo completo es de un 1,3 % de pérdida en NVFP4 y un 2,0 % en INT4.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, orientado a flujos agénticos y tareas de programación complejas.
- Comprensión de imagen y vídeo como entrada (codificador ViT-G/14, hasta 4.096 tokens visuales por imagen); la salida es siempre texto.
- Llamada a herramientas y *function calling*, con secuencias de llamadas más concisas que en la versión 1.0.
- Razonamiento agéntico multi-paso y ejecución de tareas largas gracias al contexto de 1M+ tokens.
- Manejo de contexto largo para sesiones prolongadas de código y agentes.
- Decodificación especulativa con el borrador DFlash-2 para acelerar la inferencia local.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "thinking": no disponible (la model card no lo menciona).

## Casos de uso

- **Asistente de programación en local**: con 1M+ tokens de contexto y trazas de razonamiento más cortas, el modelo puede mantener un repositorio completo en contexto y resolver tareas de refactorización o corrección de errores en un portátil con GPU de consumo usando la versión Q4_K.
- **Agentes autónomos con llamadas a herramientas**: la concisión en las secuencias de llamadas reduce el consumo de tokens y la latencia en bucles de varios pasos, útil para automatizar tareas de soporte o extracción de datos.
- **Análisis de documentos técnicos con imágenes**: al aceptar texto e imagen, puede procesar manuales, diagramas o capturas de pantalla junto a su texto asociado, con hasta 4.096 tokens visuales por imagen.
- **Revisión de vídeo para control de calidad**: la entrada de vídeo permite inspeccionar grabaciones y generar informes textuales, por ejemplo en inspección de líneas de producción o análisis de material de formación.
- **Atención al cliente multi-turno**: el contexto de 1M+ tokens permite conversaciones muy largas sin truncar el historial, con integración de herramientas para consultar sistemas internos.
- **Pipelines de CI/CD con generación de código**: mediante *function calling* y el formato GGUF en llama.cpp, puede integrarse en servidores sin GPU dedicada usando aceleración INT8 en CPU o en GPU pre-Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio GGUF ocupa 19,2 GB, con el LLM en Q4_K y el proyector de visión en Q4_1/Q8_0; se debe sumar el borrador DFlash-2 (W4A16, ~2,8B parámetros) si se usa decodificación especulativa.
- VRAM estimada: entorno a 20-24 GB para el LLM Q4_K más el proyector de visión, con margen para la caché KV; la caché KV global puede cuantizarse a INT4 en el esquema INT4 del modelo base, lo que reduce su huella.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; GPU pre-Blackwell (A100, H100, RTX 4090) y aceleradores INT8 (Apple M5+, AMD/Intel) para el esquema INT4.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más (por ejemplo RTX 4090) usando Q4_K; en GPUs de 16 GB habría que reducir contexto o recurrir a cuantizaciones más agresivas no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp (formato nativo de este repo), el motor *muse-inference* de Meta (servidor HTTP local con tool calling y multi-sesiones), y runtimes que sirvan pesos W4A16 sin aceleración NVFP4/INT8 nativa.
- Latencia y throughput: no disponibles; la model card solo indica que la decodificación especulativa con DFlash-2 acelera la inferencia local en hardware de consumo compatible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (GGUF) | ~29.6B denso | 1M+ | Texto + imagen + vídeo | Apache 2.0 | Hugging Face (repositorio de terceros `metalteca-tech`) |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | Apache 2.0 (según model card) | Colección Muse Glimmer en Hugging Face |
| Alternativas de ~30B denso | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento numérico con alternativas concretas.

## Limitaciones y advertencias

- Riesgo de alucinación propio de modelos generativos; no se han publicado evaluaciones de fiabilidad en la información disponible.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- La fecha de corte de conocimiento es 2026-02-28; cualquier información posterior no está cubierta.
- La conversión GGUF es de un tercero (`metalteca-tech`) y no de Meta; no hay descargas ni valoraciones que permitan verificar su calidad, y puede diferir del modelo base en comportamiento.
- La pérdida de precisión por cuantización es de aproximadamente un 2,0 % en INT4 (frente al 1,3 % en NVFP4 según Meta), lo que puede afectar a tareas sensibles a precisión.
- En GPUs sin aceleración NVFP4 o INT8 nativa, el modelo se sirve en W4A16 con activaciones BF16/FP16, con mayor consumo de memoria y menor velocidad.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre datos de entrenamiento ni sobre el uso de las salidas.
- El borrador DFlash-2 y el proyector de visión requieren configuración específica en llama.cpp; el soporte nativo en motores upstream está pendiente según la model card (guía de inicio temporal disponible).

## Enlaces

- Hugging Face: https://huggingface.co/metalteca-tech/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper sobre cuantización de caché KV: https://arxiv.org/abs/2609.19969
- DFlash-2: https://inco.ai/blog/dflash2/
- Quantization-aware training (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
