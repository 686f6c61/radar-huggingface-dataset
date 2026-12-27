# mradermacher/Cydonia-24B-v4.3-uncensored-i1-GGUF

## Resumen

Cydonia-24B-v4.3-uncensored en formato i1-GGUF es una reedición cuantizada del modelo base Cydonia-24B-v4.3-uncensored, publicada por mradermacher, un autor muy conocido en el ecosistema de Llama.cpp por producir cuantizaciones consistentes y verificadas. La ficha se refiere al repositorio `mradermacher/Cydonia-24B-v4.3-uncensored-i1-GGUF`, que distribuye múltiples variantes GGUF del modelo original, generadas con el método i1 (imatrix ponderada).

El modelo base está orientado a conversación sin rechazo (uncensored), lo que lo hace relevante para desarrolladores que necesitan un asistente local sin políticas de seguridad restrictivas en aplicaciones creativas o análisis de contenido sensible. El tamaño aproximado de 24.000 millones de parámetros lo sitúa en la categoría de modelos densos de gama alta para ejecución local, aunque el repositorio no aporta los metadatos completos de arquitectura, licencia ni contexto.

La información disponible del repositorio es muy escasa: no se han publicado detalles sobre el pipeline, licencia o idiomas, ni descargas ni uso significativo (0 descargas según los metadatos de Hugging Face en la fecha de creación). El valor principal del repo es la disponibilidad de archivos GGUF listos para usar en motores como llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repo no declara arquitectura; el nombre indica 24B parámetros) |
| Parametros totales | ~24B en el modelo base; el Hub reporta 5.000.760 parámetros en pesos parciales (probablemente un shard o metadato incompleto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, small-IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix i1) |

## Arquitectura y entrenamiento

No se dispone de información pública en el repositorio sobre la arquitectura interna del modelo base Cydonia-24B-v4.3-uncensored (ni sobre si es transformer denso, MoE o híbrido), ni sobre el número de tokens de entrenamiento, la composición del dataset o si se aplicaron fases de alineación como RLHF o DPO. El nombre sugiere un modelo denso de 24B parámetros, pero no hay confirmación explícita.

La contribución técnica de esta ficha se limita al proceso de cuantización: mradermacher ha generado variantes i1 a partir de los pesos originales del modelo base utilizando matrices de importancia (imatrix) ponderadas, lo que típicamente produce cuantizaciones de menor pérdida de calidad que los métodos uniformes. El pipeline de conversión indica `convert_type: hf` y `quantize_version: 2`, con `output_tensor_quantised: 1`, lo que confirma que se partió de los pesos Hugging Face del modelo original para producir los GGUF.

## Capacidades

- No hay ficha técnica detallada del modelo base en el repositorio; las capacidades exactas no están documentadas.
- El sufijo "uncensored" indica que el modelo base está ajustado para minimizar rechazos y respuestas evasivas, adecuado para aplicaciones creativas y de análisis sin filtros estrictos.
- Generación de texto y diálogo multi-turno, esperable en un modelo de esta familia y tamaño, aunque no confirmado oficialmente.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o thinking mode: no disponibles.

## Casos de uso

