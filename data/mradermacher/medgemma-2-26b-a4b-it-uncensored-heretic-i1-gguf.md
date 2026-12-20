# mradermacher/medgemma-2-26B-A4B-it-UNCENSORED-heretic-i1-GGUF

## Resumen
`medgemma-2-26B-A4B-it-UNCENSORED-heretic-i1-GGUF` es una cuantización GGUF en formato imatrix del modelo `xtools-at/medgemma-2-26B-A4B-it-UNCENSORED-heretic`, una variante "abliterated" o decensurada de un modelo médico de la familia MedGemma de Google. El modelo original tiene 25.233.142.046 parámetros totales (aproximadamente 25,2 B) y la nomenclatura "A4B" sugiere una arquitectura MoE con unos 4 B de parámetros activos, aunque este dato no está confirmado en la información disponible. El autor de la cuantización es mradermacher y el modelo base es un fine-tuning de la comunidad sobre MedGemma.

La relevancia de esta ficha radica en que combina tres características poco habituales: dominio médico, arquitectura de mezcla de expertos de gran tamaño y una modificación "uncensored/heretic" que elimina o reduce las salvaguardas de contenido del modelo original. El repositorio ofrece un abanico muy amplio de cuantizaciones GGUF (desde ~8,4 GB en IQ1_S hasta formatos Q6_K), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores.

