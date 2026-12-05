# huggingface-mic-temp/mistral3-vllm-mic

## Resumen

mistral3-vllm-mic es un artefacto de prueba (fixture) publicado por la cuenta huggingface-mic-temp, no un modelo entrenado. Se trata de una version reducida de mistralai/Mistral-Small-3.1-24B-Instruct-2503 con solo 8,6 millones de parametros, creada para validar contratos de integracion con vLLM bajo la arquitectura Mistral3ForConditionalGeneration. El repositorio incluye pesos "slim", instrucciones de uso ejecutables y un directorio de expectativas del framework (integration.json, usage.md, expectations).

El proposito es servir como banco de pruebas reproducible: los ficheros del procesador (tokenizer, chat template, generation config, tekken.json, preprocessor) se copian byte a byte del modelo real, mientras que los pesos se generan aleatoriamente con semilla 17 y se recortan las capas de vision y de texto a 2 cada una. Los pesos aleatorios superaron una puerta de sensibilidad a la entrada (cada perturbacion de las entradas movio los logits al menos 0,001), por lo que no fue necesario entrenamiento.

Es relevante para desarrolladores que integran Mistral3 en vLLM o en el backend Transformers: permite ejecutar pruebas de contrato (nombres de tensores, dtypes, formas de entrada/salida) sin cargar los 24B parametros del modelo original. No debe usarse para inferencia real ni para evaluacion de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (multimodal, transformer con vision encoder) |
| Parametros totales | 8.607.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la informacion) |
| Tipos de cuantizacion | bfloat16 (dtype de guardado); se declara finito en float32, bfloat16 y float16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |
| Modelo base | mistralai/Mistral-Small-3.1-24B-Instruct-2503 |
| Capas de texto / vision | 2 / 2 (recortadas respecto al base) |
| Semilla de pesos | 17 (aleatorios) |
| Ficheros de procesador | copiados byte a byte del base (SYSTEM_PROMPT.txt, chat_template.json, generation_config.json, params.json, preprocessor_config.json, processor_config.json, special_tokens_map.json, tekken.json, tokenizer.json, tokenizer_config.json) |
| Clave de fixture | 46f00074a78b |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Mistral-Small-3.1-24B-Instruct-2503: un transformer multimodal Mistral3ForConditionalGeneration con encoder de vision y decodificador de texto. El fixture conserva exactamente los mismos nombres de tensores que el checkpoint real, pero reduce num_hidden_layers a 2 tanto en vision como en texto mediante la regla generica de sweep.py del repositorio transformers-mic. Los ficheros del procesador se copian sin modificacion, de modo que el pipeline de tokenizacion y el chat template son identicos a los del modelo real.

No hubo entrenamiento. Los pesos se inicializan aleatoriamente con semilla 17 y se validan con una puerta de sensibilidad a la entrada: se perturban las entradas del contrato y se comprueba que los logits se mueven al menos 0,001 (la perturbacion mas debil, input_ids:reverse, produjo 1,72). El fixture se guarda en bfloat16, el dtype por defecto del modelo base, y se verifica que forward, loss y gradientes son finitos en float32, bfloat16 y float16. La construccion se realiza con build_fixtures.py y queda registrada en build.json con fuentes fijadas, resultados de la puerta y hashes de ficheros.

## Capacidades

- Ejecucion de pruebas de contrato de integracion con vLLM (backend Transformers y codigo de modelo propio de vLLM).
- Verificacion de nombres y formas de tensores frente al checkpoint real de Mistral-Small-3.1-24B-Instruct-2503.
- Validacion de ficheros de procesador copiados byte a byte (tokenizer, chat template, generation config, preprocessor, tekken).
- Comprobacion de estabilidad numerica en float32, bfloat16 y float16 (forward, loss, gradientes).
- Pruebas de sensibilidad a la entrada mediante perturbaciones y comparacion de logits.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues reales: los pesos son aleatorios.

## Casos de uso

- CI de integracion con vLLM: ejecutar el contrato de mistral3 en pipelines de integracion continua sin descargar los 24B parametros del modelo base, usando integration.json y usage.md como referencia.
- Desarrollo de kernels y backends: validar que un nuevo backend (Transformers o el codigo propio de vLLM) produce tensores con los nombres y formas esperados antes de pasar al checkpoint completo.
- Pruebas de compatibilidad de tokenizer y chat template: al copiarse byte a byte del base, permite verificar que el pipeline de preprocesado se comporta igual sin cargar pesos reales.
- Validacion de dtypes y estabilidad numerica: comprobar que forward, loss y gradientes no producen NaN/Inf en float32, bfloat16 y float16 antes de desplegar en produccion.
- Regresion de contratos entre versiones de framework: fijar el fixture 46f00074a78b como referencia y detectar roturas cuando cambie la version de vLLM o de Transformers.
- Pruebas de sensibilidad a la entrada: usar las perturbaciones documentadas (por ejemplo input_ids:reverse) para verificar que un cambio en el pipeline mueve los logits de forma esperada.
- Reproducibilidad de artefactos: reconstruir el fixture con python example/build_fixtures.py --fixture mistral3-vllm-mic y comparar hashes con build.json.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo es un artefacto de prueba con pesos aleatorios, por lo que cualquier metrica de calidad carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (8,6M parametros, aproximadamente 17 MB de pesos); el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU consumer o integrada con soporte de bfloat16 o float16; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, e incluso CPU para pruebas de contrato).
- Opciones de despliegue: vLLM (backend Transformers y codigo de modelo propio de vLLM, segun los documentos de integracion), y Transformers para pruebas de forward/loss/gradientes.
- Latencia y throughput: no disponibles; al ser un fixture de test no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mistral3-vllm-mic | 8,6M | no disponible | Fixture de contrato para vLLM | no disponible | Hugging Face (109 descargas) |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 | 24B | no disponible en esta ficha | Modelo multimodal de produccion | no disponible en esta ficha | Hugging Face |
| Otros fixtures de transformers-mic | variable (segun sweep.py) | no disponible | Pruebas de contrato de otras arquitecturas | no disponible | Hugging Face (cuenta huggingface-mic-temp) |

La comparativa con modelos de la misma categoria (fixtures de test) no esta disponible mas alla de la referencia generica a la coleccion de transformers-mic.

## Limitaciones y advertencias

- No es un modelo usable: los pesos son aleatorios (semilla 17) y las salidas no tienen significado semantico.
- Etiquetado como test-artifact para excluirlo de busquedas de modelos candidatos; no debe aparecer en catalogos de produccion.
- Solo cubre checkpoints con ficheros de procesador byte-identicos y config coincidente tras el recorte; no representa otras variantes de Mistral3.
- La licencia no esta declarada en la informacion disponible, por lo que no puede confirmarse el uso comercial.
- El recorte a 2 capas de texto y 2 de vision implica que no reproduce el comportamiento numerico del modelo base, solo la estructura del contrato.
- No hay datos de sesgos, alucinacion ni cobertura idiomatica porque no se ha entrenado.
- El repositorio ocupa 0,0 GB y solo incluye pesos slim, uso y expectativas; otros ficheros deben regenerarse con build_fixtures.py.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huggingface-mic-temp/mistral3-vllm-mic
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Como se recorto el fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/mistral3-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla de recorte: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
