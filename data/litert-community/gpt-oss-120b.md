# litert-community/gpt-oss-120b

## Resumen

gpt-oss-120b LiteRT-LM es una conversión del modelo de razonamiento abierto de OpenAI (openai/gpt-oss-120b) al formato LiteRT-LM, realizada por la comunidad litert-community. El objetivo no es reentrenar el modelo, sino empaquetarlo para que pueda ejecutarse con la librería LiteRT-LM sobre hardware diverso (CPU y GPU WebGPU), preservando el comportamiento del modelo original. El repositorio incluye dos artefactos de 77,26 GB cada uno: una variante para CPU y otra para GPU, ambas con contexto de 4096 tokens.

El modelo subyacente es un transformer MoE de 36 capas con 117B parámetros totales y 5,1B activos por token, con 128 expertos por capa de los que se usan 4 por token. Alterna atención de ventana deslizante (128 tokens) y atención completa, y emplea el formato harmony de OpenAI, que separa el razonamiento en un canal `analysis` antes de emitir la respuesta final en el canal `final`.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 117B parámetros en un Apple M4 Max con 128 GB de memoria unificada, algo imposible con los pesos originales en MXFP4 sin conversión. La conversión re-cuantiza los expertos a int4 y adapta la activación a GELU tanh, con resultados verificados de coincidencia de veredicto con el modelo fuente en 12 de 12 preguntas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención alternada (sliding-window de 128 tokens y atención completa) |
| Parámetros totales | 117B |
| Parámetros activos | 5,1B |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | Expertos int4 blockwise (bloque 32); atención q/k/v/o y lm_head int8 por canal; router, biases, sinks, norms y tabla de tokens en fp32; activaciones fp16 en la variante GPU |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), con un fichero para CPU y otro para GPU |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 36 capas. Cada capa contiene 128 expertos, de los cuales se activan 4 por token, lo que da 5,1B parámetros activos sobre 117B totales. La atención alterna capas de ventana deslizante de 128 tokens con capas de atención completa. El modelo original de OpenAI fue entrenado con datos no especificados en esta conversión; la model card de la conversión no detalla el dataset ni el proceso de RLHF/DPO del modelo fuente.

La innovación técnica de esta conversión reside en el proceso de adaptación a LiteRT-LM. Los pesos MXFP4 originales de los expertos se re-cuantizan a int4, y la activación de los expertos se cambia a GELU en forma tanh sin el clamp a 7 del modelo fuente, porque el operador `moe` de LiteRT-LM 0.19.1 no soporta clamp ni SiLU. Cada capa implementa sus 128 expertos como un único operador custom de TFLite (`moe`), computando solo los 4 expertos enrutados por token. La variante GPU divide cada entrada de RMSNorm por su valor absoluto máximo, transporta el residual stream a 1/8, escala q antes de q·k y usa 1/64 como unidad de sesgo de los expertos para evitar desbordamientos en fp16. La activación se comparó con el SwiGLU con clamp del modelo fuente sobre las 36 capas: con los pesos MXFP4 sin cambios, el modelo elige el siguiente token del fuente en 399 de 413 posiciones de respuesta (96,6 %, teacher-forced).

## Capacidades

- Generación de texto y razonamiento con canal de análisis separado (formato harmony): el razonamiento se emite en `channels["analysis"]` y la respuesta final en el mensaje `final`.
- Razonamiento multi-paso y modo thinking implícito en el canal de análisis.
- Generación de código y matemáticas (heredado del modelo base gpt-oss-120b).
- Tool calling / function calling: las llamadas a herramientas se devuelven como texto con metadato de tipo `generic_model`.
- Soporte de conversaciones multi-turno dentro de la ventana de 4096 tokens.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión ni audio en esta conversión.

## Casos de uso

