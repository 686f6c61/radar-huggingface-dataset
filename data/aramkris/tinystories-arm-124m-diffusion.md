# aramkris/tinystories-arm-124m-diffusion

## Resumen

El modelo `tinystories-arm-124m-diffusion` es un modelo de lenguaje de 124 millones de parámetros entrenado desde cero con un objetivo de difusión enmascarada (masked diffusion), en lugar del clásico modelado autorregresivo. Lo desarrolla el autor independiente aramkris dentro del proyecto tinystories-ARM-model, y se presenta como la variante de difusión de su modelo base autorregresivo FineWeb-Edu 124M, del que comparte arquitectura, datos y tokenizador. La diferencia entre ambos es únicamente la función objetivo: aquí el modelo genera texto denoising, partiendo de una secuencia de tokens `[MASK]` y revelando iterativamente las posiciones en las que tiene mayor confianza.

La arquitectura es un transformer de 12 capas y 768 dimensiones con RoPE, SwiGLU, sin sesgos y con QK-norm, que atiende en ambas direcciones y opera sobre un contexto de 512 tokens. Se entrenó sobre Mini FineWeb-Edu (completo) y subconjuntos de Cosmopedia, alcanzando 2,5 mil millones de tokens procesados. El checkpoint subido corresponde a la actualización 120.000 y se seleccionó por su cota de verosimilitud, aunque el autor advierte que esta empeoró en las últimas 30.000 actualizaciones.

Su relevancia es fundamentalmente de investigación: permite comparar directamente, con los mismos datos y arquitectura, el rendimiento de un objetivo autorregresivo frente a uno de difusión enmascarada a pequeña escala. No es un modelo orientado a producción: el propio autor lo describe como un modelo de investigación que produce texto fluido pero poco cohesionado y con escasos hechos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión enmascarada (masked diffusion), 12 capas x 768, RoPE, SwiGLU, sin sesgos, QK-norm, atención bidireccional |
| Parametros totales | 124M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch), más `config.json`, `metrics.json`, `loss.png`, `manifest.json` |

## Arquitectura y entrenamiento

El modelo es un transformer de 12 capas y 768 dimensiones de modelo que utiliza embeddings rotatorios (RoPE), activación SwiGLU, ausencia de términos de sesgo y normalización QK (QK-norm). La particularidad es que la atención es bidireccional: el modelo no predice el siguiente token, sino que, dada una secuencia parcialmente enmascarada, predice simultáneamente todas las posiciones con `[MASK]`. El proceso de generación parte de una continuación completamente enmascarada y, en cada paso, revela las posiciones en las que el modelo tiene mayor certeza, con 64 niveles de ruido configurados durante el entrenamiento.

El entrenamiento se realizó desde cero sobre Mini FineWeb-Edu (completo) y subconjuntos de Cosmopedia, hasta un total de 2,5 mil millones de tokens y 152.600 actualizaciones, idénticas a las del modelo base autorregresivo. El checkpoint publicado es el mejor según la cota de verosimilitud (actualización 120.000), aunque esta métrica se degradó hasta aproximadamente 3,9 en las últimas 30.000 actualizaciones. No se menciona el uso de RLHF, DPO ni ajuste por preferencias; el entrenamiento es puramente de modelado generativo con objetivo de difusión.

## Capacidades

- Generación de texto en inglés mediante denoising iterativo, partiendo de una secuencia enmascarada.
- Relleno y continuación de texto con atención bidireccional, lo que en principio permite condicionar sobre contexto a izquierda y derecha.
- Evaluación de verosimilitud de respuestas mediante cota de verosimilitud (8 enmascarados por respuesta), usada por el autor para calcular los benchmarks.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: solo inglés.
- No se documenta modo de razonamiento explícito, visión ni audio.
- Inferencia en CPU documentada en el ejemplo de uso (`load(..., "cpu")`).

## Casos de uso

- Investigación comparativa de objetivos de entrenamiento: sirve para contrastar, con datos y arquitectura idénticos, el rendimiento de difusión enmascarada frente a modelado autorregresivo a escala de 124M, tal como hace el autor en la sección 38 de su proyecto.
- Reproducción de experimentos académicos: el repositorio incluye pesos, configuración, historial de pérdida y muestras, lo que facilita replicar el pipeline de entrenamiento y evaluación en un entorno controlado.
- Estudio de decodificación por denoising: permite analizar cómo varía la calidad del texto según el número de pasos de revelado y el tamaño de bloque (`block_size`), parámetros expuestos en la API de generación.
- Docencia sobre modelos de lenguaje: por su tamaño reducido (124M) y su licencia MIT, es adecuado para explicar en clase las diferencias entre generación autorregresiva y generación por difusión.
- Pruebas de infraestructura de inferencia en CPU: el ejemplo oficial carga el modelo en CPU y genera 64 tokens, lo que permite validar pipelines ligeros sin GPU.
- Evaluación de métricas de verosimilitud en modelos no autorregresivos: el autor puntúa benchmarks como HellaSwag o PIQA mediante cotas de verosimilitud, un enfoque útil para investigar alternativas de evaluación.
- Base para experimentos de escalado: al compartir tokenizador y datos con el modelo autorregresivo base, puede servir como punto de partida para estudiar variantes de difusión a mayor escala.

