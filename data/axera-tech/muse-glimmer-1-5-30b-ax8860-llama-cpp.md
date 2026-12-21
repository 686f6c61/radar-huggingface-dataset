# AXERA-TECH/Muse-Glimmer-1.5-30B-AX8860-llama.cpp

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parámetros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Incorpora un codificador de percepción dedicado (ViT-G/14 de unos 1,8B de parámetros) que le permite aceptar entradas de texto, imagen y vídeo, manteniendo una salida exclusivamente textual. Está orientado a flujos de trabajo agénticos, generación de código y despliegue local eficiente.

La arquitectura parte de Muse Glimmer 1.0 y añade mejoras en razonamiento y uso de herramientas con trazas más cortas, manejo de contexto largo de más de 1M de tokens y decodificación especulativa mediante borradores DFlash-2. El modelo se distribuye con dos esquemas de cuantización entrenados por destilación consciente de cuantización (QAD): NVFP4 para GPU Blackwell de NVIDIA e INT4 (INT4w/INT8a) para hardware con operaciones INT8 nativas.

La ficha que nos ocupa, AXERA-TECH/Muse-Glimmer-1.5-30B-AX8860-llama.cpp, es un repositorio de conversión a GGUF para llama.cpp del modelo base, con el modelo INT4 en formato Q4_K, el proyector de visión (mmproj) y el borrador DFlash-2 INT4. El repositorio ocupa 19,2 GB y los metadatos del Hub indican 27.854.794.240 parámetros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador de vision); metadatos Hub: 27.854.794.240 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 e INT4 (INT4w/INT8a) en el modelo base; GGUF Q4_K en este repositorio; proyector de vision en Q4_1/Q8_0 |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) en este repositorio; safetensors/BF16 y cuantizaciones NVFP4/INT4 en el modelo base |

