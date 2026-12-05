# mradermacher/Darwin-35B-ColdWeight-i1-GGUF

## Resumen

Darwin-35B-ColdWeight-i1-GGUF es una cuantización en formato GGUF del modelo Darwin-35B-ColdWeight, publicada por el usuario mradermacher. Se trata de una conversión orientada a inferencia local que emplea cuantización con pesos ponderados mediante matriz de importancia (imatrix), una técnica que reduce el error de cuantización preservando las activaciones más relevantes del modelo original. El repositorio contiene múltiples variantes de cuantización en el rango de Q2 a Q6, lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

El modelo base cuenta con aproximadamente 34.660 millones de parámetros (34,66B), según los datos de safetensors del repositorio, y está etiquetado como conversacional. La información pública disponible es muy limitada: no se especifican la arquitectura exacta, la longitud de contexto, los idiomas soportados ni la licencia. El repositorio tiene un tamaño de 48,7 GB, coherente con un conjunto de cuantizaciones de un modelo de este tamaño.

La relevancia de esta ficha radica en que permite evaluar rápidamente la viabilidad de desplegar un modelo de ~35B en hardware de consumo mediante GGUF, aunque la ausencia de datos técnicos del modelo base obliga a tratar muchas especificaciones como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Darwin-35B-ColdWeight; presumiblemente transformer, sin confirmar) |
| Parametros totales | 34.660.610.688 (~34,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small-IQ4_NL), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Darwin-35B-ColdWeight. El nombre y el tamaño (~34,66B parámetros) sugieren un transformer de gran tamaño, pero no se confirma si emplea atención estándar, arquitectura MoE u otra variante. Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: las variantes GGUF se generaron con cuantización ponderada mediante imatrix, un método que calcula una matriz de importancia a partir de las activaciones observadas en un corpus de calibración y la usa para asignar más precisión a los pesos críticos. Esto mejora la calidad de las cuantizaciones agresivas (Q2, Q3, IQ) frente a la cuantización uniforme. El repositorio incluye una amplia gama de niveles, desde IQ1_S hasta Q6_K, lo que permite elegir el compromiso entre tamaño y fidelidad.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como conversacional, orientado a diálogo multi-turno.
- Razonamiento y generación de texto general: capacidades presumibles de un modelo de ~35B, aunque no documentadas explícitamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Despliegue local de un modelo de ~35B en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs con 24 GB de VRAM, algo inviable con los pesos en precisión completa.
- Asistentes conversacionales autoalojados: al estar etiquetado como conversacional, es adecuado para chatbots de atención al cliente o asistentes internos donde la privacidad exige no enviar datos a APIs externas.
- Prototipado e investigación: la disponibilidad de cuantizaciones desde IQ1_S hasta Q6_K permite estudiar el impacto de la cuantización en la calidad de las respuestas con un mismo modelo base.
- Generación de texto en entornos con recursos limitados: las variantes Q2 y Q3 reducen el tamaño lo suficiente para hardware modesto, a costa de calidad.
- Evaluación comparativa de técnicas de cuantización: el uso de imatrix frente a cuantización estándar permite medir diferencias de rendimiento en tareas concretas.
- Integración en pipelines de inferencia con llama.cpp u Ollama: el formato GGUF es compatible con estos motores, lo que facilita su incorporación en flujos de trabajo existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (estimación a partir del tamaño de parámetros, no confirmada por el autor):
  - Q2_K / IQ2: aproximadamente 10-13 GB.
  - Q3_K_M / IQ3: aproximadamente 14-16 GB.
  - Q4_K_M / IQ4_XS: aproximadamente 19-22 GB.
  - Q5_K_M: aproximadamente 23-26 GB.
  - Q6_K: aproximadamente 27-30 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4 y Q5; RTX 3090 (24 GB) para Q4; A100 40/80 GB o H100 para Q6 y para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4 e inferiores; en GPUs de 16 GB solo con Q2/Q3 y posible offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y otros motores compatibles con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Información técnica muy escasa: se desconocen arquitectura, contexto, idiomas y datos de entrenamiento del modelo base.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base antes de usarlo en producción.
- Riesgo de alucinación: inherente a los modelos generativos; sin datos de evaluación no puede cuantificarse.
- Sesgos: no documentados.
- Las cuantizaciones agresivas (IQ1, Q2, Q3) degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- Algunas variantes del listado de cuantizaciones aparecen duplicadas o con nombres inconsistentes (por ejemplo, IQ3_XXS repetido), lo que conviene verificar en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del resultado de la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Darwin-35B-ColdWeight-i1-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-35B-ColdWeight
