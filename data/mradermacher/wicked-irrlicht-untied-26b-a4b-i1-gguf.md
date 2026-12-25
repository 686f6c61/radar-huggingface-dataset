# mradermacher/Wicked-Irrlicht-Untied-26B-A4B-i1-GGUF

## Resumen

Wicked-Irrlicht-Untied-26B-A4B-i1-GGUF es una colección de cuantizaciones en formato GGUF, generadas mediante el método de cuantización con importancia (imatrix) de mradermacher, a partir del modelo base armstrong64/Wicked-Irrlicht-Untied-26B-A4B. El repositorio contiene múltiples niveles de cuantización (desde IQ1_S hasta Q6_K), lo que permite desplegar el modelo en hardware heterogéneo, desde GPUs de consumo hasta servidores de altas prestaciones.

El modelo base tiene aproximadamente 25.970 millones de parámetros (25.97B), según los metadatos del Hub, y su nombre sugiere una arquitectura MoE (Mixture of Experts) con alrededor de 4 mil millones de parámetros activos (notación "A4B"), aunque esta característica no está confirmada explícitamente en la información disponible. La ficha se centra en los artefactos cuantizados y en las implicaciones prácticas de su despliegue, ya que la model card original solo proporciona las etiquetas de los quants generados.

Este repositorio es relevante para desarrolladores que necesitan ejecutar el modelo en local con llama.cpp u otras herramientas compatibles con GGUF, aprovechando cuantizaciones optimizadas con imatrix para preservar la calidad en niveles de compresión agresivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE presumible por la nomenclatura (no confirmada en la informacion disponible) |
| Parametros totales | 25.971.339.550 (~25.97B) |
| Parametros activos | ~4B (segun la notacion "A4B" del nombre, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors del modelo base, presumiblemente) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna, los datos de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO. El nombre del modelo base (Wicked-Irrlicht-Untied-26B-A4B) indica un total de ~26B parámetros con ~4B activos, lo que es consistente con una arquitectura de mezcla de expertos (MoE), pero no se proporciona confirmación técnica.

Lo que sí se especifica es el proceso de cuantización: se han generado cuantizaciones GGUF de tipo "weighted/imatrix", lo que implica el cálculo de una matriz de importancia (imatrix) para guiar la cuantización de los tensores, mejorando la calidad de los cuants de baja precisión. El repositorio tiene un tamaño de 82.0 GB, que incluye todos los cuants listados. No se dispone de información sobre innovaciones adicionales como decodificación especulativa, atención lineal, ni detalles de entrenamiento.

## Capacidades

- Generación de texto conversacional (la etiqueta "conversational" está presente en el Hub).
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Soporte para cuantizaciones de diversas precisiones que permiten ajustar calidad y recursos.
- No se dispone de información sobre tool calling, function calling, razonamiento multi-paso, capacidades multilingües, modo thinking, visión o audio.
- Soporte de agentes: no disponible.

## Casos de uso

- Despliegue en local con llama.cpp: el repositorio ofrece cuantizaciones desde IQ1_S hasta Q6_K, lo que permite ejecutar el modelo en máquinas con diferentes capacidades de memoria (desde ~2-4 GB hasta ~17 GB de VRAM/RAM, según la cuantización).
- Integración en aplicaciones de chat conversacional: el modelo está etiquetado como "conversational" y es compatible con endpoints, lo que facilita su uso mediante APIs locales o servidores como llama.cpp server.
- Prototipado rápido de aplicaciones NLP: al disponer de formatos ligeros, se puede iterar en entornos de desarrollo sin necesidad de GPUs de gama alta.
- Evaluación comparativa de cuantizaciones: los múltiples niveles permiten a investigadores medir el impacto de la compresión en la calidad de las respuestas para un modelo de ~26B.
- Uso en entornos con memoria limitada: las cuantizaciones IQ (imatrix) de baja precisión (IQ1/IQ2) permiten, si la arquitectura es MoE con ~4B activos, un equilibrio entre calidad y recursos.
- Experimentación en pipelines de inferencia: el formato GGUF es compatible con herramientas como Ollama, llama.cpp y otros, facilitando la integración en flujos existentes.
- Investigación sobre cuantización con imatrix: el repositorio sirve como referencia de los diferentes niveles generados y puede usarse para estudiar el efecto de la matriz de importancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Para 26B parámetros, los rangos aproximados (sujetos al modelo base) son:
  - IQ1_S/IQ1_M: ~3-5 GB
  - IQ2_*: ~6-9 GB
  - Q3_*: ~10-12 GB
  - Q4_*: ~13-16 GB
  - Q5_*: ~16-19 GB
  - Q6_K: ~20-22 GB
- GPU recomendadas: para cuantizaciones Q5/Q6 se recomienda al menos una GPU con 24 GB (RTX 4090, A10, L40S). Para Q4 puede funcionar en RTX 3090/4090 (24 GB) o RTX 4080 (16 GB) si la arquitectura permite offload. Para cuants bajos, GPUs de 8-12 GB pueden ser suficientes.
- Cabe en GPU de consumo: sí, en cuantizaciones IQ1/IQ2/IQ3 los modelos de ~26B pueden caber en GPUs de 8-12 GB (RTX 3060 12GB, RTX 4070, etc.), dependiendo del contexto y de la implementación.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor que soporte GGUF; también compatible con endpoints (según etiqueta). vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para realizar una comparativa con modelos concretos de la misma categoría. La ausencia de benchmarks, licencia e información de arquitectura impide una comparación rigurosa con alternativas. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos: no se dispone de información sobre sesgos conocidos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación específica en la información disponible.
- Limitaciones de contexto o idioma: el idioma no está especificado; la ventana de contexto no está disponible.
- Licencia: la licencia no está indicada en el repositorio, lo que impide confirmar si permite uso comercial. Es imprescindible verificar la licencia del modelo base (armstrong64/Wicked-Irrlicht-Untied-26B-A4B) antes de cualquier uso en producción.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido ampliamente probado. La falta de model card detallada (solo etiquetas de quants) limita la evaluación de calidad. El tamaño total del repo (82 GB) implica múltiples archivos, y algunos cuants con nombres como "small-IQ4_NL" requieren atención al seleccionar el archivo adecuado. La naturaleza presumiblemente MoE no está confirmada; si no lo fuera, el rendimiento y los requisitos de memoria podrían diferir.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Wicked-Irrlicht-Untied-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/armstrong64/Wicked-Irrlicht-Untied-26B-A4B
