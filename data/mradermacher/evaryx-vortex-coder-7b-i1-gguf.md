# mradermacher/Evaryx-Vortex-Coder-7B-i1-GGUF

## Resumen

Evaryx-Vortex-Coder-7B-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo base Evaryx-Vortex-Coder-7B, publicada por el usuario mradermacher. El modelo original lo desarrolla EvaryxTechnologies y, por su nombre y tamaño (7.615.616.512 parámetros según los metadatos del Hub, es decir, aproximadamente 7,6 mil millones), está orientado a tareas de generación de código y conversación. Esta publicación no es un modelo nuevo, sino una redistribución optimizada para inferencia local mediante llama.cpp y herramientas compatibles con GGUF.

La relevancia de esta ficha radica en que permite ejecutar el modelo en hardware de consumo mediante cuantizaciones de 1 a 6 bits, incluyendo variantes con cuantización ponderada por imatrix (etiqueta `imatrix` en los metadatos), lo que mejora la calidad de las cuantizaciones de baja precisión. El repositorio ocupa 89 GB porque agrupa todas las variantes de cuantización en un único paquete, no porque el modelo requiera ese espacio en inferencia.

No se dispone de información sobre la arquitectura interna del modelo base, su licencia, idiomas soportados ni datos de entrenamiento en la información proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no confirmado) |
| Parámetros totales | 7.615.616.512 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones del modelo base en safetensors/HF) |

## Arquitectura y entrenamiento

La model card de esta publicación no describe la arquitectura del modelo base Evaryx-Vortex-Coder-7B. Los metadatos del Hub indican un total de 7.615.616.512 parámetros, coherente con un modelo denso de aproximadamente 7,6B parámetros, pero no se confirma si emplea atención completa, atención lineal, mezcla de expertos u otra variante. Tampoco se detallan el número de capas, dimensiones ocultas, cabeceras de atención ni el tamaño de vocabulario.

Respecto al entrenamiento, no hay información sobre el número de tokens, la composición del dataset, el uso de RLHF o DPO, ni sobre técnicas de decodificación especulativa. Lo único documentado en esta publicación es el proceso de cuantización: se trata de cuantizaciones ponderadas con imatrix (`weighted/imatrix quants`) generadas con `quantize_version: 2` y `output_tensor_quantised: 1`, a partir del modelo original en formato Hugging Face (`convert_type: hf`). La etiqueta `nicoboss` aparece en los metadatos como referencia al método de cuantización empleado.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` en los metadatos indica que el modelo está ajustado o preparado para diálogo.
- Generación de código: el nombre del modelo (Coder) sugiere especialización en tareas de programación, aunque no se documentan benchmarks que lo confirmen.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse a través de APIs compatibles con el formato de Hugging Face.
- Inferencia local mediante GGUF: todas las cuantizaciones son ejecutables con llama.cpp y derivados.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en el IDE: el modelo puede integrarse en extensiones locales (por ejemplo, mediante llama.cpp u Ollama) para autocompletar y explicar código sin enviar datos a la nube, usando las cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y memoria.
- Chat conversacional en estación de trabajo: con la cuantización Q4_K_M (aproximadamente 4,5-5 GB de pesos para un modelo de 7,6B), puede ejecutarse en una GPU de consumo de 8 GB o en CPU con RAM suficiente.
- Prototipado de pipelines de generación de código en CI: las variantes Q6_K o Q5_K_S permiten servir el modelo con llama.cpp server y exponer un endpoint compatible con la API de OpenAI para pruebas automatizadas.
- Evaluación de calidad de cuantizaciones: el repositorio incluye 24 variantes desde IQ1_S hasta Q6_K, lo que permite comparar degradación de calidad frente a tamaño en un mismo modelo base.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ2_XXS, IQ2_XS o IQ3_XXS permiten ejecutar el modelo en dispositivos con 4-6 GB de VRAM, a costa de pérdida de precisión.
- Investigación sobre cuantización ponderada con imatrix: útil para estudiar el impacto de la cuantización por importancia en modelos de código de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de ~7,6B parámetros, pesos más overhead de contexto y KV cache):
  - IQ1_S / IQ1_M: aproximadamente 2-3 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: aproximadamente 2,5-3,5 GB.
  - Q2_K / Q2_K_S: aproximadamente 3-3,5 GB.
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M / Q3_K_S / Q3_K_M / Q3_K_L: aproximadamente 3,5-4,5 GB.
  - IQ4_XS / IQ4_NL / Q4_0 / Q4_1 / Q4_K_S / Q4_K_M: aproximadamente 4,5-5,5 GB.
  - Q5_K_S / Q5_K_M: aproximadamente 5,5-6,5 GB.
  - Q6_K: aproximadamente 6,5-7,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput. Cualquier GPU con 8 GB o más puede ejecutar las cuantizaciones Q4 y Q5.
- Cabe en GPU de consumo: sí, desde GPUs de 6-8 GB con cuantizaciones Q3/Q4; en GPUs de 4 GB solo caben las variantes IQ2/IQ3.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Evaryx-Vortex-Coder-7B ni de sus cuantizaciones, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas como Qwen2.5-Coder-7B, DeepSeek-Coder-6.7B o CodeLlama-7B. La comparación se limita a aspectos estructurales:

| Modelo | Parámetros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Evaryx-Vortex-Coder-7B (esta publicación) | ~7,6B | no disponible | no disponible | GGUF (24 cuantizaciones) |
| Qwen2.5-Coder-7B | 7,6B | 128K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-6.7B | 6,7B | 16K | Licencia propia permisiva | safetensors, GGUF |
| CodeLlama-7B | 6,7B | 16K | Llama 2 Community | safetensors, GGUF |

La ventaja diferencial de esta publicación es la amplitud de cuantizaciones (24 variantes con imatrix), superior a la mayoría de repositorios GGUF de modelos de 7B.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base antes de usarlo en producción.
- Idiomas no documentados: no se puede asumir soporte de castellano ni de otros idiomas distintos del inglés.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la calidad del modelo en código, matemáticas o razonamiento.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 7B; no hay datos de evaluación que lo cuantifiquen.
- Cuantizaciones de muy baja precisión (IQ1, IQ2): pueden degradar notablemente la calidad de generación de código; se recomienda Q4_K_M o superior para tareas serias.
- El repositorio ocupa 89 GB por incluir todas las variantes; descargar solo el archivo GGUF necesario.
- Modelo base de autoría poco conocida (EvaryxTechnologies): sin documentación pública verificable sobre entrenamiento, datos o seguridad.
- Fecha de creación en los metadatos (2026-12-19): conviene verificar la procedencia y el estado de mantenimiento del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Evaryx-Vortex-Coder-7B-i1-GGUF
- Modelo base: https://huggingface.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B
