# huggingface-mic-temp/granite-4.0-1b-speech-vllm-mic

## Resumen

`granite-4.0-1b-speech-vllm-mic` es un artefacto de prueba (fixture) publicado por la cuenta `huggingface-mic-temp` como parte de la infraestructura de validación de integraciones del proyecto transformers-mic. No es un modelo usable: se trata de una version reducida artificialmente del modelo `ibm-granite/granite-4.0-1b-speech` de IBM, con solo 14,7 millones de parametros y pesos aleatorios, disenada para verificar contratos de ejecucion en vLLM y en el backend de Transformers.

El proposito del repositorio es servir como caso de prueba reproducible: incluye el manifiesto de contrato (`integration.json`), la documentacion de uso y expectativas para vLLM con ambos backends, y la procedencia del fixture (`build.json`). La arquitectura subyacente es `GraniteSpeechForConditionalGeneration`, pero con el numero de capas del codificador, del decodificador de texto y del proyector reducido a 2 en cada caso mediante una regla generica de reduccion.

Es relevante unicamente para desarrolladores que trabajen en la integracion de modelos de voz de la familia Granite con vLLM o que necesiten reproducir pruebas de contrato sin descargar el checkpoint completo. Cualquier uso como modelo de produccion, generacion de texto o reconocimiento de voz real es inviable: los pesos son aleatorios y el modelo no ha sido entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteSpeechForConditionalGeneration (reducida: 2 capas en texto, 2 en codificador, 2 en proyector) |
| Parametros totales | 14.674.716 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bfloat16) |
| Idiomas soportados | no disponible (los ficheros de procesador incluyen `multilingual_sample.wav`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `GraniteSpeechForConditionalGeneration`, propia de la familia Granite Speech de IBM, que combina un codificador de audio con un decodificador de texto y un proyector intermedio. En este fixture, la configuracion se ha reducido mediante la regla generica de `sweep.py`: 2 capas en el decodificador de texto, 2 capas en el codificador y 2 capas en el proyector. Los nombres de tensores coinciden con los del checkpoint real, de modo que el fixture puede cargarse con el mismo codigo que el modelo original.

No hubo entrenamiento. Los pesos son aleatorios con semilla 17, y se validaron con una puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato movio los logits al menos 0,001 (la mas debil, `input_features:halve`, 0,02). Los ficheros de procesador (`added_tokens.json`, `chat_template.jinja`, `merges.txt`, `multilingual_sample.wav`, `preprocessor_config.json`, `processor_config.json`, `special_tokens_map.json`, `tokenizer.json`, `tokenizer_config.json`, `vocab.json`) se copiaron byte a byte desde `ibm-granite/granite-4.0-1b-speech`. Los pesos son finitos en float32, bfloat16 y float16 tanto en forward como en loss y gradientes.

## Capacidades

- No es un modelo funcional: no genera texto, no transcribe audio ni razona.
- Sirve como fixture de contrato para verificar la integracion de vLLM con el backend de Transformers y con el codigo propio de vLLM.
- Permite validar la carga de tensores con los mismos nombres que el checkpoint real.
- Permite comprobar el comportamiento del procesador (tokenizer, preprocessor de audio) con los ficheros originales.
- No soporta tool calling, agentes, razonamiento multi-paso ni modo thinking.
- No tiene capacidades multilingues reales, aunque el procesador incluya una muestra de audio multilingue.

## Casos de uso

- Pruebas de integracion en vLLM: usar el fixture para verificar que el pipeline de carga, tokenizacion y forward de `GraniteSpeechForConditionalGeneration` funciona con el backend de Transformers y con el codigo nativo de vLLM, sin descargar el checkpoint completo.
- Desarrollo de contratos de API: validar que las entradas y salidas esperadas por el contrato (`integration.json`) se cumplen antes de probar con el modelo real.
- CI/CD de transformers-mic: ejecutar la suite de pruebas de reduccion de modelos con un artefacto ligero y reproducible, con hashes registrados en `build.json`.
- Reproduccion de bugs: aislar problemas de carga de pesos o de configuracion usando un modelo de 14,7M de parametros en lugar de uno de miles de millones.
- Validacion de procesadores de audio: comprobar el comportamiento de `preprocessor_config.json` y del tokenizer original con la muestra `multilingual_sample.wav`.
- Formacion y documentacion interna: explicar el flujo de construccion de fixtures con `build_fixtures.py` y `sweep.py` usando un ejemplo concreto y verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de prueba con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K, WER) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (14,7M de parametros, aproximadamente 30 MB de pesos).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en la mayoria de entornos CPU.
- Opciones de despliegue: vLLM (con backend de Transformers o con el codigo propio de vLLM, segun los documentos de integracion), y carga directa con Transformers.
- Latencia y throughput: no disponibles; al ser un fixture, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.0-1b-speech-vllm-mic | 14,7M | no disponible | Fixture de contrato | no disponible | Hugging Face |
| ibm-granite/granite-4.0-1b-speech | no disponible en la informacion | no disponible | Modelo de voz real de IBM | no disponible | Hugging Face |
| Otros fixtures de transformers-mic | variable | no disponible | Pruebas de integracion | no disponible | Hugging Face (cuenta huggingface-mic-temp) |

## Limitaciones y advertencias

- No es un modelo usable: los pesos son aleatorios y el modelo no ha sido entrenado.
- Etiquetado como `test-artifact` para excluirlo de la busqueda de modelos candidatos.
- La licencia no esta declarada en la informacion disponible; no debe asumirse uso comercial.
- La arquitectura esta reducida a 2 capas por componente, por lo que no representa el comportamiento del checkpoint real.
- No debe emplearse para generacion de texto, transcripcion de audio, atencion al cliente ni ninguna tarea de produccion.
- Cualquier metrica de calidad obtenida con este fixture es irrelevante.
- El repositorio ocupa 0,0 GB y las descargas son muy bajas (66), lo que confirma su caracter de artefacto interno.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/granite-4.0-1b-speech-vllm-mic
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b-speech
- Como se redujo el fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/granite-4.0-1b-speech-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla de reduccion: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Uso en vLLM con backend de Transformers: `integrations/vllm/transformers/usage.md` (en el repositorio)
- Expectativas en vLLM con backend de Transformers: `integrations/vllm/transformers/expectations` (en el repositorio)
- Uso en vLLM con codigo propio: `integrations/vllm/vllm/usage.md` (en el repositorio)
- Expectativas en vLLM con codigo propio: `integrations/vllm/vllm/expectations` (en el repositorio)
- Manifiesto de contrato: `integration.json` (en el repositorio)
- Procedencia del fixture: `build.json` (en el repositorio)
