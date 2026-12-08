# latentport/LPCompact-Qwen4-35B-A3B

## Resumen

LPCompact-Qwen4-35B-A3B es un selector de compactación de memoria de atención entrenado por Simon P. Villani (LatentPort) para el modelo base Qwen/Qwen4-35B-A3B. No es un modelo de lenguaje completo, sino un artefacto auxiliar que se carga junto al modelo base para reducir el almacenamiento del KV cache durante la inferencia de secuencias largas. Se distribuye como un único fichero `model.safetensors` con 196.865 parámetros, acompañado de un `config.json` que registra arquitectura, política y huellas del checkpoint.

El selector puntúa los valores de atención en las capas 3, 15 y 31 del transformer, retiene bloques completos de cuatro tokens en las diez capas de atención dispersa y preserva el estado recurrente, el contexto n-gram y el reloj de continuación lógica. Se expone mediante `state.compact()` en la librería LatentPort (versión 0.4.17 o superior), que soporta backends BF16, NF4 y GGUF sobre llama.cpp b12977.

Su relevancia radica en que permite reducir el KV cache de 65.537 a 8.189 posiciones (ratio 8×) manteniendo la calidad de recuperación en tareas de retrieval sintéticas, con una mejora de velocidad de decodificación del 11% a 64K y del 23% a 128K tokens de historia. Es una pieza de infraestructura para despliegues de contexto largo, no un modelo autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactación de atención (scoring en capas 3, 15 y 31; retención de bloques de 4 tokens en 10 capas sparse) |
| Parametros totales | 196.865 |
| Parametros activos | no disponible (el modelo base es MoE, el selector no) |
| Longitud de contexto | Activación normal a partir de 65.536 posiciones físicas; probado hasta 131.072 |
| Tipos de cuantizacion | BF16, NF4, GGUF Q4_K_M (backend) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (selector y código LatentPort); modelos Qwen y dependencias conservan sus licencias upstream |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El selector es un módulo ligero de puntuación que opera sobre tensores de estado del modelo base Qwen4-35B-A3B. Puntúa los valores de atención en tres capas (3, 15 y 31) y aplica una política que retiene bloques completos de cuatro tokens en las diez capas de atención dispersa, preservando además el estado recurrente, el contexto n-gram y el reloj lógico de continuación. La política conserva las primeras y últimas 512 posiciones con un suelo de 1.024 posiciones; el ratio por defecto es 8 (configurable a 4 para retener más memoria).

El entrenamiento se realizó sobre el modelo base BF16 congelado, que aportó todas las features y la supervisión derivada de atención. Un calentamiento de etiquetas de registro usó 16 historias independientes de 16K y 256 actualizaciones AdamW. El entrenamiento de utilidad usó 32 historias adicionales de 16K, 32K, 64K y 128K, con 32 preguntas de estudio disjuntas por historia y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza cuando se elimina una entrada histórica. El selector desplegado acepta únicamente tensores de estado.

## Capacidades

- Compactación de KV cache en inferencia de secuencias largas, reduciendo posiciones de atención de 65.537 a 8.189 con ratio 8×.
- Puntuación de valores de atención en capas 3, 15 y 31 del modelo base.
- Retención de bloques completos de cuatro tokens en las diez capas de atención dispersa.
- Preservación del estado recurrente, contexto n-gram y reloj de continuación lógica.
- Soporte de append, guardado/carga y fork del estado compactado.
- Compatibilidad con backends BF16, NF4 y GGUF Q4_K_M sobre llama.cpp b12977.
- Integración mediante `lp.load_model()`, `model.prefill()` y `state.compact()`.

## Casos de uso

- Atención al cliente con historial largo: el selector permite mantener conversaciones multi-turno con historiales de 64K-128K tokens reduciendo el KV cache a una octava parte, lo que abarata el coste de memoria por sesión en producción.
- Análisis de repositorios de código: la tarea de "repository function lookup" obtuvo 32/32 aciertos con compactación 8×, por lo que es adecuado para asistentes que consultan funciones en bases de código extensas.
- Recuperación de decisiones previas: la tarea "latest decision" mantuvo 32/32 aciertos, útil en agentes que deben recordar la última decisión tomada en una sesión larga.
- Búsqueda de registros estructurados: 32/32 aciertos en "structured record lookup", aplicable a pipelines de extracción de datos sobre documentos largos.
- Búsqueda documental de dos saltos: 30/32 aciertos (2 perdidos, 2 ganados), adecuado para QA sobre corpus con preguntas que requieren encadenar referencias.
- Despliegue en GPU de una sola tarjeta: en una NVIDIA L40S se midió prefill de 30,7 s a 64K y 76,7 s a 128K, con aplicación del selector de 14,6 ms y 26,8 ms respectivamente, lo que permite servir contexto largo en hardware de gama profesional.
- Persistencia de sesiones: el estado compactado soporta save/load y fork, útil para reanudar sesiones de agente sin recalcular el prefill completo.