Se trata de un modelo multimodal (la model card indica que es un modelo de visión y que los ficheros mmproj están en el repositorio estático). El idioma declarado es inglés (`en`). La licencia es `health-ai-developer-foundations`, con enlace a los términos de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), inferida de la nomenclatura "A4B"; detalles no disponibles |
| Parámetros totales | 25.233.142.046 (~25,2 B) |
| Parámetros activos | ~4 B (inferido de "A4B"; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (lista parcial del README) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `health-ai-developer-foundations` (términos de Google Health AI Developer Foundations) |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna más allá de la nomenclatura "26B-A4B", que apunta a un modelo de mezcla de expertos con ~26 B de parámetros totales y ~4 B activos. El modelo es multimodal (visión), según la nota de la model card que indica que los ficheros `mmproj` están en el repositorio estático. El modelo base `medgemma-2-26B-A4B-it-UNCENSORED-heretic` es a su vez una variante "heretic/abliterated" de un modelo MedGemma, es decir, un modelo médico ajustado para eliminar o reducir los mecanismos de rechazo de contenido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. La cuantización es de tipo imatrix (importance matrix), generada por mradermacher con la herramienta de cuantización de llama.cpp, lo que mejora la calidad respecto a cuantizaciones estáticas del mismo tamaño.

## Capacidades
- Generación de texto y razonamiento en dominio médico (el modelo base está etiquetado como `medical` y `medical-reasoning`).
- Capacidades multimodales de visión (modelo de visión; requiere ficheros mmproj del repositorio estático).
- Conversación multi-turno (`conversational`).
- Modelo "uncensored/heretic": reduce o elimina los rechazos de contenido del modelo original, lo que permite respuestas sobre temas que el modelo base rechazaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo "thinking": no disponible en la información proporcionada.

## Casos de uso
- Asistente clínico de apoyo a la decisión: el modelo puede procesar texto e imágenes médicas (radiografías, informes) y generar resúmenes o hipótesis diagnósticas en inglés, aprovechando su especialización en razonamiento médico.
- Análisis de documentación clínica: extracción y resumen de historiales, notas de evolución y resultados de laboratorio en conversaciones multi-turno con contexto largo (longitud exacta no disponible).
- Educación médica y simulación: generación de casos clínicos, preguntas de examen y explicaciones detalladas para estudiantes, con la ventaja de que la variante "uncensored" permite abordar temas sensibles sin rechazos.
- Investigación en seguridad de modelos médicos: el modelo sirve como caso de estudio para evaluar el impacto de la eliminación de salvaguardas en un dominio de alto riesgo como la salud.
- Despliegue en hardware de consumo: gracias a las cuantizaciones GGUF desde ~8,4 GB (IQ1_S) hasta ~16,9 GB (Q4_K_M), puede ejecutarse en GPUs de consumo como RTX 4090 (24 GB) con cuantizaciones Q4_K_M o superiores, o en equipos con 16 GB de VRAM usando Q4_K_S.
- Integración en pipelines de inferencia local con llama.cpp u Ollama: el formato GGUF y la disponibilidad de ficheros imatrix permiten desplegar el modelo en entornos sin conexión o con requisitos de privacidad de datos médicos.
- Prototipado de aplicaciones de visión médica: al ser un modelo multimodal, puede usarse para tareas de descripción de imágenes médicas y respuesta a preguntas visuales (VQA) en inglés, siempre que se incluyan los ficheros mmproj.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (según tamaño de cuantización):
  - IQ1_S (~8,4 GB): ~10 GB de VRAM.
  - IQ2_M (~10,5 GB): ~12 GB de VRAM.
  - IQ3_S (~12,3 GB): ~14 GB de VRAM.
  - Q4_K_S (~15,6 GB): ~17-18 GB de VRAM.
  - Q4_K_M (~16,9 GB): ~18-19 GB de VRAM.
  - Q6_K (tamaño no listado en el fragmento): superior a 20 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para cuantizaciones Q4_K_M o superiores; RTX 3090 (24 GB) equivalente; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para Q4_K_S o inferiores.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M; en GPUs de 16 GB con Q4_K_S; en GPUs de 12 GB con IQ3_S o inferiores.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, LM Studio, y servidores compatibles con GGUF. Para el modelo base en transformers, vLLM o TGI (no confirmado para esta variante cuantizada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-26B-A4B-it-UNCENSORED-heretic-i1-GGUF (este) | ~25,2 B totales / ~4 B activos (inferido) | no disponible | no disponible | health-ai-developer-foundations | GGUF en HF |
| medgemma-2-26B-A4B-it-UNCENSORED-heretic (base) | ~25,2 B totales | no disponible | no disponible | health-ai-developer-foundations | transformers en HF |
| MedGemma original (Google) | no disponible | no disponible | no disponible | health-ai-developer-foundations | HF |
| Modelos médicos GGUF de 7-8 B (p. ej. variantes de Llama/Mistral fine-tuned) | ~7-8 B | variable | no disponible | variable | GGUF en HF |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa rigurosa con alternativas. La comparación se limita a parámetros, licencia y formato de disponibilidad.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo médico entrenado principalmente en inglés, es probable que tenga sesgos de dominio y de idioma.
- Riesgo de alucinación: alto en un modelo médico de este tipo, especialmente en la variante "uncensored", que puede generar afirmaciones clínicas sin las salvaguardas del modelo original.
- Limitaciones de contexto o idioma: solo inglés declarado; longitud de contexto no disponible.
- Restricciones de licencia: la licencia `health-ai-developer-foundations` de Google impone términos específicos para uso comercial y clínico; es obligatorio revisar el enlace de la licencia antes de cualquier uso en producción. El uso clínico real puede estar restringido o requerir cumplimiento regulatorio adicional.
- Caveat importante para producción: la modificación "uncensored/heretic" elimina o reduce los rechazos de contenido, lo que la hace inadecuada para aplicaciones clínicas reales sin supervisión humana y controles de seguridad adicionales. No debe usarse como dispositivo médico ni para diagnóstico sin validación profesional.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; la model card recomienda Q4_K_M como opción rápida y recomendada, y Q4_K_S como tamaño/velocidad/calidad óptimos.
- El repositorio ocupa 301 GB en total, por lo que la descarga completa no es práctica; conviene descargar solo la cuantización deseada.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/mradermacher/medgemma-2-26B-A4B-it-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/medgemma-2-26B-A4B-it-UNCENSORED-heretic
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/medgemma-2-26B-A4B-it-UNCENSORED-heretic-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#medgemma-2-26B-A4B-it-UNCENSORED-heretic-i1-GGUF
- Licencia (Google Health AI Developer Foundations): https://developers.google.com/health-ai-developer-foundations/terms
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
