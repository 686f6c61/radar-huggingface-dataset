# huggingface-mic-temp/Mixtral-8x7B-Instruct-v0.1-vllm-mic

## Resumen

Mixtral-8x7B-Instruct-v0.1-vllm-mic es un artefacto de prueba publicado por la cuenta huggingface-mic-temp, no un modelo utilizable. Se trata de una version reducida (fixture) del checkpoint mistralai/Mixtral-8x7B-Instruct-v0.1, generada para validar contratos de integracion con vLLM dentro del proyecto transformers-mic. El repositorio incluye pesos reducidos, ejemplos de uso y expectativas de framework en un unico lugar.

El modelo conserva la arquitectura MixtralForCausalLM pero con una configuracion drasticamente menor: 2 capas ocultas y 4.318.016 parametros totales, frente a los aproximadamente 46.700 millones del Mixtral-8x7B original. Los pesos son aleatorios (semilla 17) y no han sido entrenados; superaron una puerta de sensibilidad de entrada que exige que cada perturbacion de las entradas mueva los logits al menos 0.001. Los ficheros de procesador (tokenizer, generation config, special tokens) se copiaron byte a byte del checkpoint original.

Su relevancia es exclusivamente de ingenieria: sirve como fixture reproducible para probar integraciones de vLLM y el backend de Transformers sin descargar ni ejecutar el modelo completo. Esta etiquetado como test-artifact precisamente para excluirlo de busquedas de modelos candidatos. No debe emplearse para inferencia real, evaluacion de calidad ni produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MixtralForCausalLM), configuracion reducida |
| Parametros totales | 4.318.016 |
| Parametros activos | no disponible (el fixture no conserva el enrutado MoE funcional del original) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture replica la clase MixtralForCausalLM con los mismos nombres de tensores que el checkpoint real, pero con num_hidden_layers reducido a 2 mediante la regla generica de sweep.py del repositorio transformers-mic. Los ficheros de procesador (generation_config.json, special_tokens_map.json, tokenizer.json, tokenizer.model, tokenizer_config.json) se copiaron sin modificaciones desde mistralai/Mixtral-8x7B-Instruct-v0.1.

No hubo entrenamiento. Los pesos se inicializaron aleatoriamente con semilla 17 y se validaron con una puerta de sensibilidad: cada perturbacion de las entradas del contrato debe desplazar los logits al menos 0.001; la perturbacion mas debil (attention_mask:all_ones) produjo 0.795. El modelo es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. La clave de fixture 5a98df05a884 agrupa todos los checkpoints con ficheros de procesador identicos y config coincidente tras el shrink. El proceso de construccion esta documentado en build_fixtures.py y los hashes y resultados de la puerta en build.json.

## Capacidades

- No genera texto coherente: los pesos son aleatorios y no han sido entrenados.
- No soporta tool calling ni function calling de forma funcional.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues reales; el tokenizer es el del modelo original, pero los pesos no codifican conocimiento linguistico.
- Sirve para validar contratos de integracion: carga en vLLM (backend Transformers y codigo propio de vLLM), comprobacion de nombres de tensores, dtypes y estabilidad numerica.
- Permite probar pipelines de CI sin descargar el checkpoint completo de 46.700 millones de parametros.

## Casos de uso

- Pruebas de integracion con vLLM: el fixture permite ejecutar el camino de carga y forward en vLLM con el backend de Transformers sin consumir los recursos del modelo real, validando contratos en integracion continua.
- Validacion del backend propio de vLLM: los directorios integrations/vllm/vllm/usage.md y expectations permiten comprobar que el codigo nativo de vLLM maneja correctamente la configuracion reducida.
- Verificacion de compatibilidad de tokenizer: al copiar byte a byte los ficheros de procesador del Mixtral original, sirve para probar que el pipeline de tokenizacion se comporta igual antes y despues del shrink.
- Pruebas de estabilidad numerica: al ser finito en float32, bfloat16 y float16, se puede usar para detectar regresiones de precision en kernels o capas personalizadas.
- Reproducibilidad de fixtures: con build.json y build_fixtures.py se puede reconstruir el artefacto y comparar hashes, util para auditorias de pipelines de publicacion.
- Desarrollo de herramientas de inspeccion de modelos: sus 4,3 millones de parametros permiten iterar rapidamente sobre utilidades que leen safetensors, comparan nombres de tensores o validan configs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de prueba con pesos aleatorios, cualquier metrica de calidad seria carente de significado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en bfloat16 (4,3 millones de parametros); cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; cualquier GPU con soporte de bfloat16 o float16 es suficiente. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en cualquier modelo (RTX 3060, RTX 4090, etc.) y en iGPU.
- Opciones de despliegue: vLLM (backend Transformers y backend propio, segun el contrato del repositorio), y en principio cualquier runtime que cargue safetensors con la clase MixtralForCausalLM.
- Latencia y throughput: no disponibles; al no ser un modelo funcional, las metricas de rendimiento no son representativas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mixtral-8x7B-Instruct-v0.1-vllm-mic (este) | 4,3 M (fixture) | no disponible | Fixture de pruebas | no disponible | Hugging Face |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | ~46,7 B (MoE, ~12,9 B activos) | 32.768 tokens | Modelo instructivo real | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.2 | ~7,2 B | 32.768 tokens | Modelo instructivo denso | Apache 2.0 | Hugging Face |

La comparativa con el modelo base solo es valida a nivel de arquitectura y ficheros de procesador; en parametros, capacidad y proposito no son equivalentes.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y las salidas carecen de sentido.
- Etiquetado como test-artifact para excluirlo de busquedas de modelos candidatos; usarlo en produccion seria un error de seleccion.
- La licencia no esta declarada en el repositorio; no se puede asumir la licencia Apache 2.0 del modelo base para este artefacto.
- Los ficheros de procesador son identicos a los del Mixtral original, pero eso no implica que el fixture reproduzca el comportamiento del modelo real.
- El repositorio tiene un tamano de 0.0 GB y solo 70 descargas; es un artefacto de baja difusion y sin mantenimiento garantizado.
- No se han publicado evaluaciones de sesgo, alucinacion ni robustez, y no tendrian sentido con pesos aleatorios.
- Cualquier integracion que dependa de capacidades MoE reales (enrutado de expertos, parametros activos) no queda cubierta por este fixture.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huggingface-mic-temp/Mixtral-8x7B-Instruct-v0.1-vllm-mic
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Documentacion del shrink del fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/Mixtral-8x7B-Instruct-v0.1-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla de shrink (sweep.py): https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
