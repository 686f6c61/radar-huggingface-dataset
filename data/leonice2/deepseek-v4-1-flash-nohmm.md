# leonice2/DeepSeek-V4.1-Flash-nohmm

## Resumen

DeepSeek-V4.1-Flash-nohmm es un ajuste fino quirúrgico del modelo DeepSeek-V4.1-Flash, publicado por el usuario leonice2 en Hugging Face. No es un modelo completo, sino un reemplazo de un único shard del checkpoint oficial (`model-00043-of-00048.safetensors`), el que contiene la matriz de pesos de la cabeza de lenguaje (`head.weight`). El objetivo es corregir un fallo de degeneración específico del modelo base: la aparición de bucles de tokens del tipo "Hmm, hmm — hmm: hmm, hmm…" dentro del bloque de razonamiento, que el modelo casi nunca abandona en sesiones de agente largas.

El ajuste se limita exclusivamente a la LM head; el backbone, las capas draft DSpark/MTP, el tokenizador y la plantilla de chat permanecen intactos, por lo que el shard resultante es intercambiable con el original y funciona en vLLM estándar con la receta oficial. La variante recomendada (E) elimina los bucles "hmm" y sustituye la mayoría de aperturas de frase "Let me…" por "I'll…"; existe una variante conservadora (D) que solo elimina los bucles.

La relevancia actual del proyecto es práctica: aborda un problema de robustez en producción de un modelo de razonamiento de gran escala, y lo hace con un artefacto de 2,9 GB en lugar de un reentrenamiento completo. La licencia MIT facilita su uso comercial, aunque el modelo base subyacente conserva su propia licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base DeepSeek-V4.1-Flash); este repo solo sustituye la LM head |
| Parámetros totales | no disponible (el repo contiene únicamente la cabeza: 129280×5120 en el shard E) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base; se documentan pruebas a 289.731 tokens de entrada) |
| Tipos de cuantización | FP8 (revisión UNCENSORED FP8 validada); el shard se distribuye en el formato original del checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (shard `model-00043-of-00048.safetensors` y factores de bajo rango en FP32) |

## Arquitectura y entrenamiento

El modelo base es un transformer de razonamiento de la familia DeepSeek V4.1 Flash, con capas draft DSpark/MTP para decodificación especulativa. El ajuste publicado aquí no modifica esa arquitectura: entrena únicamente la matriz `head.weight` de la cabeza de lenguaje, de dimensiones 129280×5120, contra la revisión `dba1be0a40aa45a94ad051997016db3960a90277` del modelo oficial. El resultado se distribuye como un shard de idéntico tamaño y layout de tensores que el original, de modo que las comprobaciones de integridad del checkpoint siguen pasando.

El entrenamiento se orienta a dos objetivos concretos: romper el atractor a nivel de token que produce secuencias repetitivas de "Hmm" dentro de las etiquetas think, y reducir la frecuencia de aperturas de frase "Let me…". Se ofrecen dos variantes: la E (recomendada), que cubre ambos objetivos, y la D (conservadora), que solo elimina los bucles. Además se publican los pesos de la cabeza como factores de bajo rango en FP32 (`u` de 129280×256 y `v` de 256×5120) para quien prefiera reconstruir la matriz. La release del 10 de octubre de 2026 añade un runtime de recuperación (`runtime/decode_recovery.py`) con middleware que elimina pasajes cíclicos del historial del asistente y un procesador de logits que valida cada prefijo draft de DSpark de forma independiente, respetando las máscaras de gramática.

## Capacidades

- Generación de texto y razonamiento con etiquetas think, heredados del modelo base.
- Recuperación de conversaciones contaminadas por bucles de degeneración: con el pensamiento pre-rellenado con un pasaje "hmm", la cabeza original continúa el bucle en 30 de 30 muestras y esta cabeza se recupera en 29–30 de 30.
- Eliminación de la mayoría de aperturas "Let me…" en favor de "I'll…" (variante E).
- Tool calling y round-trips de herramientas: validado con 4/4 en pruebas de tool round-trip.
- Copia exacta y tareas de código: 12/12 en copia exacta y 6/8 en código nativo según la model card.
- Soporte de decodificación especulativa DSpark/MTP en vLLM (el runtime de recuperación mantiene DSpark activado).
- Capacidades multilingües: no disponible.

## Casos de uso

