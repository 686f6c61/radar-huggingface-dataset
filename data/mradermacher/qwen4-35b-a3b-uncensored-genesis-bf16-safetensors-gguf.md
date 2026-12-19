# mradermacher/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF` es un repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo base `JoemamaAI/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors`. Por el nombre se deduce que se trata de una variante "uncensored" (sin ajuste de rechazo) de un modelo Qwen de la familia Qwen4 con arquitectura Mixture-of-Experts de 35B de parámetros totales y 3B activos por token (denominación A3B).

El repositorio no contiene pesos nuevos ni un modelo entrenado desde cero: es un paquete de conversión a formato GGUF con múltiples niveles de cuantización (de Q2_K a Q8_0, más una versión x-f16), pensado para ejecutar el modelo en llama.cpp y derivados. Su relevancia práctica es que permite desplegar un MoE de 35B en hardware de consumo o en servidores con VRAM limitada eligiendo el nivel de cuantización adecuado.

Los metadatos del Hub indican 56.376.690.560 parámetros en los pesos completos y un tamaño de repositorio de 174,4 GB, coherente con el conjunto de todas las cuantizaciones incluidas. La model card es mínima: solo lista las cuantizaciones disponibles y enlaza al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el nombre, Mixture-of-Experts de la familia Qwen4) |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); etiqueta comercial 35B-A3B |
| Parametros activos | 3B (según la denominación A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo origen está en safetensors BF16 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura en la model card proporcionada. El nombre del repositorio indica que se trata de un modelo de la familia Qwen4 con arquitectura Mixture-of-Experts (35B de parámetros totales, 3B activos) y que ha sido sometido a un proceso de "uncensoring" o abliteration por parte de JoemamaAI, aunque no se documenta la metodología concreta (abliteration, fine-tuning con datasets sin filtros, DPO, etc.).

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineación (RLHF/DPO) ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. Los metadatos del proceso de conversión a GGUF indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que las cuantizaciones se generaron a partir de los pesos Hugging Face del modelo origen con la herramienta estándar de llama.cpp.

## Capacidades

- Generación de texto conversacional (el tag `conversational` aparece en los metadatos del Hub).
- Razonamiento y generación de código: capacidades esperables en un modelo de la familia Qwen, aunque no documentadas en la ficha disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Modo "uncensored": el nombre indica que el modelo ha sido modificado para reducir los rechazos y filtros de seguridad del modelo original; no se documenta el alcance ni los efectos secundarios de esa modificación.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: al ser un MoE con 3B activos, las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en GPUs de 24 GB (RTX 3090/4090) con llama.cpp u Ollama, manteniendo una velocidad de generación cercana a la de un modelo de 3B.
- Servidores de inferencia con VRAM limitada: las cuantizaciones Q6_K y Q8_0 ofrecen una calidad cercana al BF16 original para entornos con una sola GPU de 48-80 GB (A6000, A100 80GB), usando llama.cpp como backend.
- Experimentación en investigación sobre seguridad y alineación: el modelo "uncensored" sirve como caso de estudio para evaluar cómo las técnicas de abliteration afectan a la tasa de rechazo, la calidad del texto y la aparición de contenido dañino.
- Prototipado de asistentes conversacionales sin restricciones de contenido: útil en entornos de pruebas internos donde se quiere evitar los rechazos del modelo base, siempre con las salvaguardas externas adecuadas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 variantes (de Q2_K a Q8_0), lo que permite medir la degradación de calidad por nivel de cuantización en un mismo modelo.
- Integración en pipelines con endpoints compatibles con OpenAI: el tag `endpoints_compatible` sugiere que los GGUF pueden servirse a través de servidores compatibles (por ejemplo, llama.cpp server o vLLM con soporte GGUF), facilitando su uso en aplicaciones existentes.
- Generación de código y texto en entornos aislados: con Q4_K_S o IQ4_XS se puede desplegar en hardware modesto (16-24 GB de VRAM) para tareas de generación de texto y código sin conexión a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (estimación a partir de 56,4B parámetros totales; el número real depende de cuántos expertos se carguen en memoria):
  - Q8_0: aproximadamente 60 GB.
  - Q6_K: aproximadamente 46 GB.
  - Q5_K_M: aproximadamente 39 GB.
  - Q4_K_M: aproximadamente 34 GB.
  - Q3_K_M: aproximadamente 27 GB.
  - Q2_K: aproximadamente 21 GB.
  - x-f16: aproximadamente 113 GB.
- GPU recomendadas: A100 80GB o H100 para Q8_0 y x-f16; A6000 48GB o A100 40GB para Q6_K; RTX 4090/3090 (24 GB) para Q4_K_S, Q3_K_M o IQ4_XS con descarga parcial de expertos a RAM.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones de Q4_K_S hacia abajo, siempre que se acepte offloading de expertos a memoria del sistema; en GPUs de 16 GB solo con Q2_K o IQ4_XS y offloading agresivo.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), llama.cpp server con API compatible con OpenAI, y servidores con soporte GGUF como vLLM (soporte experimental). TGI no soporta GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3B activos, el throughput esperado es notablemente superior al de un modelo denso de 35B, pero no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Genesis (este repo, GGUF) | 56,4B totales / 3B activos | no disponible | no disponible | GGUF (12 cuantizaciones) | Variante uncensored de un MoE Qwen4 |
| Modelo origen: JoemamaAI/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors | 56,4B totales / 3B activos | no disponible | no disponible | safetensors BF16 | Pesos completos sin cuantizar |
| Qwen MoE de la familia Qwen3 (referencia) | ~30B totales / ~3B activos | hasta 128K en algunas variantes | Apache 2.0 en la mayoría de variantes | safetensors, GGUF | No confirmado como equivalente exacto; datos no disponibles en esta búsqueda |

No se dispone de información suficiente para una comparativa cuantitativa con alternativas concretas; los datos de rendimiento, contexto y licencia de este modelo no están publicados en la ficha disponible.

## Limitaciones y advertencias

- La model card no documenta la licencia del modelo origen ni de las cuantizaciones; antes de un uso comercial es imprescindible verificar la licencia en el repositorio de JoemamaAI.
- El modelo ha sido modificado para eliminar filtros de seguridad ("uncensored"); es esperable que genere contenido que el modelo original rechazaría, con riesgos legales y reputacionales en producción.
- No hay información sobre sesgos, idiomas soportados ni calidad multilingüe.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados.
- La longitud de contexto no está documentada, por lo que no se puede planificar su uso en tareas de contexto largo sin verificar en el modelo origen.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de su funcionamiento ni de su calidad.
- El tamaño total del repositorio (174,4 GB) implica descargar solo el archivo de cuantización deseado, no el repositorio completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF
- Modelo origen: https://huggingface.co/JoemamaAI/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors
