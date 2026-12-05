# KDDSTLC/lfed-qwen2.5-coder-14b-two-hop-gguf

## Resumen

`KDDSTLC/lfed-qwen2.5-coder-14b-two-hop-gguf` es una exportación en formato GGUF del modelo `KDDSTLC/lfed-qwen2.5-coder-14b-two-hop-bf16`, un ajuste fino (LoRA de rango 64) sobre `Qwen/Qwen2.5-Coder-14B-Instruct`. El ajuste se ha entrenado sobre trayectorias verificadas de tipo "Multi-Turn Two-Hop guard-aware" en el dominio de rendición de cuentas educativas K-12, con etiquetas asociadas a DuckDB, text-to-SQL y generative UI. El resultado es un modelo especializado en consultas SQL de varios saltos sobre bases de datos DuckDB dentro de flujos conversacionales.

El interés práctico del modelo reside en su orientación a text-to-SQL multi-salto con conciencia de guardas (guard-aware), un nicho poco cubierto por los modelos generalistas. La versión publicada aquí es una cuantización calibrada `Q4_K_M` de 8.571,7 MB, pensada para despliegue local con llama.cpp u Ollama. El modelo base aporta 14.770.033.664 parámetros y la arquitectura transformer decoder-only de Qwen2.5-Coder, orientada a código y con capacidades conversacionales.

La ficha se basa únicamente en la información disponible en la model card y en los metadatos de Hugging Face; no se han publicado resultados de benchmarks ni detalles completos del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder), ajuste fino LoRA r64 sobre el modelo instruct |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` calibrado (imatrix); el repo bf16 de origen contiene pesos en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (este repo); safetensors/bf16 en el repo base |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-14B-Instruct`, un transformer decoder-only denso de aproximadamente 14.770 millones de parámetros. Sobre él se aplicó un ajuste fino LoRA de rango 64 entrenado sobre `unsloth/qwen2.5-coder-14b-instruct-bnb-4bit` y posteriormente fusionado en los pesos del modelo instruct antes de la cuantización. El adaptador se entrenó sobre trayectorias verificadas "Multi-Turn Two-Hop guard-aware" del dominio de rendición de cuentas educativas K-12, lo que sugiere un énfasis en consultas SQL encadenadas (dos saltos) con verificación de guardas intermedias.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO adicionales. La cuantización GGUF `Q4_K_M` se ha calibrado con imatrix, lo que típicamente mejora la fidelidad de la cuantización respecto a una calibración por defecto. No se documentan innovaciones arquitectónicas propias más allá del ajuste fino.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredado de Qwen2.5-Coder-14B-Instruct.
- Generación de código y, específicamente, text-to-SQL orientado a DuckDB.
- Resolución de consultas SQL de dos saltos (two-hop) con conciencia de guardas intermedias.
- Soporte de generative UI según las etiquetas del autor (generación de componentes de interfaz a partir de consultas).
- Capacidades de tool calling y function calling heredadas del modelo base instruct (no verificadas específicamente en este ajuste).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Asistente de consultas analíticas sobre DuckDB: el modelo traduce preguntas en lenguaje natural a SQL de varios saltos, encadenando subconsultas y verificando guardas intermedias antes de ejecutar.
- Generación de paneles de generative UI: a partir de una consulta SQL resuelta, el modelo puede producir la especificación de un componente de interfaz que muestre el resultado, integrándose en flujos de business intelligence.
- Automatización de informes de rendición de cuentas educativas K-12: consultas multi-tabla sobre métricas de centros y alumnos con validación de guardas para evitar agregaciones incorrectas.
- Copiloto de SQL para analistas: sugerencias de consultas encadenadas con explicación del razonamiento intermedio, útil en entornos donde la trazabilidad de cada salto es requisito.
- Validación de pipelines de datos: el modelo puede generar consultas de comprobación que verifiquen invariantes en dos pasos sobre tablas DuckDB.
- Prototipado rápido de agentes de datos: al estar en GGUF, se puede desplegar localmente con llama.cpp u Ollama para iterar sobre flujos de text-to-SQL sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para la cuantización `Q4_K_M` publicada: en torno a 8,6 GB de pesos, más overhead de contexto KV; se recomienda al menos 10-12 GB de VRAM para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090, A100 40/80 GB, H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090).
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (`lfed-qwen2.5-coder-14b-two-hop-gguf`) | 14,77 B | no disponible | Text-to-SQL two-hop sobre DuckDB | no disponible | GGUF Q4_K_M |
| `Qwen/Qwen2.5-Coder-14B-Instruct` | ~14,7 B | no disponible en esta ficha | Código generalista e instruct | Apache 2.0 (según el modelo original) | safetensors, GGUF |
| `Qwen/Qwen2.5-Coder-7B-Instruct` | ~7,6 B | no disponible en esta ficha | Código generalista, menor coste | Apache 2.0 (según el modelo original) | safetensors, GGUF |

La comparación con alternativas especializadas en text-to-SQL multi-salto no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está orientado a un dominio muy concreto (rendición de cuentas educativas K-12 y DuckDB); su rendimiento fuera de ese ámbito puede degradarse respecto al modelo base.
- No se han publicado evaluaciones independientes; el rendimiento real en producción es desconocido.
- La licencia no está indicada, lo que impide confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base (Qwen2.5-Coder) y del autor del ajuste antes de desplegarlo.
- Riesgo de alucinación en la generación de SQL: las consultas pueden referenciar columnas o tablas inexistentes; se recomienda validación y ejecución en sandbox.
- La longitud de contexto no está documentada; no se debe asumir la del modelo base sin verificación.
- Los idiomas soportados no están documentados; el ajuste se entrenó presumiblemente en inglés.
- La cuantización `Q4_K_M` introduce una pérdida de precisión respecto al bf16; para tareas sensibles conviene comparar con la versión bf16 del repo base.

## Enlaces

- Hugging Face (este repo GGUF): https://huggingface.co/KDDSTLC/lfed-qwen2.5-coder-14b-two-hop-gguf
- Repo base bf16: https://huggingface.co/KDDSTLC/lfed-qwen2.5-coder-14b-two-hop-bf16
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Modelo de entrenamiento LoRA: https://huggingface.co/unsloth/qwen2.5-coder-14b-instruct-bnb-4bit
