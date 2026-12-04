# Chungulus/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Se trata de una variante "uncensored" (sin las capas de alineación y rechazo habituales) de un modelo de la familia Qwen4 con arquitectura de mezcla de expertos (MoE), con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones de parámetros activos por token según la nomenclatura A3B del nombre.

El modelo es multimodal: la pipeline declarada es image-text-to-text, y el repositorio incluye ficheros de proyección multimodal (mmproj) y ficheros de embeddings (ple) que acompañan a los pesos principales. Esto lo sitúa en la categoría de modelos de lenguaje y visión que aceptan imágenes y texto como entrada y generan texto como salida.

La relevancia de esta ficha es doble: por un lado, documenta un modelo "uncensored" que renuncia deliberadamente a los filtros de seguridad, lo que tiene implicaciones importantes para su uso en producción; por otro lado, el dato real de parámetros en safetensors (20.480.458.752, es decir, unos 20.500 millones) no coincide con el "35B" del nombre, lo que sugiere que la nomenclatura del autor puede referirse a otra métrica o que el modelo base tiene una configuración distinta a la que el nombre indica. El repositorio ocupa 349,6 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según nomenclatura A3B del nombre; detalles no disponibles |
| Parametros totales | 20.480.458.752 (dato real en safetensors); el nombre indica 35B |
| Parametros activos | Aproximadamente 3B según el sufijo A3B del nombre; no confirmado en la información disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base presumiblemente en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de lo que se deduce del nombre: un modelo de mezcla de expertos con unos 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (sufijo A3B). El dato real de parámetros en safetensors (20.480.458.752) contradice esa cifra, por lo que no es posible confirmar la configuración exacta sin consultar el modelo base. La pipeline image-text-to-text y la presencia de ficheros mmproj y ple en el repositorio confirman que se trata de un modelo multimodal con proyección de visión y embeddings de lenguaje.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO u otras técnicas de alineación. El calificativo "uncensored" indica que el modelo base ha sido sometido a algún proceso para eliminar o reducir los mecanismos de rechazo y las capas de seguridad, pero no se documenta el método empleado. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base Qwen4.
- Procesamiento de imágenes y texto (image-text-to-text): acepta entradas multimodales y genera respuestas textuales.
- Capacidad de respuesta sin filtros de contenido (uncensored), lo que incluye la generación de contenido que los modelos alineados rechazarían.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; el modelo base Qwen4 probablemente soporta varios idiomas, pero no se documenta.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un sistema sin capas de rechazo, comparándolo con su versión alineada para analizar qué tipos de contenido se generan y cómo varía la calidad de las respuestas.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativas que aborden temas sensibles sin los bloqueos habituales de los modelos alineados, útil en entornos editoriales controlados.
- Procesamiento de documentos con imágenes: al ser multimodal, puede extraer y resumir información de capturas, diagramas o documentos escaneados en flujos de digitalización.
- Análisis de contenido para moderación: usar el modelo como generador de casos adversarios para entrenar o evaluar sistemas de moderación propios.
- Despliegue local con llama.cpp: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en hardware de consumo, lo que facilita prototipado y pruebas offline sin depender de APIs.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes de cuantización, lo que permite medir el impacto de la compresión en la calidad de las respuestas multimodales para un mismo modelo base.
- Experimentación con modelos MoE en local: al tener pocos parámetros activos por token, es adecuado para estudiar el equilibrio entre calidad y coste computacional en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repositorio y las cuantizaciones, las variantes Q4_K_M y Q5_K_M de un modelo de este tamaño suelen requerir del orden de 20-30 GB de VRAM o memoria unificada, pero esta cifra no está confirmada por el autor.
- GPU recomendadas: no disponibles. Por el tamaño, cabría esperar que las variantes de baja cuantización (Q2_K, Q3_K) pudieran ejecutarse en GPUs de consumo con 16-24 GB (RTX 4090, RTX 3090), y las de alta cuantización en A100 o H100, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente en las cuantizaciones más bajas, sin confirmación.
- Opciones de despliegue: llama.cpp, usando una build compatible con Qwen4 (el autor enlaza una rama concreta de ggml-org/llama.cpp). Para imágenes hay que añadir el proyector F16 con `--mmproj` y los ficheros de embeddings con `--shard` cuando corresponda. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 20,5B reales (35B en el nombre) | No disponible | Apache 2.0 | GGUF | Variante uncensored multimodal |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible | No disponible | Apache 2.0 (según base) | Safetensors presumiblemente | Modelo base del que se derivan las cuantizaciones |
| Modelos Qwen4 alineados de la familia oficial | No disponible | No disponible | No disponible | No disponible | Referencia de comparación; sin datos concretos en la información disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El calificativo "uncensored" implica que el modelo carece de las capas de rechazo y alineación de seguridad habituales; puede generar contenido dañino, ofensivo o ilegal sin filtros.
- Riesgo elevado de alucinación y de respuestas no verificadas, especialmente en temas sensibles donde el modelo no tiene mecanismos de contención.
- La discrepancia entre el nombre (35B) y los parámetros reales en safetensors (20,5B) genera incertidumbre sobre la configuración real y el rendimiento esperado.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que dificulta planificar su uso en producción.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo uncensored puede acarrear riesgos legales y reputacionales según la jurisdicción y el tipo de contenido generado; conviene revisar el fichero LICENSE del repositorio.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado en la misma fecha (2026-12-04), lo que sugiere que no ha sido validado por la comunidad.
- Requiere una build específica de llama.cpp compatible con Qwen4; no se garantiza compatibilidad con otras herramientas de inferencia.
- Los ficheros de embeddings (ple) y el proyector multimodal deben emparejarse correctamente con cada cuantización; un emparejamiento incorrecto puede degradar la calidad o impedir el procesamiento de imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Build de llama.cpp recomendada por el autor: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
