# huggingface-mic-temp/Mistral-7B-Instruct-v0.2-vllm-mic

## Resumen

Mistral-7B-Instruct-v0.2-vllm-mic es un artefacto de prueba publicado por la organizacion huggingface-mic-temp, no un modelo de lenguaje utilizable. Se trata de un fixture reducido de 8,4 millones de parametros construido a partir de mistralai/Mistral-7B-Instruct-v0.2, con el objetivo de validar contratos de integracion con vLLM y con el backend de Transformers. El autor lo etiqueta explicitamente como test-artifact y advierte de que no debe emplearse como modelo de inferencia real.

El fixture conserva la arquitectura MistralForCausalLM pero reduce la configuracion a 2 capas ocultas mediante la regla generica de sweep.py del repositorio transformers-mic. Los ficheros de procesador (tokenizer, generation_config, special_tokens_map y tokenizer_config) se copian byte a byte del checkpoint original, mientras que los pesos son aleatorios con semilla 17 y se guardan en bfloat16.

Su relevancia es exclusivamente de ingenieria: permite comprobar que una integracion concreta (vLLM con codigo propio o con backend Transformers) acepta tensores, nombres de parametros y contratos de entrada identicos a los del modelo real, sin necesidad de descargar ni ejecutar los 7B parametros completos. No aporta capacidades de generacion, razonamiento ni comprension del lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only), configuracion reducida a 2 capas ocultas |
| Parametros totales | 8.438.400 (fixture); el modelo base Mistral-7B-Instruct-v0.2 tiene aproximadamente 7.240 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no verificada en el fixture) |
| Tipos de cuantizacion | no disponible; pesos guardados en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture replica la arquitectura MistralForCausalLM del checkpoint mistralai/Mistral-7B-Instruct-v0.2, pero con num_hidden_layers reducido a 2 segun la regla generica implementada en sweep.py del repositorio huggingface/transformers-mic. Los ficheros de procesador (generation_config.json, special_tokens_map.json, tokenizer.json, tokenizer.model y tokenizer_config.json) se copian byte a byte del modelo original, de modo que el contrato de tokenizacion es identico al del checkpoint real.

Los pesos no proceden de entrenamiento: son aleatorios con semilla 17. El autor justifica esta decision indicando que superaron la puerta de sensibilidad a la entrada, es decir, que cada perturbacion de las entradas del contrato movio los logits al menos 0,001 (el caso mas debil, attention_mask:all_ones, produjo 0,455). Los tensores conservan los mismos nombres que el checkpoint real y el fixture es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. El identificador de fixture es 7b972dfd82f4 y cubre todos los checkpoints cuyos ficheros de procesador son identicos byte a byte y cuya configuracion coincide tras el proceso de reduccion.

## Capacidades

- No es un modelo funcional: los pesos son aleatorios y no han sido entrenados, por lo que no genera texto coherente ni responde a instrucciones.
- No dispone de razonamiento, codigo, matematicas ni vision utilizables.
- No soporta tool calling ni function calling de forma real.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues verificadas.
- Su unica funcion es servir como fixture de contrato para validar integraciones con vLLM (backend Transformers y codigo propio de vLLM) y con el pipeline de Transformers.
- Conserva el tokenizador y la configuracion de generacion del modelo base, lo que permite probar rutas de preprocesado y decodificacion.

## Casos de uso

