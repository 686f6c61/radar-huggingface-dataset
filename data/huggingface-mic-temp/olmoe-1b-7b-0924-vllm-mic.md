# huggingface-mic-temp/OLMoE-1B-7B-0924-vllm-mic

## Resumen

OLMoE-1B-7B-0924-vllm-mic es un artefacto de prueba (fixture) publicado por la cuenta huggingface-mic-temp, no un modelo de lenguaje utilizable. Se trata de una version reducida del modelo allenai/OLMoE-1B-7B-0924 de Ai2, rebajado a 6,7 millones de parametros mediante la regla generica de reduccion de sweep.py del repositorio transformers-mic. Su proposito es servir como fixture de integracion para validar el contrato de despliegue con vLLM y el backend de Transformers, no para generar texto de calidad.

El modelo conserva la clase de arquitectura OlmoeForCausalLM (mezcla de expertos, MoE) pero con solo 2 capas ocultas y pesos aleatorios generados con semilla 17. Los ficheros de procesador (tokenizer, generation_config, special tokens) se copian byte a byte del checkpoint original, de modo que las herramientas de tokenizacion y los pipelines de vLLM funcionan igual que con el modelo real.

Es relevante unicamente en el contexto de pruebas de infraestructura: permite ejecutar el ciclo completo de carga, validacion de contrato y comprobacion de expectativas de framework sin descargar los 7B parametros del OLMoE real. La propia model card lo etiqueta como test-artifact y advierte de que no es un modelo usable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OlmoeForCausalLM (transformer MoE), reducida a 2 capas ocultas |
| Parametros totales | 6.669.376 (6,7M) |
| Parametros activos | no disponible (el checkpoint original es MoE 1B activos / 7B totales; el fixture no documenta expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture reproduce la arquitectura OlmoeForCausalLM del checkpoint allenai/OLMoE-1B-7B-0924, pero con la configuracion reducida por la regla generica de sweep.py: num_hidden_layers igual a 2. Mantiene los mismos nombres de tensores que el checkpoint real y los ficheros de procesador copiados byte a byte (generation_config.json, special_tokens_map.json, tokenizer.json, tokenizer_config.json, olmoe-logo.png).

No hubo entrenamiento. Los pesos son aleatorios con semilla 17 y superaron la puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato movio los logits al menos 0,001 (la mas debil, input_ids:roll_batch, 0,666). Los pesos son finitos en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. La clave de fixture es 208cd43bc81e y cubre todos los checkpoints cuyos ficheros de procesador son identicos byte a byte y cuya config coincide tras la reduccion.

## Capacidades

- No genera texto coherente: los pesos son aleatorios y el modelo no ha sido entrenado.
- Sirve como fixture de integracion para validar el contrato de vLLM con backend Transformers.
- Permite comprobar la carga de tokenizer y generation_config identicos al OLMoE real.
- Valida la sensibilidad de entradas del contrato (input_ids, attention_mask, etc.).
- Comprueba la estabilidad numerica en float32, bfloat16 y float16.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles (dependen del tokenizer heredado, no del modelo).

## Casos de uso

- Pruebas de integracion de vLLM: cargar el fixture en un pipeline de vLLM con backend Transformers para verificar que el contrato de entrada y salida se cumple antes de desplegar el OLMoE real, reduciendo el coste de descarga y VRAM.
- Validacion de CI/CD de transformers-mic: ejecutar build_fixtures.py y las puertas de sensibilidad en cada cambio del repositorio sin necesidad de GPU de gran capacidad.
- Desarrollo de herramientas de tokenizacion: usar el tokenizer copiado byte a byte para probar pipelines de preprocesado identicos a los del modelo real.
- Verificacion de compatibilidad de dtype: comprobar que un runtime acepta bfloat16, float16 y float32 con el mismo grafo de tensores que el checkpoint original.
- Pruebas de regresion de nombres de tensores: asegurar que las herramientas de carga mapean correctamente cada parametro del OLMoE real.
- Documentacion de expectativas de framework: servir como referencia ejecutable del directorio integrations/vllm/transformers/expectations.
- Reproducibilidad de fixtures: reconstruir el artefacto con build_fixtures.py y comparar hashes de build.json.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo es un artefacto de prueba con pesos aleatorios, por lo que cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (6,7M parametros, aproximadamente 13 MB de pesos mas overhead de activaciones y KV cache).
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer y en CPU.
- Opciones de despliegue: vLLM con backend Transformers (objetivo del fixture), y previsiblemente llama.cpp u Ollama si se convierte a GGUF, aunque no esta documentado.
- Latencia y throughput: no disponibles; al ser un fixture de 2 capas, la latencia sera muy baja pero sin valor representativo del OLMoE real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| OLMoE-1B-7B-0924-vllm-mic (este) | 6,7M (fixture) | no disponible | no disponible | Fixture de integracion vLLM |
| allenai/OLMoE-1B-7B-0924 | 7B totales / 1B activos (MoE) | 4.096 tokens (segun model card original) | Apache 2.0 (segun model card original) | Modelo MoE real para generacion |
| Otros fixtures de transformers-mic | variable (reducidos) | no disponible | no disponible | Pruebas de contrato de frameworks |

La comparativa con modelos de la misma categoria (LLM de 7B) no es significativa: el fixture no compite en calidad ni rendimiento, solo en compatibilidad de contrato con el checkpoint original.

## Limitaciones y advertencias

- No es un modelo usable: los pesos son aleatorios y la salida no tiene sentido linguistico.
- Etiquetado explicitamente como test-artifact para excluirlo de busquedas de modelos candidatos.
- Licencia no disponible: no se puede asumir uso comercial sin consultar la licencia del modelo base (Apache 2.0 en el OLMoE original, a verificar).
- Solo 2 capas ocultas: no representa el comportamiento del OLMoE real en contexto largo ni en tareas de razonamiento.
- Riesgo de confusion: si se despliega por error en produccion, generara texto incoherente.
- No dispone de informacion sobre sesgos, alucinacion o idiomas porque no ha sido entrenado.
- El repositorio pesa 0,0 GB segun Hugging Face, coherente con el tamano reducido del fixture.

## Enlaces

- Hugging Face: https://huggingface.co/huggingface-mic-temp/OLMoE-1B-7B-0924-vllm-mic
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0924
- Contrato de integracion: integration.json (en el repositorio)
- Uso de vLLM con backend Transformers: integrations/vllm/transformers/usage.md (en el repositorio)
- Expectativas de vLLM: integrations/vllm/transformers/expectations (en el repositorio)
- Procedencia del fixture: build.json (en el repositorio)
- Explicacion de la reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/OLMoE-1B-7B-0924-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla de reduccion: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
