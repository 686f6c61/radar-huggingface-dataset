# mradermacher/sedweave-7b-synthetic-i1-GGUF

## Resumen

`mradermacher/sedweave-7b-synthetic-i1-GGUF` es una recopilación de cuantizaciones en formato GGUF generada por mradermacher a partir del modelo base `asterbraid/sedweave-7b-synthetic`. El identificador indica un modelo de 7.000 millones de parámetros, pero los metadatos del Hub informan de un total de 2.267.636 parámetros en los pesos, una discrepancia que conviene verificar antes de desplegarlo.

El repositorio agrupa cuantizaciones de tipo weighted/imatrix, es decir, calculadas con una matriz de importancia para reducir la pérdida de calidad en bits bajos. Incluye una veintena de variantes que cubren desde cuantizaciones de 2 bits agresivas hasta Q6_K, lo que permite ajustar el equilibrio entre tamaño en disco y fidelidad de la inferencia.

Es relevante para desarrolladores que quieran ejecutar el modelo base en hardware de consumo mediante llama.cpp, Ollama o servidores compatibles con GGUF, sin necesidad de descargar los pesos en precisión completa. El repositorio se creó el 24 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes y un tamaño reportado de 0,0 GB, lo que sugiere que el paquete aún no está completo o no ha sido replicado en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 2.267.636 (según metadatos del Hub; el nombre indica 7B, discrepancia sin resolver) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura, los datos de entrenamiento ni el proceso de alineación del modelo base. El único dato técnico explícito son los campos de conversión: `convert_type: hf`, `quantize_version: 2` y `output_tensor_quantised: 1`, que indican una conversión desde pesos en formato Hugging Face a GGUF con cuantización por tensor.

Las cuantizaciones se generan como weighted/imatrix: se emplea una matriz de importancia calculada sobre datos de calibración para asignar menos bits a los tensores menos sensibles. La lista de variantes abarca desde formatos heredados (Q4_0, Q4_1) hasta los esquemas K-quant e IQ (IQ1_M, IQ2_XXS, IQ3_XXS, IQ4_XS), lo que sugiere compatibilidad con versiones recientes de llama.cpp. La model card no incluye datos sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones como decodificación especulativa.

## Capacidades

- Generación de texto en formato GGUF: no se documentan capacidades específicas del modelo base en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas en los metadatos).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en CPU y GPU mediante el ecosistema llama.cpp, Ollama y servidores GGUF compatibles, por el propio formato de los pesos.
- Ajuste de tamaño y calidad mediante selección de cuantización (desde IQ1_S hasta Q6_K).

## Casos de uso

- Despliegue local en portátiles y estaciones de trabajo: las variantes Q4_K_M y Q5_K_M permiten ejecutar el modelo con llama.cpp u Ollama en equipos con 8-16 GB de VRAM o en CPU, manteniendo un equilibrio razonable entre tamaño y calidad.
- Inferencia en entornos con memoria limitada: las variantes IQ2_XXS, IQ2_XS e IQ1_M reducen el peso del modelo a un dígito de gigabytes, útiles para pruebas de concepto en GPUs de gama de entrada o en contenedores con cuotas estrictas de memoria.
- Servidores de desarrollo sin GPU: la combinación de formato GGUF y cuantización Q4_0/Q4_K_S permite servir el modelo en CPU con llama.cpp, adecuado para entornos de integración continua o demostraciones internas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes del mismo modelo, lo que facilita medir la degradación de calidad entre IQ1/IQ2, Q3, Q4, Q5 y Q6 sobre el mismo conjunto de prompts.
- Prototipado de aplicaciones de generación de texto: integrar el GGUF en scripts con `llama-cpp-python` o en un endpoint compatible con la API de OpenAI para validar flujos de chat o completado antes de migrar a un modelo en producción.
- Distribución offline: al ser un único archivo GGUF autocontenido, se puede copiar a máquinas aisladas sin acceso a Internet ni a la infraestructura del Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, un modelo de 7B en Q4_K_M suele ocupar en torno a 4-5 GB y en Q6_K en torno a 6-7 GB, pero estas cifras no proceden de la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño real del modelo y de la cuantización elegida.
- Opciones de despliegue: llama.cpp, Ollama y cualquier servidor que acepte GGUF (por ejemplo, llama.cpp server). No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mradermacher/sedweave-7b-synthetic-i1-GGUF | 2.267.636 según metadatos (7B por nombre) | no disponible | GGUF | no disponible | Cuantizaciones weighted/imatrix del modelo base |
| asterbraid/sedweave-7b-synthetic | no disponible | no disponible | no disponible (origen en formato HF) | no disponible | Modelo base referenciado en la model card |

No se dispone de información sobre otros modelos comparables en la búsqueda realizada.

## Limitaciones y advertencias

- La model card no documenta licencia: antes de usar el modelo en producción o con fines comerciales es imprescindible verificar la licencia del modelo base `asterbraid/sedweave-7b-synthetic`.
- Discrepancia en el número de parámetros: los metadatos del Hub indican 2.267.636 parámetros, mientras que el nombre del repositorio sugiere 7B. Es necesario comprobar el tamaño real antes de planificar el hardware.
- Tamaño del repositorio reportado como 0,0 GB y 0 descargas: el paquete puede no estar completo o no haberse subido íntegramente.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- Cobertura de idiomas: no declarada; no asumir soporte multilingüe sin validación.
- Las cuantizaciones IQ1/IQ2 y Q2_K pueden degradar notablemente la calidad respecto a los pesos originales; conviene medir el impacto con una batería de evaluación propia.
- No hay datos de benchmarks ni de latencia que permitan garantizar un rendimiento concreto en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/sedweave-7b-synthetic-i1-GGUF
- Modelo base: https://huggingface.co/asterbraid/sedweave-7b-synthetic