## Benchmarks y rendimiento

| Modelo | Cota de verosimilitud (nats/token) | HellaSwag | LAMBADA | ARC-Easy | PIQA | Winogrande |
|---|---|---|---|---|---|---|
| Este modelo, 2,5B tokens (subido) | 3,830 | 28,0 | 14,4 | 30,1 | 55,4 | 49,1 |
| Este modelo tras 1B tokens | 3,923 | 27,6 | 11,8 | 30,7 | 54,2 | 49,6 |
| Base autorregresivo, 2,5B tokens (mismos datos) | 2,963 (pérdida) | 32,3 | 20,3 | 46,8 | 62,4 | 49,9 |

Media de benchmarks: 35,4 para este modelo (34,8 tras 1B tokens; 42,3 para el base autorregresivo). En ventanas retenidas de FineWeb-Edu, la cota de verosimilitud es 4,148 frente a la pérdida de 3,296 del base. La cota de verosimilitud es una cota superior de la pérdida por token; los benchmarks puntúan cada respuesta por su cota de verosimilitud con 8 enmascarados por respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 124M parámetros en precisión completa (fp32) el peso ronda los 0,5 GB, coherente con el tamaño del repositorio (0,5 GB).
- GPU recomendadas: no documentadas. El ejemplo oficial de inferencia se ejecuta en CPU.
- Cabe en GPU de consumo: sí, por tamaño (124M de parámetros), aunque el autor no publica requisitos específicos ni cifras de VRAM.
- Opciones de despliegue: el proyecto proporciona su propio cargador y función de generación (`diffusion_models.model.load` y `diffusion_models.sample.diffusion_generate`) dentro del repositorio de GitHub; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor señala que la generación requiere 64 pasadas para 64 tokens, lo que implica un coste computacional notablemente superior al de un modelo autorregresivo equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Objetivo | Media de benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tinystories-arm-124m-diffusion (este) | 124M | 512 | Difusión enmascarada | 35,4 | MIT | Hugging Face |
| FineWeb-Edu 124M base (autorregresivo) | 124M | 512 | Autorregresivo | 42,3 | No disponible en la información | Hugging Face |
| Modelos de difusión de lenguaje de mayor escala | No disponible | No disponible | Difusión | No disponible | No disponible | No disponible |

La comparación más directa es con el modelo autorregresivo base del mismo autor, que comparte datos, tokenizador y arquitectura y supera a este en todos los benchmarks reportados salvo Winogrande, donde las cifras son muy próximas (49,9 frente a 49,1). No se dispone de datos sobre otros modelos de difusión de lenguaje comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor lo describe como un modelo de investigación: genera texto fluido pero con conexiones laxas entre ideas y pocos hechos verificables.
- Riesgo elevado de alucinación y de contenido factualmente incorrecto, dado su tamaño y su objetivo de entrenamiento.
- Contexto limitado a 512 tokens, insuficiente para tareas que requieran documentos largos.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Coste de inferencia alto en relación con su tamaño: 64 pasadas para generar 64 tokens.
- El checkpoint publicado no es el de mejor rendimiento global: la cota de verosimilitud empeoró en las últimas 30.000 actualizaciones del entrenamiento.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento, por lo que no es adecuado para pipelines de producción que dependan de estas capacidades.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías sobre la calidad o seguridad del modelo.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre FineWeb-Edu y Cosmopedia, puede heredar sesgos de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aramkris/tinystories-arm-124m-diffusion
- Repositorio del proyecto: https://github.com/a-ramakrishnan/tinystories-ARM-model
- Historia del proyecto, sección 38 (comparación de objetivos): https://a-ramakrishnan.github.io/tinystories-ARM-model/story.html#38-two-ways-to-write-compared-f4
- Modelo base autorregresivo: https://huggingface.co/aramkris/fineweb-edu-124m-base
- Dataset Mini FineWeb-Edu: https://huggingface.co/datasets/BaoMinhTran/mini-fineweb-edu
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
