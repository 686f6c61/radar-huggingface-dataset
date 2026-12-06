# huggingface-mic-temp/starcoder2-3b-vllm-mic

## Resumen

`starcoder2-3b-vllm-mic` es un artefacto de prueba (test fixture) publicado por la cuenta `huggingface-mic-temp` dentro de la infraestructura de validación de contratos de integración de Hugging Face. No es un modelo entrenado ni utilizable: se trata de una versión "adelgazada" (slim) del checkpoint `bigcode/starcoder2-3b`, reducida a 3,2 millones de parámetros mediante la regla genérica de reducción de `sweep.py`, que recorta el número de capas ocultas a 2 manteniendo la arquitectura `Starcoder2ForCausalLM`.

El propósito del repositorio es servir como fixture reproducible para verificar que las expectativas de integración con vLLM (backend Transformers) se cumplen: los ficheros de procesador (`tokenizer.json`, `merges.txt`, `vocab.json`, `special_tokens_map.json`, `tokenizer_config.json`) se copian byte a byte del modelo original, los nombres de tensores coinciden con el checkpoint real y los pesos se generan aleatoriamente con semilla 17. El modelo pasa una puerta de sensibilidad a la entrada (cada perturbación de las entradas del contrato mueve los logits al menos 0,001), lo que permite validar el pipeline sin necesidad de entrenamiento.

