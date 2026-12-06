# huggingface-mic-temp/llama-vllm-mic

## Resumen

`llama-vllm-mic` es un artefacto de prueba publicado por la cuenta `huggingface-mic-temp`, no un modelo entrenado utilizable. Se trata de un "fixture" reducido derivado de `HuggingFaceTB.SmolLM2-135M`, pensado para validar contratos de integración con frameworks de inferencia (en este caso, vLLM con backend de Transformers) sin necesidad de cargar el checkpoint completo ni de ejecutar entrenamiento.

El repositorio contiene pesos "slim" de 3.219.776 parámetros con la misma arquitectura (`LlamaForCausalLM`) y los mismos nombres de tensor que el modelo base, pero con la configuración encogida (2 capas ocultas) y los pesos generados aleatoriamente con semilla 17. Los ficheros de procesador (tokenizer, generation config, special tokens) se copian byte a byte desde SmolLM2-135M, de modo que la interfaz de entrada-salida es idéntica a la del modelo real.

Su relevancia es exclusivamente de ingeniería: permite a los mantenedores de integraciones comprobar que el pipeline de carga, tokenización y forward pass funciona correctamente en vLLM y Transformers, con un repositorio de 0.0 GB y una huella de memoria mínima. El propio autor lo etiqueta como `test-artifact` para excluirlo de búsquedas de modelos candidatos. No debe emplearse para generación de texto, evaluación de calidad ni ningún uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 3.219.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (config encogida a 2 capas; no se documenta max_position_embeddings) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (tokenizer heredado de SmolLM2-135M) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Llama con la configuración reducida a 2 capas ocultas mediante la regla genérica de `sweep.py` del repositorio `transformers-mic`. Conserva los nombres de tensor del checkpoint original de SmolLM2-135M y los ficheros de procesador copiados byte a byte (`generation_config.json`, `merges.txt`, `special_tokens_map.json`, `tokenizer.json`, `tokenizer_config.json`, `vocab.json`), lo que garantiza compatibilidad de interfaz con el modelo base.

No hubo entrenamiento. Los pesos son aleatorios (semilla 17) y se validaron con un "input-sensitivity gate": cada perturbación de las entradas del contrato movía los logits al menos 0.001 (el caso más débil, `input_ids:reverse`, con 2.11). Los pesos se guardaron en bfloat16, el dtype por defecto de SmolLM2-135M, y se verificó que son finitos en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. El fixture cubre todos los checkpoints cuyos ficheros de procesador son idénticos byte a byte y cuya config coincide tras el encogido (clave de fixture `ebd716dc45dd`).

## Capacidades

- No es un modelo funcional: los pesos son aleatorios, por lo que no genera texto coherente ni razona.
- Sirve como fixture de integración para validar la carga del checkpoint en vLLM con backend de Transformers.
- Verifica la compatibilidad de tokenizer y generation config con SmolLM2-135M.
- Comprueba la estabilidad numérica en float32, bfloat16 y float16 (forward, loss, gradientes).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma útil.
- No tiene capacidades multilingües reales (el tokenizer es el de SmolLM2-135M, pero los pesos no producen salidas significativas).
- No dispone de modo thinking, visión, audio ni ninguna capacidad especial.

## Casos de uso

- Pruebas de integración con vLLM: cargar el fixture en el backend de Transformers para verificar que el pipeline de carga, tokenización y forward pass no rompe, sin consumir recursos del checkpoint completo.
- CI/CD de integraciones de frameworks: ejecutar tests automáticos en cada release de vLLM o Transformers usando este repositorio como dependencia ligera (0.0 GB).
- Validación de contratos de API: comprobar que las expectativas documentadas en `integrations/vllm/transformers/expectations` se cumplen con un checkpoint que replica la interfaz de SmolLM2-135M.
- Desarrollo de herramientas de introspección de modelos: inspeccionar nombres de tensor y shapes sin descargar el modelo base.
- Reproducción de experimentos de "shrinking": validar la regla genérica de `sweep.py` sobre arquitecturas Llama.
- Tests de estabilidad numérica: verificar que un forward pass, el cálculo de loss y los gradientes son finitos en float32, bfloat16 y float16.
- Formación de mantenedores: ejemplo didáctico de cómo construir un fixture representativo de un checkpoint real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de prueba con pesos aleatorios, cualquier métrica de calidad (MMLU, HumanEval, GSM8K) carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (3.219.776 parámetros × 2 bytes ≈ 6,4 MB de pesos, más overhead de activaciones y tokenizer).
- GPU recomendadas: cualquier GPU consumer o integrada; también es viable en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, incluso iGPU).
- Opciones de despliegue: vLLM con backend de Transformers (caso de uso principal documentado), y Transformers estándar. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un fixture, no se publican mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama-vllm-mic | 3,2 M | no disponible | Fixture de integracion (pesos aleatorios) | no disponible | Hugging Face |
| SmolLM2-135M | 135 M | no disponible en la informacion | Modelo pequeño real para generacion de texto | no disponible en la informacion | Hugging Face |
| SmolLM2-360M | 360 M | no disponible en la informacion | Modelo pequeño real para generacion de texto | no disponible en la informacion | Hugging Face |

La comparación es solo estructural: los SmolLM2 son modelos entrenados y utilizables, mientras que `llama-vllm-mic` es un fixture de 3,2 M de parámetros con pesos aleatorios. No se dispone de datos de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- Pesos aleatorios (semilla 17): no genera texto coherente ni responde a instrucciones.
- Etiquetado explícitamente como `test-artifact` por el autor; no debe usarse en producción ni en evaluación de calidad.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- Idiomas soportados no documentados; el tokenizer procede de SmolLM2-135M pero los pesos no producen salidas lingüísticas válidas.
- Contexto máximo no documentado; la config está encogida a 2 capas y no se especifica `max_position_embeddings`.
- No apto para fine-tuning con fines de calidad: los pesos de partida son ruido.
- El repositorio no incluye todos los ficheros de build; para regenerarlos hay que ejecutar `python example/build_fixtures.py --fixture llama-vllm-mic`.
- Riesgo de confusión: el nombre `llama-vllm-mic` puede llevar a pensar que es un modelo Llama real; no lo es.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/llama-vllm-mic
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Manifest de contrato: `integration.json` (en el repositorio)
- Uso de vLLM con backend de Transformers: `integrations/vllm/transformers/usage.md` (en el repositorio)
- Expectativas de vLLM: `integrations/vllm/transformers/expectations` (en el repositorio)
- Procedencia del fixture: `build.json` (en el repositorio)
- Explicación del encogido: https://huggingface-mic-mic-coverage.static.hf.space/shrink/llama-vllm-mic.html
- Script de barrido: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construcción de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
