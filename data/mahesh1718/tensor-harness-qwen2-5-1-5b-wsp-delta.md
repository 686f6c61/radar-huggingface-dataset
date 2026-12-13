# Mahesh1718/tensor-harness-qwen2.5-1.5b-wsp-delta

## Resumen

`tensor-harness-qwen2.5-1.5b-wsp-delta` es un artefacto experimental de edición de modelos publicado por Mahesh Reddy (Tensor Harness Lab) sobre el checkpoint `Qwen/Qwen2.5-1.5B-Instruct` de Alibaba. No es un modelo entrenado de forma convencional, sino un delta disperso de pesos que codifica una intervención localizada en la matriz `down_proj` de la capa 7 del transformer. El objetivo declarado es estudiar la diferencia entre un cambio local en el comportamiento del modelo y una mejora medible en el rendimiento de la tarea, con controles emparejados (intervención dirigida frente a dos intervenciones aleatorias de norma equivalente).

El repositorio no contiene pesos completos ni tokenizador ni configuración: solo un fichero `columns.safetensors` con tensores de forma [1536, 64] en BF16 que deben copiarse como columnas de reemplazo en el peso original. Requiere descargar aparte el checkpoint base de Qwen (Apache-2.0, BF16) y aplicar el parche siguiendo el manifiesto. El tamaño del repo es de 0,0 GB, coherente con un delta de pocas decenas de miles de valores.

Su relevancia es metodológica más que práctica: los resultados bloqueados muestran que la intervención dirigida cambia 12 respuestas sobre 96 casos de evaluación pero no corrige ninguna respuesta incorrecta ni rompe ninguna correcta (exactas 44/96 en original y dirigida). Es un caso de estudio reproducible sobre edición de pesos y sobre la necesidad de controles pareados en experimentos de interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con delta de edición en `model.layers.7.mlp.down_proj.weight` |
| Parametros totales | 1.540 millones (modelo base Qwen2.5-1.5B-Instruct); el delta solo contiene columnas de reemplazo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | el delta se distribuye en BF16; el base admite las cuantizaciones habituales de Qwen2.5 (no validadas para este parche) |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `columns.safetensors` (BF16, tensores [1536, 64]); requiere el checkpoint base BF16 de Qwen |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 con atención causal estándar, 1.540 millones de parámetros y tokenizador propio de Qwen2.5. Sobre él se aplica una edición de pesos en espacio de columnas: para una dirección de contraste unitaria `u` y las columnas seleccionadas `W`, el programa dirigido escribe `W − 0,5·u(uᵀW)`, redondeado a BF16. Las ramas aleatorias usan direcciones rank-one independientes con la misma norma de Frobenius previa al redondeo y sobre las mismas columnas, lo que permite aislar el efecto de la dirección frente al de la magnitud del cambio.

No hay entrenamiento supervisado, RLHF ni DPO en este artefacto: es una intervención post-hoc sobre pesos congelados. El manifiesto del repositorio incluye índices de columnas, normas observadas, hashes y recuentos. La reconstrucción se hace copiando las columnas en orden de manifiesto, sin sumar ni apilar intervenciones, para reproducir la proyección congelada byte a byte sin un segundo paso de redondeo. El redondeo a BF16 del delta es la única fuente de error numérico respecto al tensor reconstruido.

## Capacidades

- Generación de texto y razonamiento heredados del base Qwen2.5-1.5B-Instruct (no se documentan capacidades nuevas).
- Soporte de tool calling y function calling heredado del base, no validado tras el parche.
- Razonamiento multi-paso y uso como agente: no validado en la model card.
- Capacidades multilingües: la model card declara únicamente `en`; el base soporta más idiomas, pero el parche no se ha evaluado fuera del inglés.
- Tareas evaluadas en el estudio: lookup, handoff, reconciliación y puentes de HotpotQA (24 casos por categoría, 96 en total).
- No hay visión, audio ni modo thinking documentados para este artefacto.

## Casos de uso