Es relevante únicamente para desarrolladores que trabajen en el ecosistema `transformers-mic` o que necesiten reproducir contratos de integración de vLLM con un coste computacional mínimo. La model card lo etiqueta explícitamente como `test-artifact` para excluirlo de las búsquedas de modelos candidatos. No debe confundirse con el modelo base real `bigcode/starcoder2-3b`, que sí es un modelo de código de 3.000 millones de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Starcoder2ForCausalLM (transformer decoder-only, versión reducida) |
| Parámetros totales | 3.204.480 (3,2 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el fixture reduce capas, no se documenta la ventana efectiva) |
| Tipos de cuantización | no disponible (pesos guardados en float32; verificado finito en float32, bfloat16 y float16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | bigcode/starcoder2-3b |
| Capas ocultas | 2 (reducidas desde el checkpoint original) |
| Semilla de pesos | 17 (pesos aleatorios) |
| Dtype de guardado | float32 |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

El fixture conserva la arquitectura `Starcoder2ForCausalLM` del modelo base, pero con `num_hidden_layers` reducido a 2 según la regla genérica implementada en `sweep.py` del repositorio `transformers-mic`. Los ficheros de tokenizador y procesador se copian literalmente de `bigcode/starcoder2-3b`, de modo que el contrato de tokenización es idéntico al del modelo real. Los nombres de tensores también coinciden con el checkpoint original, lo que permite que las herramientas de carga (vLLM con backend Transformers, en particular) funcionen sin adaptaciones.

No hubo entrenamiento. Los pesos son aleatorios (semilla 17) y se validaron con una puerta de sensibilidad a la entrada: cada perturbación de las entradas del contrato provoca un desplazamiento de logits de al menos 0,001 (el caso más débil, `attention_mask:all_ones`, registra 0,803). Se verificó que el modelo es finito en float32, bfloat16 y float16 tanto en forward como en pérdida y gradientes. El repositorio incluye además un manifiesto de contrato (`integration.json`), documentación de uso y expectativas para vLLM con backend Transformers, y procedencia del fixture (`build.json`).

## Capacidades

- No es un modelo funcional: no genera texto, código ni razonamiento con calidad útil.
- Sirve como fixture de integración para validar la carga de checkpoints `Starcoder2ForCausalLM` en vLLM (backend Transformers).
- Permite verificar contratos de tokenización idénticos a `bigcode/starcoder2-3b` (ficheros de procesador copiados byte a byte).
- Valida la compatibilidad de nombres de tensores con el checkpoint real.
- Comprueba estabilidad numérica en float32, bfloat16 y float16 (forward, loss, gradientes).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües reales.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Pruebas de integración de vLLM: cargar el fixture con el backend Transformers de vLLM para verificar que el pipeline de inferencia acepta la arquitectura `Starcoder2ForCausalLM` sin consumir recursos de un modelo de 3 B.
- Validación de contratos de tokenización: comprobar que un servicio de tokenización produce los mismos IDs que `bigcode/starcoder2-3b` usando los ficheros de procesador copiados byte a byte.
- CI/CD de `transformers-mic`: ejecutar la suite de tests del repositorio `transformers-mic` con un artefacto de 3,2 M de parámetros en lugar del checkpoint completo, reduciendo el tiempo de build y el almacenamiento.
- Reproducibilidad de fixtures: reconstruir el artefacto con `python example/build_fixtures.py --fixture starcoder2-3b-vllm-mic` y comparar hashes registrados en `build.json`.
- Verificación de estabilidad numérica: ejecutar forward, pérdida y gradientes en float32, bfloat16 y float16 para detectar regresiones en kernels o en el grafo de cómputo.
- Pruebas de sensibilidad a la entrada: validar que perturbaciones en `attention_mask` y otras entradas del contrato mueven los logits por encima del umbral de 0,001.
- Desarrollo de herramientas de inspección de checkpoints: usar un checkpoint con los mismos nombres de tensores que el modelo real para probar cargadores, conversores y utilidades de análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo es un artefacto de prueba con pesos aleatorios, por lo que cualquier métrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (3,2 M de parámetros); prácticamente despreciable en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: vLLM con backend Transformers (caso de uso principal documentado), Transformers estándar; no se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un fixture de 2 capas, la latencia es mínima pero no representativa de ningún modelo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| starcoder2-3b-vllm-mic | 3,2 M | no disponible | Fixture de test para contratos vLLM | no disponible | Hugging Face |
| bigcode/starcoder2-3b | 3.000 M | no disponible en esta ficha | Generación de código | no disponible en esta ficha | Hugging Face |
| bigcode/starcoder2-7b | 7.000 M | no disponible en esta ficha | Generación de código | no disponible en esta ficha | Hugging Face |
| bigcode/starcoder2-15b | 15.000 M | no disponible en esta ficha | Generación de código | no disponible en esta ficha | Hugging Face |

La comparación con la familia StarCoder2 es pertinente solo por linaje arquitectónico: el fixture comparte tokenizador y nombres de tensores con `bigcode/starcoder2-3b`, pero no comparte pesos ni capacidades. Frente a otros fixtures de test del ecosistema `transformers-mic`, la diferencia es la arquitectura cubierta (`Starcoder2ForCausalLM`) y el backend de inferencia validado (vLLM con Transformers).

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y la salida no tiene significado.
- Etiquetado como `test-artifact` para excluirlo de búsquedas de modelos candidatos; no debe desplegarse en producción.
- Solo tiene 2 capas ocultas, por lo que no reproduce el comportamiento del checkpoint real de 3 B más allá del contrato de carga y tokenización.
- La licencia no está declarada en la información disponible; verificar la del modelo base `bigcode/starcoder2-3b` antes de cualquier uso derivado.
- No se documentan idiomas soportados ni sesgos, al no ser un modelo entrenado.
- Riesgo de confusión con `bigcode/starcoder2-3b`: el nombre incluye "starcoder2-3b" pero el tamaño real es de 3,2 M de parámetros.
- El repositorio no incluye todos los ficheros generados; algunos deben reconstruirse con `build_fixtures.py`.
- No se han publicado datos de contexto, cuantización ni rendimiento; cualquier uso que dependa de esos parámetros requiere consultar el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/starcoder2-3b-vllm-mic
- Modelo base: https://huggingface.co/bigcode/starcoder2-3b
- Documentación de uso de vLLM (backend Transformers): integrations/vllm/transformers/usage.md (relativa al repo)
- Expectativas de vLLM (backend Transformers): integrations/vllm/transformers/expectations (relativa al repo)
- Manifiesto de contrato: integration.json (relativo al repo)
- Procedencia del fixture: build.json (relativo al repo)
- Explicación del proceso de reducción: https://huggingface-mic-mic-coverage.static.hf.space/shrink/starcoder2-3b-vllm-mic.html
- Repositorio `transformers-mic`: https://github.com/huggingface/transformers-mic
- Script de reducción `sweep.py`: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construcción `build_fixtures.py`: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
