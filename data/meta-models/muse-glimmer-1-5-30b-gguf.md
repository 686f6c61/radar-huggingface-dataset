# meta-models/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parámetros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Incluye un codificador de percepción dedicado (ViT-G/14 de unos 1,8B de parámetros) que le permite aceptar entradas de texto, imagen y vídeo, con salida únicamente de texto. Está diseñado específicamente para flujos de trabajo agénticos y de programación, con énfasis en el despliegue local eficiente.

La arquitectura es un transformer causal denso de 52 capas con dimensión oculta de 6656, atención con patrón repetido [Local, Local, Local, Global], ventana deslizante de 2048 tokens, GQA con ratio 16:1 (32 cabezas Q / 2 KV) y FFN SwiGLU de dimensión intermedia 19.968. Soporta más de 1 millón de tokens de contexto, lo que lo hace adecuado para tareas de codificación y agentes de larga duración. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales) y el corte de conocimiento es el 28 de febrero de 2026.

Esta ficha cubre la variante GGUF del modelo, orientada a llama.cpp, que incluye el modelo INT4 en formato Q4_K, el proyector de visión (`mmproj`) y un drafter DFlash-2 INT4 para decodificación especulativa. La cuantización se obtiene mediante destilación con conciencia de cuantización (QAD) desde el modelo BF16, con dos esquemas: NVFP4 (para GPUs NVIDIA Blackwell) e INT4 asimétrico (INT4w/INT8a, para hardware con operaciones INT8 nativas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción ViT-G/14 |
| Parametros totales | ~29,6B (incluye codificador de visión); 27.854.794.240 según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | GGUF Q4_K (INT4), NVFP4, INT4 asimétrico (INT4w/INT8a); drafter DFlash-2 W4A16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con dimensión oculta 6656, atención con patrón repetido [Local, Local, Local, Global] y ventana deslizante de 2048 tokens. Usa atención con compuerta (gated attention), GQA con ratio 16:1 (32 cabezas Q y 2 KV), dimensión de cabeza 128 y FFN SwiGLU con dimensión intermedia de 19.968. La codificación posicional es RoPE con θ = 500.000, aplicada solo en las capas locales. El codificador de percepción es un ViT-G/14 de ~1,8B de parámetros, 50 capas, anchura 1536 y tamaño de parche 14, con un máximo de 4.096 tokens visuales por imagen.

Los datos de entrenamiento son contenido multimodal procedente de fuentes públicas, datos proporcionados por terceros e información de productos y servicios de Meta, curado y enriquecido por redes de proveedores externos y personal de Meta. El corte de conocimiento es el 28 de febrero de 2026. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO. Las innovaciones técnicas destacadas son la destilación con conciencia de cuantización (QAD) para producir los esquemas NVFP4 e INT4, la decodificación especulativa mediante el drafter DFlash-2 (~2,8B, 5 capas, QAT W4A16) y la atención con ventana deslizante combinada con capas globales para manejar contexto de 1M+ tokens. El modelo se apoya en el motor *muse-inference* (PyTorch, ExecuTorch y Helion) para fusión de kernels y mayor utilización de cómputo en inferencia local.

## Capacidades

- Generación de texto y razonamiento con trazas de razonamiento más cortas y secuencias de llamadas a herramientas más concisas que la versión 1.0.
- Programación y tareas de codificación complejas, incluidas tareas agénticas de múltiples pasos.
- Comprensión multimodal nativa: entrada de texto, imagen y vídeo; salida de texto.
- Soporte de tool calling / function calling.
- Soporte de agentes y razonamiento multi-paso.
- Manejo de contexto largo de 1M+ tokens, reforzado con entrenamiento en contexto extendido.
- Decodificación especulativa con drafter DFlash-2 para acelerar la inferencia local.
- Capacidades multilingües: no disponible (no se detallan idiomas soportados).
- Etiquetas think: la model card no menciona etiquetas de razonamiento explícitas.

## Casos de uso

- Asistente de programación en local: el modelo puede integrarse en un IDE o servidor HTTP local (vía *muse-inference*) para autocompletar, refactorizar y explicar código, aprovechando su contexto de 1M+ tokens para mantener el historial de un repositorio completo.
- Agentes autónomos de múltiples pasos: con soporte de tool calling y razonamiento multi-paso, puede orquestar llamadas a APIs, ejecutar comandos y encadenar tareas de larga duración con trazas de razonamiento concisas que reducen el coste computacional.
- Atención al cliente multimodal: puede procesar conversaciones multi-turno con imágenes o vídeos adjuntos (por ejemplo, capturas de pantalla o grabaciones) gracias a su codificador de percepción y a la ventana de contexto extendida.
- Análisis de documentos e imágenes: extracción de información de capturas, diagramas o vídeos, con hasta 4.096 tokens visuales por imagen, para tareas de soporte técnico o revisión de contenido.
- Pipelines de CI/CD con agentes de código: el modelo puede revisar pull requests, sugerir parches y ejecutar flujos de verificación mediante tool calling, desplegado en hardware con INT8 nativo o Blackwell.
- Despliegue en portátiles y estaciones de trabajo: la variante GGUF Q4_K con drafter DFlash-2 permite inferencia local acelerada en GPUs de consumo (Apple M5+, NVIDIA pre-Blackwell, AMD/Intel) y CPUs, con un consumo de memoria aproximado de 20,9 GB para el repositorio completo.
- Prototipado de aplicaciones de vídeo: comprensión de clips de vídeo para resúmenes, búsqueda semántica o moderación de contenido, con salida de texto estructurado.
- Evaluación de modelos y benchmarking local: al ser Apache 2.0 y estar disponible en GGUF, sirve para experimentar con cuantización INT4/NVFP4 y medir degradación de calidad frente al BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que NVFP4 presenta una pérdida media de precisión del 1,3 % frente al modelo completo, mientras que INT4 presenta un 2,0 %, con un consumo de memoria similar entre ambos esquemas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 20,9 GB; el modelo INT4 en Q4_K requiere aproximadamente 15-18 GB de VRAM para los pesos, más el proyector de visión (`mmproj`) y la caché KV (que según la model card usa INT4 asimétrico en capas globales y BF16/FP16 en locales).
- GPU recomendadas: NVIDIA Blackwell (H100, B200, RTX 50xx) para NVFP4 nativo; GPUs pre-Blackwell (A100, RTX 4090) y AMD/Intel con operaciones INT8 nativas para el esquema INT4; Apple M5+ con Neural Accelerators.
- Cabe en GPU de consumo: sí, en GPUs con al menos 24 GB de VRAM (por ejemplo, RTX 4090 o RTX 3090) usando Q4_K; en GPUs de 16 GB puede requerir offloading parcial o cuantizaciones más agresivas no listadas en la información disponible.
- Opciones de despliegue: llama.cpp (formato GGUF), *muse-inference* (servidor HTTP local con tool calling y multi-sesión), y el modelo base en safetensors para otros motores. No se confirma soporte nativo en vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponible. La model card indica que la decodificación especulativa con DFlash-2 acelera la inferencia en hardware de consumo compatible, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B (denso) | 1M+ | Texto, imagen, vídeo (entrada) | Apache 2.0 | GGUF y safetensors |
| Muse Glimmer 1.0 | ~30B (denso) | No disponible | Texto e imagen | Apache 2.0 (según model card) | No disponible en la información |
| Alternativas de ~30B denso | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; el entrenamiento con datos de productos y servicios de Meta y de terceros puede introducir sesgos no documentados.
- Riesgo de alucinación: no se cuantifica; como modelo generativo de 30B, es esperable en tareas de razonamiento abierto y contexto muy largo.
- Limitaciones de contexto o idioma: el contexto es de 1M+ tokens, pero la lista de idiomas soportados no está disponible; no se garantiza un rendimiento multilingüe homogéneo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: la model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream aún no está disponible y remite a una guía temporal de inicio; el motor *muse-inference* es la vía recomendada. La cuantización INT4 introduce una pérdida media de precisión del 2,0 % (1,3 % en NVFP4) frente al BF16. El drafter DFlash-2 añade ~2,8B de parámetros adicionales en memoria. El repositorio tiene solo 5 descargas y 10 likes en el momento de la consulta, lo que sugiere una adopción muy temprana.
- La información de la model card está parcialmente truncada al final ("With three lines of command, you can try"), por lo que pueden faltar detalles de despliegue.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper sobre cuantización de KV cache: https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre quantization-aware training (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
