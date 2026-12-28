# lucidunitylabs/Clank-9B-v1.0-GGUF

## Resumen
Clank-9B v1.0 GGUF es un modelo multimodal de 9,2 mil millones de parametros desarrollado por lucidunitylabs, obtenido mediante ajuste fino (finetune) sobre Qwen/Qwen3.5-9B. Se distribuye en formato GGUF cuantizado con llama-imatrix para ejecucion local en equipos con 12-16 GB de memoria, y conserva de forma exacta (bit-exact) la torre de vision del modelo base, lo que permite tareas de image-text-to-text ademas de texto y llamada a herramientas.

El ajuste se realizo con entrenamiento on-policy sobre el dataset Team-ACE/ToolACE usando Dr.GRPO (una variante de optimizacion por politicas de grupo), con un mean_kl de 0,00598 frente al modelo original. El objetivo declarado es mejorar el razonamiento matematico, el conocimiento y la vision sin degradar las capacidades del modelo base, optimizando ademas el soporte de tool calling.

En la practica el modelo es funcionalmente equivalente a Qwen3.5-9B (deltas evaluados no significativos estadisticamente), con ventaja destacada en tool calling `live_multiple` (94%) y en vision MMMU-100 (+10 puntos porcentuales frente a Gemma 4 E4B). Su interes actual radica en ofrecer un paquete GGUF multimodal listo para Ollama y llama.cpp bajo licencia Apache-2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B, con torre de vision); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las evaluaciones se realizaron con 4096 tokens) |
| Tipos de cuantizacion | Q4_K_M con llama-imatrix; proyector de vision F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`clank-9b-v1-Q4_K_M.gguf`, `clank-9b-v1-mmproj-f16.gguf`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B y mantiene su arquitectura transformer multimodal; la model card no detalla configuracion de capas, atencion ni dimension del estado. Se aplico un ajuste fino on-policy con ToolACE y Dr.GRPO, reportando `mean_kl = 0,00598` respecto al base y una divergencia KL de 0,00041 en vision, lo que indica cambios pequenos en la distribucion de salida. La torre de vision se preservo bit-exact según la documentacion del autor.

La cuantizacion se realizo con `llama-imatrix` a Q4_K_M (5,8 GB) y el proyector multimodal se entrega aparte en F16 (0,92 GB), necesario unicamente para tareas de imagen. El repositorio incluye `Modelfile` para Ollama y `SHA256SUMS`.

## Capacidades
- Generacion de texto y razonamiento general.
- Razonamiento matematico (evaluado en MATH-500 Hard).
- Conocimiento general (evaluado en MMLU-Pro).
- Generacion de codigo (evaluado en HumanEval+).
- Vision multimodal image-text-to-text: descripcion de imagenes y evaluacion tipo MMMU.
- Tool calling / function calling (evaluado con BFCL v4).
- Conversacional multi-turno (tag `conversational`).
- Ejecucion local mediante Ollama y llama.cpp (`llama-mtmd-cli`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso
- Asistente local multimodal en 12-16 GB: con Q4_K_M y el proyector F16 puede ejecutarse en portatiles o estaciones con 16 GB de VRAM o RAM, atendiendo consultas de texto e imagen sin conexion a la nube.
- Atencion al cliente con imagenes: permite recibir capturas o fotografias del usuario y responder con texto, usando el proyector de vision (`llama-mtmd-cli`) sobre un servidor local.
- Automatizacion con tool calling: BFCL v4 del 88% y `live_multiple` del 94% lo hacen apto para agentes que invocan varias funciones en una misma turnada (por ejemplo, consulta de inventario, calendario o API internas).
- Asistencia en programacion integrada en IDE: HumanEval+ del 75% lo situa cerca del modelo base; util para autocompletado y explicacion de codigo en entornos privados donde no se permite salida a servicios externos.
- Apoyo al estudio con matematicas: MATH-500 Hard del 93,3% (28/30) permite resolver problemas competetivos en local, util para entornos educativos con restricciones de red.
- Analisis documental con OCR basico y vision: el proyector F16 permite describir capturas, diagramas y formularios; combinado con tool calling se puede encadenar extraccion seguida de llamada a APIs.
- Prototipado de agentes en investigacion: licencia Apache-2.0 y formato GGUF simplifican la reproducion de experimentos en hardware no servidor.

## Benchmarks y rendimiento
Resultados publicados por el autor (BF16, thinking off):

| Benchmark | Qwen3.5-9B (base) | Clank-9B v1.0 | W/L (p) |
|---|---:|---:|---:|
| BFCL v4 (300 tareas) | 87,0% | 88,0% (`live_multiple` 94%) | 5W/2L (0,45) |
| MATH-500 Hard, 30 tareas @ 4096 | 90,0% | 93,3% (28/30) | 2W/1L (1,00) |
| MMLU-Pro, 50 tareas @ 4096 | 74,0% | 76,0% (38/50) | 1W/0L (1,00) |
| Razonamiento combinado no visto, 80 @ 4096 | 80,0% | 82,5% | 3W/1L (0,63) |
| HumanEval+, 80 tareas @ 4096 | 76,3% | 75,0% (79/80 identicas) | 0W/1L (1,00) |
| MMMU vision, 100 tareas @ 768 | 54,0% | 54,0% (KL 0,0004) | 1W/1L (1,00) |

Comparativa adicional citada por el autor: Gemma 4 E4B (5,0 GB) empata en text80 (82,5%) y supera en HumanEval+ single-pass (82,5% vs 75,0%); Clank-9B supera a Gemma 4 E4B en MMMU-100 (+10 pp, 54,0% frente a 44,0%). Los propios deltas por pares no alcanzan significacion estadistica con `p > 0,05` según el autor.

## Requisitos de hardware
- VRAM aproximada: ~5,8 GB para Q4_K_M en texto; sumar ~0,92 GB si se usa el proyector de vision F16 (total ~6,7 GB).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080/4090) para Q4_K_M; estaciones con A100/H100 innecesarias para este tamano.
- Comportamiento en GPUs consumer: cabe en 8 GB con margen ajustado y en 12-16 GB con holgura, especialmente si se carga vision.
- Despliegue: Ollama (`ollama run hf.co/lucidunitylabs/Clank-9B-v1.0-GGUF:Q4_K_M`), llama.cpp (`llama-mtmd-cli` para multimodal), integraciones compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | MMMU-100 | Tool calling | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Clank-9B v1.0 GGUF | 9,2 B | no disponible | 54,0% | BFCL v4 88% | Apache-2.0 | GGUF, Ollama, llama.cpp |
| Qwen3.5-9B (base) | 9 B | no disponible | 54,0% | BFCL v4 87% | no disponible | pesos originales |
| Gemma 4 E4B | no disponible | no disponible | 44,0% | no disponible (`live_multiple` inferior) | no disponible | 5,0 GB |

## Limitaciones y advertencias
- Las mejoras frente al base no son estadisticamente significativas (`p > 0,05`) segun el propio autor: rendimiento equivalente a Qwen3.5-9B.
- HumanEval+ empeora ligeramente (75,0% frente a 76,3% del base).
- La model card no detalla idiomas, contexto soportado ni arquitectura interna; no se recomienda asumir capacidades mas alla de lo documentado.
- La cuantizacion Q4_K_M puede introducir degradacion adicional sobre el modelo BF16 evaluado; los benchmarks se publicaron en BF16.
- El uso de imagenes requiere descargar el proyector F16 aparte; sin el, solo hay texto.
- Riesgo de alucinacion y sesgos heradados del modelo base Qwen3.5-9B; no se documentan mitigaciones especificas.
- Licencia Apache-2.0 permite uso comercial, pero el autor pide revisar `LICENSE-APACHE-2.0.txt`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuario muy limitado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lucidunitylabs/Clank-9B-v1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/Team-ACE/ToolACE
- Benchmarks y metodologia: https://clank.online/benchmarks
