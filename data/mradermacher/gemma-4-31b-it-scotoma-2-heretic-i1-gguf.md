# mradermacher/gemma-4-31B-it-scotoma-2-heretic-i1-GGUF

## Resumen

`mradermacher/gemma-4-31B-it-scotoma-2-heretic-i1-GGUF` es una redistribución en formato GGUF del modelo `sh0ck0r/gemma-4-31B-it-scotoma-2-heretic`, un ajuste fino de tipo "heretic/abliterated" sobre una base Gemma 4 de 31B en su variante instruction-tuned. El autor de la cuantización, mradermacher, es un conocido publicador de quants GGUF de la comunidad open source. El modelo base deriva de la familia Gemma 4 de Google, aunque el fine-tuning concreto (scotoma-2-heretic) no está documentado en la información disponible.

El modelo tiene 30.697.345.596 parámetros (~30,7B) en pesos safetensors y se distribuye en una amplia gama de cuantizaciones imatrix (i1) que van desde IQ1_S (7,3 GB) hasta Q6_K y superiores. Está etiquetado como `uncensored`, `decensored` y `abliterated`, lo que indica que se ha eliminado o reducido el alineamiento de seguridad del modelo original mediante técnicas de abliteración. La model card menciona que es un modelo de visión, con ficheros mmproj disponibles en el repositorio estático.

Es relevante para desarrolladores que necesitan ejecutar localmente un modelo de ~31B con capacidades conversacionales y de visión en hardware de consumo, a costa de asumir los riesgos de un modelo sin alineamiento de seguridad. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a la licencia de Gemma 4 de Google, lo que introduce ambigüedad legal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, detalles no disponibles) |
| Parámetros totales | 30.697.345.596 (~30,7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, entre otras |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de pertenecer a la familia Gemma 4 de Google y ser un transformer de ~30,7B parámetros. No se especifican el número de capas, dimensiones ocultas, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. El modelo base `sh0ck0r/gemma-4-31B-it-scotoma-2-heretic` es un ajuste fino sobre una variante instruction-tuned de Gemma 4, pero no se documentan en la información proporcionada los datos de entrenamiento, el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El aspecto técnico destacable es la metodología de cuantización: mradermacher ha generado cuantizaciones imatrix (i1), que utilizan una matriz de importancia para preservar mejor la calidad en cuantizaciones agresivas. El repositorio incluye también el fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. El etiquetado `heretic`/`abliterated` indica que el fine-tuning se orientó a eliminar el comportamiento de rechazo del modelo original, presumiblemente mediante técnicas de abliteración de direcciones de activación, aunque no se detalla el procedimiento exacto.

## Capacidades

- Generación de texto conversacional en inglés, con formato instruction-tuned.
- Capacidades de visión: la model card indica explícitamente que es un modelo de visión, con ficheros mmproj en el repositorio estático.
- Comportamiento "uncensored": el modelo ha sido modificado para reducir o eliminar rechazos ante peticiones que el modelo original rechazaría.
- Soporte de conversaciones multi-turno (etiqueta `conversational`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling, agentes o modo thinking en la información disponible.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.
- Razonamiento, código y matemáticas: no se documentan explícitamente, aunque al derivar de un modelo instruction-tuned de 31B es razonable esperar capacidades generales, sin datos concretos disponibles.

## Casos de uso

- Despliegue local de un asistente conversacional de ~31B en inglés: gracias a las cuantizaciones i1-Q4_K_M (18,8 GB) o i1-Q4_K_S (17,9 GB), puede ejecutarse en GPUs de consumo con 24 GB de VRAM, ofreciendo un asistente generalista sin dependencia de la nube.
- Investigación sobre alineamiento y seguridad: el modelo es útil para estudiar el efecto de la abliteración en el comportamiento de un modelo de 31B, comparando respuestas con el modelo Gemma 4 original.
- Procesamiento de imágenes con descripción textual: al ser un modelo de visión, puede emplearse para tareas de image captioning o respuesta a preguntas sobre imágenes, cargando el fichero mmproj correspondiente del repositorio estático.
- Generación de contenido creativo sin restricciones: para proyectos donde se requiere texto sin filtros de contenido (ficción, guiones, roleplay), el modelo ofrece respuestas sin los rechazos típicos de modelos alineados.
- Fine-tuning posterior o destilación: el fichero imatrix y las cuantizaciones intermedias permiten experimentar con distintas relaciones calidad/tamaño y servir como base para ajustes adicionales en formato GGUF.
- Evaluación comparativa de cuantizaciones: el amplio rango de quants (desde IQ1_S de 7,3 GB hasta Q6_K) permite medir el impacto de la cuantización en la calidad de un modelo de 31B en tareas concretas.
- Inferencia en CPU o sistemas con poca VRAM: las cuantizaciones IQ2/IQ3 (8,8–14,5 GB) permiten ejecutar el modelo en equipos con 16 GB de RAM/VRAM, a costa de una pérdida notable de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~7,3 GB (i1-IQ1_S) y ~22 GB o más (i1-Q5_K_M en adelante), según la cuantización elegida. La opción recomendada por el autor, i1-Q4_K_M, ocupa 18,8 GB.
- GPU recomendadas: para las cuantizaciones Q4/Q5, una RTX 4090 (24 GB), RTX 3090 (24 GB) o A100/H100 para despliegues de mayor throughput. Para cuantizaciones IQ2/IQ3, GPUs de 12–16 GB como RTX 4070 Ti o RTX 4080.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4_K_M o Q4_K_S; en GPUs de 16 GB con cuantizaciones IQ3 o IQ2.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar. También puede usarse con transformers cargando el modelo base en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-31B-it-scotoma-2-heretic-i1-GGUF (este) | ~30,7B | no disponible | apache-2.0 (ambiguo) | GGUF | Fine-tune abliterated, solo inglés, con visión |
| Gemma 4 31B IT (original de Google) | ~30,7B | no disponible | licencia Gemma | safetensors | Modelo alineado, multilingüe, sin modificaciones |
| mradermacher/gemma-4-31B-it-scotoma-2-heretic-GGUF (static) | ~30,7B | no disponible | apache-2.0 | GGUF | Mismo modelo, cuantizaciones estáticas en lugar de imatrix |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: se ha eliminado o reducido el alineamiento de seguridad, por lo que puede generar contenido dañino, ofensivo o ilegal sin rechazo. No apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación: no se documentan evaluaciones de fidelidad; los modelos abliterated suelen degradar ligeramente la coherencia y el razonamiento respecto al original.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia ambigua: aunque se declara apache-2.0, el enlace de licencia apunta a la licencia de Gemma 4 de Google, que impone restricciones de uso comercial y de redistribución. Es necesario verificar los términos aplicables antes de un uso en producción.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificar experimentalmente el límite real.
- Calidad de las cuantizaciones extremas: las variantes IQ1 e IQ2 (7,3–11 GB) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento en MMLU, HumanEval, GSM8K ni tareas de visión.
- Fecha de creación futura (2026-11-27) en los metadatos: inconsistencia que conviene verificar antes de confiar en la procedencia y vigencia del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-31B-it-scotoma-2-heretic-i1-GGUF
- Modelo base: https://huggingface.co/sh0ck0r/gemma-4-31B-it-scotoma-2-heretic
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/gemma-4-31B-it-scotoma-2-heretic-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#gemma-4-31B-it-scotoma-2-heretic-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
