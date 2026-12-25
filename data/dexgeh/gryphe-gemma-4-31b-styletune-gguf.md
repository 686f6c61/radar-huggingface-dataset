# dexgeh/Gryphe-Gemma-4-31B-StyleTune-GGUF

## Resumen

Gryphe-Gemma-4-31B-StyleTune-GGUF es la versión cuantizada en formato GGUF de Gryphe/Gemma-4-31B-StyleTune, un modelo de lenguaje de 31B parámetros (32.106.631.740 pesos según los metadatos del Hub) afinado para conversación, instrucciones y escritura creativa mediante una técnica de style-tune. La cuantización la publica el usuario dexgeh, que parte de los pesos BF16 de bartowski/Gryphe_Gemma-4-31B-StyleTune-GGUF y aplica `llama-quantize` con configuraciones personalizadas por tensor.

El modelo es relevante porque ofrece recetas de cuantización explícitas y reproducibles: mantiene capas críticas en precisión alta (Q6_K, Q8_0 o F32/F16 para normas, escalas y `rope_freqs`) y comprime ataques y FFN a Q4_0 en los perfiles más agresivos. El autor documenta además un problema concreto detectado en producción —la "pereza" del modelo Q4 tras 25-30k tokens de contexto— y propone mitigarlo manteniendo Q8_0 en las primeras y últimas 8 capas.

El repositorio ocupa 120,2 GB e incluye varios perfiles de cuantización (~28 GB, ~24 GB y ~20 GB), pensados para ejecución local con llama.cpp y herramientas compatibles. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), según el nombre del modelo; detalles internos no disponibles |
| Parametros totales | 32.106.631.740 (~31B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona degradación tras 25-30k tokens en Q4) |
| Tipos de cuantizacion | GGUF: MY-Q6_K_XL (~28 GB), MY-Q5_K_M / MY-IQ5_K_M (~24 GB), MY-Q4_K_XL (~20 GB); mezclas de Q6_K, Q8_0, Q4_0 y F32/F16 por tensor |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con imatrix opcional para los perfiles Q5_K_M / IQ5_K_M) |

## Arquitectura y entrenamiento

El modelo base es Gryphe/Gemma-4-31B-StyleTune, un ajuste de estilo (style-tune) sobre Gemma 4 de 31B orientado a conversación, seguimiento de instrucciones y escritura creativa. No se dispone de información detallada sobre la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención o variantes como atención lineal o decodificación especulativa), ni sobre el volumen de tokens de entrenamiento, la composición del dataset o el uso de RLHF/DPO.

La información disponible se centra en el proceso de cuantización. Se parte de pesos BF16 (GGUF dividido en dos shards) de bartowski/Gryphe_Gemma-4-31B-StyleTune-GGUF y se aplica `llama-quantize` con reglas por tensor: las normas se mantienen en F32 (o F16 en Q5), `layer_output_scale` y `rope_freqs` en F32/F16, y se asignan Q6_K, Q8_0 o Q4_0 a atención, FFN y embeddings según el perfil. El perfil Q5_K_M / IQ5_K_M admite cuantización data-free o con una matriz de importancias (imatrix) de AtomicChat (`imatrix-coding.gguf`).

## Capacidades

- Generación de texto conversacional e instrucciones (tags `conversational`, `instruct`).
- Escritura creativa y ajuste de estilo (tag `creative-writing`, `style-tune`).
- Conversaciones multi-turno con ventanas de contexto largas, aunque con degradación documentada en cuantizaciones Q4 más allá de 25-30k tokens.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags).
- Capacidades de tool calling, agentes, visión, audio, matemáticas o código: no disponibles en la información proporcionada.

## Casos de uso

- Escritura creativa asistida: el ajuste de estilo del modelo base está diseñado para generar prosa con voz consistente; el perfil Q6_K_XL (~28 GB) preserva mejor los matices estilísticos al mantener atención y FFN en Q6_K.
- Chat conversacional local multi-turno: los perfiles Q5_K_M (~24 GB) y Q4_K_XL (~20 GB) permiten desplegar un asistente conversacional en una sola GPU de consumo alta o en dos GPUs, con contexto extendido gracias a la retención en Q8_0 de las primeras y últimas 8 capas.
- Generación de texto largo con contexto de 25-30k tokens: el perfil Q5_K_M con Q8_0 en capas extremas está específicamente pensado para evitar la "pereza" del modelo Q4 en contextos largos, siendo adecuado para resúmenes de documentos extensos o reescritura de capítulos.
- Prototipado e investigación de cuantización: las recetas `llama-quantize` documentadas permiten reproducir los perfiles y estudiar el impacto de precisiones mixtas (Q4_0 frente a Q6_K/Q8_0) en la calidad de salida.
- Integración en pipelines de inferencia con llama.cpp: el formato GGUF y la compatibilidad con endpoints permiten servir el modelo con llama.cpp o servidores compatibles en entornos sin GPUs de数据中心.
- Evaluación comparativa de style-tunes: sirve como referencia para comparar el efecto del ajuste de estilo frente a otros Gemma 4 de 31B en tareas de escritura y diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~20 GB para MY-Q4_K_XL, ~24 GB para MY-Q5_K_M / MY-IQ5_K_M y ~28 GB para MY-Q6_K_XL (tamaños de archivo indicados por el autor; la VRAM real depende de la longitud de contexto y del backend).
- GPUs recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU de consumo (por ejemplo, dos RTX 4090 de 24 GB) para los perfiles Q5 y Q6; una única RTX 4090 de 24 GB puede alojar el perfil Q4_K_XL (~20 GB) con margen limitado para contexto.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más para Q4_K_XL; los perfiles Q5 y Q6 requieren 24-28 GB o reparto entre varias GPUs.
- Opciones de despliegue: llama.cpp (formato nativo), servidores compatibles con GGUF y endpoints de inferencia; Ollama, vLLM o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| dexgeh/Gryphe-Gemma-4-31B-StyleTune-GGUF | ~31B | No disponible | GGUF (Q4/Q5/Q6 personalizados) | Apache-2.0 | Cuantizaciones propias con reglas por tensor e imatrix opcional |
| bartowski/Gryphe_Gemma-4-31B-StyleTune-GGUF | ~31B | No disponible | GGUF BF16 (origen) | Apache-2.0 (según base) | Pesos BF16 de referencia usados como entrada |
| Gryphe/Gemma-4-31B-StyleTune | ~31B | No disponible | Safetensors (modelo base) | Apache-2.0 | Modelo sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de lenguaje; no se documenta evaluación específica.
- Degradación en contextos largos: el autor advierte de "pereza" en cuantizaciones Q4 tras 25-30k tokens, mitigada parcialmente en Q5_K_M con Q8_0 en las primeras y últimas 8 capas.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe específico.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Gemma 4 subyacente antes de producción.
- Las cuantizaciones agresivas (Q4_0 en atención y FFN) pueden degradar la calidad estilística, especialmente en escritura creativa.
- El repositorio ocupa 120,2 GB, lo que exige espacio en disco considerable si se descargan todos los perfiles.

## Enlaces

- Hugging Face: https://huggingface.co/dexgeh/Gryphe-Gemma-4-31B-StyleTune-GGUF
- Modelo base: https://huggingface.co/Gryphe/Gemma-4-31B-StyleTune
- Pesos BF16 de origen: https://huggingface.co/bartowski/Gryphe_Gemma-4-31B-StyleTune-GGUF