## Benchmarks y rendimiento

Evaluación de recuperación (selector congelado vs. modelo BF16 sin comprimir, 8 historias independientes por longitud):

| History tokens | Full memory | 8× compaction | Full-memory answers retained |
| ---: | ---: | ---: | ---: |
| 65.536 | 62/64 | 63/64 | 61/62 |
| 131.072 | 64/64 | 63/64 | 63/64 |

Por familia de tarea (ambas longitudes combinadas):

| Task | Full memory | 8× compaction | Lost after compaction | Gained after compaction |
| --- | ---: | ---: | ---: | ---: |
| Repository function lookup | 32/32 | 32/32 | 0 | 0 |
| Latest decision | 32/32 | 32/32 | 0 | 0 |
| Structured record lookup | 32/32 | 32/32 | 0 | 0 |
| Two-hop document lookup | 30/32 | 30/32 | 2 | 2 |

Verificación a 65.537 tokens en una NVIDIA L40S (lookup exacto de codename y número antes y después de guardar/restaurar):

| Backend | KV positions before → after | Full memory | Restored compacted state |
| --- | ---: | ---: | ---: |
| BF16 | 65.537 → 8.189 | 2/2 | 2/2 |
| NF4 | 65.537 → 8.189 | 2/2 | 2/2 |
| GGUF Q4_K_M | 65.537 → 8.189 | 2/2 | 2/2 |

Velocidad (BF16, una NVIDIA L40S, LatentPort 0.4.14, mediana de tres ejecuciones pareadas, 16 tokens de continuación):

| History tokens | Decode full → 8× compact (tok/s) | Decode speedup | First token full → compact (s) | Attention KV full → compact (MiB) |
| ---: | ---: | ---: | ---: | ---: |
| 65.536 | 3,07 → 3,39 | +11% | 2,00 → 1,91 | 1.280 → 160 |
| 131.072 | 2,74 → 3,36 | +23% | 2,10 → 1,96 | 2.560 → 320 |

Prefill inicial: 30,7 s a 64K y 76,7 s a 128K. Aplicación del selector calentado: 14,6 ms y 26,8 ms respectivamente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el selector en sí ocupa 196.865 parámetros (menos de 1 MB en BF16). El consumo dominante es el del modelo base Qwen4-35B-A3B, no incluido en este repo (tamaño del repo: 0,0 GB).
- GPU recomendadas: NVIDIA L40S (medida en los benchmarks del autor); se requiere CUDA PyTorch para BF16 y NF4.
- Cabe en consumer GPU: no disponible para el modelo base; el selector es despreciable en memoria.
- Opciones de despliegue: LatentPort 0.4.17 o superior (`latentport[qwen4]` para BF16, `latentport[qwen4-nf4]` para NF4, `latentport[qwen4-gguf]` para GGUF); GGUF usa llama.cpp b12977 con el primer shard del checkpoint oficial Q4_K_M.
- Latencia y throughput: decodificación de 3,07-3,39 tok/s a 64K y 2,74-3,36 tok/s a 128K en L40S con BF16; speedup de +11% y +23% respectivamente frente a memoria completa.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCompact-Qwen4-35B-A3B | Selector de compactación KV | 196.865 | 65K-131K (probado) | Apache-2.0 | Hugging Face, PyPI |
| Qwen/Qwen4-35B-A3B (base) | LLM MoE | no disponible | no disponible | upstream Qwen | Hugging Face |
| ggml-org/Qwen4-35B-A3B-GGUF | Checkpoint cuantizado Q4_K_M | no disponible | no disponible | upstream Qwen | Hugging Face |

No se dispone de información sobre otros selectores de compactación comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La compactación es con pérdida y depende de la tarea; los resultados provienen de tareas de retrieval sintéticas con una sola semilla de entrenamiento.
- Reduce el almacenamiento de KV de atención, no los pesos del modelo base ni toda la memoria de trabajo pico.
- Una fuente compactada no puede pasarse actualmente a un bridge.
- La calidad medida en un modelo, backend o panel de tareas no debe asumirse para otro.
- Las respuestas exactas dependen del modelo base y de la historia.
- Requiere el modelo base Qwen4-35B-A3B por separado; el repo solo contiene el selector.
- Dependencia de versiones concretas de LatentPort (0.4.17+) y llama.cpp (b12977) para GGUF.
- Idiomas soportados no disponibles en la información proporcionada.
- Uso comercial permitido por Apache-2.0 para el selector y el código, pero los modelos Qwen y dependencias conservan sus licencias upstream, que deben verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint GGUF Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/06c1bf24df22f0045948928730f4ac8169a81f30
- GitHub LatentPort: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
