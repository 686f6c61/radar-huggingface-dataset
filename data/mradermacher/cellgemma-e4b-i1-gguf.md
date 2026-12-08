# mradermacher/cellgemma-e4b-i1-GGUF

## Resumen

cellgemma-e4b-i1-GGUF es una recuantización en formato GGUF del modelo base google/cellgemma-e4b, publicada por el usuario mradermacher. El repositorio no contiene un modelo original, sino una conversión de los pesos de Google a cuantizaciones de baja precisión (Q2 a Q6, además de variantes IQ) pensadas para inferencia local con llama.cpp y derivados. La nomenclatura "e4b" sugiere una variante de la familia Gemma con aproximadamente 4.000 millones de parámetros efectivos, aunque la model card no aporta detalles arquitectónicos.

El interés de esta ficha es limitado y debe interpretarse con cautela: se trata de un artefacto de cuantización derivado, con cero descargas y cero likes en el momento de la consulta, creado y actualizado en diciembre de 2026. No se dispone de información sobre licencia, idiomas, contexto ni datos de entrenamiento en la información proporcionada, por lo que muchas especificaciones quedan como "no disponible".

La relevancia práctica radica en que permite ejecutar el modelo base de Google en hardware de consumo mediante GGUF, pero al no existir model card propia, benchmarks ni documentación de licencia, cualquier uso en producción exige consultar directamente el repositorio original google/cellgemma-e4b.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/cellgemma-e4b; presumiblemente transformer de la familia Gemma, sin confirmar) |
| Parametros totales | 2.192.734 (dato reportado en safetensors; inconsistente con la denominación "e4b", ver limitaciones) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix/weighted) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en la documentación proporcionada. La model card únicamente indica que se trata de cuantizaciones "weighted/imatrix" del modelo google/cellgemma-e4b, generadas con un pipeline de conversión (convert_type: hf) y quantize_version 2, con tensores de salida cuantizados (output_tensor_quantised: 1). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

La innovación técnica reseñable de este repositorio es el uso de matrices de importancia (imatrix) para guiar la cuantización de las variantes IQ, lo que en la práctica de llama.cpp suele mejorar la calidad de los cuantizados de baja precisión (Q2, IQ2, IQ3) frente a cuantizaciones uniformes. No obstante, no se aportan métricas que confirmen la pérdida de calidad respecto al modelo original.

## Capacidades

- Generación de texto: capacidad esperable por herencia del modelo base, sin confirmar en la documentación.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Inferencia local: capacidad efectiva del repositorio, al ofrecer cuantizaciones GGUF ejecutables con llama.cpp y compatibles con Ollama, LM Studio y otros runners basados en GGUF.

## Casos de uso

- Inferencia local en hardware de consumo: las variantes Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs con 8-12 GB de VRAM o en CPU con RAM suficiente, usando llama.cpp u Ollama, sin depender de servicios en la nube.
- Prototipado rápido sin GPU dedicada: las cuantizaciones Q2_K e IQ2 permiten probar el comportamiento del modelo en portátiles, aceptando la pérdida de calidad asociada a 2-3 bits por peso.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de 20 variantes, lo que facilita medir el compromiso entre tamaño, velocidad y calidad para un caso concreto antes de fijar una versión.
- Despliegue en entornos con restricciones de memoria: en dispositivos edge o contenedores con límites estrictos de RAM, las variantes IQ3 e IQ4 reducen la huella manteniendo un formato estándar GGUF.
- Integración en pipelines de llama.cpp: al ser GGUF compatible, puede cargarse con la API de llama.cpp o servidores compatibles (llama-server) para tareas de generación de texto por lotes.
- Reproducción de experimentos: útil para investigadores que quieran comparar el modelo base de Google con sus versiones cuantizadas bajo el mismo prompt y parámetros de muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que el número de parámetros reportado (2.192.734) es inconsistente con la denominación "e4b". Si se asume un modelo de ~4B parámetros, una cuantización Q4_K_M ocuparía aproximadamente 2,5-3 GB, Q6_K unos 3,5 GB e IQ2 en torno a 1,5 GB; estas cifras son estimaciones y no datos confirmados.
- GPU recomendadas: no disponible en la documentación. Por tamaño, cabría esperar ejecución en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores si el modelo es de ~4B; sin confirmar.
- GPU de consumo: probablemente sí para cuantizaciones Q4 e inferiores si el modelo es de ~4B, pero no confirmado.
- Opciones de despliegue: llama.cpp, llama-server, Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| cellgemma-e4b-i1-GGUF (este) | 2.192.734 reportados (inconsistente) | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| google/cellgemma-e4b (base) | no disponible | no disponible | no disponible | safetensors (presumible) | Hugging Face |
| Otras cuantizaciones GGUF de la familia Gemma | ~2B-4B según variante | variable | heredada de Gemma | GGUF | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Inconsistencia de parámetros: el dato de safetensors (2.192.734) no cuadra con la denominación "e4b"; podría tratarse de un error de metadatos o de un modelo mucho menor de lo que sugiere el nombre. Verificar antes de dimensionar hardware.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. La licencia del modelo base de Google (Gemma) impone condiciones específicas que deben consultarse en google/cellgemma-e4b.
- Sin model card propia: el repositorio solo documenta el proceso de cuantización, no las capacidades, limitaciones ni sesgos del modelo base.
- Cero tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- Riesgo de alucinación: desconocido, pero inherente a los modelos de lenguaje; no hay evaluaciones publicadas.
- Pérdida por cuantización: las variantes Q2 e IQ1/IQ2 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.
- Idiomas y contexto sin confirmar: no se puede garantizar soporte multilingüe ni una ventana de contexto concreta.
- Fecha de creación futura (diciembre de 2026): tratar los metadatos con escepticismo y verificar la integridad del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/cellgemma-e4b-i1-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Perfil del autor: https://huggingface.co/mradermacher
