# mradermacher/Lento-1.0-GGUF

## Resumen

Lento-1.0-GGUF es la version cuantizada en formato GGUF del modelo Lento-1.0, publicado por el usuario mradermacher a partir de los pesos originales de RLinf. Se trata de un repositorio de conversión, no de un modelo entrenado por el autor del repo: mradermacher se limita a generar cuantizaciones estáticas del checkpoint original para facilitar su ejecución en entornos de inferencia local compatibles con llama.cpp y derivados.

La información pública disponible es muy limitada. No se especifican en la model card ni la arquitectura, ni el número de parámetros, ni la longitud de contexto, ni los idiomas soportados, ni la licencia. El tamaño del repositorio (1,6 GB) corresponde al conjunto de cuantizaciones generadas, no al tamaño del modelo original, por lo que no debe usarse para inferir el número de parámetros.

Por tanto, esta ficha debe interpretarse como una referencia de disponibilidad del artefacto GGUF y de sus opciones de cuantización, no como una evaluación técnica del modelo subyacente. Cualquier dato de rendimiento, arquitectura o entrenamiento queda marcado como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en formato Hugging Face (convert_type: hf) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo original Lento-1.0 (transformer, MoE, híbrido u otra), ni sobre el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO. La model card del repositorio GGUF no incluye estos datos.

Lo único verificable es el proceso de conversión: se trata de cuantizaciones estáticas (quantize_version: 2, output_tensor_quantised: 1) generadas a partir de los pesos en formato Hugging Face del checkpoint RLinf/Lento-1.0, con el vocabulario preservado (vocab_type no especificado). No se ha aplicado ningún skip sobre componentes multimodales (skip_mmproj vacío), aunque no se confirma que el modelo tenga capacidades multimodales.

## Capacidades

- No se han documentado capacidades específicas del modelo en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- La única capacidad confirmada es la de ejecución en runtimes compatibles con GGUF (llama.cpp y derivados), derivada del formato de pesos.

## Casos de uso

- Inferencia local en CPU o GPU de gama consumer: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en entornos con memoria limitada usando llama.cpp u Ollama, siempre que se valide previamente el comportamiento del modelo original.
- Despliegue en dispositivos edge: las variantes Q3_K_S y Q2_K reducen el peso del artefacto para escenarios con restricciones severas de memoria, a costa de una pérdida de calidad no cuantificada en la información disponible.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes (desde x-f16 hasta Q2_K), lo que permite medir la degradación de calidad entre niveles de cuantización sobre el mismo checkpoint.
- Integración en pipelines de llama.cpp: al ser GGUF estático, puede cargarse directamente en servidores de inferencia basados en llama.cpp sin pasos adicionales de conversión.
- Pruebas de concepto y prototipado: útil para equipos que quieran experimentar con Lento-1.0 sin gestionar los pesos originales en formato Hugging Face.
- Archivado y reproducibilidad: al fijar cuantizaciones concretas, facilita la reproducibilidad de experimentos que dependan de un artefacto GGUF estable.
- Advertencia: ninguno de estos casos puede validarse sin conocer la licencia y las capacidades reales del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (1,6 GB) agrupa todas las cuantizaciones y no permite derivar el tamaño del modelo ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no determinable con los datos aportados.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF (Ollama, servidores basados en llama.cpp). vLLM y TGI no cargan GGUF de forma nativa en todas sus versiones, por lo que requerirían los pesos originales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoría porque se desconoce el tamaño, la arquitectura y la licencia de Lento-1.0.

## Limitaciones y advertencias

- Licencia no especificada: no puede confirmarse el uso comercial ni la redistribución de los pesos cuantizados.
- Idiomas no documentados: no hay garantía de soporte multilingüe.
- Arquitectura y tamaño desconocidos: imposible estimar requisitos de hardware o rendimiento esperado.
- Riesgo de alucinación: no evaluado; sin benchmarks ni model card detallada no puede caracterizarse.
- Sesgos conocidos: no documentados.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.
- Es una conversión de terceros: la calidad de las cuantizaciones depende del pipeline de mradermacher y no ha sido validada por el autor original (RLinf).
- Fecha de creación del repositorio posterior a la consulta habitual de datos (2026-12-14): conviene verificar la vigencia y el estado del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lento-1.0-GGUF
- Modelo original: https://huggingface.co/RLinf/Lento-1.0
- Paper, blog, repositorio de código o demo: no disponible.