Detalles arquitectónicos adicionales del modelo base: dimensión oculta 6656, 52 capas, patrón de atención [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atención con compuerta (gated attention), 32 cabezas Q y 2 cabezas KV (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968, RoPE con θ = 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y hasta 4.096 tokens visuales por imagen. Fecha de corte de conocimiento: 2026-02-28.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con atención híbrida local/global: tres capas locales con ventana deslizante de 2048 seguida de una capa global, lo que reduce el coste de atención en contexto largo. Usa GQA con ratio 16:1 y atención con compuerta, además de RoPE restringido a las capas locales. El codificador de percepción es un ViT-G/14 de 50 capas, anchura 1536 y tamaño de parche 14, con unos 1,8B de parámetros. La ventana de 1M+ tokens se apoya en entrenamiento con contexto extendido.

Los datos de entrenamiento son contenido multimodal procedente de fuentes públicas, datos de terceros y productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. La model card no especifica el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO. Como innovaciones destacadas, el modelo se distribuye con cuantizaciones entrenadas por QAD desde el modelo BF16 (NVFP4 e INT4), borradores DFlash-2 de unos 2,8B de parámetros y 5 capas (QAT W4A16) para decodificación especulativa, y codificadores de percepción con PTQ de precisión mixta. La pérdida media de precisión declarada es del 1,3% para NVFP4 y del 2,0% para INT4.

## Capacidades

- Generación de texto y razonamiento en tareas complejas, con trazas de razonamiento más cortas que la versión 1.0.
- Generación y edición de código, con soporte para tareas de programación multi-paso.
- Capacidades agénticas: uso de herramientas (tool calling / function calling) y razonamiento multi-paso con secuencias de llamadas más concisas.
- Multimodalidad de entrada: texto, imagen y vídeo; salida exclusivamente textual.
- Manejo de contexto largo de más de 1M de tokens, orientado a flujos de trabajo de código y agentes de larga duración.
- Decodificación especulativa con borradores DFlash-2 para acelerar la inferencia local.
- Etiquetas think: la model card no detalla un modo de razonamiento explícito con etiquetas think, pero sí menciona trazas de razonamiento.
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en local: con 1M+ tokens de contexto y soporte de tool calling, el modelo puede mantener sesiones de refactorización sobre repositorios completos y ejecutar herramientas de compilación o pruebas dentro de un bucle agéntico.
- Agentes autónomos multi-paso: las trazas de razonamiento y las secuencias de llamadas a herramientas más concisas reducen el coste computacional en pipelines que encadenan varias acciones (búsqueda, edición, verificación).
- Atención al cliente multimodal: el codificador ViT-G/14 permite procesar capturas de pantalla o imágenes enviadas por el usuario (por ejemplo, errores de una aplicación) junto con el texto de la conversación.
- Análisis de vídeo e imagen en local: hasta 4.096 tokens visuales por imagen permiten describir, resumir o extraer información de documentos escaneados, diagramas y clips de vídeo sin enviar datos a la nube.
- Despliegue en hardware de consumo y edge: las cuantizaciones INT4 y GGUF Q4_K, junto con los borradores DFlash-2, están pensadas para ejecutar el modelo en GPU de consumo, Apple Silicon (M5+ con aceleradores neuronales) y CPU.
- Generación de código en producción con CI/CD: integrado mediante el servidor HTTP local de muse-inference o mediante llama.cpp, el modelo puede revisar diffs, generar pruebas y responder a peticiones de herramientas en pipelines automatizados.
- Documentación técnica y extracción de información: con contexto de 1M+ tokens puede procesar manuales extensos o múltiples documentos y responder preguntas con citas sobre el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo declara la pérdida media de precisión de las cuantizaciones respecto al modelo BF16: 1,3% para NVFP4 y 2,0% para INT4.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 19,2 GB, por lo que la cuantización Q4_K requiere aproximadamente 18-20 GB de memoria para los pesos, más la caché KV y el proyector de visión. En contexto muy largo (1M+ tokens) la caché KV puede crecer de forma significativa, aunque el patrón de atención local/global con ventana de 2048 y KV en INT4 (grupo 32) en capas globales mitiga el coste.
- GPU recomendadas: GPU Blackwell de NVIDIA para NVFP4 nativo; GPU NVIDIA pre-Blackwell, AMD e Intel para INT4/INT8; Apple Silicon M5+ con aceleradores neuronales para INT8 nativo.
- GPU de consumo: el formato Q4_K de 19,2 GB puede caber en GPU de consumo de 24 GB (por ejemplo, RTX 4090) con contexto moderado; en 16 GB no cabe con el proyector de visión incluido.
- Opciones de despliegue: llama.cpp (este repositorio GGUF), muse-inference (motor propio basado en PyTorch, ExecuTorch y Helion con servidor HTTP local, tool calling y multi-sesión). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card indica que la decodificación especulativa con DFlash-2 acelera la inferencia local, pero no aporta cifras.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la información disponible. La única comparación interna es entre las dos cuantizaciones del propio modelo:

| Variante | Hardware objetivo | Pérdida de precisión media |
|---|---|---|
| NVFP4 | GPU Blackwell de NVIDIA | 1,3% |
| INT4 (INT4w/INT8a) | Apple M5+, NVIDIA pre-Blackwell, AMD/Intel, CPU | 2,0% |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la model card; al entrenarse con datos públicos, de terceros y de productos de Meta, es esperable heredar sesgos de esas fuentes.
- Riesgo de alucinación: no se cuantifica en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de código y razonamiento multi-paso.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el contexto de 1M+ tokens exige memoria adicional y puede degradar la calidad en los extremos de la ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: el soporte nativo de Muse Glimmer 1.5 aún no ha llegado a los motores upstream, por lo que la model card remite a una guía temporal de inicio; este repositorio es una conversión de terceros (AXERA-TECH) a GGUF y no está avalado por Meta. La cuantización INT4 pierde un 2,0% de precisión media frente a BF16.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Muse-Glimmer-1.5-30B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper sobre cuantización de KV cache: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
