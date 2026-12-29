# mradermacher/Qwen3.5-4B-RANA-abliterated-i1-GGUF

## Resumen

Qwen3.5-4B-RANA-abliterated-i1-GGUF es una recopilación de cuantizaciones GGUF del modelo abliterant/Qwen3.5-4B-RANA-abliterated, publicada por el usuario mradermacher. Se trata de una variante "abliterated" (con las direcciones de rechazo eliminadas mediante edición de pesos) del Qwen3.5 de 4.326.350.848 parámetros, que mantiene las capacidades de visión y razonamiento ("thinking") del modelo original de Qwen.

El repositorio ofrece cuantizaciones ponderadas mediante imatrix (algoritmo de cuantización que minimiza el error de reconstrucción usando datos de calibración), lo que permite ejecutar un modelo multimodal de 4B en hardware de consumo con calidades que van desde 1,6 GB (i1-IQ1_S) hasta 3,7 GB (i1-Q6_K). Es relevante para desarrolladores que necesitan un modelo conversacional y multimodal sin filtros editoriales, ejecutable en local con llama.cpp u Ollama.

La licencia es Apache 2.0, y la versión cuantizada conserva la etiqueta de idioma inglés del modelo base. El repositorio contiene 55,8 GB en total y acumula 6.852 descargas desde su publicación el 26 de diciembre de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) con modo de razonamiento, según etiquetas del repositorio |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; además de fichero imatrix y cuantizaciones estáticas en el repositorio hermano |
| Idiomas soportados | en (inglés, según metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original Qwen3.5-4B. Los metadatos indican que es un modelo de lenguaje y visión ("vision-language"), con modo de razonamiento ("thinking") y orientado a conversación. La variante "RANA-abliterated" procede de abliterant/Qwen3.5-4B-RANA-abliterated, una edición que elimina las direcciones de rechazo en los pesos (técnica de abliteration), de modo que el modelo deja de negarse a responder a contenido que el original filtraría.

Sobre esta base, mradermacher ha generado las cuantizaciones i1 (ponderadas con imatrix), que preservan mejor la calidad que las cuantizaciones estáticas a igual tamaño. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento extendido (modo "thinking", gestionado con etiquetas think).
- Capacidades de visión (el repositorio está etiquetado como "vision-language"; los ficheros mmproj, si existen, están en el repositorio estático hermano).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Contenido sin filtrado editorial (variante abliterated).

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede ejecutarse en un portátil o estación de trabajo con GPU de consumo gracias a las cuantizaciones de 2,7–3,3 GB (i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_M), manteniendo la fluidez conversacional de un modelo de 4B.
- Análisis de imágenes sin restricciones editoriales: al ser una variante abliterated de un modelo vision-language, es adecuado para tareas de descripción de imágenes o extracción de información visual en contextos donde el filtrado de contenido resulta problemático.
- Investigación sobre seguridad y edición de modelos: la abliteration y las cuantizaciones asociadas sirven para estudiar cómo persisten los comportamientos al cuantizar y cómo afecta la eliminación de direcciones de rechazo a la calidad.
- Prototipado de pipelines de generación de texto con razonamiento: el modo "thinking" permite generar cadenas de razonamiento antes de la respuesta final, útil para tareas que exigen justificación explícita.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ3_S y IQ4_XS (2,3–2,7 GB) permiten servirlo en equipos con 4–8 GB de VRAM o en CPU con llama.cpp.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 25 variantes más el fichero imatrix, lo que permite medir el impacto de cada cuantización en la calidad y la velocidad en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (inferencia): entre 1,6 GB (i1-IQ1_S) y 3,7 GB (i1-Q6_K) solo para los pesos; hay que sumar la caché KV y, en tareas de visión, los ficheros mmproj del repositorio estático.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con holgura; también puede ejecutarse en CPU con llama.cpp (el tamaño de 2,7–3,3 GB, i1-Q4_K_S o i1-Q4_K_M, es el punto de equilibrio recomendado).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para cuantizaciones Q4; con menos de 6 GB usar IQ3 o inferencia parcial en CPU.
- Opciones de despliegue: llama.cpp, Ollama (con el fichero GGUF correspondiente), así como servidores compatibles con GGUF; la cuantización i1-IQ4_XS, i1-Q4_K_S e i1-Q4_K_M figuran como recomendadas por el autor para tamaño, velocidad y calidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. A efectos prácticos, las alternativas de la misma categoría son el modelo base abliterant/Qwen3.5-4B-RANA-abliterated (mismos pesos sin cuantizar, requiere más VRAM) y las cuantizaciones estáticas de mradermacher/Qwen3.5-4B-RANA-abliterated-GGUF (sin "i1", mismas variantes de calidad pero peor preservación de calidad que las cuantizaciones ponderadas por imatrix).

## Limitaciones y advertencias

- La variante abliterated elimina las direcciones de rechazo, por lo que el modelo puede generar contenido sensible, ofensivo o peligroso que el Qwen3.5 original evitaría; requiere supervisión y filtrado externos.
- Riesgo de alucinación propio de un modelo de 4B, agravado por las cuantizaciones de menor precisión (IQ1, IQ2, Q2_K), que el propio autor califica como "very low quality" o "for the desperate".
- Idiomas: la model card solo declara inglés; no hay datos de rendimiento en castellano.
- Longitud de contexto: no disponible; conviene consultar la model card del modelo base.
- Las aplicaciones de visión necesitan ficheros mmproj adicionales, que están en el repositorio estático y no en el de cuantizaciones ponderadas i1.
- Licencia Apache 2.0 para los pesos; no obstante, el uso en producción exige revisar las implicaciones de desactivar los mecanismos de rechazo del modelo original.
- El repositorio ocupa 55,8 GB; descargar el conjunto completo no es necesario: basta elegir una cuantización concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-4B-RANA-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen3.5-4B-RANA-abliterated-GGUF
- Página de resumen y descargas de mradermacher: https://hf.tst.eu/model#Qwen3.5-4B-RANA-abliterated-i1-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