- Reproducción de experimentos de edición de pesos: aplicar el parche sobre el checkpoint base BF16 y verificar con SHA-256 el fichero, la proyección base y el tensor reconstruido antes de generar, tal como indica el ejemplo del repositorio.
- Estudio de controles emparejados en interpretabilidad: comparar las ramas `targeted`, `random1` y `random2` con el mismo prompt sintético para observar cuánto del cambio de comportamiento se debe a la dirección elegida y cuánto a la perturbación de norma equivalente.
- Docencia sobre evaluación rigurosa: usar la tabla de resultados bloqueados (exactas 44/96, grounded 25/96, soportes válidos 119-120/192) como ejemplo de que cambiar respuestas no equivale a mejorar la tarea.
- Auditoría de metodología de benchmarks: el harness léxico fijo, la inferencia greedy en MLX y los límites de 1.024/1.536 tokens con reserva de 100 tokens sirven como plantilla para replicar evaluaciones controladas en modelos pequeños.
- Desarrollo de pipelines de parcheo de checkpoints: el formato de columnas de reemplazo con manifiesto es un patrón reutilizable para distribuir deltas pequeños sin publicar pesos completos.
- Verificación de integridad de artefactos: el flujo de comprobación por hash del ejemplo es aplicable a la distribución de cualquier delta de pesos en producción.

## Benchmarks y rendimiento

Resultados bloqueados del estudio (evaluación de 96 casos, inferencia greedy en MLX):

| Rama | Valores cambiados | Norma de actualización | Exactas /96 | Grounded /96 | Soportes válidos /192 |
|---|---:|---:|---:|---:|---:|
| original | 0 | 0 | 44 | 25 | 119 |
| targeted | 89.405 | 0,240803 | 44 | 25 | 120 |
| random1 | 84.801 | 0,240731 | 44 | 25 | 119 |
| random2 | 84.498 | 0,240675 | 43 | 25 | 120 |

La intervención dirigida cambia doce respuestas decodificadas sobre 96 casos, no corrige ninguna respuesta incorrecta y no rompe ninguna correcta. La precisión de citación dirigida baja de 119/595 a 120/622. Las cuatro ramas fallan los 24 casos de reconciliación. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GB en BF16 para el checkpoint base; el delta añade un fichero de columnas de tamaño reducido (repo de 0,0 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; el estudio usó inferencia MLX, lo que implica hardware Apple Silicon.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores, y en equipos Apple con memoria unificada suficiente.
- Opciones de despliegue: el ejemplo oficial usa `transformers>=5,<6`, `torch>=2.6`, `safetensors` y `huggingface_hub`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y un pipeline estándar de Transformers no puede cargar el directorio por sí solo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de artefacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensor-harness-qwen2.5-1.5b-wsp-delta | 1.540 M (base) + delta de columnas | no disponible | Delta de edición experimental | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.540 M | no disponible en la informacion proporcionada | Checkpoint completo | Apache-2.0 | Hugging Face |
| Alternativas de edición de modelos de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables entre estos artefactos en la información proporcionada; la comparación con el base solo puede hacerse en términos de las 96 evaluaciones del estudio, donde las exactas coinciden (44/96).

## Limitaciones y advertencias

- El propio autor indica que un único candidato y una prueba pareada pequeña no establecen ni mejora general ni equivalencia.
- No se realizó validación amplia de seguridad, multilingüe, cuantizada ni de producción.
- El artefacto no es cargable de forma autónoma: requiere el checkpoint base BF16 de Qwen y la aplicación manual de columnas según el manifiesto.
- Las cuatro ramas fallan los 24 casos de reconciliación, lo que sugiere una limitación del harness o del base en esa tarea, no resuelta por el parche.
- La precisión de citación empeora ligeramente con la intervención dirigida (de 119/595 a 120/622).
- Riesgo de alucinación: no evaluado específicamente; heredado del base y no mitigado por el parche.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache-2.0 acompaña a los parámetros modificados, pero el uso comercial de un artefacto experimental sin validación no está recomendado por el autor.
- El redondeo a BF16 del delta introduce una fuente de error numérico respecto al tensor teórico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mahesh1718/tensor-harness-qwen2.5-1.5b-wsp-delta
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Paper de investigación (Zenodo): https://zenodo.org/records/24867717
- DOI: https://doi.org/10.5281/zenodo.24867717
- Repositorio Tensor Harness Lab: https://github.com/MaheshReddy-ML/tensor-harness-lab
- Issues para replicaciones: https://github.com/MaheshReddy-ML/tensor-harness-lab/issues
