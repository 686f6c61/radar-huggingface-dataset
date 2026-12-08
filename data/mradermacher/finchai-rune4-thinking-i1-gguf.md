# mradermacher/FinchAI-Rune4-Thinking-i1-GGUF

## Resumen

FinchAI-Rune4-Thinking-i1-GGUF es una cuantización en formato GGUF del modelo FinchAI-Rune4-Thinking, publicada por el usuario mradermacher. Se trata de un artefacto de inferencia derivado, no de un modelo original: el autor de la cuantización aplica el pipeline de imatrix de llama.cpp sobre los pesos del modelo base para generar múltiples niveles de compresión, desde IQ1_S hasta Q6_K, orientados a ejecución local en CPU o GPU con recursos limitados.

El modelo base declarado es whcl412/FinchAI-Rune4-Thinking, del que no se dispone de información pública en la ficha proporcionada (ni arquitectura, ni datos de entrenamiento, ni licencia). El recuento de parámetros en safetensors es de 1.550.888, un valor que no se corresponde con un modelo de lenguaje completo y sugiere que el repositorio contiene únicamente tensores parciales o metadatos de cuantización, no el conjunto completo de pesos.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio registra cero descargas y cero likes en el momento de la consulta, el tamaño del repo es de 0.0 GB y no hay model card sustantiva más allá de comentarios internos del proceso de cuantización. Cualquier evaluación de capacidades, rendimiento o idoneidad para producción es, por tanto, imposible con la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.550.888 (según safetensors; posible recuento parcial) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas del modelo base) |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura del modelo base FinchAI-Rune4-Thinking. El repositorio es un artefacto de cuantización generado con la herramienta de llama.cpp en modo imatrix (quantize_version 2, output_tensor_quantised 1, convert_type hf), lo que indica que los pesos originales estaban en formato Hugging Face y fueron convertidos y comprimidos por mradermacher. La etiqueta interna "nicoboss" aparece en los metadatos del proceso de cuantización, pero no aporta información sobre el entrenamiento.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del modelo base. La única información verificable es el conjunto de cuantizaciones generadas, que cubre desde niveles de 1 bit por peso (IQ1_S, IQ1_M) hasta 6 bits (Q6_K), pasando por variantes estándar K-quant y las nuevas variantes IQ (importancia-matrix) de llama.cpp.

## Capacidades

- No se han documentado capacidades específicas en la información disponible.
- No consta soporte de tool calling o function calling.
- No consta soporte de agentes ni razonamiento multi-paso verificado.
- No consta información sobre capacidades multilingües.
- No consta modo thinking verificado ni etiquetas think documentadas en la model card.
- No consta soporte de visión, audio ni otras modalidades.

## Casos de uso

- Despliegue local en hardware de gama baja: las cuantizaciones IQ1_S e IQ2_XXS permiten, en teoría, ejecutar el modelo en equipos con muy poca memoria, aunque sin datos de calidad no puede recomendarse para uso real.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes del mismo modelo, útil para medir la degradación de calidad entre niveles de compresión en un pipeline de investigación.
- Pruebas de integración con llama.cpp: sirve como banco de pruebas para verificar que el runtime carga correctamente formatos IQ y K-quant.
- Experimentación académica con modelos de autoría desconocida: solo con fines de estudio, nunca en producción.
- Benchmarking de memoria y velocidad por nivel de cuantización: permite medir el consumo de VRAM/RAM y throughput de cada variante en un equipo concreto.
- Archivo y preservación: al ser un artefacto derivado, puede servir para conservar una instantánea del modelo base si este desaparece del Hub.

Ninguno de estos casos está respaldado por datos de calidad, latencia o evaluación publicados; se plantean como usos plausibles dada la naturaleza del artefacto, no como recomendaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con fiabilidad, dado que el recuento de parámetros (1.550.888) no permite estimar el tamaño real del modelo base. Si el modelo base tuviera un tamaño típico de 7B, las cuantizaciones IQ1_S ocuparían del orden de 2 GB y Q6_K del orden de 6 GB, pero esto es especulación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no verificable; dependería del tamaño real del modelo base.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) son los runtime compatibles con el formato GGUF; vLLM y TGI no cargan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque se desconoce la arquitectura, el tamaño efectivo y la licencia del modelo base FinchAI-Rune4-Thinking.

## Limitaciones y advertencias

- Licencia no disponible: no puede utilizarse comercialmente sin verificar previamente los términos del modelo base whcl412/FinchAI-Rune4-Thinking.
- El recuento de parámetros en safetensors (1.550.888) es anómalo para un modelo de lenguaje y sugiere que el repositorio no contiene los pesos completos o que el dato está mal reportado.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- Tamaño del repo de 0.0 GB: indicio de que los archivos pueden no estar realmente alojados o de un fallo en el reporte del Hub.
- Riesgo elevado de alucinación y comportamiento impredecible al no existir evaluación publicada.
- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M) degradan sustancialmente la calidad en la mayoría de modelos; no se recomienda su uso más allá de experimentación.
- No apto para producción sin una evaluación independiente previa del modelo base.
- Sin información sobre sesgos, idiomas o seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/FinchAI-Rune4-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/whcl412/FinchAI-Rune4-Thinking
