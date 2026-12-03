# meatlo4f/Jima-35B-stock

## Resumen

Jima-35B-stock es una variante podada del modelo Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen y cuantizado a 2,08 bits por peso en formato EXL3 por UnstableLlama. El autor de esta ficha, meatlo4f, aplica una poda selectiva de expertos: elimina los 26 expertos menos utilizados de cada capa (conserva 230 de 256) y suprime por completo la torre de visión. El resultado es un modelo de aproximadamente 4.764 millones de parámetros totales que ocupa 8,94 GiB en disco y alcanza un pico de 10,68 GiB de memoria con contexto de 8k, disenado para ejecutarse en un Mac Apple Silicon de 16 GB.

La propuesta diferencial no es la cuantización (que ya venía del modelo base), sino la poda guiada por frecuencia de enrutamiento, medida sobre el split de entrenamiento de WikiText-2 más una muestra de código. Los tensores de los expertos eliminados se sueldan y las filas correspondientes del router se descartan, sin recuantizar los pesos restantes. El modelo se ejecuta en MLXL3 stock sobre Apple Silicon, sin pasos de compilación, y expone una API compatible con OpenAI.

Es relevante ahora porque demuestra que la poda de expertos en modelos MoE cuantizados a muy baja precisión puede preservar e incluso mejorar ciertas métricas de tarea (HumanEval pasa de 132 a 159 aciertos respecto al cuantizado de origen) mientras reduce el footprint lo suficiente para caber en hardware de consumo. La licencia Apache 2.0 facilita su uso comercial, aunque las limitaciones de plataforma (solo Apple Silicon verificado) acotan su alcance en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), cuantizado EXL3 a 2,08 bpw, podado a 230 expertos por capa |
| Parametros totales | 4.764.249.216 (dato real de safetensors) |
| Parametros activos | no disponible (el modelo base es A3B, pero no se especifica el conteo activo tras la poda) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de servicio); probado hasta 64k |
| Tipos de cuantizacion | EXL3 2,08 bpw; variante con embeddings de 8 bits (q8emb) documentada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3/MLXL3) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3.6-35B-A3B: un transformer con capas de mezcla de expertos donde cada token activa un subconjunto de expertos. La modificación de meatlo4f consiste en eliminar, capa por capa, los 26 expertos con menor frecuencia de enrutamiento, calculada sobre el split de entrenamiento de WikiText-2 más una muestra de código (no sobre el split de test usado en las evaluaciones). Tras la poda quedan 230 expertos de los 256 originales, y las filas del router correspondientes a los expertos eliminados se descartan. No se recuantizan los pesos: los tensores supervivientes conservan la cuantización EXL3 a 2,08 bpw del modelo base.

Adicionalmente se elimina la torre de visión, lo que convierte el modelo en puramente textual. La variante `pruned10-q8emb` aplica además una cuantización de 8 bits a los embeddings, reduciendo el tamano a 8,46 GiB y el pico de memoria a 10,19 GiB. Los scripts `prune_experts.py` y `embed_q8.py` del repositorio trellis-fit permiten reconstruir los pesos byte a byte desde el cuantizado de origen. No se documenta en la información disponible si hubo fases adicionales de RLHF o DPO más allá de las del modelo Qwen original.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (etiquetas think), verificado en tareas de código y conocimiento general.
- Generación de código: 159 aciertos sobre 164 en HumanEval, a la par del modelo bf16 de referencia.
- Razonamiento matemático y de conocimiento: 121 aciertos sobre 150 en una muestra de MMLU.
- Recuperación de código plantado a contexto largo: 64 de 64 aciertos tanto a 32k como a 64k tokens.
- Copia exacta de código a contexto largo: 16 de 16 aciertos a 32k y 64k.
- Soporte de agentes multi-paso: evaluado con un agente ReAct de código sobre AppWorld, con 70,2% en la primera ronda y 65,5% en la segunda.
- Compatibilidad con clientes OpenAI: el servidor MLXL3 expone `/v1/chat/completions` con parámetros `temperature`, `top_k` y `repetition_penalty`.
- Capacidades multilingües: no disponible (no se documentan idiomas soportados).
- Visión: no soportada (torre de visión eliminada).

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo alcanza 159/164 en HumanEval y puede servirse con `mlxl3 serve` en un Apple Silicon de 16 GB, lo que permite autocompletado y generación de funciones sin depender de la nube.
- Agentes ReAct de automatización: evaluado sobre AppWorld con un agente de código stock, con ~70% de tareas resueltas; adecuado para orquestar llamadas a APIs y flujos multi-paso en entornos de escritorio.
- Procesamiento de documentos largos: con 65.536 tokens de contexto y recuperación perfecta de códigos plantados a 64k, sirve para analizar repositorios, contratos o logs extensos en una sola pasada.
- Prototipado de pipelines de CI/CD: al exponer una API compatible con OpenAI, se integra en scripts de revisión de código o generación de tests que se ejecutan en máquinas de desarrollo Apple Silicon.
- Investigación sobre poda de MoE: el repositorio incluye `pruning.json` con los índices originales de cada experto conservado y scripts de reconstrucción, lo que lo convierte en material de estudio para experimentos de compresión.
- Inferencia offline y privada: al caber en 10,68 GiB de pico y no requerir conexión, es apto para entornos donde los datos no pueden salir del dispositivo, como análisis de código propietario.
- Evaluación comparativa de cuantizaciones: la model card publica métricas de perplejidad, KL y acuerdo top-1 frente al bf16, útil para calibrar el impacto de la poda en pipelines de investigación.

## Benchmarks y rendimiento

Perplejidad sobre WikiText-2 test (16 ventanas de 2.048 tokens, segunda mitad puntuada, 16.368 tokens), sobre Apple M5 Max:

| Modelo | Tamano en disco | Perplejidad | KL vs bf16 (media) | Acuerdo top-1 | Pico de memoria a 8k |
|---|---|---|---|---|---|
| bf16 referencia | 67 GB | 5,903 | 0 | 1 | - |
| EXL3 2,08 bpw (origen) | 10,57 GiB | 6,303 | 0,1141 | 85,9% | 11,48 GiB |
| pruned10 (este modelo) | 8,94 GiB | 6,353 | 0,1261 | 85,4% | 10,68 GiB |
| pruned10-q8emb | 8,46 GiB | 6,354 | 0,1264 | 85,5% | 10,19 GiB |

Pruebas de tarea (harness propio, greedy, thinking activo, límite de 12.288 tokens de respuesta):

| Test | bf16 | Cuantizado 2,08 origen | pruned10 | pruned10-q8emb |
|---|---|---|---|---|
| HumanEval (164) | 159 | 132 | 159 | 153 |
| MMLU muestra (150) | no ejecutado | 124 | 121 | 124 |
| Recuperación de código plantado a 32k y 64k (64) | no ejecutado | 64 | 64 | 64 |
| Copia exacta de código a 32k y 64k (16) | no ejecutado | 14 | 16 | 16 |

AppWorld `test_normal` (168 tareas, agente ReAct stock, temperature 1,0, top-k 20, sin semilla, una ejecución por celda):

| Configuración | bf16 (mlx-lm) | pruned10-q8emb (fork MLXL3) |
|---|---|---|
| Ronda uno: thinking previo descartado, límite 8.192 tokens | 121 (72,0%) | 118 (70,2%) |
| Ronda dos: thinking previo conservado, límite 24.576 tokens | 123 (73,2%) | 110 (65,5%) |
| Ambas rondas, de 336 | 244 (72,6%) | 228 (67,9%) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,68 GiB de pico con contexto de 8k para pruned10; 10,19 GiB para la variante q8emb; 8,94 GiB en disco.
- GPU recomendadas: Apple Silicon (verificado en Apple M5 Max con 128 GB); disenado para un Mac de 16 GB, aunque el autor indica que no se ha probado en una máquina real de 16 GB.
- Cabe en GPU de consumo: sí, en Apple Silicon de 16 GB según el diseno; no verificado en NVIDIA ni AMD (no probado en exllamav3 sobre esas plataformas).
- Opciones de despliegue: MLXL3 stock (motor 2.0.19 verificado), con `mlxl3 serve <ruta> --port 8000 --context-length 65536`; API compatible con OpenAI. La variante Jima-35B requiere un fork de MLXL3.
- Latencia y throughput: no disponibles en la información proporcionada.
- Ajuste de memoria: `MLXL3_ALLOCATOR_CACHE_MIB=512` antes de servir para evitar que MLX retenga memoria tras prompts largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | AppWorld | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Jima-35B-stock (este) | 4.764 M totales, 230 expertos/capa | 65.536 | 159/164 | ~70% | Apache 2.0 | Apple Silicon (MLXL3) |
| Qwen3.6-35B-A3B EXL3 2,08 (origen) | 256 expertos/capa | no disponible | 132/164 | no ejecutado | Apache 2.0 | Apple Silicon (MLXL3) |
| Jima-27B | no disponible | no disponible | no disponible | superior en tareas de agente según el autor | Apache 2.0 | Apple Silicon |
| Qwen3.6-35B-A3B bf16 | 35B (A3B) | no disponible | 159/164 | 72,6% | Apache 2.0 | mlx-lm |

El modelo de origen pierde puntos en HumanEval por bucles de razonamiento (31 problemas atascados redraftando hasta el límite de tokens), mientras que los modelos podados casi no entran en bucle (2 y 5 problemas). El autor senala que Jima-27B es más lento pero puntúa mucho más alto en tareas de agente.

## Limitaciones y advertencias

- Una sola ejecución sin semilla por celda de AppWorld; sin top-p ni min-p (MLXL3 los rechaza). Rerun del mismo modelo en las mismas tareas cambió entre 36 y 50 tareas, por lo que una diferencia de menos de ~10 tareas no es resoluble con una ejecución.
- No probado en una máquina real de 16 GB; las cifras de memoria provienen de un Mac de 128 GB.
- Solo texto: la torre de visión fue eliminada, por lo que no admite entradas de imagen.
- No probado en exllamav3 sobre NVIDIA o AMD; el conteo de expertos por capa (230) difiere del config base (256), lo que puede romper cargadores que asuman la configuración original.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en dominios no cubiertos por sus datos de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá de la del modelo Qwen original.
- Licencia Apache 2.0 permite uso comercial, pero la plataforma verificada (MLXL3 stock sobre Apple Silicon) limita el despliegue en servidores NVIDIA/AMD convencionales.
- El servidor MLXL3 rechaza `top_p`, `min_p` y `seed`, lo que restringe el control fino de la decodificación; las builds posteriores a la 2.0.39 aceptan `chat_template_kwargs: {"preserve_thinking": false}`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meatlo4f/Jima-35B-stock
- Modelo base cuantizado: https://huggingface.co/UnstableLlama/Qwen3.6-35B-A3B-exl3-2.08bpw
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante Jima-35B (requiere fork): https://huggingface.co/meatlo4f/Jima-35B
- Variante Jima-27B: https://huggingface.co/meatlo4f/Jima-27B
- Nota de laboratorio: https://enriquegalindo.github.io/trellis-fit/
- Repositorio de scripts: https://github.com/EnriqueGalindo/trellis-fit
- Motor MLXL3: https://github.com/0xZKnw/mlxl3
