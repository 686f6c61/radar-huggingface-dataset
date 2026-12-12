# martincousseau/esann2027-compose-v2

## Resumen

Este repositorio no contiene un modelo entrenado al uso, sino una colección de 316 estados comprimidos de pesos derivados de seis modelos base de pequeño tamaño (SmolLM2-135M, SmolLM2-360M, SmolLM2-1.7B, Qwen2.5-0.5B, Qwen2.5-1.5B y OLMo-2-0425-1B). Lo publica el autor martincousseau como material reproducible del estudio v2 que compara el orden de aplicación de poda no estructurada y cuantización de pesos bajo compensación de Hessiano (OBS), de cara a un artículo en preparación para ESANN 2027.

El objetivo es responder a una pregunta concreta de compresión de modelos: si podar y cuantizar conmutan, es decir, si aplicar poda y luego cuantización produce el mismo resultado que el orden inverso o que una pasada conjunta. Para ello se almacenan estados con poda sola, cuantización sola y las combinaciones en tres órdenes (podar y luego cuantizar, cuantizar y luego podar, y barrido conjunto), además de brazos de ablación que aíslan por qué cuantizar primero degrada el resultado.

Cada fichero guarda únicamente las capas lineales comprimidas de los bloques decodificadores en un formato compacto exacto (códigos enteros, escala y punto cero por grupo, mapa de bits de dispersión); las embeddings, normas y cabeza LM son las del modelo base sin modificar. La decodificación reconstruye los pesos fp32 evaluados bit a bit. Es relevante para investigadores en compresión de modelos y para quien quiera reproducir o auditar resultados de poda y cuantización sobre modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de los modelos base (SmolLM2, Qwen2.5, OLMo-2); el repositorio almacena estados comprimidos de sus capas lineales |
| Parametros totales | No disponible como modelo único; los base van de 135M a 1.7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la ficha) |
| Tipos de cuantizacion | Asimétrica min-max por grupo de 128 pesos; estados de 4 y 8 bits en los ejemplos; poda no estructurada con mapas de bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato propio `esann2027-v2-compact-1` (códigos uint8, escala fp32, cero uint8, mapas de bits, valores fp32) |

## Arquitectura y entrenamiento

No hay entrenamiento propio: el repositorio es un artefacto de compresión sobre modelos ya entrenados. La arquitectura subyacente es la de cada modelo base (transformer decoder denso). El procedimiento aplica el barrido OBS del código del artículo (`src/core.py`) sobre pesos fp32, con Hessianos calculados en una única GPU (NVIDIA L4), TF32 desactivado y kernels deterministas. La calibración usa 128 ventanas de 2048 tokens de C4, y la rejilla de cuantización es asimétrica min-max por grupo de 128 pesos.

Los estados se organizan en familias de experimentos: E1 (rejilla principal en fp32, 72 estados), E3 (brazos de mecanismo Q->P, 40), E4 (puntos de frontera adicionales, 15), E5 (semillas de calibración 1 y 2, 120), E6 (rejilla sobre modelos mayores, 59) y E6B (estados de modelos mayores re-ejecutados con benchmarks, 10). La evaluación incluye perplejidad en WikiText-2 y C4, divergencia KL y acuerdo top-1 con el modelo denso, y en E1 y E4 nueve tareas zero-shot con lm-evaluation-harness 0.4.13 sobre splits completos con registros por ítem.

## Capacidades

- Generación de texto y modelado de lenguaje heredados de los modelos base (SmolLM2, Qwen2.5, OLMo-2), en su versión comprimida.
- Reproducción exacta de pesos fp32 evaluados mediante decodificación del formato compacto.
- Evaluación controlada de perplejidad (WikiText-2, C4), divergencia KL y acuerdo top-1 frente al modelo denso.
- Evaluación zero-shot en nueve tareas con lm-evaluation-harness.
- Brazos de ablación para aislar el efecto del orden poda/cuantización (reajuste de rejilla, máscara de poda, rejilla obsoleta).
- Reproducibilidad instrumentada: cada línea de resultado registra GPU, driver, imagen de Colab, versiones de librerías, commit y hash de código.
- Capacidades de tool calling, agentes, visión o audio: no disponibles.

## Casos de uso