- Razonamiento asistido en local sobre Apple Silicon: un desarrollador con un M4 Max de 128 GB puede ejecutar el fichero GPU vía WebGPU con 66,72 tok/s de decodificación y 1,03 s hasta el primer token, útil para prototipado de agentes de razonamiento sin depender de la nube.
- Evaluación de modelos abiertos en pipelines de investigación: el formato LiteRT-LM permite comparar el comportamiento del modelo fuente con la versión convertida usando el mismo juez automático, como demuestra la tabla de accuracy (12/12 veredictos coincidentes).
- Generación de código en entornos con restricciones de privacidad: al ejecutarse localmente, el modelo puede integrarse en flujos de autocompletado o revisión de código sin enviar datos a servicios externos, limitado a inglés y a 4096 tokens de contexto.
- Experimentación con tool calling en agentes: las llamadas a herramientas devueltas como texto permiten integrar el modelo en orquestadores propios que parseen la salida del canal `final`, aunque requiere manejo explícito del formato.
- Despliegue en CPU para tareas de baja frecuencia: el fichero CPU con 8 hilos ofrece 4,82 tok/s de decodificación y 55 tok/s de prefill, adecuado para procesamiento por lotes no interactivo donde la latencia no es crítica.
- Docencia y formación en arquitecturas MoE: el repositorio incluye MEASUREMENTS.md con el detalle de la conversión capa a capa, lo que lo convierte en material didáctico para estudiar cuantización int4, operadores custom de TFLite y diferencias entre activaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta métricas de rendimiento y accuracy de la conversión:

| Métrica | GPU (WebGPU) | CPU (8 hilos) |
|---|---:|---:|
| Prefill (tok/s) | 1.012,98 | 55,00 |
| Decode (tok/s) | 66,72 | 4,82 |
| Time to first token | 1,03 s | 18,8 s |
| Peak footprint | 85,83 GB | 6,98 GB |
| Peak resident memory | 55,5 GB | 82,1 GB |
| Coincidencia de veredicto (12 preguntas) | 12/12 | 12/12 |
| Termina con token de stop | 12/12 | 12/12 |
| 3 turnos, ninguno peor que el fuente | 3/3 | 3/3 |

Medido en Apple M4 Max (128 GB, macOS 27.0) con LiteRT-LM 0.19.1, 1.024 tokens de prefill y 256 de decode, el 2026-11-12.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero GPU tiene un peak footprint de 85,83 GB y 55,5 GB de memoria residente; el fichero CPU ocupa 77,3 GB mapeados en memoria con un peak residente de 82,1 GB.
- GPU recomendadas: Apple M4 Max con 128 GB de memoria unificada (único hardware documentado); no se documenta soporte para A100, H100 ni RTX 4090.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.) dado el tamaño del artefacto.
- Opciones de despliegue: LiteRT-LM 0.19.1 desde PyPI (API Python) y CLI en C++ `litert_lm_advanced_main` compilado desde el tag v0.19.1; requisito mínimo de runtime LiteRT-LM 0.19.0 por el operador `moe` con activación `gelu_tanh`.
- Latencia y throughput: ver tabla de benchmarks (66,72 tok/s en GPU, 4,82 tok/s en CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-120b LiteRT-LM (esta ficha) | 117B | 5,1B | 4096 | Apache 2.0 | LiteRT-LM, CPU y GPU |
| openai/gpt-oss-120b (fuente) | 117B | 5,1B | no disponible en esta ficha | Apache 2.0 | Pesos originales en MXFP4 |
| Alternativas de formato | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras conversiones o modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- Ventana de contexto limitada a 4096 tokens, inferior a la del modelo fuente original.
- En la API Python de LiteRT-LM 0.19.1, el fichero GPU produjo respuestas de solo "!" en los turnos 2 y 3 de una conversación de 3 turnos (una ejecución, causa no identificada); el CLI en C++ con `--sampler_handles_input=false` sí coincidió con el fuente en los 3 turnos.
- La activación de los expertos difiere del modelo fuente (GELU tanh sin clamp frente a SwiGLU con clamp), lo que introduce una divergencia del 3,4 % en la elección del siguiente token (399/413 posiciones).
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de sesgo.
- Las llamadas a herramientas se devuelven como texto genérico, sin esquema estructurado, lo que exige parseo manual.
- El tamaño del artefacto (77,26 GB) limita el despliegue a hardware con al menos ~86 GB de memoria disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base en el enlace indicado.
- El rendimiento está "aún en ajuste" según la model card; las cifras pueden cambiar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/gpt-oss-120b
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Licencia del modelo base: https://huggingface.co/openai/gpt-oss-120b/blob/main/LICENSE
- Reproducción de la conversión: https://github.com/john-rocky/hf-to-litertlm/tree/main/gpt_oss_120b_work
- Detalles de medidas: MEASUREMENTS.md (referenciado en el repositorio)
- LiteRT-LM en PyPI: no disponible como URL directa en la información proporcionada