- Validacion de integraciones con vLLM: permite comprobar que el codigo de carga, mapeo de tensores y ejecucion del backend acepta los nombres de parametros y el contrato de entradas del checkpoint Mistral-7B-Instruct-v0.2 sin descargar los pesos completos.
- Pruebas de CI/CD en transformers-mic: el fixture se puede reconstruir con `python example/build_fixtures.py --fixture Mistral-7B-Instruct-v0.2-vllm-mic`, lo que facilita pruebas reproducibles en pipelines automatizados.
- Verificacion de contratos de tokenizacion: al copiar los ficheros de procesador byte a byte, sirve para validar que el pipeline de tokenizacion y detokenizacion se comporta igual que con el modelo real.
- Comprobacion de dtypes: al ser finito en float32, bfloat16 y float16, permite probar rutas de ejecucion en distintas precisiones sin riesgo de NaN o infinitos.
- Test de sensibilidad a entradas: los resultados de la puerta de sensibilidad (perturbaciones con desplazamiento minimo de 0,001 en logits) permiten validar que una integracion propaga correctamente attention_mask y otras entradas del contrato.
- Desarrollo de herramientas de inspeccion de modelos: util para probar utilidades que leen config.json, inspeccionan nombres de tensores o verifican el mapeo entre checkpoint y framework.
- Pruebas de regresion en el ecosistema Hugging Face: cualquier cambio en la carga de safetensors o en el manejo de configuraciones Mistral puede validarse contra este fixture antes de ejecutar sobre el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que es un artefacto de prueba y no un modelo utilizable, por lo que no existen metricas de calidad (MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 para el fixture (8,4M parametros, aproximadamente 17 MB de pesos); el checkpoint base Mistral-7B-Instruct-v0.2 requiere unos 14-15 GB en bfloat16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para el fixture; para el modelo base se recomienda A100, H100, L40S o RTX 4090.
- Cabe en cualquier GPU consumer, e incluso en CPU, dado el tamano reducido del fixture.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio de vLLM, segun los documentos de integracion del repositorio) y Transformers. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un fixture de 2 capas, las mediciones no serian representativas del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.2-vllm-mic (este) | 8,4M (fixture) | no disponible | Fixture de contrato para vLLM/Transformers | no disponible | Hugging Face, 65 descargas |
| mistralai/Mistral-7B-Instruct-v0.2 | ~7.240M | no disponible en la informacion proporcionada | Modelo instructivo de proposito general | Apache 2.0 (segun el modelo base, no confirmado en la informacion) | Hugging Face |
| Mistral-7B-Instruct-v0.1 | ~7.240M | no disponible en la informacion proporcionada | Modelo instructivo de proposito general | Apache 2.0 (segun el modelo base, no confirmado en la informacion) | Hugging Face |

La comparativa con otros fixtures de contrato no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios (semilla 17) y no han sido entrenados; cualquier salida sera incoherente.
- El autor lo etiqueta como test-artifact precisamente para excluirlo de busquedas de modelos candidatos; no debe confundirse con un checkpoint funcional.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar condiciones de uso comercial.
- No se declaran idiomas soportados ni longitud de contexto verificada para el fixture.
- El fixture solo cubre checkpoints cuyos ficheros de procesador son identicos byte a byte y cuya configuracion coincide tras la reduccion (clave 7b972dfd82f4); no sirve para validar variantes con procesadores distintos.
- Los resultados de la puerta de sensibilidad (desplazamiento minimo de 0,001 en logits) son especificos de este fixture y no garantizan el comportamiento del modelo base.
- Riesgo de alucinacion: total, al no existir aprendizaje; no debe desplegarse en produccion bajo ninguna circunstancia.
- La fecha de creacion indicada (2026-11-26) es futura respecto a la mayoria de referencias del ecosistema, lo que conviene verificar antes de citar el artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huggingface-mic-temp/Mistral-7B-Instruct-v0.2-vllm-mic
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de reduccion (sweep.py): https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Documentacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/Mistral-7B-Instruct-v0.2-vllm-mic.html
- Manifiesto de contrato (integration.json): https://huggingface.co/huggingface-mic-temp/Mistral-7B-Instruct-v0.2-vllm-mic/blob/main/integration.json
- Procedencia del fixture (build.json): https://huggingface.co/huggingface-mic-temp/Mistral-7B-Instruct-v0.2-vllm-mic/blob/main/build.json
