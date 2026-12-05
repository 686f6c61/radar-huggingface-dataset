# husnainbinmunawar/docfusion-graph-order-residual-experimental

## Resumen

DocFusion graph-order residual (experimental) es un checkpoint de investigación publicado en Hugging Face por el usuario husnainbinmunawar. Se presenta como un candidato acotado y entrenado de forma efectiva para la calibración del orden de lectura (reading-order) dentro del sistema DocFusion. El modelo parte de un DocFusion congelado y añade un flujo de logits de relación y un residual geométrico, sin modificar los pesos de entidad y relación del modelo base. La model card indica que la verificación fresca del experimento ha dado PASS y que la promoción recomendada es PROMOTE_RESEARCH_CANDIDATE.

El interés de esta publicación es acotado y muy específico: no se trata de un modelo de lenguaje generalista, sino de un artefacto experimental que documenta un ajuste sobre la etapa de ordenación de documentos de DocFusion. El autor deja claro que la versión insignia congelada de DocFusion sigue siendo la recomendada para producción y que este release es una evidencia experimental, no una afirmación de rendimiento universal en OCR, PDF o documentos de producción.

La información pública disponible es mínima: el repositorio ocupa 0.0 GB, no declara pipeline, licencia ni idiomas, y no incluye arquitectura, tamaño de parámetros ni longitud de contexto. Cualquier dato de ese tipo debe considerarse no disponible a partir de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se describe un flujo de logits de relación congelado y un residual geométrico sobre DocFusion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamaño del repo: 0.0 GB) |

## Arquitectura y entrenamiento

La model card describe el artefacto como un candidato de investigación para la calibración del orden de lectura de DocFusion. Técnicamente, se apoya en un flujo de logits de relación congelado y en un residual geométrico; los pesos de entidad y relación del modelo base no se modifican. Es decir, el entrenamiento se limita a la etapa de ordenación, no al extractor de entidades ni al de relaciones.

El experimento se identifica como `docfusion-graph-order-residual-1796293360` y reporta una verificación fresca con resultado PASS. La partición de datos indicada es de 49 documentos para ajuste, 13 para selección y 18 documentos no tocados para evaluación. El checkpoint candidato tiene SHA-256 `adadb7e8ba026ba20a70762040722cb5904ea4063ee8d3ace35ce71a0c42e8ab`. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO; esos datos no están disponibles.

## Capacidades

- Calibración del orden de lectura en documentos procesados por DocFusion, mediante un residual geométrico y logits de relación.
- Trabajo sobre un DocFusion congelado: no altera los pesos de entidad ni de relación del modelo base.
- Evaluación acotada sobre un conjunto de documentos no tocados (18 documentos) según la model card.
- Verificación reproducible del checkpoint mediante hash SHA-256.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documenta modo thinking ni soporte de audio.

## Casos de uso

- Investigación en ordenación de documentos: el checkpoint sirve para reproducir y auditar el experimento de calibración de reading-order sobre DocFusion, usando la partición de 49/13/18 documentos indicada.
- Validación de pipelines de extracción documental: permite comprobar si el residual geométrico mejora la secuencia de lectura antes de promover cambios al DocFusion insignia.
- Control de regresiones en OCR/PDF: al ser un candidato acotado, se puede usar como referencia experimental frente a la versión congelada de producción.
- Reproducibilidad de experimentos: el hash del checkpoint y la etiqueta del experimento permiten fijar exactamente el artefacto evaluado en un informe interno.
- Evaluación de la etapa de relación: dado que los pesos de entidad y relación no cambian, sirve para aislar el efecto del flujo de logits de relación en el orden final.
- Docencia o estudio de técnicas de calibración post-hoc: el planteamiento de residual geométrico sobre un modelo congelado es un ejemplo concreto de ajuste acotado sin reentrenamiento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una verificación fresca con resultado PASS y la partición de documentos (49 de ajuste, 13 de selección, 18 no tocados), sin métricas numéricas de precisión, F1 ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponible.
- Nota: el tamaño del repositorio es de 0.0 GB según Hugging Face, lo que sugiere que el artefacto publicado no incluye pesos de un modelo de gran tamaño, pero no se confirma en la model card.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (calibración de orden de lectura sobre DocFusion) ni datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es un release experimental de evidencia, no una versión de producción; el propio autor recomienda el DocFusion insignia congelado para producción.
- No se declara licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- No se declaran idiomas soportados ni pipeline, lo que impide garantizar cobertura multilingüe o compatibilidad con herramientas estándar.
- La evaluación se limita a 18 documentos no tocados; la muestra es pequeña y no permite extrapolar a dominios documentales amplios.
- No hay métricas de benchmarks publicadas, por lo que no se puede cuantificar la mejora frente al modelo base.
- No se documentan sesgos, riesgos de alucinación ni comportamiento fuera del dominio de ordenación de documentos.
- El estado PASS de la verificación se refiere al protocolo interno del experimento, no a una validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/husnainbinmunawar/docfusion-graph-order-residual-experimental
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
