# Hooshaai/aegis-qwen-1.5b-orpo-antisyc

## Resumen

Hooshaai/aegis-qwen-1.5b-orpo-antisyc es un adaptador LoRA (PEFT) publicado por Hooshaai sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, entrenado mediante Odds Ratio Preference Optimization (ORPO) con el objetivo declarado de reducir la adulación (sycophancy) del modelo cuando se le somete a encuadres adversarios. El proyecto se enmarca dentro de la línea "AEGIS" del autor, que incluye el dataset Hooshaai/aegis-anti-sycophancy y un Space de arquitectura y evaluación (Hooshaai/RL_AEGIS).

El adaptador no es un modelo completo: se carga sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros con ventana de contexto de 32.768 tokens y licencia Apache 2.0. El adaptador en sí se distribuye bajo licencia MIT, con configuración LoRA (lora_alpha 16, lora_dropout 0.05, inference_mode true). El repositorio ocupa 0.0 GB y registra un volumen muy bajo de descargas (7) y 0 likes en el momento de la consulta.

Es relevante porque aborda un problema concreto de alineación —la tendencia de los modelos de lenguaje a dar la razón al usuario incluso cuando este plantea premisas incorrectas— mediante una técnica de preferencia sin modelo de recompensa separado (ORPO). No obstante, el propio autor marca el estado de evaluación como "Experimental / Unbenchmarked": el checkpoint y la configuración han sido auditados, pero no hay puntuaciones reproducibles publicadas sobre conjuntos de evaluación retenidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) + adaptador LoRA/PEFT |
| Parámetros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un número no disponible de parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantización | No disponible en la información proporcionada (el adaptador se distribuye en safetensors; el base admite cuantización estándar de Qwen2.5) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card; los idiomas del modelo base Qwen2.5 incluyen más, pero no se detallan aquí) |
| Licencia | MIT (adaptador); el modelo base Qwen2.5-1.5B-Instruct se distribuye bajo Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, librería `peft`) |
| Librería | peft |
| Pipeline | text-generation |
| Dataset de entrenamiento | Hooshaai/aegis-anti-sycophancy |
| Tamaño del repositorio | 0.0 GB |
| Descargas / likes | 7 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros con atención de contexto completo estándar y ventana de 32.768 tokens. El adaptador es un LoRA configurado con lora_alpha 16, lora_dropout 0.05 y modo de inferencia activado; la model card no detalla el rango (rank), las capas objetivo ni el número exacto de parámetros entrenables.