- Sesiones de agente de larga duración: el modelo evita el colapso en bucles de "hmm" que aparece típicamente en lo profundo de sesiones multi-turno, lo que lo hace adecuado para agentes que acumulan historial extenso.
- Recuperación de conversaciones ya degradadas: con el runtime de recuperación, se pueden retomar sesiones contaminadas por `HEAD 401`, comillas, asteriscos de Markdown o tokens de fin de pensamiento repetidos sin que el modelo vuelva al bucle.
- Generación de código en pipelines con feedback de tests: la model card documenta 3 de 3 sesiones de código fallidas reparadas en un solo follow-up tras recibir la salida real de pytest.
- Tareas de tool calling con resultados estructurados: el middleware preserva los mensajes de usuario y herramienta y los datos JSON completos, lo que permite integrarlo en flujos donde la integridad del JSON es crítica.
- Citas de código con referencia `file:line`: sin `repetition_penalty`, la model card reporta un 98,7% de citas respaldadas por un resultado de herramienta, frente a aproximadamente el 70% con penalización 1,1.
- Despliegue en vLLM sobre hardware AMD: se incluye un script de arranque en frío fijado para 2×MI350X con ROCm, útil para entornos que no usan CUDA.
- Sustitución drop-in en infraestructura existente: al mantener el tamaño y layout del shard, se puede reemplazar el checkpoint oficial sin cambiar la configuración de servicio.

## Benchmarks y rendimiento

Resultados publicados en la model card (pruebas sintéticas de sesiones contaminadas, no una réplica de la sesión original eliminada):

| Prueba | Resultado |
|---|---|
| Regresiones nativas de procesador/middleware | 31/31 |
| Recuperación corta con semilla | 60/60 utilizables, sin ciclos sostenidos |
| 44 sesiones multi-turno sintéticas, 132 continuaciones, presupuestos de 16.384 y 32.768 tokens | 0 ciclos sostenidos, 0 respuestas en blanco, 0 truncamientos, 0 errores de API |
| Finalización estricta de tareas en esas continuaciones | 90/132 (38 errores de expectativa en tests generados, 4 resultados JSON numéricos incorrectos) |
| Tests independientes de implementaciones de caché generadas | 44/44 archivos de código superados |
| Sesiones de código fallidas con feedback real de pytest | 3/3 reparadas en un follow-up |
| Mismas 50 tareas de herramienta, baseline E frente a E + recuperación | 32/50 frente a 32/50 completadas |
| Código nativo / copia exacta a 289.731 tokens de entrada / tool round-trip | 6/8 · 12/12 · 4/4 |
| Throughput en un solo stream tras despliegue (warm code / code con thinking / ensayo) | 374,9–385,9 / 272,0 / 166,4 tok/s |
| Recuperación de bucle con pensamiento pre-rellenado | 29–30 de 30 (frente a 30/30 de continuación del bucle en el original) |

## Requisitos de hardware

- VRAM: no disponible para el modelo completo; el repo en sí ocupa 2,9 GB y solo contiene la cabeza y utilidades.
- GPU recomendadas: la configuración validada es 2×AMD MI350X con ROCm y una build de vLLM fijada en `runtime/manifest.json`.
- GPU de consumo: no disponible; el modelo base completo requiere hardware de centro de datos.
- Despliegue: vLLM estándar con la receta oficial, usando el runner V2 nativo y DSpark activado; el runtime de recuperación se instala junto a la cabeza E.
- Latencia y throughput: 374,9–385,9 tok/s en código en caliente, 272,0 tok/s con thinking y 166,4 tok/s en ensayo, medidos en un solo stream tras el despliegue (muestras pequeñas según el autor).
- Advertencia del autor: el runtime no se ha validado en otras builds de vLLM ni en otras configuraciones de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash (original) | no disponible | no disponible | Modelo base de razonamiento | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-nohmm (E) | solo cabeza (129280×5120) | heredado del base | Corrección de bucles "hmm" y aperturas "Let me" | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-nohmm (D) | solo cabeza | heredado del base | Solo corrección de bucles "hmm" | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las pruebas son sesiones sintéticas contaminadas, no una réplica de la sesión original eliminada; eliminar bucles no garantiza respuestas correctas: la finalización estricta falló en 42 de 132 continuaciones.
- La cabeza E por sí sola no se recupera de forma fiable de conversaciones contaminadas con `HEAD 401`, comillas, asteriscos de Markdown o tokens de fin de pensamiento repetidos; requiere el runtime de recuperación.
- No se debe usar `repetition_penalty`: con valor 1,1 la model card reporta aproximadamente un 30% de citas `file:line` incorrectas y una pérdida de velocidad de decodificación del 3–18%.
- Las mediciones de velocidad son muestras pequeñas y el runtime solo se ha validado en 2×MI350X con una build concreta de vLLM sobre ROCm.
- La licencia MIT cubre este repositorio, pero el modelo base subyacente puede tener condiciones distintas que deben verificarse antes de uso comercial.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; los 4 resultados JSON numéricos incorrectos en las pruebas sugieren errores residuales en tareas numéricas.
- Idiomas soportados: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leonice2/DeepSeek-V4.1-Flash-nohmm
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Runtime de recuperación: `runtime/decode_recovery.py` (incluido en el repositorio)
- Script de arranque en frío para 2×MI350X: `runtime/boot-mi350x2.sh` (incluido en el repositorio)
- Documentación del runtime: `runtime/README.md` (incluido en el repositorio)
- Manifiesto de la build de vLLM: `runtime/manifest.json` (incluido en el repositorio)