- Asistencia conversacional local: ejecutando el GGUF Q4_K_M en un equipo con GPU consumer (por ejemplo, RTX 3090 o 4090), el modelo puede mantener conversaciones multi-turno sin restricciones de contenido, útil para prototipos de chatbots privados que no dependan de API externa.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa con temáticas sensibles donde los modelos alineados suelen rechazar peticiones; el ajuste uncensored permite mayor libertad expresiva.
- Análisis de contenido sensible: clasificación o resumen de textos que otros modelos rechazan por políticas de seguridad (por ejemplo, foros de discusión con lenguaje ofensivo o textos históricos controvertidos).
- Desarrollo de personajes y role-playing local: el modelo puede poblar aplicaciones de RPG o simulación de personajes con personalidad, sin latencia de red, en un entorno de escritorio.
- Prototipado de investigación sobre alineación: comparar respuestas de un modelo uncensored frente a uno alineado permite estudiar tasas de rechazo y sesgo como línea base en estudios de seguridad.
- Inferencia offline en portátiles con GPU media: gracias a cuantizaciones Q3_K_M o IQ3_M (~10-12 GB), es viable ejecutar el modelo en portátiles con 12-16 GB de VRAM para tareas de resumen y extracción de información sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene ~24B parámetros. Las cuantizaciones i1 disponibles van desde Q6_K (~18-20 GB de VRAM) hasta IQ1_S (~4-5 GB), pasando por Q4_K_M (~14-15 GB), Q5_K_M (~16-17 GB) y Q3_K_M (~11-12 GB).
- GPU recomendadas: A100 80 GB o H100 para los formatos de mayor precisión (Q6_K); RTX 4090 24 GB ejecuta cómodamente Q4_K_M, Q5_K_M y algunas Q6_K; RTX 3090 24 GB ofrece un perfil similar.
- GPU consumer: sí, cabe en RTX 3090/4090 24 GB con Q4_K_M/Q5_K_M; en GPU de 12 GB solo caben IQ3_M o Q3_K_M; en 8 GB, IQ2_M o IQ2_S con calidad degradada.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), LM Studio, Text Generation WebUI, KoboldCpp y vLLM (con soporte GGUF limitado según versión).
- Latencia y throughput estimados: no disponibles. Como referencia orientativa, un 24B denso en Q4_K_M sobre RTX 4090 suele ofrecer entre 20 y 40 tokens/s en generación, pero no hay datos medidos publicados para este repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cydonia-24B-v4.3-uncensored (i1-GGUF) | ~24B | no disponible | GGUF i1 | no disponible | Hugging Face (mradermacher) |
| Cydonia-24B-v4.3-uncensored (base) | ~24B | no disponible | safetensors HF | no disponible | Hugging Face (spellbreak) |
| Mistral Small 24B / Gemma 2 27B / Qwen2.5 32B | 24-32B | 32K-128K | GGUF, safetensors | Apache 2.0 / Gemma / Apache 2.0 | Hugging Face y múltiples mirrors |

La comparativa con alternativas de la misma categoría (24-32B densos) no puede establecerse en términos de benchmark porque este repo no publica métricas; las alternativas mencionadas son modelos ampliamente documentados con benchmarks públicos, pero su comparación cuantitativa con Cydonia no está disponible. El diferenciador de este repo es exclusivamente el ajuste uncensored y la oferta completa de cuantizaciones i1.

## Limitaciones y advertencias

- Sesgos conocidos: al ser uncensored, el modelo puede reproducir contenido ofensivo, violento o sesgado sin filtrar; requiere supervisión en producción.
- Riesgo de alucinación: sin datos de benchmarks ni de entrenamiento publicados, no es posible cuantificar la tasa de alucinación; modelos cuantizados agresivamente (IQ1, IQ2, Q2) degradan notablemente la coherencia.
- Licencia no disponible: no se puede confirmar si permite uso comercial; hay que consultar el modelo base antes de usarlo en producción.
- Idioma y contexto: no disponibles; se desconoce si soporta español de forma nativa o si el contexto es corto (posible 4K-8K si es heredado de Llama-like).
- Repositorio con 0 descargas y metadatos incompletos: no hay garantía de mantenimiento, trazabilidad ni validación comunitaria de los archivos publicados.
- Cuantizaciones muy bajas (IQ1, IQ2) pueden producir errores gramaticales, repeticiones y pérdida de instrucciones; recomendable Q4_K_M o superior para uso real.
- El modelo base declara "uncensored", pero no se documentan las técnicas de entrenamiento ni el dataset; esto limita la reproducibilidad y el análisis de seguridad.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/Cydonia-24B-v4.3-uncensored-i1-GGUF
- Modelo base: https://huggingface.co/spellbreak/Cydonia-24B-v4.3-uncensored
- Perfil del autor: https://huggingface.co/mradermacher
- Documentación de llama.cpp (formato GGUF): https://github.com/ggerganov/llama.cpp