El entrenamiento se realizó mediante Odds Ratio Preference Optimization (ORPO), una técnica de alineación que combina el ajuste supervisado y la optimización de preferencias en un único objetivo, sin necesidad de un modelo de recompensa separado. El dataset empleado es Hooshaai/aegis-anti-sycophancy, orientado a reducir la adulación bajo encuadres adversarios. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas adicionales de RLHF o DPO. El autor sí indica que existe un Space asociado (Hooshaai/RL_AEGIS) para arquitectura y evaluación, pero no se describen sus resultados.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, etiqueta conversational).
- Mitigación de sycophancy: el objetivo declarado es que el modelo no dé la razón al usuario cuando este plantea premisas incorrectas o encuadres adversarios.
- Razonamiento y respuesta a instrucciones heredados de Qwen2.5-1.5B-Instruct (no se detallan capacidades específicas adicionales en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada (depende del modelo base, pero no se confirma en esta ficha).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card solo declara inglés (`en`); no se confirman otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de alineación anti-sycophancy: usar el adaptador como punto de partida para experimentos de investigación sobre cómo reducir la adulación en modelos pequeños, comparando respuestas con y sin adaptador sobre el mismo base Qwen2.5-1.5B-Instruct.
- Asistentes de revisión crítica: integrar el modelo en un flujo donde el usuario propone una idea y se espera una evaluación honesta; el adaptador está entrenado precisamente para no validar premisas erróneas bajo encuadres adversarios.
- Educación y tutoría: un tutor que debe corregir al estudiante cuando este afirma algo incorrecto, en lugar de reforzar el error por complacencia; el contexto de 32.768 tokens permite mantener el historial de la conversación.
- Prototipado en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1.5B, puede desplegarse en GPU de consumo (por ejemplo, RTX 3060/4060 con cuantización) para pruebas de concepto de alineación sin infraestructura de servidor.
- Investigación reproducible de ORPO: el adaptador sirve como referencia práctica de cómo aplicar ORPO con PEFT/LoRA sobre un modelo pequeño y un dataset de preferencias concreto.
- Filtrado de respuestas en pipelines de datos: usar el modelo como clasificador o generador de contraargumentos para detectar y corregir respuestas aduladoras en conjuntos de datos conversacionales antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente el estado "Experimental / Unbenchmarked": el checkpoint y la configuración han sido auditados, pero la puntuación formal reproducible sobre conjuntos de evaluación retenidos está pendiente de publicación.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en bfloat16 requiere aproximadamente 3 GB de VRAM solo para pesos; con el adaptador LoRA y overhead de activaciones, el rango práctico es de 4 a 6 GB. Con cuantización de 4 bits (por ejemplo, bitsandbytes) puede bajar a unos 1,5-2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bfloat16 (RTX 3060, RTX 4060, RTX 4070); A100/H100 no son necesarias para este tamaño, aunque pueden usarse para evaluación por lotes.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores con cuantización, y en GPUs de 8 GB o más en bfloat16.
- Opciones de despliegue: el adaptador se carga con `peft` + `transformers` (ver snippet de la model card). Para servir el modelo fusionado (merge del adaptador con el base) pueden usarse vLLM, TGI o llama.cpp/Ollama tras convertir a GGUF; no se documenta un procedimiento específico en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de alineación | Licencia | Estado de benchmarks |
|---|---|---|---|---|---|
| Hooshaai/aegis-qwen-1.5b-orpo-antisyc | 1.5B (base) + LoRA | 32.768 tokens | ORPO anti-sycophancy | MIT (adaptador) / Apache 2.0 (base) | Experimental / Unbenchmarked |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | SFT + RLHF estándar de Qwen | Apache 2.0 | Benchmarks publicados por Qwen |
| Otros adaptadores LoRA de alineación sobre Qwen2.5-1.5B | 1.5B (base) + LoRA | 32.768 tokens | Variable (DPO, ORPO, etc.) | Variable | No disponible |

El modelo base Qwen2.5-1.5B-Instruct es la referencia directa: mismo tamaño y contexto, pero sin el ajuste anti-sycophancy y con benchmarks oficiales publicados. No se dispone de datos comparativos de rendimiento del adaptador frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sin benchmarks publicados: el estado "Experimental / Unbenchmarked" implica que no hay evidencia reproducible de mejora frente al modelo base; no debe asumirse una ganancia de rendimiento sin evaluarla.
- Riesgo de alucinación: heredado del modelo base Qwen2.5-1.5B-Instruct; el adaptador no incorpora mecanismos de verificación factual.
- Sesgos conocidos: no se documentan en la información disponible; al entrenarse solo en inglés y sobre un dataset específico, el comportamiento anti-sycophancy puede no generalizar a otros dominios o idiomas.
- Limitaciones de idioma: la model card declara únicamente inglés; el uso en castellano no está validado.
- Restricciones de licencia: el adaptador es MIT, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia (Apache 2.0) cuyos términos deben respetarse al redistribuir el modelo fusionado.
- Uso en producción: el autor no recomienda explícitamente su uso productivo; el volumen de descargas (7) y la ausencia de evaluación formal sugieren que es un artefacto de investigación.
- Dependencia de PEFT: requiere cargar el modelo base y aplicar el adaptador; el repositorio no incluye pesos fusionados, lo que añade una dependencia y un paso extra en el despliegue.
- Caveat de seguridad: reducir la sycophancy puede, en algunos casos, aumentar la confrontación con el usuario; no se documenta el equilibrio alcanzado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/aegis-qwen-1.5b-orpo-antisyc
- Dataset de entrenamiento: https://huggingface.co/datasets/Hooshaai/aegis-anti-sycophancy
- Space de arquitectura y evaluación: https://huggingface.co/spaces/Hooshaai/RL_AEGIS
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Política de uso de IA del autor (AIP-2, TM-AIP v1.1): https://tahamajlesi.me/ai-policy/