- Investigación en compresión de modelos: usar los estados E1 para reproducir la curva de perplejidad frente a bits por peso y validar la metodología OBS en modelos pequeños.
- Estudio del orden poda/cuantización: comparar `p_then_q`, `q_then_p` y `joint` sobre el mismo modelo base para determinar si los operadores conmutan en la práctica.
- Análisis de mecanismos de degradación: emplear los brazos `q_then_p_refit`, `q_then_p_pmask`, `q_then_p_pmask_refit` y `p_then_q_stale` para atribuir la pérdida a la rejilla de cuantización o a la máscara de poda.
- Validación de robustez a semillas: usar los 120 estados de E5 (semillas 1 y 2) para medir la varianza de los resultados de calibración.
- Docencia y divulgación: cargar estados con `load_esann2027.py` en un cuaderno para ilustrar el efecto de la poda y la cuantización sobre la perplejidad con ejemplos concretos.
- Auditoría de pipelines de compresión: contrastar una implementación propia de poda y cuantización contra estos estados de referencia bit a bit.
- Reproducibilidad de publicación: enlazar cada estado con su ejecución de Weights & Biases para verificar métricas y diagnósticos por capa.

## Benchmarks y rendimiento

Resultados parciales publicados en la model card (perplejidad WikiText-2 test, C4 validación y KL frente al denso) para SmolLM2-135M:

| Estado | Familia | Semilla | bits/peso | PPL | C4 PPL | KL |
|---|---|---|---|---|---|---|
| Poda 25% | E1 | 0 | 13,00 | 16,48 | 21,63 | 0,067 |
| Poda 33% | E1 | 0 | 11,67 | 18,37 | 23,58 | 0,173 |
| Poda 50% | E1 | 0 | 9,00 | 32,82 | 39,17 | 0,740 |
| Poda 60% | E4 | 0 | 7,40 | 71,43 | 80,24 | 1,503 |
| 8 bits | E1 | 0 | 8,00 | 15,44 | 20,59 | 0,002 |

El resto de estados (combinaciones y brazos de ablación) no se incluyen en la información disponible; los resultados completos están en el repositorio de GitHub y en Weights & Biases.

## Requisitos de hardware

- Los estados se generaron y evaluaron en una NVIDIA L4 (fp32, TF32 desactivado, kernels deterministas).
- VRAM de inferencia: depende del modelo base cargado; un SmolLM2-135M en fp32 ocupa del orden de 0,5 GB de pesos, y un SmolLM2-1.7B en fp32 del orden de 7 GB, más activaciones y caché KV.
- Cabe en GPU consumer (RTX 3060, 4090, etc.) para todos los modelos base en fp32; los estados comprimidos reducen el espacio de las capas lineales.
- Despliegue: el repositorio proporciona `load_esann2027.py` que reconstruye el modelo con transformers en fp32; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| esann2027-compose-v2 (este) | estados de 135M a 1.7B | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| SmolLM2-135M / 1.7B | 135M / 1.7B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B / 1.5B | 0.5B / 1.5B | no disponible | Apache 2.0 | Hugging Face |
| OLMo-2-0425-1B | 1B | no disponible | Apache 2.0 | Hugging Face |

La comparación directa de rendimiento no procede: este repositorio no es un modelo alternativo, sino un conjunto de estados comprimidos de esos mismos modelos base.

## Limitaciones y advertencias

- No es un modelo listo para producción: es material de investigación con 0 descargas y 0 likes, sin pipeline declarado.
- Los pesos solo son válidos para las capas lineales comprimidas; embeddings, normas y cabeza LM deben tomarse del modelo base correspondiente.
- El formato `esann2027-v2-compact-1` es propio y requiere el cargador del repositorio; no es compatible directamente con vLLM, llama.cpp ni Ollama.
- La calibración usa un único conjunto (C4) y ventanas de 2048 tokens; el comportamiento fuera de esa distribución no está caracterizado.
- El artículo está en preparación para ESANN 2027; los resultados completos y la cita aún no están disponibles.
- El repositorio ocupa 133,8 GB, lo que dificulta su descarga y almacenamiento local.
- No se declaran idiomas soportados ni sesgos específicos; los hereda de los modelos base.
- Riesgo de alucinación: el de los modelos base subyacentes, no evaluado en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero la calidad de los estados comprimidos para producción no está validada.

## Enlaces

- Hugging Face: https://huggingface.co/martincousseau/esann2027-compose-v2
- Código y resultados: https://github.com/martin-cousseau/pruning-quantization-compose (rama `main`)
- Weights & Biases: https://wandb.ai/martin-css/esann2027-compose-v2
- Modelos base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M, https://huggingface.co/HuggingFaceTB/SmolLM2-360M, https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B, https://huggingface.co/Qwen/Qwen2.5-0.5B, https://huggingface.co/Qwen/Qwen2.5-1.5B, https://huggingface.co/allenai/OLMo-2-0425-1B
