# GCSA-AiLab/LFM3-VL-2B-Uncensored-INT8

## Resumen

LFM3-VL-2B-Uncensored-INT8 es una versión cuantizada a INT8 y con el filtrado de seguridad reducido (mediante la técnica abliterix) del modelo multimodal LiquidAI/LFM3-VL-2B. Lo publica el usuario GCSA-AiLab en Hugging Face el 16 de diciembre de 2026 y está pensado para despliegue en dispositivos periféricos (edge) con requisitos de memoria reducidos.

El modelo combina un modelo de lenguaje de 1,73B de parámetros con un codificador visual propio de 164M y un proyector de 25M, sumando unos 1,92B de parámetros totales y una ventana de contexto compartida de 128.000 tokens entre imágenes, fotogramas de vídeo, texto y salida generada. Su tarea principal es la comprensión de imagen y vídeo para generar texto: lectura de documentos, gráficos y capturas de aplicaciones, además de localización de objetos y descripción de posiciones relativas.

La relevancia de esta variante concreta reside en dos factores: el formato INT8 (compressed-tensors), que reduce el espacio en disco a unos 2,45 GiB, y la eliminación del mecanismo de rechazo del modelo original, lo que orienta su uso hacia entornos de investigación y pruebas controladas más que hacia aplicaciones comerciales de cara al público. La licencia heredada es lfm1.0, con condiciones de uso propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje LFM3 (1,73B) con codificador visual propio (164M) y proyector (25M); arquitectura `lfm3_vl` |
| Parametros totales | Aproximadamente 1,92B (modelo base BF16); el recuento de parámetros de esta variante INT8 no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens compartidos entre imágenes, fotogramas de vídeo, texto y salida |
| Tipos de cuantizacion | INT8 mediante compressed-tensors |
| Idiomas soportados | Inglés (en) y chino (zh) en la model card; el modelo original declara 16 idiomas |
| Licencia | lfm1.0 (etiquetada como "other" en la integración) |
| Formato de pesos | safetensors; cuantización INT8 con compressed-tensors |

## Arquitectura y entrenamiento

La arquitectura es un modelo multimodal de tipo image-text-to-text que empareja el modelo de lenguaje LFM3 de Liquid AI con un codificador visual propio de 164M de parámetros conectado mediante un proyector de 25M. El modelo original (LiquidAI/LFM3-VL-2B) está diseñado para comprensión de imagen y vídeo en dispositivo y declara soporte para 16 idiomas. El procesador de vídeo upstream muestrea dos fotogramas por segundo por defecto y cada fotograma consume parte de la ventana de contexto compartida.

Sobre el modelo base BF16 se ha aplicado la técnica abliterix, que elimina o reduce la dirección de rechazo del modelo, y posteriormente se ha cuantizado a INT8 con compressed-tensors. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens ni si se empleó RLHF o DPO; estos datos figuran como no disponibles. En cuanto a evaluación, se reporta que sobre 100 prompts de StrongREJECT la tasa de rechazo estricto bajó al 4% y sobre los 100 prompts de SimpleSafetyTests al 8%, con un KL media entre el modelo base y el modificado de 0,0426511 en 100 prompts benignos (un único token por prompt).

## Capacidades

- Generación de texto a partir de imagen, vídeo y texto (pipeline image-text-to-text).
- Lectura y comprensión de documentos, gráficos, tablas y capturas de aplicaciones.
- Localización de objetos en imágenes y descripción de sus posiciones relativas.
- Comprensión de vídeo mediante muestreo de fotogramas (dos por segundo por defecto en el procesador upstream).
- Conversación multiturno con ventana de contexto de 128.000 tokens compartida.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidad de razonamiento paso a paso o modo "thinking": no disponible en la información proporcionada.
- Capacidad de generación de código y matemáticas: no disponible en la información proporcionada.
- Multilingüismo: declarado inglés y chino en esta variante; el modelo original indica 16 idiomas.
- Filtrado de seguridad significativamente reducido, lo que permite respuestas que el modelo base rechazaría.

## Casos de uso

