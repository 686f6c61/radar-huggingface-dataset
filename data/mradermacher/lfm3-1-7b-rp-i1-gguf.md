# mradermacher/LFM3-1.7B-RP-i1-GGUF

## Resumen

LFM3-1.7B-RP-i1-GGUF es una colección de cuantizaciones en formato GGUF generada por mradermacher a partir del modelo base Anon170/LFM3-1.7B-RP. Se trata, por tanto, de una distribución derivada: el trabajo de mradermacher consiste en convertir y cuantizar los pesos originales en múltiples variantes de precisión (desde IQ1_S hasta Q6_K) para facilitar su despliegue en llama.cpp y entornos de inferencia local. El modelo subyacente pertenece a la familia LFM3 con aproximadamente 1.700 millones de parámetros, según se desprende del nombre, y está orientado a role-play (RP).

La relevancia de esta ficha es acotada: el repositorio no incluye model card descriptiva del modelo base, ni datos de entrenamiento, ni benchmarks, ni licencia declarada. La información disponible se limita a los metadatos de Hugging Face y a los comentarios internos del proceso de cuantización. Cualquier evaluación rigurosa del modelo requiere consultar el repositorio original Anon170/LFM3-1.7B-RP, que no forma parte de la información proporcionada.

El dato de "parámetros totales: 899.013" que aparece en los metadatos de Hugging Face es inconsistente con el nombre del modelo (1.7B) y probablemente corresponde a un tensor concreto o a un error de indexación; debe interpretarse con cautela y no como el recuento real de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, sin confirmar) |
| Parametros totales | ~1.700 millones segun el nombre del modelo; el metadato de Hugging Face indica 899.013 (inconsistente) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1, con imatrix) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Anon170/LFM3-1.7B-RP. El nombre sugiere la familia LFM3, pero no se confirma en la información proporcionada si se trata de un transformer denso, un modelo híbrido o una variante con atención lineal. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o fine-tuning específico para role-play.

Lo único verificable es el proceso de cuantización: los comentarios de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, es decir, conversión desde pesos en formato Hugging Face y cuantización con la versión 2 del pipeline de mradermacher. Se han generado cuantizaciones ponderadas con imatrix (weighted/imatrix quants), lo que habitualmente mejora la calidad de las variantes de baja precisión (IQ1, IQ2, IQ3) respecto a cuantizaciones sin matriz de importancia. La etiqueta interna `nicoboss` aparece en los metadatos, sin más contexto.

## Capacidades

- Generación de texto conversacional orientada a role-play, según el sufijo "RP" del nombre del modelo base.
- No se documentan capacidades de razonamiento, código, matemáticas o visión.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Role-play local en consumer GPU: las cuantizaciones Q4_K_M o Q5_K_M de un modelo de ~1.7B caben en GPUs de 4-8 GB de VRAM, lo que permite ejecutar conversaciones de rol en equipos de gama media mediante llama.cpp.
- Prototipado de chatbots conversacionales: usar IQ4_XS o Q4_K_S para iterar rápidamente sobre prompts y personalidad del personaje sin requerir hardware dedicado.
- Despliegue en CPU: las variantes Q2_K, Q3_K_S e IQ2 permiten inferencia en CPU con RAM modesta, útil para pruebas o entornos sin GPU.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de veinte variantes, lo que facilita medir la degradación de calidad entre precisiones para este modelo concreto.
- Ficción interactiva y narrativa generativa: el ajuste a role-play del modelo base lo hace adecuado para generar diálogos de personajes y tramas ramificadas en aplicaciones de escritura asistida.
- Experimentación académica sobre cuantización: sirve como caso de estudio de cómo las cuantizaciones i1 con imatrix afectan a modelos pequeños orientados a conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB para Q2_K/IQ2, 2,5-3 GB para Q4_K_M, 3,5-4 GB para Q6_K (estimación basada en el tamaño nominal de ~1.7B parámetros; no verificada con el modelo real).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para cuantizaciones medias (GTX 1650, RTX 3050, RTX 4060); A100/H100 no aportan ventaja significativa a este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4-8 GB de VRAM para cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa para este caso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-RP-i1-GGUF (este) | ~1.7B | no disponible | no disponible | GGUF | Cuantizaciones i1 con imatrix de un modelo RP |
| Modelo base Anon170/LFM3-1.7B-RP | ~1.7B | no disponible | no disponible | safetensors (presumible) | Origen de las cuantizaciones |
| Otras familias de ~1.7B RP | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificables |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- La model card no documenta sesgos, por lo que se desconoce el comportamiento del modelo en dominios sensibles.
- Riesgo de alucinación no evaluado; al ser un modelo pequeño (~1.7B) y orientado a role-play, es esperable una fiabilidad factual limitada.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse el repositorio original antes de cualquier despliegue en producción.
- El metadato de parámetros totales (899.013) es inconsistente con el nombre del modelo y no debe usarse como referencia.
- No hay información sobre longitud de contexto ni idiomas soportados; asumir un contexto corto (2K-8K) hasta confirmarlo con el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- Al ser una cuantización, las variantes IQ1/IQ2 pueden degradar notablemente la coherencia en comparación con los pesos originales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LFM3-1.7B-RP-i1-GGUF
- Modelo base: https://huggingface.co/Anon170/LFM3-1.7B-RP
