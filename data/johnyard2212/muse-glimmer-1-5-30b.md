# Johnyard2212/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal de tipo transformer denso con un codificador de percepción dedicado, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de la evolución del modelo Muse Glimmer 1.0 y mantiene el mismo tamaño (~29,6B de parámetros totales, incluido el codificador visual de ~1,8B) mientras mejora las capacidades agénticas, la generación de código, la eficiencia de razonamiento y la inferencia local.

El modelo es multimodal: acepta texto, imagen y vídeo como entrada y genera texto. Su contexto supera el millón de tokens, lo que lo orienta a flujos de trabajo agénticos de larga duración y a tareas de programación sobre repositorios extensos. La arquitectura emplea atención híbrida con un patrón local-global repetido (ventana deslizante de 2048 en bloques locales y atención global cada cuarto bloque) y GQA con ratio 16:1, lo que reduce el coste de memoria del KV cache.

Es relevante ahora porque combina un modelo de 30B con esquemas de cuantización entrenados mediante destilación con conocimiento de la cuantización (NVFP4 e INT4) y un borrador de decodificación especulativa (DFlash-2), de modo que puede ejecutarse en hardware de consumo con pérdidas de precisión acotadas, y porque se acompaña de un motor de inferencia abierto (`muse-inference`) que expone un servidor HTTP local compatible con tool calling y sesiones múltiples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29.776.626.688 (~29,6B, incluye el codificador visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos); NVFP4 (bloques 1x16 con escalas FP8); INT4 asimétrico W4A16 grupo 256; activaciones INT8 dinámicas; GGUF `Q4_1`/`Q8_0` para el codificador visual |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 59,6 GB) |

