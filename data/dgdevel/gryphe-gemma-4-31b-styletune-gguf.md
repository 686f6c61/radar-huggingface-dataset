# dgdevel/Gryphe-Gemma-4-31B-StyleTune-GGUF

## Resumen

Gryphe-Gemma-4-31B-StyleTune-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo Gryphe/Gemma-4-31B-StyleTune, un ajuste de estilo (style-tune) sobre la familia Gemma 4 de 31B de parámetros orientado a conversación, instrucciones y escritura creativa. La publica el usuario dgdevel en Hugging Face, partiendo de los pesos BF16 ya cuantizados por bartowski, y aplicando `llama-quantize` con configuraciones personalizadas por tensor.

El interés de esta ficha radica en que las cuantizaciones no son estándar: el autor define niveles propios (MY-Q6_K_XL, MY-Q5_K/MY-i-Q5_K y MY-Q4_K_XL) con reglas específicas de precisión por capa, pensadas para mitigar la degradación de calidad en contextos largos (25-30k tokens) que el autor atribuye a una "pereza" del modelo cuantizado a Q4. El repositorio ocupa 120,2 GB y acumula 2036 descargas.

Al tratarse de una cuantización derivada, las capacidades, arquitectura y entrenamiento del modelo subyacente no se documentan en la información disponible; esta ficha se centra en lo que sí consta y marca explícitamente como no disponible todo lo demás.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4; detalles no documentados en la informacion proporcionada) |
| Parametros totales | 32.106.631.740 (aprox. 32,1B, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona ventanas de 25-30k tokens en relacion con la degradacion de las cuantizaciones Q4) |
| Tipos de cuantizacion | GGUF: MY-Q6_K_XL (~28 GB), MY-Q5_K / MY-i-Q5_K (~24 GB), MY-Q4_K_XL (~20 GB); mezclas de Q8_0, Q6_K, Q4_0, F32 y F16 por tensor |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado desde BF16; repo de 120,2 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de su pertenencia a la familia Gemma 4 y de su tamaño de 31B parámetros. La model card no describe el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Los tags indican que el modelo base es un "style-tune" orientado a conversación, instrucciones y escritura creativa, pero no se detalla el procedimiento de ajuste.

La innovación técnica documentada reside en el proceso de cuantización. El autor parte de los pesos BF16 de bartowski y aplica `llama-quantize` con `--leave-output-tensor` y reglas `--tensor-type` para asignar precisiones distintas a normas, escalas de salida, frecuencias RoPE, proyecciones de atención y capas FFN. En el nivel MY-Q5_K/MY-i-Q5_K se mantienen las primeras y últimas 8 capas en Q8_0 para contrarrestar la degradación en contextos de 25-30k tokens, y se ofrece una variante con imatrix (`imatrix-coding.gguf`, de AtomicChat) frente a la cuantización sin datos.

## Capacidades

- Generación de texto conversacional e instrucciones (tags: conversational, instruct).
- Escritura creativa y ajuste de estilo (tag: style-tune).
- Compatibilidad con endpoints (tag: endpoints_compatible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Escritura creativa asistida: el ajuste de estilo del modelo base lo hace adecuado para generar relatos, diálogos y textos con una voz consistente; las cuantizaciones MY-Q6_K_XL (~28 GB) preservan mejor el matiz estilístico que las de menor precisión.
- Asistentes conversacionales de dominio general: el tag "instruct" y la licencia Apache 2.0 permiten desplegar el modelo en entornos de atención al usuario o chat interno sin restricciones comerciales adicionales.
- Generación de texto en contextos largos (25-30k tokens): las variantes MY-Q5_K y MY-i-Q5_K mantienen las primeras y últimas 8 capas en Q8_0 precisamente para evitar la pérdida de calidad que el autor observa en Q4 a partir de esa longitud.
- Despliegue en hardware con VRAM limitada: la versión MY-Q4_K_XL (~20 GB) permite ejecutar el modelo en GPUs de 24 GB (por ejemplo, RTX 4090) con cuantización agresiva, a cambio de la degradación documentada en contextos largos.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece tres niveles con recetas reproducibles de `llama-quantize`, útil para medir el impacto de la precisión por tensor en tareas de estilo y conversación.
- Integración en pipelines locales con llama.cpp u Ollama: el formato GGUF y la disponibilidad de variantes de ~20-28 GB facilitan su uso en estaciones de trabajo sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~20 GB para MY-Q4_K_XL, ~24 GB para MY-Q5_K/MY-i-Q5_K y ~28 GB para MY-Q6_K_XL, más el overhead de contexto KV (no cuantificado en la información disponible).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, encajan en GPUs de 24 GB (RTX 4090) para Q4, y requieren 32 GB o más (A100 40 GB, H100, RTX 6000 Ada) para Q5 y Q6.
- Cabe en consumer GPU: sí, la variante MY-Q4_K_XL (~20 GB) en tarjetas de 24 GB; las variantes Q5 y Q6 quedan fuera de las consumer de gama alta actuales.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, `llama-quantize` documentado), Ollama y otros runners compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gryphe-Gemma-4-31B-StyleTune-GGUF (esta ficha) | ~32,1B | no disponible | Apache 2.0 | GGUF, 3 niveles de cuantización |
| Gryphe/Gemma-4-31B-StyleTune (modelo base) | ~32,1B | no disponible | no disponible | pesos originales |
| bartowski/Gryphe_Gemma-4-31B-StyleTune-GGUF | ~32,1B | no disponible | no disponible | GGUF BF16 y cuantizaciones estándar |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un ajuste de estilo sobre Gemma 4, hereda los sesgos del modelo base, que no se documentan aquí.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto o idioma: la model card advierte de una degradación de calidad ("lazyness") en las cuantizaciones Q4 a partir de 25-30k tokens de contexto; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Gryphe/Gemma-4-31B-StyleTune, no indicada en la información disponible.
- Caveats para producción: las cuantizaciones son recetas personalizadas del autor, no niveles estándar de llama.cpp; la variante MY-i-Q5_K depende de un imatrix externo (AtomicChat) cuya reproducibilidad no está garantizada. El repositorio de 120,2 GB contiene múltiples variantes, por lo que conviene descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/dgdevel/Gryphe-Gemma-4-31B-StyleTune-GGUF
- Modelo base: https://huggingface.co/Gryphe/Gemma-4-31B-StyleTune
- Pesos BF16 de partida: https://huggingface.co/bartowski/Gryphe_Gemma-4-31B-StyleTune-GGUF
