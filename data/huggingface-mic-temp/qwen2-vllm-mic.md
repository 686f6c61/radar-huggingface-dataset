# huggingface-mic-temp/qwen2-vllm-mic

## Resumen

`qwen2-vllm-mic` es un artefacto de prueba (fixture) publicado por la cuenta `huggingface-mic-temp`, no un modelo entrenado. Se trata de una version reducida de `Qwen/Qwen2-0.5B` con solo 9.798.208 parametros, obtenida mediante una regla generica de reduccion de configuracion que rebaja `num_hidden_layers` a 2, manteniendo la misma arquitectura `Qwen2ForCausalLM` y exactamente los mismos nombres de tensores que el checkpoint original.

Su proposito no es la inferencia real ni la generacion de texto, sino servir como contrato ejecutable para validar la integracion de vLLM con el backend de Transformers. El repositorio incluye pesos en formato safetensors, un manifiesto de contrato (`integration.json`), instrucciones de uso para vLLM y un directorio de expectativas de framework. Los pesos son aleatorios (semilla 17) y no han pasado por ningun proceso de entrenamiento.

El modelo esta etiquetado explicitamente como `test-artifact` para excluirlo de busquedas de modelos candidatos. Cualquier uso para generacion de texto, razonamiento o tareas productivas carece de sentido: los pesos no codifican conocimiento alguno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only), reducida a 2 capas |
| Parametros totales | 9.798.208 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bfloat16) |
| Idiomas soportados | no disponible (tokenizer heredado de Qwen2-0.5B) |
| Licencia | no disponible (el fichero LICENSE se copia byte a byte del modelo base) |
| Formato de pesos | safetensors (bfloat16) |
| Modelo base | Qwen/Qwen2-0.5B |
| Semilla de pesos | 17 (aleatorios) |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo `Qwen2ForCausalLM`, identico en estructura al de `Qwen/Qwen2-0.5B` pero con la configuracion reducida: `num_hidden_layers` pasa a 2 mediante la regla generica implementada en `sweep.py` del repositorio `transformers-mic`. Los ficheros de procesador (`LICENSE`, `generation_config.json`, `merges.txt`, `tokenizer.json`, `tokenizer_config.json`, `vocab.json`) se copian byte a byte del checkpoint original, de modo que el tokenizer y la configuracion de generacion son los reales de Qwen2-0.5B.

No hubo entrenamiento. Los pesos se inicializan aleatoriamente con semilla 17 y se validan con un test de sensibilidad a la entrada: cada perturbacion de las entradas del contrato debe mover los logits al menos 0.001; el caso mas debil (`attention_mask:all_ones`) produjo 0.324. Los tensores son finitos en float32, bfloat16 y float16 (forward, loss y gradientes). El fixture cubre todos los checkpoints cuyos ficheros de procesador son byte-identicos y cuya configuracion coincide tras la reduccion, identificado por la clave `db330bd3fbc9`.

## Capacidades

- No genera texto util: los pesos son aleatorios y no contienen conocimiento aprendido.
- Sirve como fixture de conformidad para validar la integracion de vLLM con el backend de Transformers.
- Permite comprobar contratos de entrada/salida (formas de tensores, dtypes, `attention_mask`) sin coste computacional.
- Mantiene los mismos nombres de tensores que el checkpoint real, lo que facilita pruebas de carga y mapeo de pesos.
- Tokenizer funcional heredado de Qwen2-0.5B (tokenizacion real, decoding real).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.
- Multilingue solo en la medida en que lo sea el tokenizer heredado; sin capacidad de traduccion ni comprension.

## Casos de uso

- Pruebas de integracion de vLLM: ejecutar el fixture en lugar del checkpoint completo para verificar que el pipeline de carga, tokenizacion y forward funciona antes de pasar a produccion.
- CI/CD de frameworks: usar el modelo como caso de prueba rapido en la suite de Transformers para detectar regresiones en `Qwen2ForCausalLM` sin descargar 0.5B parametros.
- Validacion de contratos de API: comprobar que las expectativas documentadas en `integrations/vllm/transformers/expectations` se cumplen (formas, dtypes, comportamiento de `attention_mask`).
- Desarrollo de herramientas de reduccion de modelos: servir de ejemplo reproducible del proceso de `sweep.py` para generar fixtures de otros checkpoints.
- Pruebas de serializacion y carga: verificar que safetensors en bfloat16 se carga correctamente y que los tensores son finitos en float32, bfloat16 y float16.
- Benchmarking de infraestructura: medir latencia de arranque, overhead de carga y throughput de frameworks con un modelo minimo, aislando el coste del modelo del coste del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) seria meaningless y no se reporta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (9.8M parametros, ~20 MB de pesos) mas overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso iGPU) y en CPU.
- Opciones de despliegue: vLLM (objetivo principal del fixture) y Transformers con backend estandar; llama.cpp y Ollama no estan documentados para este artefacto.
- Latencia y throughput: no disponibles; al ser un fixture, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2-vllm-mic | 9.798.208 | no disponible | Fixture de test | no disponible | Hugging Face |
| Qwen/Qwen2-0.5B | ~494M | 32.768 tokens (segun model card del base) | Modelo real de generacion | Apache 2.0 (segun model card del base) | Hugging Face |
| Qwen2-1.5B | ~1.5B | 32.768 tokens | Modelo real de generacion | Apache 2.0 | Hugging Face |

La comparativa relevante es con el propio modelo base: el fixture conserva arquitectura, tokenizer y nombres de tensores, pero reduce capas a 2 y sustituye los pesos entrenados por pesos aleatorios. No es un sustituto funcional de Qwen2-0.5B en ninguna tarea de generacion.

## Limitaciones y advertencias

- Pesos aleatorios: no produce texto coherente ni responde a instrucciones; su uso en produccion es un error de configuracion.
- Etiquetado como `test-artifact`: el autor lo excluye explicitamente de busquedas de modelos candidatos.
- Licencia no disponible: aunque el fichero LICENSE se copia del modelo base, la ficha no declara licencia propia; verificar antes de cualquier redistribucion.
- Sin datos de sesgos, alucinacion o comportamiento multilingue: no aplica al no haber entrenamiento.
- Contexto maximo no documentado: la configuracion reducida no publica `max_position_embeddings` en la informacion disponible.
- No apto para evaluaciones de calidad: cualquier benchmark de capacidad seria invalido.
- Fecha de creacion futura (2026-11-27) en los metadatos: posible inconsistencia del repositorio temporal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/qwen2-vllm-mic
- Modelo base: https://huggingface.co/Qwen/Qwen2-0.5B
- Manifiesto de contrato: `integration.json` (en el repositorio)
- Uso de vLLM con backend Transformers: `integrations/vllm/transformers/usage.md` (en el repositorio)
- Expectativas de vLLM: `integrations/vllm/transformers/expectations` (en el repositorio)
- Procedencia del fixture: `build.json` (en el repositorio)
- Explicacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/qwen2-vllm-mic.html
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla de reduccion: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