Datos adicionales de arquitectura: dimensión oculta 6656, 52 capas, patrón de atención [Local, Local, Local, Global] con ventana deslizante de 2048, atención con compuerta (gated attention), 32 cabezas Q y 2 cabezas KV (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968, codificación posicional RoPE con θ = 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y máximo de 4.096 tokens visuales por imagen.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas que alterna tres bloques de atención local con ventana deslizante de 2048 y un bloque de atención global, lo que limita el crecimiento del KV cache y permite sostener contextos superiores a un millón de tokens. La atención global almacena el KV cache en el formato cuantizado del esquema elegido (NVFP4 o INT4 asimétrico) mientras los bloques locales lo mantienen en BF16/FP16. El codificador de percepción es un ViT-G/14 de ~1,8B con 50 capas y anchura 1536, además de parche de 14, y se distribuye en versión PTQ con precisión mixta (NVFP4 + MXFP8 en el esquema NVFP4, INT4 + INT8 en el esquema INT4). La codificación posicional RoPE se aplica únicamente en las capas locales.

En cuanto a datos de entrenamiento, la model card indica ingestion de contenido multimodal procedente de datos públicos, datos de terceros y productos y servicios de Meta, curado por proveedores externos y personal de Meta; no se publica el número de tokens, la composición del dataset ni si se emplearon métodos de alineación como RLHF o DPO. Incluye una fecha de corte de conocimiento de 2026-02-28. Como innovaciones técnicas destacables, el modelo se publica junto con dos esquemas de cuantización obtenidos por destilación con conocimiento de la cuantización (QAD) y emparejados con borradores de decodificación especulativa DFlash-2 (~2,8B, 5 capas, W4A16), además de un motor de inferencia propio basado en PyTorch, ExecuTorch y Helion que fusiona kernels para aprovechar la cuantización.

## Capacidades

- Generación de texto con razonamiento multi-paso y trazas de razonamiento más cortas que en la versión 1.0, según la model card.
- Generación de código y tareas de programación complejas, incluyendo flujos de trabajo agénticos.
- Comprensión multimodal: entrada de texto, imagen (hasta 4.096 tokens visuales por imagen) y vídeo; salida exclusivamente en texto.
- Soporte de tool calling y function calling, con secuencias de llamadas a herramientas más concisas.
- Operación como agente en tareas de varios pasos con ventanas de contexto de más de un millón de tokens.
- Modo de inferencia con decodificación especulativa mediante los borradores DFlash-2.
- Capacidades multilingües: no documentadas en la información disponible.
- Fecha de corte de conocimiento: 2026-02-28.

## Casos de uso

- Agentes de programación sobre repositorios extensos: con más de un millón de tokens de contexto, el modelo puede cargar varios módulos, historiales de commits y documentación dentro de la misma ventana, evitando fragmentación del contexto y reduciendo recuperación externa.
- Automatización de revisiones de código en CI/CD: el modelo soporta tool calling y puede integrarse en pipelines para leer el diff, consultar el código base y emitir comentarios estructurados o parches propuestos.
- Asistentes de desarrollo locales con privacidad: los pesos cuantizados (NVFP4 o INT4) permiten ejecutar el modelo en estación de trabajo o portátil sin enviar código a servicio externo, sirviendo a través del servidor HTTP local de `muse-inference`.
- Atención técnica con capturas de pantalla: al aceptar imagen y texto como entrada, puede interpretar errores en pantalla, diagramas de arquitectura o capturas de interfaz y responder con instrucciones accionables.
- Análisis de vídeo corto para soporte y monitorización: la entrada de vídeo permite resumir una grabación de incidente o una demostración de fallo y generar un informe textual con pasos de reproducción.
- Extracción y agrografía de documentación visual: lectura de diagramas, figuras y tablas en PDF convertido a imagen para construir documentación estructurada o inventarios técnicos.
- Flujos agénticos de larga duración con múltiples sesiones: el servidor local admite sesiones múltiples y tool calling, lo que facilita encadenar tareas sobre ficheros locales sin reenviar el estado completo en cada paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo informa de pérdida media de precisión frente al modelo BF16: 1,3% para el esquema NVFP4 y 2,0% para el esquema INT4.

## Requisitos de hardware

- Pesos completos en BF16: el repositorio ocupa 59,6 GB, lo que exige del orden de 60 GB de VRAM solo para pesos, más el KV cache de un contexto de un millón de tokens; viable en H100 80 GB o A100 80 GB, no en GPU de consumo.
- Esquema NVFP4: orientado a GPU NVIDIA Blackwell con Tensor Cores NVFP4 nativos; el consumo de memoria es similar al del esquema INT4 según la model card (cifra exacta de VRAM no disponible).
- Esquema INT4 (W4A16 / INT4w-INT8a): orientado a hardware con operaciones INT8 nativas, incluyendo aceleradores neuronales de Apple M5+, GPU NVIDIA anteriores a Blackwell, GPU AMD e Intel y CPU. Para 29,6B parámetros a 4 bits, el peso ronda los 15 GB, por lo que cabe en GPU de consumo como RTX 4090 (24 GB) con contexto corto y en equipos Apple silicon con memoria unificada suficiente.
- W4A16 en tiempo de ejecución sin aceleración nativa: ambos formatos de pesos pueden servirse con activaciones BF16/FP16, a costa de menor velocidad.
- Opciones de despliegue: motor `muse-inference` (PyTorch, ExecuTorch, Helion) con servidor HTTP local y compatible con tool calling; los ficheros cuantizados se publican también en GGUF (`Q4_1`/`Q8_0`), lo que abre la puerta a motores tipo llama.cpp. No se documenta soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. La model card solo indica de forma cualitativa que la decodificación especulativa con DFlash-2 acelera la inferencia en hardware de consumo compatible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B (denso) | 1M+ | Texto, imagen y vídeo de entrada | Apache 2.0 | Hugging Face, repo de 59,6 GB, motor `muse-inference` |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | Apache 2.0 (indicado en la model card) | Colección Muse Glimmer 1.5 |
| Otros modelos de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos entre Muse Glimmer 1.5 y otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación en tareas de código, hechos y citas: la model card no documenta tasas de error ni evaluaciones de fiabilidad.
- Sesgos conocidos: no documentados en la información disponible; no se publica la composición del dataset de entrenamiento ni sus filtros.
- Idiomas soportados: no se indican; no hay garantía explícita de calidad multilingüe más allá del vocabulario BPE de 200.000 tokens.
- La fecha de corte de conocimiento es 2026-02-28, por lo que el modelo no conoce eventos ni librerías posteriores.
- No se publican cifras de benchmark, de latencia ni de throughput; las afirmaciones de mejoras en capacidades agénticas y de código son cualitativas.
- Los borradores DFlash-2 añaden ~2,8B de parámetros adicionales al despliegue si se usa decodificación especulativa.
- El repositorio asociado a esta ficha (Johnyard2212/Muse-Glimmer-1.5-30B) es un espejo con 0 descargas y 0 likes que no pertenece a Meta; la model card apunta a repositorios oficiales de Meta. Para entornos de producción conviene verificar la procedencia de los pesos.
- Licencia Apache 2.0: permite uso comercial, pero exige mantener el aviso de copyright y la licencia; se recomienda revisar las condiciones de los datos de entrenamiento si se requiere trazabilidad legal.
- El soporte nativo de Muse Glimmer 1.5 en motores de terceros no está disponible todavía, según el propio aviso de la model card; la integración en producción depende de los motores propios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Johnyard2212/Muse-Glimmer-1.5-30B
- Colección oficial Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio de Muse Glimmer 1.5: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor de inferencia `muse-inference`: https://github.com/meta-models/muse-inference
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Artículo sobre el codificador de percepción: https://arxiv.org/abs/2504.13181
- Artículo sobre cuantización del KV cache global sin escala global: https://arxiv.org/abs/2609.19969
- Blog de NVIDIA sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
