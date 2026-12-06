# huggingface-mic-temp/smolvlm-vllm-mic

## Resumen

smolvlm-vllm-mic es un artefacto de prueba (fixture) publicado por el usuario huggingface-mic-temp, no un modelo utilizable. Se trata de una version reducida del modelo multimodal HuggingFaceTB/SmolVLM2-2.2B-Instruct, con solo 6.578.368 parametros reales frente a los 2.2B del original, generada para validar contratos de integracion con vLLM. El autor lo etiqueta explicitamente como `test-artifact` para excluirlo de las busquedas de modelos candidatos.

El fixture conserva la arquitectura SmolVLMForConditionalGeneration pero con una configuracion encogida: 2 capas en el codificador visual y 2 capas en el modelo de texto, segun la regla generica de sweep.py del repositorio transformers-mic. Los pesos son aleatorios (semilla 17) y no han sido entrenados; superaron un test de sensibilidad de entradas que exigia que cualquier perturbacion de las entradas moviera los logits al menos 0.001.

Su relevancia es puramente de ingenieria: sirve para comprobar que el codigo de integracion de vLLM (tanto con backend Transformers como con el codigo propio de vLLM) produce las salidas esperadas sobre un checkpoint con los mismos nombres de tensores que el modelo real, sin necesidad de descargar los 2.2B de parametros. Los ficheros de procesador (tokenizer, chat template, preprocessor config) se copiaron byte a byte del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLMForConditionalGeneration (vision + texto), configuracion reducida |
| Parametros totales | 6.578.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo replica la arquitectura SmolVLM, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para generacion condicionada por imagen. En este fixture, el codificador visual tiene 2 capas ocultas y el modelo de texto otras 2, aplicando la regla generica de reduccion del script sweep.py del proyecto transformers-mic. Los ficheros de procesador (added_tokens.json, chat_template.json, generation_config.json, merges.txt, preprocessor_config.json, processor_config.json, special_tokens_map.json, tokenizer.json, tokenizer_config.json, vocab.json) se copiaron byte a byte desde HuggingFaceTB/SmolVLM2-2.2B-Instruct.

No hubo entrenamiento. Los pesos se inicializaron aleatoriamente con semilla 17 y se validaron con un test de sensibilidad de entradas: cada perturbacion de las entradas del contrato desplazo los logits al menos 0.001 (el caso mas debil, attention_mask:all_ones, dio 0.00275). Los tensores conservan los mismos nombres que el checkpoint real y el modelo es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. La clave de fixture es 7fbe1f1b1d2e y cubre todos los checkpoints cuyos ficheros de procesador son identicos byte a byte y cuya config coincide tras el encogimiento.

## Capacidades

- No es un modelo funcional: no genera texto, codigo ni respuestas coherentes.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues reales.
- No dispone de modo thinking, vision util ni audio.
- Su unica funcion es servir como fixture de integracion para vLLM con backend Transformers y con el codigo propio de vLLM.

## Casos de uso

- Validacion de integracion con vLLM (backend Transformers): ejecutar el contrato de uso descrito en integrations/vllm/transformers/usage.md para comprobar que el pipeline de inferencia acepta el checkpoint y produce logits deterministas.
- Validacion de integracion con vLLM (codigo propio): repetir la prueba con integrations/vllm/vllm/usage.md para verificar que la implementacion nativa de vLLM maneja los mismos nombres de tensores y la misma config.
- Pruebas de CI/CD en el repositorio transformers-mic: ejecutar build_fixtures.py y comparar hashes de build.json para detectar regresiones en el contrato.
- Desarrollo de tests de sensibilidad de entradas: reutilizar la puerta de sensibilidad (perturbaciones con umbral 0.001) como plantilla para validar otros fixtures multimodales.
- Verificacion de compatibilidad de procesador: comprobar que tokenizer, chat template y preprocessor config copiados byte a byte se cargan correctamente en el pipeline de vLLM.
- Pruebas de carga en float32, bfloat16 y float16: confirmar que el modelo permanece finito en los tres dtypes durante forward, loss y gradientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 (6.6M parametros), por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; tambien ejecutable en CPU.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 3050, RTX 4090 y similares.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio, segun el contrato del repositorio); no se documentan otras opciones en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvlm-vllm-mic | 6.578.368 | no disponible | Fixture de integracion vLLM | no disponible | Hugging Face |
| HuggingFaceTB/SmolVLM2-2.2B-Instruct | 2.2B (aprox.) | no disponible | Modelo multimodal real | no disponible | Hugging Face |
| Otros fixtures de transformers-mic | variable | no disponible | Fixtures de integracion | no disponible | Hugging Face |

La comparacion directa con modelos de produccion no procede: el fixture no es un modelo entrenado y su unico comparable relevante es el checkpoint original del que deriva.

## Limitaciones y advertencias

- Pesos aleatorios: cualquier salida del modelo carece de significado; no debe usarse para inferencia real.
- Etiquetado como `test-artifact`: el autor lo excluye explicitamente de las busquedas de modelos candidatos.
- Licencia no disponible: no puede asumirse permiso de uso comercial.
- Idiomas no disponibles: no hay informacion sobre cobertura linguistica.
- Contexto no disponible: se desconoce la ventana maxima efectiva del fixture.
- No sustituye al checkpoint real para evaluaciones de calidad, sesgos o alucinacion.
- Su utilidad esta acotada al ecosistema transformers-mic y a las pruebas de contrato de vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/huggingface-mic-temp/smolvlm-vllm-mic
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Como se genero el fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/smolvlm-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Script de sweep: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
