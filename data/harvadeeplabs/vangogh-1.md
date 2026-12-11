# harvadeeplabs/VanGogh-1

## Resumen

VanGogh-1 es un modelo open-weight de generación vectorial autoregresiva desarrollado por Asimov Super Intelligence Labs (publicado bajo el identificador `harvadeeplabs/VanGogh-1`). Su tarea principal es convertir imágenes ráster (PNG, JPG, WebP) en gráficos vectoriales escalables (SVG) estructurados, resolviendo el cuello de botella de contexto largo que sufren los modelos visión-lenguaje densos cuando deben emitir miles de tokens de salida para describir geometrías complejas.

La arquitectura combina un codificador visual de doble flujo (`sam_model` + `vision_model` + `MlpProjector`) que comprime la imagen de entrada en 273 o 1.057 tokens visuales, con un decodificador Transformer autoregresivo de tipo Mixture-of-Experts disperso (`VanGogh1DecoderModel`) de 12 capas. El modelo total declara 3.340 millones de parámetros, de los cuales solo unos 500 millones se activan por token (6 de 64 expertos enrutados más 2 compartidos), lo que permite ejecución en hardware de consumo.

La ventana de contexto es de 32.768 tokens, la licencia es Apache 2.0 y los pesos se distribuyen en dos ficheros safetensors que suman 3.043,3 MB. Es relevante ahora porque ofrece una alternativa open-weight para pipelines de vectorización automatizada con requisitos de memoria muy contenidos (menos de 1 GB de VRAM en GPU y en torno a 6 GB de RAM en CPU).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo multimodal con MoE disperso (12 capas, layer 0 densa + 11 capas MoE) y codificador visual de doble flujo |
| Parámetros totales | 3.336,11 M (3,34 B); pesos en safetensors: 2.200.695.040 |
| Parámetros activos | ~0,5 B por token (6 de 64 expertos enrutados + 2 compartidos) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | 8-bit (etiqueta del repo); no se detallan otras variantes en la información disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards: `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`, 3.043,3 MB) |

## Arquitectura y entrenamiento

El modelo se compone de tres bloques. El codificador visual de doble flujo incluye un `sam_model` (ViT de 12 capas, dimensión 768, 12 cabezas, atención con ventana más global, 95,57 M de parámetros), un `vision_model` (ViT de 24 capas, dimensión 1024, 16 cabezas, 303,18 M) y un `MlpProjector` lineal de 2048 a 1280 (2,62 M). La imagen se aplana sobre un lienzo gris neutro de 1024×1024 o 2048×2048 sin mosaico y se comprime en 273 o 1.057 tokens visuales que codifican geometría de trazos, disposición espacial y valores de color.

El decodificador `VanGogh1DecoderModel` tiene 12 capas con atención multi-cabeza (10 cabezas, dimensión de cabeza 128, RoPE) y una ventana de 32.768 tokens. La capa 0 usa una FFN densa SwiGLU (1280 → 6848 → 1280); las 11 restantes son capas MoE con 2 expertos compartidos (intermedio 1792) y 64 expertos enrutados (intermedio 896) con enrutamiento top-6. El vocabulario es de 129.280 tokens con dimensión 1280. La innovación operativa destacada es el ciclo de vida separado por fases: el codificador visual se activa en RAM de CPU durante la fase 1 y se desacopla a "Inactive Standby" (`sam_model=None`) antes de la fase 2 de decodificación, lo que reduce drásticamente el consumo de memoria. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de SVG estructurado a partir de imágenes ráster, con jerarquía `svg` / `g` / `path` y salida XML.
- Vectorización de gráficos con codificación de geometría de trazos, disposición espacial y valores de color.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento visual autoregresivo sobre prefijos visuales comprimidos (273 o 1.057 tokens).
- Soporte de streaming de XML durante la generación (según la demo del proyecto).
- Extracción de características (`feature-extraction`).
- No se documenta en la información disponible soporte de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Vectorización automatizada de logotipos e iconos: el modelo convierte un PNG de marca en SVG editable, aprovechando la compresión visual en 273 tokens para mantener la fidelidad de trazos y colores en contextos cortos.
- Generación de ilustraciones vectoriales para diseño gráfico: a partir de un boceto ráster, produce SVG con jerarquía de grupos y rutas que puede importarse en Inkscape o Illustrator para retoque manual.
- Pipelines de conversión por lotes en servidores sin GPU: con ~6 GB de RAM en CPU y sin VRAM, se puede procesar una cola de imágenes en un contenedor modesto, activando el codificador visual solo durante la fase 1.
- Edición y refactorización de SVG existentes: el contexto de 32.768 tokens permite reemitir gráficos con miles de nodos `path` sin truncar la salida, útil para simplificar o recolorear assets.
- Prototipado rápido en herramientas de diseño asistido: la demo de streaming XML permite mostrar el SVG en construcción en tiempo real, adecuado para interfaces interactivas.
- Investigación en modelos visuales autoregresivos: la separación por fases y el MoE disperso con 0,5 B activos sirven como banco de pruebas para estudiar eficiencia de memoria en generación vectorial.
- Generación de gráficos para documentación técnica o dashboards: conversión de capturas o diagramas ráster en SVG escalable para insertar en webs y manuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona un fichero `BENCHMARKS.md` con un informe de hardware y calidad, pero su contenido no se ha proporcionado; no se incluyen cifras de MMLU, HumanEval, GSM8K ni métricas específicas de vectorización.

Datos de rendimiento de hardware sí disponibles en la model card: ejecución en CPU con `0,0 MB` de VRAM y `~5,7–6,4 GB` de RAM; ejecución en GPU con `~982,7 MB–2,28 GB` de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~982,7 MB y ~2,28 GB en GPU, según la fase y la configuración.
- RAM en CPU: ~5,7–6,4 GB para ejecución completa sin GPU.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el rango de VRAM, cabe en GPUs de consumo con 4 GB o más.
- Cabe en GPU de consumo: sí, con menos de 2,3 GB de VRAM en el peor caso declarado.
- Opciones de despliegue: `transformers` con código personalizado (`trust_remote_code`), motor de inferencia offline propio del repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (generación vectorial autoregresiva) ni datos de rendimiento que permitan una comparación rigurosa con alternativas de tamaño o tarea similares.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluación de sesgos en la información disponible.
- Riesgo de alucinación: al ser un modelo generativo autoregresivo, puede producir rutas SVG malformadas o geometrías que no correspondan fielmente a la imagen de entrada; requiere validación del XML generado.
- Idiomas soportados no declarados; la salida es XML/SVG, pero no se especifica el comportamiento ante instrucciones en lenguaje natural en distintos idiomas.
- La ventana de 32.768 tokens puede resultar insuficiente para SVG extremadamente complejos con decenas de miles de nodos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los componentes visuales subyacentes (`sam_model`, `vision_model`) por si arrastran restricciones adicionales no reflejadas en la model card.
- El modelo requiere `trust_remote_code` por el uso de código personalizado (`modeling_vangogh1.py`, `vangogh1_decoder.py`), lo que implica auditar el código antes de desplegarlo en producción.
- Solo 51 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria muy limitados.
- No se documentan resultados de benchmarks de calidad, por lo que la idoneidad en producción no está respaldada por métricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/harvadeeplabs/VanGogh-1
- GitHub: https://github.com/harvatechs/VanGogh-1
- Página del proyecto (demo interactiva): https://harvatechs.github.io/VanGogh-1/
