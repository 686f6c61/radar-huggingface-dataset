# Jiwawa/Jiwawa1.2-3B

## Resumen

Jiwawa1.2-3B es un modelo de lenguaje de 3,01B parámetros de solo texto desarrollado por Jiwawa, obtenido comprimiendo el backbone híbrido Qwen3.5-4B (4,21B parámetros) mediante capas MixT de redes tensoriales. El modelo está especializado en razonamiento matemático de nivel competición, tanto con cadena de pensamiento pura como con ejecución de código Python con estado (TIR). La compresión sustituye 18 de las 32 FFN densas por capas tensor-network, manteniendo 24 capas Gated DeltaNet y 8 de atención completa.

Es una release de investigación con receta abierta: publica checkpoints por etapa, la mezcla de datos completa, logs de W&B, un plugin de serving para vLLM en BF16 y un informe técnico detallado. El entrenamiento total (compresión y post-entrenamiento en cinco etapas de SFT) procesó 41,2B tokens en unas 10.800 horas de acelerador en Sugon 8000, con un coste estimado de unos 54.000 RMB (aproximadamente 8.000 USD).

La relevancia actual radica en su enfoque de compresión tensor-network aplicada a un modelo híbrido de atención lineal, y en su capacidad de despliegue en una única GPU de consumo (RTX 5090 de 32 GB) en BF16 con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas Gated DeltaNet + 8 capas de atención completa; 18 FFN MixT tensor-network + 14 FFN SwiGLU densas |
| Parametros totales | 3,01B (2.931.731.456 según metadatos del Hub); comprimido desde 4,21B de Qwen3.5-4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 posiciones de capacidad; SFT entrenado a ≤128K; calidad más allá de 128K no validada |
| Tipos de cuantizacion | no disponible (release en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un backbone híbrido con 24 capas Gated DeltaNet (atención lineal) y 8 capas de atención completa. Sobre esa base se seleccionaron las 18 FFN densas con menor influencia de bloque medida y se sustituyó cada una por una capa MixT de red tensorial. Tras cada sustitución, los módulos comprimidos se entrenaron para igualar la distribución de salida del profesor Qwen3.5-4B congelado antes de pasar a la siguiente capa, lo que da un proceso de destilación capa a capa.

El post-entrenamiento consta de cinco etapas de SFT, desde razonamiento matemático con cadena de pensamiento hasta uso de herramientas en Python y ajuste fino sobre soluciones verificadas. Los datasets declarados incluyen OpenMathReasoning, Nemotron-SFT-Math-v4, DeepScaleR-Preview-Dataset, OpenMathInstruct-2, fineweb, tulu-3-sft-mixture, OpenHermes-2.5, Magpie-Qwen2.5-Pro-1M, ultrachat_200k, glaive-code-assistant-v3 y tulu-3-sft-personas-instruction-following. No se documenta RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento matemático de nivel competición, con cadena de pensamiento pura.
- Ejecución de código Python con estado (TIR, tool-integrated reasoning) para resolver problemas matemáticos.
- Generación de código (dataset glaive-code-assistant-v3 en el entrenamiento).
- Seguimiento de instrucciones y conversación multi-turno (ultrachat_200k, tulu-3-sft-personas).
- Capacidad multilingüe limitada a inglés y chino.
- Modo de razonamiento extendido mediante etiquetas think, según la model card.
- No se documentan capacidades de visión, audio, tool calling genérico ni agentes multi-paso más allá del TIR.

## Casos de uso

- Investigación en compresión de modelos: el modelo sirve como banco de pruebas reproducible para estudiar sustitución de FFN por capas tensor-network, con checkpoints por etapa y logs completos.
- Resolución de problemas matemáticos de competición: apropiado para generar soluciones paso a paso con cadena de pensamiento en problemas de conteo, geometría y álgebra donde el paso crítico es elegir el principio correcto.
- Razonamiento con herramientas Python: el soporte TIR permite integrar el modelo en pipelines que ejecutan código intermedio para verificar cálculos simbólicos o numéricos.
- Despliegue en una sola GPU de consumo: con 3,01B parámetros en BF16 cabe en una RTX 5090 de 32 GB mediante vLLM y el plugin incluido, útil para prototipos y experimentos locales.
- Evaluación de recetas abiertas: investigadores pueden re-implementar y verificar por etapas el pipeline de compresión y SFT usando la mezcla de datos pública y los manifiestos curados.
- Asistencia en tareas de código y matemáticas en inglés o chino: el modelo puede emplearse en entornos educativos o de análisis técnico en esos dos idiomas, con la cautela de que la calidad más allá de 128K de contexto no está validada.

## Benchmarks y rendimiento

La model card incluye una figura de rendimiento en benchmarks de razonamiento matemático, pero no se proporcionan valores numéricos en el texto disponible. El autor indica explícitamente que los resultados se publican como diagnósticos y comprobaciones de reproducibilidad, no como afirmaciones de superioridad general.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 6 GB solo para pesos (3,01B × 2 bytes), más overhead de KV cache y activaciones; el autor indica despliegue en una RTX 5090 de 32 GB.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) para BF16 con vLLM; GPUs de mayor VRAM (A100, H100) no están documentadas pero son compatibles en principio con vLLM.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB según el autor; no se documenta soporte en GPUs de 24 GB o menos.
- Opciones de despliegue: exclusivamente vLLM con el plugin incluido; `transformers` standalone no está soportado según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jiwawa1.2-3B | 3,01B | 262K (validado ≤128K) | Apache 2.0 | Compresión tensor-network de Qwen3.5-4B; solo vLLM |
| Qwen3.5-4B (base) | 4,21B | no disponible en la información | no disponible en la información | Modelo profesor; arquitectura híbrida Gated DeltaNet + atención completa |
| Alternativas de razonamiento matemático de ~3B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Release de investigación: el autor declara explícitamente que no es un producto comercial ni una entrada de leaderboard.
- Calidad de contexto: aunque la capacidad posicional es de 262.144 tokens, el SFT se entrenó a ≤128K y la calidad más allá de 128K no está validada.
- Idiomas: solo inglés y chino; no hay soporte documentado para castellano.
- Despliegue restringido: requiere vLLM con el plugin BF16 incluido; `transformers` standalone no está soportado.
- Riesgo de alucinación: no se documentan tasas de alucinación; en tareas matemáticas fuera del dominio de entrenamiento el comportamiento no está caracterizado.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor recalca que el modelo no está pensado como producto comercial.
- Tamaño del repo: 51,5 GB, lo que implica descargas pesadas por incluir checkpoints por etapa.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ), lo que limita el despliegue en GPUs de menor VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jiwawa/Jiwawa1.2-3B
- Blog de release (inglés): https://huggingface.co/spaces/Jiwawa/Jiwawa1.2-Blog
- Blog de release (chino): https://huggingface.co/spaces/Jiwawa/Jiwawa1.2-Blog-zh
- Dataset de post-entrenamiento: https://huggingface.co/datasets/Jiwawa/Jiwawa1.2-3B-PostTrain-Data
- Logs de entrenamiento en W&B: https://forge.coreweave.com/wandb/Jiwawa-ai/Jiwawa1.2-3b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
