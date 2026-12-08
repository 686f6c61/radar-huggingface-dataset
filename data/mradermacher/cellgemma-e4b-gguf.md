# mradermacher/cellgemma-e4b-GGUF

## Resumen

CellGemma E4B es un modelo de lenguaje especializado en biología computacional, concretamente en el análisis de datos de célula única (single-cell) y predicción de perturbaciones génicas. Lo desarrolla Google como parte de la familia Gemma 4, y esta ficha concreta corresponde a la cuantización GGUF realizada por mradermacher del modelo original `google/cellgemma-e4b`. El modelo resuelve el problema de razonar sobre expresiones génicas y transcriptómica directamente en lenguaje natural, una tarea históricamente reservada a pipelines bioinformáticas especializadas.

Con 7.730.531.626 parámetros totales (aproximadamente 7,7 mil millones), el modelo se distribuye en formato GGUF con múltiples niveles de cuantización (desde Q2_K hasta f16), lo que permite ejecutarlo en hardware de consumo. La licencia Apache 2.0 facilita su uso comercial y su integración en herramientas de investigación.

Es relevante ahora porque combina un modelo base de propósito general (Gemma 4) con capacidades específicas de dominio biológico, ofreciendo una vía accesible para investigadores que necesitan asistencia automatizada en análisis transcriptómico sin depender de infraestructura propietaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B) |
| Parámetros totales | 7.730.531.626 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K (estáticas); también IQ4_XS e imatrix/weighted en repo i1 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 de Google, una familia de transformers densos. La variante E4B corresponde a una especialización orientada a datos biológicos (single-cell, transcriptómica, predicción de perturbaciones y expresión génica), según los tags de la model card. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO, ya que la model card del repositorio de cuantización no incluye esa información.

La innovación principal de esta ficha es la cuantización realizada por mradermacher mediante su pipeline estándar (convert_type hf, quantize_version 2, output_tensor_quantised 1), que genera versiones GGUF estáticas y una variante con imatrix para quienes priorizan calidad por bit. El modelo base conserva la arquitectura del Gemma 4 original; la cuantización no altera la topología, solo la precisión numérica de los pesos.

## Capacidades

- Generación de texto y razonamiento sobre contenido biológico y transcriptómico.
- Análisis de datos de célula única (single-cell) y expresión génica.
- Predicción de perturbaciones génicas a partir de descripciones o datos de entrada.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad especial: dominio específico de biología computacional (transcriptómica, perturbaciones).

## Casos de uso

- Análisis exploratorio de datos single-cell: el modelo puede interpretar matrices de expresión génica descritas en texto y generar hipótesis sobre tipos celulares o estados, adecuado por su especialización en transcriptómica.
- Predicción de perturbaciones génicas: útil en investigación para anticipar el efecto de knockouts o tratamientos sobre perfiles de expresión, gracias a su entrenamiento orientado a perturbation-prediction.
- Asistencia en redacción de informes bioinformáticos: el modelo puede resumir resultados de análisis de expresión y proponer interpretaciones biológicas en inglés.
- Docencia e investigación en biología computacional: sirve como apoyo para explicar conceptos de transcriptómica y expresión génica de forma interactiva.
- Integración en pipelines de análisis con GGUF: al ejecutarse con llama.cpp u Ollama, puede incorporarse a flujos locales de investigación sin enviar datos sensibles a la nube.
- Prototipado rápido en laboratorios con hardware de consumo: las cuantizaciones Q4_K_M (5,6 GB) permiten desplegar el modelo en estaciones de trabajo con GPU de gama media para experimentación.
- Generación de código de análisis biológico: aunque no confirmado explícitamente, un modelo Gemma 4 especializado puede asistir en la escritura de scripts de procesamiento de datos ómicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~4,7 GB; Q4_K_M ~5,6 GB; Q6_K ~6,5 GB; Q8_0 ~8,4 GB; f16 ~15,6 GB.
- GPU recomendadas: para f16, GPU con 16 GB o más (RTX 4090, A100, H100). Para Q4_K_M, GPU con 6-8 GB (RTX 3060, RTX 4060, etc.).
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones (Q2_K a Q6_K) en GPUs con 6-8 GB de VRAM; f16 requiere 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (transformers con soporte GGUF, endpoints_compatible según tags).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| cellgemma-e4b-GGUF (este) | 7,73 B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| google/cellgemma-e4b (base) | 7,73 B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Gemma 4 E4B estándar | ~7,7 B (estimado) | no disponible | Apache 2.0 | safetensors/GGUF | Hugging Face |
| Modelos biológicos especializados comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado principalmente en inglés, puede presentar sesgos lingüísticos y culturales.
- Riesgo de alucinación: presente como en cualquier LLM; en dominio biológico, las predicciones de perturbaciones o interpretaciones génicas deben validarse experimentalmente.
- Limitaciones de contexto o idioma: solo inglés según la model card; longitud de contexto no especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos de la licencia Gemma de Google enlazados en la model card.
- Caveats para producción: las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad en tareas biológicas sensibles; se recomienda Q6_K o Q8_0 para uso científico. El modelo es una cuantización de terceros, no la versión oficial de Google.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/cellgemma-e4b-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/cellgemma-e4b-i1-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#cellgemma-e4b-GGUF
- Licencia Gemma: https://ai.google.dev/gemma/apache_2
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
