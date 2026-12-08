# harvadeeplabs/VanGogh-1

## Resumen

VanGogh-1 es un modelo open-weight de generación vectorial autoregresiva desarrollado por Asimov Super Intelligence Labs (publicado bajo el identificador `harvadeeplabs/VanGogh-1` en Hugging Face). Su tarea principal es convertir imágenes ráster (PNG, JPG, WebP) en gráficos vectoriales escalables (SVG) estructurados, resolviendo el cuello de botella de contexto que supone generar miles de tokens de salida para SVG complejos en modelos visión-lenguaje densos.

El modelo combina un codificador visual de doble flujo (`sam_model` de 95,57 M de parámetros y `vision_model` de 303,18 M) con un decodificador Transformer autoregresivo de mezcla de expertos dispersa (MoE) de 12 capas. El decodificador contiene 2,93 B de parámetros dentro de un modelo total de 3,34 B, pero solo activa 6 de 64 expertos enrutados más 2 expertos compartidos (unos 0,5 B de parámetros) por token, sobre una ventana de contexto de 32.768 tokens.

La relevancia del modelo reside en su eficiencia: gracias a la compresión visual en 273 o 1.057 tokens y a un ciclo de vida separado por fases (el codificador visual se desactiva tras la fase de codificación), puede ejecutarse en hardware de consumo, desde CPU con 5,7–6,4 GB de RAM hasta GPU con 982,7 MB–2,28 GB de VRAM. Se distribuye con licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con MoE dispersa (12 capas: 1 densa + 11 MoE) + codificador visual de doble flujo (ViT) |
| Parámetros totales | 3.336,11 M (3,34 B) |
| Parámetros activos | ~0,5 B por token (6 de 64 expertos enrutados + 2 compartidos) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | 8-bit (etiqueta del repo); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, 3.043,3 MB en total) |

## Arquitectura y entrenamiento

El modelo se compone de dos subsistemas. El codificador visual de doble flujo procesa la imagen ráster redimensionándola y rellenándola sobre un lienzo gris neutro de 1024×1024 o 2048×2048 sin teselado, y la comprime en 273 o 1.057 tokens visuales que codifican geometría de trazos, disposición espacial y valores de color. Este codificador incluye un ViT local de 12 capas (768 dim, 12 cabezas, atención con ventana y global) de 95,57 M, un ViT global de 24 capas (1024 dim, 16 cabezas) de 303,18 M y un proyector MLP (2048 → 1280) de 2,62 M.

El decodificador `VanGogh1DecoderModel` es un Transformer autoregresivo de 12 capas con atención multi-cabeza (10 cabezas, dimensión de cabeza 128, RoPE, contexto de 32.768) y vocabulario de 129.280 tokens. La capa 0 usa una FFN densa SwiGLU (1280 → 6848 → 1280) y las 11 capas restantes son MoE con 2 expertos compartidos (intermedio 1792) y 64 expertos enrutados (intermedio 896, top-6). La innovación destacable es el ciclo de vida separado por fases: el codificador visual se activa en RAM de CPU durante la fase 1 para calcular los embeddings y después pasa a modo inactivo (`sam_model=None`), de modo que la decodificación de la fase 2 opera con una sobrecarga de memoria mínima. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de SVG estructurado (elementos `svg`, `g`, `path` en XML) a partir de imágenes ráster.
- Comprensión multimodal imagen-texto (pipeline `image-text-to-text`).
- Codificación de geometría de trazos, disposición espacial y valores de color en tokens visuales compactos.
- Generación autoregresiva de secuencias largas gracias a la ventana de 32.768 tokens.
- Enrutamiento disperso por token mediante MoE, con activación selectiva de expertos.
- Ejecución en CPU y GPU con gestión de memoria por fases (activo/inactivo).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito.
- Capacidades multilingües: no disponible.

## Casos de uso

- Vectorización automática de logotipos e iconos: el modelo convierte un PNG o JPG de un logotipo en un SVG editable, aprovechando la compresión visual en 273 tokens para imágenes de 1024×1024 y la generación de trazos `path` estructurados.
- Digitalización de ilustraciones para impresión: a partir de un ráster de 2048×2048 se generan 1.057 tokens visuales y un SVG escalable, adecuado para artes gráficas que requieren resolución independiente.
- Conversión de mapas y planos en activos web: la salida SVG puede integrarse directamente en páginas web y aplicaciones de mapas interactivos, con menor peso que el ráster original.
- Preparación de datasets vectoriales para diseño: el modelo puede procesar lotes de imágenes en CPU (5,7–6,4 GB de RAM) para generar corpus de SVG etiquetados destinados a entrenar otros modelos.
- Edición vectorial asistida en herramientas de diseño: integrado en un plugin, convierte bocetos ráster en trazados vectoriales que el diseñador puede refinar después.
- Prototipado en hardware de consumo: al requerir solo 982,7 MB–2,28 GB de VRAM en GPU, permite desplegar un servicio de vectorización en estaciones de trabajo con GPU de gama media sin infraestructura dedicada.
- Automatización de pipelines de diseño gráfico: la fase separada de codificación y decodificación facilita encadenar la vectorización con otras etapas de procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un archivo `BENCHMARKS.md` con un informe de calidad y hardware verificado, pero sus cifras no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: 982,7 MB–2,28 GB en GPU; 0,0 MB de VRAM en CPU.
- RAM para ejecución en CPU: aproximadamente 5,7–6,4 GB.
- GPU recomendadas: no se especifican modelos concretos; los requisitos de VRAM indican compatibilidad con GPU de consumo de gama media.
- Cabe en GPU de consumo: sí, según los rangos de VRAM indicados por el autor.
- Opciones de despliegue: transformers con código personalizado (`custom_code`), motor de inferencia offline incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos de generación SVG a partir de imágenes no están cubiertos en los datos disponibles, por lo que la comparativa se indica como no disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo.
- Riesgo de alucinación: no evaluado en la información disponible; la generación autoregresiva de SVG podría producir trazados inexactos o malformados.
- Idiomas soportados: no disponible; la interfaz es principalmente imagen a SVG, pero se desconoce el comportamiento con prompts en distintos idiomas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos completos del repositorio y del código personalizado.
- El modelo requiere `trust_remote_code` al usar código de modelado propio (`modeling_vangogh1.py`, `vangogh1_decoder.py`, `vision_encoder.py`), lo que implica ejecutar código del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni evidencia de uso en producción.
- No se especifican los datos de entrenamiento ni el proceso de alineación, lo que limita la evaluación de robustez y calidad.
- La cuantización solo se documenta en 8-bit; no hay variantes GGUF u otras para despliegue ligero fuera de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/harvadeeplabs/VanGogh-1
- GitHub: https://github.com/harvatechs/VanGogh-1
- Informe de benchmarks (referenciado en el repo): `BENCHMARKS.md` dentro del repositorio de Hugging Face
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
