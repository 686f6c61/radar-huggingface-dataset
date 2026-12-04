# mradermacher/Cyber-Tiel-Coder-27B-A3B-i1-GGUF

## Resumen

Cyber-Tiel-Coder-27B-A3B-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo Cyber-Tiel-Coder-27B-A3B, publicada por el usuario mradermacher. El modelo base, alojado en el repositorio ManniX-ITA/Cyber-Tiel-Coder-27B-A3B, es un modelo de lenguaje de aproximadamente 26.200 millones de parámetros totales, con un diseño que el sufijo "A3B" sugiere como arquitectura de mezcla de expertos (MoE) con alrededor de 3.000 millones de parámetros activos por token, aunque esta cifra no se confirma en la información disponible.

El interés de esta publicación reside en que ofrece versiones cuantizadas con calibración imatrix (importance matrix) y weighted quants, lo que permite ejecutar un modelo de gran tamaño en hardware de consumo mediante la reducción de la precisión de los pesos. El repositorio ocupa 21,9 GB e incluye una amplia gama de niveles de cuantización, desde IQ1_S hasta Q6_K.

La información pública disponible es muy limitada: no se especifican licencia, idiomas soportados, pipeline ni resultados de benchmarks. Esta ficha refleja exclusivamente los datos verificables del repositorio y del modelo base referenciado, indicando de forma explícita los campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), según el sufijo A3B del nombre; no confirmada en la información disponible |
| Parametros totales | 26.213.016.704 (aprox. 26,2 mil millones) |
| Parametros activos | Aproximadamente 3.000 millones según el sufijo A3B; no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de pesos safetensors del modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base Cyber-Tiel-Coder-27B-A3B. El nombre indica un modelo orientado a código ("Coder") con 27.000 millones de parámetros nominales y un diseño MoE con aproximadamente 3.000 millones de parámetros activos, patrón habitual en modelos que buscan alta capacidad con coste de inferencia reducido. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas específicas.

Respecto a esta publicación concreta, mradermacher ha generado las cuantizaciones mediante el pipeline de llama.cpp con calibración imatrix (importance matrix) y variantes "weighted", una técnica que pondera la importancia de los tensores durante la cuantización para preservar mejor la calidad en niveles de compresión agresivos. La metadata del repositorio indica quantize_version 2, output_tensor_quantised 1 y convert_type hf, lo que confirma que los pesos provienen de una conversión desde el formato Hugging Face.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Generación y asistencia en código, inferida del nombre "Coder" del modelo base; no verificada en la información disponible.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su despliegue en infraestructuras de inferencia estándar.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistencia de código en local: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar un modelo de 26.000 millones de parámetros en una GPU de consumo con 24 GB de VRAM, útil para autocompletado y revisión de código sin depender de la nube.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las variantes IQ3 e IQ4 reducen el peso a un rango manejable para equipos con 16 GB de VRAM, manteniendo calidad aceptable para tareas conversacionales.
- Prototipado de aplicaciones conversacionales: la etiqueta "conversational" y la compatibilidad con endpoints permiten integrar el modelo en backends tipo llama.cpp server para pruebas de chatbots.
- Evaluación comparativa de cuantizaciones: el repositorio incluye más de veinte niveles de cuantización, lo que permite medir el compromiso entre tamaño, velocidad y calidad en un mismo modelo.
- Inferencia en CPU con llama.cpp u Ollama: los formatos GGUF son directamente compatibles con estas herramientas, lo que habilita su uso en servidores sin GPU para tareas de baja concurrencia.
- Investigación sobre modelos MoE cuantizados: útil para estudiar cómo afecta la cuantización imatrix a modelos con expertos dispersos y pocos parámetros activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización. Las variantes IQ1/IQ2 rondan los 7-9 GB, las IQ3/Q3 en torno a 11-13 GB, las Q4 en 15-17 GB, las Q5 en 18-20 GB y Q6_K cerca de 22 GB (estimaciones a partir del tamaño del repositorio de 21,9 GB y del número de parámetros; no confirmadas por el autor).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q4_K_M y Q5_K_M; RTX 4080 (16 GB) para IQ3 y Q4 bajas; A100 o H100 para las variantes Q6_K con contexto largo o alta concurrencia.
- Cabe en GPU de consumo: sí, en las cuantizaciones IQ3, Q4 y Q5, siempre que se ajuste el contexto a la VRAM libre.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles; al tratarse de un MoE con pocos parámetros activos, se espera un throughput superior al de un modelo denso del mismo tamaño total, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Cyber-Tiel-Coder-27B-A3B (este) | 26,2 B | ~3 B (no confirmado) | no disponible | no disponible | GGUF |
| Qwen2.5-Coder-32B | 32,5 B | denso | 128 K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-V2-Lite | 15,7 B | 2,4 B | 128 K | DeepSeek License | safetensors, GGUF |
| Mixtral-8x7B | 46,7 B | 12,9 B | 32 K | Apache 2.0 | safetensors, GGUF |

La comparativa se ofrece como referencia de categoría; no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base antes de usarlo en producción.
- Idiomas no especificados: se desconoce el soporte real de castellano u otras lenguas distintas del inglés.
- Sin benchmarks publicados: no hay evidencia verificable de calidad en código, razonamiento o matemáticas.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluaciones de fidelidad disponibles.
- Sesgos: no documentados en la información disponible.
- Contexto desconocido: no se puede planificar el uso con documentos largos sin confirmar la ventana del modelo base.
- Cuantizaciones agresivas (IQ1, IQ2): pueden degradar notablemente la coherencia y la calidad del código generado.
- Repositorio con muy poca tracción (0 descargas, 1 like): sin validación comunitaria de las cuantizaciones.
- El autor de las cuantizaciones no es el autor del modelo base; conviene contrastar la metadata con el repositorio original.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/Cyber-Tiel-Coder-27B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B
