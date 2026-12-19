# meta-models/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal de tipo denso con un codificador de percepción dedicado, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. Está diseñado específicamente para flujos de trabajo agénticos y programación, con un enfoque explícito en el despliegue local eficiente: mantiene el tamaño de la versión 1.0 (unos 29,6B de parámetros, incluido el codificador visual) mientras mejora las capacidades de agente y código, la eficiencia de razonamiento, el manejo de contexto largo y la velocidad de inferencia local.

La arquitectura es un transformer causal denso de 52 capas con dimensión oculta de 6656, atención con patrón repetido [Local, Local, Local, Global], ventana deslizante de 2048 tokens y GQA con ratio 16:1 (32 cabezas Q y 2 KV). El contexto declarado supera 1M de tokens gracias a entrenamiento en contexto extendido, y el modelo acepta entradas de texto, imagen y vídeo, produciendo únicamente texto.

Su relevancia actual radica en la combinación de un contexto de más de un millón de tokens, capacidades multimodales y un ecosistema de cuantización optimizado para hardware de consumo: dos esquemas cuantizados (NVFP4 e INT4) destilados con QAD desde el modelo BF16, emparejados con drafters DFlash-2 para decodificación especulativa, más un motor de inferencia propio (`muse-inference`) compatible con tool calling y multi-sesión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (29.776.626.688 según metadatos del Hub), incluido el codificador visual |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (original), NVFP4, INT4 (INT4w/INT8a), W4A16, MXFP8 (codificador), Q4_1/Q8_0 en GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); variantes cuantizadas en la colección Muse Glimmer 1.5 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con dimensión oculta de 6656 y FFN SwiGLU de dimensión intermedia 19.968. La atención sigue un patrón repetido [Local, Local, Local, Global] con ventana deslizante de 2048 tokens, atención con compuertas (gated attention), 32 cabezas de consulta y 2 de clave/valor (GQA 16:1) con dimensión de cabeza 128. La codificación posicional es RoPE con theta de 500.000 aplicada solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 tokens BPE más 2.048 especiales), basado en el tokenizador BPE de Llama 4 según la publicación de arXiv. El codificador de percepción es un ViT-G/14 de unos 1,8B de parámetros, 50 capas, anchura 1536 y tamaño de parche 14, con un máximo de 4.096 tokens visuales por imagen.

Los datos de entrenamiento proceden de contenido multimodal de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. El corte de conocimiento es el 28 de febrero de 2026. La model card no detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO. Como innovaciones destacables, el modelo incorpora entrenamiento en contexto extendido para soportar más de 1M de tokens, destilación con conciencia de cuantización (QAD) para generar los esquemas NVFP4 e INT4, y drafters DFlash-2 de ~2,8B y 5 capas (QAT W4A16) para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con trazas de razonamiento más cortas y secuencias de llamadas a herramientas más concisas que la versión 1.0.
- Programación y tareas de código complejas, con énfasis declarado en flujos agénticos.
- Entrada multimodal: texto, imagen y vídeo (hasta 4.096 tokens visuales por imagen); la salida es solo texto.
- Soporte de tool calling / function calling, con sesiones múltiples en el motor `muse-inference`.
- Manejo de contexto largo de más de 1M de tokens para tareas de código y agentes de larga duración.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido: no disponible como capacidad explícita en la model card.
- Decodificación especulativa mediante drafters DFlash-2 en los esquemas cuantizados.

## Casos de uso

- Agentes de programación autónomos: el modelo puede ejecutar tareas de varios pasos sobre repositorios completos gracias a su contexto de más de 1M de tokens y al soporte de tool calling, manteniendo trazas de razonamiento cortas que reducen el coste computacional.
- Asistentes de código integrados en IDE: con cuantización INT4 o NVFP4 y decodificación especulativa, puede ejecutarse localmente en estaciones de trabajo de desarrolladores y responder con latencia reducida en tareas de autocompletado y refactorización.
- Revisión de código y análisis de pull requests: la ventana de contexto permite cargar archivos completos, diffs y documentación asociada en una sola pasada para detectar errores y proponer cambios.
- Automatización de atención al cliente con entrada visual: al aceptar imágenes y texto, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas de pantalla o documentos, con sesiones múltiples gestionadas por `muse-inference`.
- Análisis de vídeo e imagen en pipelines locales: el codificador ViT-G/14 permite describir, clasificar o extraer información de hasta 4.096 tokens visuales por imagen sin enviar datos a la nube, relevante para entornos con requisitos de privacidad.
- Orquestación de herramientas en flujos empresariales: el soporte de function calling y de secuencias de llamadas concisas lo hace adecuado para agentes que consultan APIs internas y encadenan resultados en tareas de varias etapas.
- Generación asistida de documentación técnica: con contexto largo puede resumir y enlazar documentación dispersa de un proyecto, manteniendo coherencia entre secciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pérdidas de precisión medias de las variantes cuantizadas frente al modelo BF16: 1,3% para NVFP4 y 2,0% para INT4.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 60 GB de pesos (el repositorio ocupa 59,6 GB), por lo que requiere GPUs de 80 GB o reparto entre varias.
- Variantes cuantizadas NVFP4 e INT4: con consumo de memoria similar entre sí y muy inferior al BF16; la model card no da cifras exactas de VRAM.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; hardware con operaciones INT8 nativas (Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, GPUs AMD/Intel y CPUs) para INT4.
- En GPUs de consumo: posible con las variantes cuantizadas; los runtimes sin aceleración nativa de NVFP4 o INT8 pueden servir cualquiera de los dos formatos en W4A16 con activaciones BF16/FP16.
- Opciones de despliegue: motor `muse-inference` (PyTorch, ExecuTorch y Helion) con servidor HTTP local, tool calling y multi-sesión; formatos GGUF (Q4_1/Q8_0) para runtimes compatibles. La model card indica que el soporte nativo en motores upstream está pendiente y remite a una guía de inicio.
- Latencia y throughput: no disponibles; la model card solo afirma aceleración mediante decodificación especulativa con drafters DFlash-2 en hardware de consumo compatible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con modelos de la misma categoría.

## Limitaciones y advertencias

- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de benchmarks en la información disponible.
- Idiomas soportados no especificados; no hay garantía documentada de cobertura multilingüe.
- El soporte nativo en motores de inferencia upstream (transformers, vLLM, etc.) está pendiente según la propia model card, lo que puede complicar el despliegue en producción.
- Las variantes cuantizadas introducen pérdida de precisión media de 1,3% (NVFP4) y 2,0% (INT4) frente a BF16.
- El corte de conocimiento es el 28 de febrero de 2026; la información posterior no está cubierta.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y los términos de los datos de entrenamiento de terceros.
- La salida es solo texto; el modelo no genera imágenes ni vídeo.
- El tamaño del repositorio (59,6 GB) y los requisitos de VRAM en BF16 limitan el despliegue a infraestructura con GPUs de gran memoria salvo que se usen las variantes cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor muse-inference: https://github.com/meta-models/muse-inference
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper sobre cuantización NVFP4 de KV cache: https://arxiv.org/abs/2609.19969
- Artículo arXiv "Muse Glimmer 30B: An On-Device Agentic Model": https://arxiv.org/html/2610.24628v1
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog de NVIDIA sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
