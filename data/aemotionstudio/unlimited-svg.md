# AEmotionStudio/Unlimited-SVG

## Resumen

Unlimited-SVG es un modelo de visión-lenguaje desarrollado por Baidu que convierte imágenes en código SVG estructurado. La versión aquí descrita es un espejo sin modificaciones publicado por AEmotionStudio, que aloja los pesos originales para garantizar que sus herramientas instalen exactamente la revisión con la que fueron probadas (commit `b639846504cd82058351bd2db65da17c4a848b6c`).

El modelo se construye sobre la arquitectura `deepseek_vl_v2` y se distribuye en formato `safetensors` con 3.336.106.240 parámetros (aproximadamente 3,34 mil millones), lo que lo sitúa en la categoría de modelos visión-lenguaje de tamaño medio. Su tarea principal es la vectorización automática de imágenes raster a SVG, un problema históricamente resuelto con herramientas heurísticas (como Potrace o VTracer) que producen resultados limitados en escenas complejas.

Su relevancia radica en aplicar un modelo generativo multimodal a una tarea de salida estructurada y verificable: el SVG resultante es editable, escalable y adecuado para flujos de diseño, documentación técnica y pipelines de activos gráficos. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `deepseek_vl_v2` (vision-language, `custom_code`) |
| Parametros totales | 3.336.106.240 (~3,34 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (Copyright (c) 2026 Baidu) |
| Formato de pesos | `safetensors` (`model-00001-of-000001.safetensors`, 6,67 GB) |
| Pipeline | `image-text-to-text` |
| Libreria | `transformers` |
| Tamano del repo | 6,7 GB |
| Modelo base | `baidu/Unlimited-SVG` |

## Arquitectura y entrenamiento

La arquitectura declarada es `deepseek_vl_v2`, un diseño visión-lenguaje que combina un codificador visual con un modelo de lenguaje para tareas de imagen-a-texto. El pipeline asignado es `image-text-to-text`, coherente con la tarea de generar código SVG a partir de una imagen de entrada. El modelo requiere `custom_code`, es decir, la carga depende de código personalizado incluido en el repositorio y no de una configuración estándar de `transformers`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la información proporcionada. El espejo de AEmotionStudio no añade documentación técnica propia: remite a la model card original de Baidu para instrucciones de ejecución y citación.

## Capacidades

- Generación de código SVG estructurado a partir de imágenes de entrada (image-to-svg).
- Procesamiento visión-lenguaje en el pipeline `image-text-to-text`.
- Salida editable y escalable en formato vectorial, apta para posprocesado.
- Capacidad de razonamiento multimodal implícita en la arquitectura `deepseek_vl_v2`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): visión confirmada por la tarea; otras no disponibles.

## Casos de uso

- Vectorización de logotipos y marcas: el modelo convierte un logotipo rasterizado en SVG editable, lo que permite reescalado sin pérdida y modificación de colores o trazados en herramientas de diseño.
- Digitalización de iconografía para sistemas de diseño: integrado en un pipeline que procesa lotes de iconos PNG y devuelve SVG normalizados para su uso en librerías de componentes.
- Reconstrucción de diagramas técnicos: a partir de capturas de diagramas de arquitectura o esquemas, el modelo genera SVG que pueden corregirse manualmente y versionarse en repositorios.
- Generación de activos para documentación: conversión automática de ilustraciones rasterizadas en documentación técnica a SVG ligero, reduciendo el peso de las páginas y mejorando la nitidez en pantallas de alta densidad.
- Preparación de datos para impresión y corte: vectorización de formas y siluetas para flujos de corte láser o impresión a gran escala, donde el formato raster no es adecuado.
- Automatización de flujos de diseño gráfico: como paso previo en herramientas que aceptan SVG como entrada (editores vectoriales, generadores de plantillas), el modelo elimina la vectorización manual de bocetos o referencias.
- Enriquecimiento de catálogos de e-commerce: conversión de imágenes de producto o pictogramas a SVG para fichas web ligeras y consistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,34 B de parámetros en `safetensors` (6,67 GB de pesos en precisión de almacenamiento), se estima un mínimo de ~7-8 GB de VRAM en la precisión original; en cuantizaciones de 8 bits o 4 bits (no publicadas por el autor) podría reducirse a rangos de ~4-5 GB y ~2,5-3,5 GB respectivamente, aunque estos valores son estimaciones y no datos oficiales.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría esperar viabilidad en GPUs de gama alta de consumo (RTX 3090/4090, 24 GB) y en aceleradores de datacenter (A100, H100) para mayor margen y throughput.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 12-24 GB de VRAM en precisión original, sujeto a verificación empírica no disponible.
- Opciones de despliegue: `transformers` con `custom_code` (requerido por la arquitectura `deepseek_vl_v2`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, la categoría de modelos visión-lenguaje de ~3 B parámetros incluye familias como Qwen2-VL-2B o PaliGemma, pero no se aportan cifras verificables para comparar en esta ficha.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG (este) | ~3,34 B | no disponible | image-to-svg / image-text-to-text | MIT | Hugging Face (espejo y original) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: al generar código SVG, el modelo puede producir trazados o elementos que no correspondan fielmente a la imagen de entrada; no hay métricas publicadas de fidelidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; se debe conservar el aviso de copyright de Baidu (2026).
- Dependencia de `custom_code`: la carga requiere ejecutar código personalizado del repositorio, lo que implica revisar la confianza en el código antes de desplegarlo en producción.
- Espejo no oficial: esta página es una copia byte a byte de una revisión concreta; Baidu puede haber publicado versiones más recientes con mejoras o correcciones. Para noticias y citación, consultar la página original.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.
- Fecha de creación del espejo: 2026-12-18; verificar la vigencia de la revisión copiada frente al repositorio original.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/AEmotionStudio/Unlimited-SVG
- Modelo original: https://huggingface.co/baidu/Unlimited-SVG
- Revisión copiada: https://huggingface.co/baidu/Unlimited-SVG/tree/b639846504cd82058351bd2db65da17c4a848b6c
- Licencia: https://huggingface.co/AEmotionStudio/Unlimited-SVG/blob/main/LICENSE
- Model card original conservada: README.baidu.md en el repositorio del espejo
