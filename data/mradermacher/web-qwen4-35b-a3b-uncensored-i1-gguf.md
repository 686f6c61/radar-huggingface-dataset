# mradermacher/Web-Qwen4-35B-A3B-Uncensored-i1-GGUF

## Resumen

Web-Qwen4-35B-A3B-Uncensored-i1-GGUF es una redistribución en formato GGUF de un modelo de lenguaje derivado de la familia Qwen, publicada por el usuario mradermacher. El modelo base es `master-is-six/Web-Qwen4-35B-A3B-Uncensored`, una variante supuestamente "uncensored" (sin los ajustes de alineamiento habituales) de un modelo Qwen de 35B de parámetros totales con 3B activos, lo que indica una arquitectura de mezcla de expertos (MoE) con activación dispersa.

El repositorio contiene únicamente pesos cuantizados en múltiples formatos (desde IQ1_S hasta Q6_K), generados con calibración imatrix a partir de los pesos originales. No se trata de un modelo entrenado desde cero ni de un fine-tuning original del autor del repo, sino de una conversión y cuantización de terceros.

La relevancia es limitada: el modelo base no está documentado en la información disponible (sin model card técnica, sin benchmarks, sin licencia declarada), y el repo acumula 0 descargas en el momento de la consulta. Es un artefacto de cuantización para experimentación, no un modelo recomendado para producción sin evaluación previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del nombre "35B-A3B"; no confirmada en la información disponible) |
| Parámetros totales | 55.518.065.792 (~55,5B según safetensors; el nombre indica 35B, discrepancia no aclarada) |
| Parámetros activos | ~3B (según el sufijo "A3B" del nombre; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); repo de 88,1 GB |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura interna, los datos de entrenamiento, el número de tokens vistos ni el proceso de alineamiento (RLHF, DPO u otros). El nombre del modelo base sugiere una arquitectura Qwen de tipo MoE con 35B de parámetros totales y 3B activos por token, pero esta cifra no coincide con los 55,5B reportados en los metadatos de safetensors, por lo que la configuración real es incierta.

El único detalle técnico verificable es el proceso de cuantización: las 24 variantes GGUF se generaron con calibración "weighted/imatrix", una técnica que optimiza los pesos cuantizados usando estadísticas de activación de un dataset de calibración. Esto mejora la calidad frente a cuantizaciones estándar en bits bajos (IQ2, IQ1), pero no aporta información sobre el entrenamiento del modelo original.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repo.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que indica que puede servirse mediante infraestructura compatible con la API de Hugging Face.
- Presunta ausencia de filtros de alineamiento ("uncensored"), sin verificación independiente.
- Soporte de tool calling, visión, agentes, modo thinking o multilingüismo: no disponible.

## Casos de uso

- Experimentación con cuantizaciones extremas: comparar la degradación de calidad entre IQ1_S, IQ2_M y Q6_K sobre el mismo modelo base para estudiar el impacto de la cuantización en tareas de generación libre.
- Investigación sobre alineamiento y censura: evaluar empíricamente qué comportamientos emergen en un modelo "uncensored" frente a su contraparte alineada, en un entorno controlado y con supervisión.
- Despliegue local en hardware de consumo: las variantes Q2_K o IQ2 permiten cargar un modelo de gran tamaño en GPU con 8-12 GB de VRAM, útil para prototipos offline.
- Generación creativa sin restricciones temáticas: escritura de ficción o guiones donde los filtros de seguridad estándar resultan limitantes, siempre con revisión humana.
- Pruebas de robustez y red teaming: usar el modelo como sujeto de pruebas para identificar fallos de seguridad antes de desplegar sistemas propios.
- Benchmarking de pipelines de cuantización: validar el impacto de la calibración imatrix frente a cuantizaciones estándar en un modelo MoE de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy variable según cuantización. Las variantes IQ1/IQ2 pueden ocupar del orden de 15-20 GB; Q4_K_M en torno a 30-35 GB; Q6_K por encima de 45 GB (estimaciones a partir del tamaño del repo y la relación típica bits/parámetro; no confirmadas).
- GPU recomendadas: A100 80GB o H100 para las cuantizaciones altas (Q5, Q6); RTX 4090 (24 GB) viable para Q2/Q3 con offload parcial; RTX 3090/4080 para cuantizaciones bajas.
- Cabe en GPU de consumo: sí, en las variantes IQ1_S a Q3_K_M con 24 GB o menos, a costa de degradación de calidad.
- Despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (llama-server); vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-i1-GGUF | ~55,5B (3B activos, según nombre) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen2.5-32B-Instruct (referencia de la familia) | 32B densos | 128K | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |
| Mixtral-8x7B-Instruct (MoE comparable) | 46,7B (12,9B activos) | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |

La comparación es aproximada: el modelo evaluado carece de documentación que permita verificar contexto, licencia o rendimiento frente a alternativas consolidadas.

## Limitaciones y advertencias

- El modelo base no tiene model card técnica publicada: se desconoce el dataset de entrenamiento, el proceso de alineamiento y los sesgos potenciales.
- La etiqueta "uncensored" implica ausencia de filtros de seguridad; el modelo puede generar contenido dañino, ilegal o engañoso sin las salvaguardas habituales.
- Riesgo elevado de alucinación no cuantificado; sin benchmarks no hay evidencia de fiabilidad.
- Discrepancia entre el nombre (35B) y los parámetros reales (55,5B): la arquitectura y el número de expertos no están confirmados.
- Licencia no declarada: no se puede garantizar el uso comercial; en la práctica, la ausencia de licencia equivale a ausencia de permiso explícito.
- Las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; no recomendadas para producción.
- Sin datos de idiomas soportados: el rendimiento en castellano es desconocido.
- 0 descargas y 1 like: sin validación por parte de la comunidad.
- Repo de 88,1 GB: requiere espacio en disco considerable incluso para descargar una sola variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Web-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
