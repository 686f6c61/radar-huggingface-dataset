# mradermacher/Nanbeige4.3-3B-SCA-heresy-GGUF

## Resumen

`mradermacher/Nanbeige4.3-3B-SCA-heresy-GGUF` es un repositorio de cuantizaciones estáticas en formato GGUF generadas por el usuario mradermacher a partir del modelo base `MuXodious/Nanbeige4.3-3B-SCA-heresy`, un modelo de 3.000 millones de parámetros de la familia Nanbeige 4.3. El repositorio no contiene un modelo entrenado desde cero, sino conversiones del modelo original a distintos niveles de cuantización para facilitar su ejecución en entornos con recursos limitados mediante motores compatibles con GGUF como llama.cpp, Ollama o LM Studio.

La relevancia de este tipo de repositorio es práctica: permite desplegar un modelo de 3B en GPU de consumo o incluso en CPU con cuantizaciones de 2 a 8 bits, manteniendo el formato de pesos estándar de la comunidad open source. Al tratarse de una cuantización derivada, las capacidades reales dependen íntegramente del modelo base, sobre el cual la información disponible en este repositorio es mínima.

No se dispone de datos sobre arquitectura interna, dataset de entrenamiento, licencia ni idiomas soportados en la información proporcionada; el repositorio se limita a listar los tipos de cuantización generados y a enlazar el modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 3B, familia Nanbeige 4.3) |
| Parametros totales | 3B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas, quantize_version 2, output_tensor_quantised 1) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base en este repositorio. Por el nombre (`Nanbeige4.3-3B-SCA-heresy`) se infiere que deriva de la familia Nanbeige 4.3 con 3.000 millones de parámetros, pero no se detalla si emplea transformer denso, atención lineal u otra variante, ni el número de capas, cabezas de atención o dimensión de embeddings.

Tampoco se dispone de datos sobre el entrenamiento: número de tokens, composición del dataset, uso de RLHF/DPO, ni innovaciones técnicas del modelo fuente. El repositorio únicamente documenta el proceso de cuantización estática (convert_type hf, quantize_version 2) realizado con herramientas del ecosistema llama.cpp sobre los pesos del modelo `MuXodious/Nanbeige4.3-3B-SCA-heresy`. La etiqueta `SCA-heresy` sugiere un ajuste fino o variante del modelo original, pero no se aporta información sobre el método de ajuste.

## Capacidades

- Generación de texto en formato GGUF, ejecutable con llama.cpp, Ollama, LM Studio y otros motores compatibles.
- Capacidades específicas de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (etiquetas think) u otras capacidades especiales: no disponible.

## Casos de uso

- **Despliegue local en equipos con GPU de consumo**: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar un modelo de 3B en GPUs con 4-6 GB de VRAM (por ejemplo, RTX 3050, RTX 3060 o GTX 1660) usando llama.cpp u Ollama, con latencias interactivas para tareas de generación de texto.
- **Inferencia en CPU**: las cuantizaciones Q2_K y Q3_K_S reducen el peso del modelo a unos 1,5-2 GB, permitiendo ejecución en portátiles sin GPU dedicada mediante llama.cpp con backend CPU, útil para prototipos y pruebas offline.
- **Integración en aplicaciones de escritorio**: al ser GGUF, el modelo se puede empaquetar en aplicaciones locales (por ejemplo, con Ollama o LM Studio) para asistentes de texto sin conexión y sin costes de API.
- **Evaluación comparativa de cuantizaciones**: el repositorio ofrece 12 variantes del mismo modelo, lo que permite medir empíricamente la degradación de calidad entre x-f16 y Q2_K en tareas concretas de generación de texto.
- **Prototipado de pipelines RAG ligeros**: un modelo de 3B cuantizado en Q4_K_M puede servir como generador en sistemas de recuperación aumentada con contexto moderado, siempre que el contexto del modelo base lo permita (dato no disponible).
- **Fine-tuning posterior y destilación**: las cuantizaciones de mayor precisión (x-f16, Q8_0) permiten servir como referencia de calidad frente a las versiones comprimidas en experimentos de evaluación o destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: para un modelo de 3B, aproximadamente 6-7 GB en x-f16; 3,5-4 GB en Q8_0; 2,5-3 GB en Q5_K_M; 2-2,5 GB en Q4_K_M; 1,5-2 GB en Q3_K_M; 1,2-1,5 GB en Q2_K (estimaciones orientativas según el tamaño típico de cuantizaciones GGUF para 3B; no confirmadas por el autor).
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB para las cuantizaciones mayores; A100/H100 no son necesarias para un modelo de este tamaño.
- **Cabe en GPU de consumo**: sí, en la mayoría de GPUs con 4 GB o más de VRAM usando Q4_K_M o inferiores; en GPUs de 8 GB o más con Q8_0 o x-f16.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier motor con soporte GGUF. vLLM y TGI no consumen GGUF de forma nativa sin conversión.
- **Latencia y throughput**: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-SCA-heresy (GGUF, este repo) | 3B | no disponible | no disponible | GGUF | Hugging Face |
| Modelo base MuXodious/Nanbeige4.3-3B-SCA-heresy | 3B | no disponible | no disponible | safetensors (probable) | Hugging Face |
| Llama 3.2 3B Instruct | 3B | 128K | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, Ollama |
| Qwen2.5 3B Instruct | 3B | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |

La comparativa con modelos de la misma categoría (3B) se ofrece como referencia de ecosistema; no se dispone de datos de rendimiento del modelo de este repositorio para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- **Licencia no especificada**: el repositorio no indica licencia, por lo que no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base `MuXodious/Nanbeige4.3-3B-SCA-heresy` antes de usarlo en producción.
- **Modelo derivado**: al ser una cuantización, cualquier sesgo, alucinación o limitación del modelo base se hereda; no se han documentado sesgos conocidos en este repositorio.
- **Riesgo de alucinación**: no evaluado en la información disponible; los modelos de 3B suelen presentar mayor tasa de alucinación que modelos de mayor tamaño, pero no hay datos confirmados para este caso.
- **Contexto e idiomas**: no se especifican la longitud de contexto ni los idiomas soportados, lo que impide garantizar su comportamiento en castellano o en tareas de contexto largo.
- **Pérdida de calidad por cuantización**: las variantes Q2_K y Q3_K_S introducen degradación notable respecto a x-f16; para tareas sensibles se recomienda Q5_K_M o superior.
- **Repositorio sin métricas ni documentación**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de calidad ni pruebas publicadas.
- **Compatibilidad de motores**: vLLM y TGI requieren conversión previa desde GGUF; el despliegue en producción con esos motores no es directo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-SCA-heresy-GGUF
- Modelo base: https://huggingface.co/MuXodious/Nanbeige4.3-3B-SCA-heresy
- llama.cpp (motor GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