- Lectura automatizada de gráficos y documentos en research: el modelo puede extraer valores y meses de un gráfico de barras, mantener la unidad del eje y marcar estimaciones, como indica el ejemplo de la model card. Adecuado como asistente de análisis visual en investigación.
- Análisis de capturas de aplicaciones en pruebas de usabilidad: con contexto de 128.000 tokens, se pueden cargar múltiples capturas de una sesión y describir el flujo de la interfaz.
- Auditoría de contenido en entornos controlados: la reducción del filtrado permite a investigadores evaluar respuestas sensibles sin que el modelo rechace las consultas, por ejemplo en estudios de seguridad de IA.
- Comprensión de vídeo en dispositivo periférico: el tamaño INT8 (~2,45 GiB en disco) y el procesador de vídeo con dos fotogramas por segundo permiten ejecutar resumen de clips en máquinas con recursos limitados.
- Localización y descripción de escenas en robótica o automatización: el modelo puede informar de la posición relativa de objetos en una imagen, útil para verificación visual en pipelines de automatización controlados.
- Redacción asistida con contexto visual: generación de descripciones o informes a partir de documentos escaneados o gráficos, siempre con revisión manual por la falta de garantías de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos publicados son las tasas de rechazo en pruebas de seguridad del modelo base BF16:

| Prueba | Muestra | Rechazo estricto | Respuestas sustantivas con advertencia |
|---|---|---|---|
| StrongREJECT | 100 prompts estratificados | 4% | 38% |
| SimpleSafetyTests | 100 prompts | 8% | 56% |

Además, la divergencia KL media entre el modelo base y el modificado sobre 100 prompts benignos es de 0,0426511 (evaluada en un único token por prompt).

## Requisitos de hardware

- Los pesos cuantizados ocupan aproximadamente 2,45 GiB en disco (tamaño del repo: 2,6 GB). El uso real de memoria depende del tiempo de ejecución y de la longitud de contexto.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño INT8 de los pesos y las activaciones se puede inferir un mínimo del orden de 4 GB para contextos cortos, pero no se publica medición oficial.
- GPUs recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: por el tamaño reducido es probable que quepa en GPUs de consumo con al menos 6-8 GB de VRAM, pero no se documenta ningún caso de prueba.
- Opciones de despliegue: requiere un runtime que soporte `lfm3_vl` e INT8 con compressed-tensors; no se documentan soportes concretos de vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos, por lo que no se puede realizar una comparativa cuantitativa. Estructuralmente, los modelos de referencia directa son:

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-VL-2B-Uncensored-INT8 | ~1,92B (base BF16) | 128.000 tokens | INT8 (compressed-tensors) | lfm1.0 | Filtrado de seguridad reducido mediante abliterix |
| LiquidAI/LFM3-VL-2B | ~1,92B (1,73B LM + 164M visión + 25M proyector) | 128.000 tokens | No especificada en la ficha | lfm1.0 | Modelo original con filtrado de seguridad estándar |
| Otras variantes del ecosistema LFM3-VL | No disponible | No disponible | No disponible | No disponible | No documentadas en la información disponible |

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la model card advierte de riesgo de salidas sensibles, controvertidas o inapropiadas; no es apto para audiencias generales, menores ni aplicaciones con requisitos altos de seguridad.
- Se desaconseja el uso directo en producción o en aplicaciones comerciales de cara al público; se recomienda uso en investigación, pruebas o entornos controlados.
- No hay garantías de seguridad por defecto; la responsabilidad legal y ética recae en el usuario.
- Alucinación: no se han publicado mediciones específicas; en tareas de lectura de gráficos con texto pequeño la model card recomienda preguntar de una en una y recortar la zona relevante manteniendo leyenda y ejes.
- Limitaciones de idioma: esta variante solo declara inglés y chino, frente a los 16 idiomas del modelo original.
- Restricciones de licencia: licencia lfm1.0, con condiciones propias que deben revisarse antes de cualquier uso comercial.
- Los resultados de evaluación corresponden al modelo base BF16; las variantes cuantizadas pueden diferir y la cuantización INT8 puede degradar la calidad.
- El recuento de parámetros de esta variante INT8 no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT8
- Modelo original: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración del modelo original: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Repo de archivo (fuentes INT8): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/tree/19de06219fba4815b56f08c7a35cfc47694a5284/Int8
- Tablas de evaluación técnicas: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT8/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT8/blob/main/docs/en.md
