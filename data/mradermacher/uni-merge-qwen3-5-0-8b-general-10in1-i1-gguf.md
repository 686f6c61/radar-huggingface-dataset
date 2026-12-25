# mradermacher/Uni-Merge-Qwen3.5-0.8B-General-10in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-General-10in1-i1-GGUF es una conversión a formato GGUF, generada por el usuario mradermacher, del modelo inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1. Se trata de un modelo de lenguaje de aproximadamente 0,5 mil millones de parámetros (506,886 según los metadatos del Hub) derivado de la familia Qwen3.5, pensado para ejecutarse en hardware modesto y en entornos de inferencia local.

El repositorio ofrece cuantizaciones en formato GGUF con distintos niveles de compresión (desde IQ1_S hasta Q6_K), lo que permite ajustar el equilibrio entre calidad y consumo de memoria. La nomenclatura "10in1" y "Uni-Merge" sugiere que el modelo base se obtuvo mediante técnicas de model merging a partir de diez variantes o checkpoints, aunque la model card no detalla el procedimiento.

La relevancia de esta ficha reside en que permite evaluar rápidamente un modelo pequeño cuantizado para despliegue en CPU, GPU de consumo o dispositivos con recursos limitados, si bien la información publicada sobre el modelo es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3.5, presumiblemente transformer) |
| Parametros totales | 506.886 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no proporciona información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El nombre del modelo indica que se trata de un merge de diez variantes ("10in1") del modelo Qwen3.5-0.8B, pero no se documenta el método de fusión (por ejemplo, SLERP, TIES, DARE o model averaging).

La conversión a GGUF se realizó con el tipo de conversión "hf" y cuantización de tensores de salida (output_tensor_quantised: 1), con quantize_version 2. Se ofrecen cuantizaciones ponderadas/mediante imatrix, lo que sugiere que se usó una matriz de importancia para preservar la calidad en niveles bajos de bits. No hay más detalles técnicos disponibles.

## Capacidades

- Generación de texto en modelos de la familia Qwen3.5 (capacidades específicas del merge no documentadas).
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Inferencia local en equipos de escritorio: al ser un modelo de ~0,5 B de parámetros en GGUF, puede ejecutarse en CPU o GPU de consumo con llama.cpp u Ollama para tareas de generación de texto sin conexión.
- Prototipado rápido de aplicaciones de chat: permite validar pipelines de inferencia en entornos con recursos limitados antes de escalar a modelos mayores.
- Despliegue en dispositivos edge: las cuantizaciones IQ1_S o IQ2_XXS reducen drásticamente la huella de memoria, útil en Raspberry Pi o mini-PC.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 24 niveles distintos, lo que sirve para estudiar el impacto de la cuantización en la calidad de salida.
- Filtrado o clasificación de texto en lotes: un modelo pequeño permite procesar grandes volúmenes en CPU con bajo coste.
- Generación de borradores o autocompletado en IDE: con baja latencia en GPU de consumo, puede servir como modelo auxiliar para sugerencias de texto.
- Experimentación en investigación sobre model merging: permite reproducir o comparar el efecto de fusiones "10in1" en un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de ~0,5 B de parámetros, las cuantizaciones Q4_K_M ocupan del orden de 300-400 MB; las Q8_0 o Q6_K rondan 500-700 MB; las IQ1_S o IQ2_XXS pueden bajar de 200 MB. Estas cifras son estimaciones basadas en el tamaño del modelo, no datos publicados.
- GPU recomendadas: cualquier GPU con 1-2 GB de VRAM es suficiente; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna, e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-General-10in1-i1-GGUF | ~0,5 B | no disponible | no disponible | Hugging Face (GGUF) |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | no disponible | Hugging Face |
| Llama 3.2 1B | 1,2 B | 128k | Llama 3.2 Community | Hugging Face, GGUF |
| Gemma 3 1B | 1 B | 32k | Gemma Terms | Hugging Face, GGUF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse el repositorio del modelo base (inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1) antes de desplegarlo.
- Idiomas soportados no documentados: no se garantiza un rendimiento adecuado en castellano.
- Riesgo de alucinación elevado por el tamaño reducido del modelo (~0,5 B) y por las cuantizaciones agresivas (IQ1_S, IQ2_XXS).
- Las cuantizaciones de muy baja precisión pueden degradar notablemente la coherencia y la precisión factual.
- No hay benchmarks publicados que permitan validar la calidad del merge ni compararlo con el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La model card no documenta el procedimiento de merging ni la composición del dataset, lo que dificulta auditar sesgos o procedencia de datos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-0.8B-General-10in1-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
