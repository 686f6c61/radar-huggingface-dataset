# Dissoluton/Karpathy-100K

## Resumen

Karpathy-100K es un modelo de lenguaje de escala muy reducida (100.000 parámetros) publicado por el usuario Dissoluton en Hugging Face. Se trata de una implementación inspirada en el ecosistema llama2.c de Andrej Karpathy, entrenada específicamente sobre el dataset TinyStories de Ronen Eldan, un corpus de cuentos infantiles sintéticos diseñado para estudiar el aprendizaje lingüístico en modelos pequeños.

El modelo resuelve un problema de carácter educativo y experimental: demostrar que arquitecturas transformer mínimas pueden generar texto coherente en inglés cuando se entrenan sobre datos simplificados y altamente estructurados. No está pensado para uso en producción ni para tareas de razonamiento complejo, sino como banco de pruebas para investigar dinámicas de entrenamiento, tokenización y generación en el régimen de parámetros extremadamente bajos.

Su relevancia actual es limitada fuera del ámbito de la investigación reproducibilidad y docencia. Con solo 100K parámetros, queda varios órdenes de magnitud por debajo de los modelos pequeños convencionales (por ejemplo, 100M-1B), lo que lo convierte en una curiosidad técnica más que en una herramienta práctica. La licencia MIT y el formato safetensors facilitan su inspección y reutilización con fines académicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo llama2.c) |
| Parametros totales | 100.000 (aproximado, según nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño de llama2.c, un transformer decoder-only minimalista con atención multi-cabeza estándar, capas feed-forward y normalización. El número exacto de capas, dimensiones ocultas y cabezas de atención no se especifica en la información disponible, aunque el tamaño total de 100K parámetros sugiere una configuración muy compacta (probablemente pocas capas y dimensiones de embedding en el rango de decenas).

El entrenamiento se realizó sobre el dataset TinyStories (roneneldan/TinyStories), un corpus de cuentos cortos generados por modelos mayores y filtrados para contener vocabulario y estructuras gramaticales simples. La métrica declarada es perplexity, aunque no se publican valores concretos. No hay evidencia de RLHF, DPO ni técnicas de alineación; se trata de un entrenamiento de lenguaje autoregresivo estándar sobre datos sintéticos.

## Capacidades

- Generación de texto en inglés a nivel de cuento infantil: frases cortas, vocabulario limitado y estructuras narrativas simples.
- Modelado de lenguaje autoregresivo básico (predicción del siguiente token).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: únicamente inglés.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.
- Adecuado para experimentación con tokenización y dinámicas de entrenamiento a muy pequeña escala.

## Casos de uso

- Docencia y formación: servir como ejemplo didáctico para explicar cómo funciona un transformer decoder-only desde cero, dado su tamaño reducido y su formato safetensors inspeccionable.
- Reproducibilidad de experimentos: permite replicar pipelines de entrenamiento estilo llama2.c sobre TinyStories con recursos mínimos (CPU o una GPU consumer antigua).
- Pruebas de tokenizadores: al operar sobre vocabulario infantil simplificado, es útil para validar tokenizadores en dominios de baja complejidad léxica.
- Generación de cuentos sintéticos de ejemplo: puede producir narrativas muy simples para prototipos de interfaces o demos educativas, siempre con revisión humana.
- Investigación en scaling laws: punto de referencia en el extremo inferior del espectro de parámetros para estudiar curvas de pérdida frente a tamaño.
- Benchmarking de frameworks de inferencia: útil para validar el soporte de safetensors y herramientas de carga en entornos de pruebas, dado su bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en pesos (100K parámetros en fp32 ≈ 0,4 MB); cabe en cualquier dispositivo.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problema.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o inferior, y en Raspberry Pi.
- Opciones de despliegue: carga directa con PyTorch y safetensors; compatible con scripts estilo llama2.c; no se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles, aunque por tamaño serán extremadamente bajos en coste computacional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Karpathy-100K | ~100K | no disponible | MIT | Hugging Face |
| TinyStories-1M (variantes comunitarias) | ~1M | no disponible | variable (MIT/Apache) | Hugging Face |
| llama2.c stories15M | ~15M | 256 tokens (típico) | MIT | Repo GitHub + HF |

La comparativa se basa en la familia de modelos TinyStories y llama2.c, que comparten filosofía de entrenamiento y dominio de datos. Karpathy-100K es el más pequeño de los tres, con capacidad generativa correspondientemente más limitada.

## Limitaciones y advertencias

- Tamaño extremadamente reducido: la coherencia del texto generado será muy limitada incluso en el dominio de TinyStories.
- Riesgo elevado de alucinación y de generar texto sin sentido fuera del dominio de cuentos infantiles.
- Solo inglés; no soporta otros idiomas.
- Entrenado sobre datos sintéticos, lo que puede introducir sesgos propios del modelo generador que produjo TinyStories.
- No apto para uso en producción, atención al cliente ni tareas que requieran fiabilidad.
- La licencia MIT permite uso comercial, pero la calidad del modelo hace inviable cualquier aplicación comercial real.
- No se documentan detalles de tokenización, contexto máximo ni hiperparámetros de entrenamiento, lo que dificulta su reproducibilidad exacta.

## Enlaces

- Hugging Face: https://huggingface.co/Dissoluton/Karpathy-100K
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Repositorio llama2.c (referencia arquitectónica): https://github.com/karpathy/llama2.c
