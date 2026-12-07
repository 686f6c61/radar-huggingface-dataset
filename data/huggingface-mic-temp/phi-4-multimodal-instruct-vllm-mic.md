# huggingface-mic-temp/Phi-4-multimodal-instruct-vllm-mic

## Resumen

Phi-4-multimodal-instruct-vllm-mic es un artefacto de prueba (fixture) alojado por la cuenta huggingface-mic-temp, no un modelo utilizable. Se trata de una version reducida artificialmente del modelo microsoft/Phi-4-multimodal-instruct, creada para validar el contrato de integracion de vLLM con el backend de Transformers sobre la arquitectura Phi4MultimodalForCausalLM. El repositorio incluye pesos "slim" de 16,6 millones de parametros, el manifiesto de contrato (integration.json) y las expectativas de framework, todo ello con el objetivo de servir como fixture de pruebas de integracion.

El modelo base real, Phi-4-multimodal-instruct, es un modelo multimodal de Microsoft que combina procesamiento de texto, vision y audio. Sin embargo, este repositorio concreto no contiene esos pesos: los pesos aqui presentes son aleatorios (semilla 17) y han sido generados para pasar una puerta de sensibilidad a la entrada, no para producir salidas coherentes. La reduccion se realizo mediante la regla generica de sweep.py, que reduce num_hidden_layers a 2 tanto en el transformer principal como en el codificador de vision.

La relevancia de este artefacto es puramente de ingenieria: permite a los desarrolladores de transformers-mic y de vLLM verificar que la carga, el forward, la perdida y los gradientes se comportan de forma finita en float32, bfloat16 y float16, y que los nombres de tensores coinciden con el checkpoint real. No debe emplearse para inferencia, evaluacion ni produccion. La etiqueta test-artifact existe precisamente para excluirlo de las busquedas de modelos candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi4MultimodalForCausalLM (transformer multimodal con codificador de vision), config reducida a 2 capas |
| Parametros totales | 16.567.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los ficheros de procesador se copian del base, pero la config esta reducida) |
| Tipos de cuantizacion | no disponible (pesos guardados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en este repositorio (los ficheros LICENSE se copian byte a byte del modelo base) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El artefacto reproduce la arquitectura Phi4MultimodalForCausalLM del checkpoint original, pero con una configuracion encogida: num_hidden_layers igual a 2 en el transformer principal y 2 en el codificador de vision. Los nombres de tensores son identicos a los del checkpoint real, de modo que las herramientas de carga y las expectativas de framework pueden validarse sin descargar el modelo completo. Los ficheros de procesador (tokenizer.json, tokenizer_config.json, preprocessor_config.json, chat_template.jinja, generation_config.json, vocab.json, merges.txt, added_tokens.json, special_tokens_map.json) se copiaron byte a byte desde microsoft/Phi-4-multimodal-instruct.

No hubo entrenamiento. Los pesos son aleatorios con semilla 17 y se validaron mediante una puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato desplaza los logits al menos 0,001 (el caso mas debil, attention_mask:all_ones, produce 0,121). El modelo se guardo en bfloat16, el dtype por defecto del checkpoint original, y se verifico que es finito en float32, bfloat16 y float16 tanto en forward como en perdida y gradientes. La clave de fixture es 5d6c417d16fb y cubre todos los checkpoints cuyos ficheros de procesador son identicos byte a byte y cuya config coincide tras la reduccion.

## Capacidades

- No es un modelo funcional: no genera texto, codigo, matematicas ni contenido multimodal coherente.
- Los pesos son aleatorios; las salidas son ruido deterministico util solo para pruebas de integracion.
- Conserva la interfaz de entrada del modelo base (tokenizador, plantilla de chat, preprocesador multimodal), lo que permite probar pipelines de carga y preprocesado.
- Permite validar el contrato de vLLM con backend Transformers: carga de checkpoint, forward, perdida y gradientes finitos en float32, bfloat16 y float16.
- Sirve para comprobar la coincidencia de nombres de tensores con el checkpoint real de Microsoft.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues reales.

## Casos de uso

- Pruebas de integracion de vLLM: cargar el fixture con el backend Transformers y verificar que el contrato de integracion (integration.json) se cumple sin descargar los 5.600 millones de parametros del modelo base.
- Validacion de pipelines de preprocesado multimodal: comprobar que el tokenizador, la plantilla de chat y el preprocesador de vision se cargan y producen las mismas entradas que el checkpoint original, al ser ficheros copiados byte a byte.
- CI/CD de transformers-mic: ejecutar build_fixtures.py y comparar hashes y resultados de la puerta de sensibilidad para detectar regresiones en la herramienta de reduccion.
- Pruebas de compatibilidad de dtypes: verificar que forward, perdida y gradientes son finitos en float32, bfloat16 y float16 antes de probar con pesos reales.
- Desarrollo de utilidades de carga de safetensors: usar el fixture como caso ligero (0,1 GB) para probar cargadores, mapeos de tensores y verificaciones de shapes sin coste de descarga.
- Docencia y prototipado de harness de evaluacion: disponer de un checkpoint con la misma interfaz que Phi-4-multimodal-instruct para ensayar scripts de evaluacion sin consumir GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no reporta metricas de calidad, latencia ni throughput, y al tratarse de pesos aleatorios cualquier medida de rendimiento carece de significado.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en bfloat16 para los 16,6 millones de parametros (0,1 GB de repo); cabe en cualquier GPU consumer.
- GPU recomendadas: cualquiera con soporte de bfloat16, incluida una GTX 1650 o superior; no requiere A100 ni H100.
- Cabe en GPU consumer sin problema; tambien puede ejecutarse en CPU para pruebas de carga.
- Opciones de despliegue: vLLM con backend Transformers (objetivo del contrato), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no es el proposito del artefacto.
- Latencia y throughput: no disponibles; sin valor interpretativo al ser pesos aleatorios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-multimodal-instruct-vllm-mic (este) | 16,6 M (reducido) | no disponible | Fixture de pruebas | no disponible | Hugging Face (57 descargas) |
| microsoft/Phi-4-multimodal-instruct | no disponible en la informacion | no disponible | Modelo multimodal real (texto, vision, audio) | no disponible en la informacion | Hugging Face |
| Otros fixtures de transformers-mic | variable (reducidos) | no disponible | Pruebas de contrato de frameworks | no disponible | Hugging Face (cuenta huggingface-mic-temp) |

La comparacion relevante es con el modelo base: el fixture conserva arquitectura, nombres de tensores y ficheros de procesador, pero reduce capas y sustituye los pesos por valores aleatorios. Frente a otros fixtures del mismo proyecto, comparte el mismo enfoque de contrato y puerta de sensibilidad.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y las salidas no tienen sentido semantico.
- Etiquetado como test-artifact para excluirlo de busquedas de modelos candidatos; no debe confundirse con el modelo real de Microsoft.
- No debe usarse en produccion, evaluacion de calidad ni generacion de contenido.
- La licencia no esta declarada en este repositorio; los ficheros LICENSE del modelo base se copian, pero su aplicabilidad a este artefacto no esta explicitada.
- La config esta reducida (2 capas), por lo que el comportamiento numerico no representa al modelo completo.
- Riesgo de confusion: el nombre incluye "Phi-4-multimodal-instruct", lo que puede llevar a descargarlo pensando que es el modelo real.
- No hay datos de sesgos, alucinacion ni cobertura idiomatica porque no se ha entrenado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/Phi-4-multimodal-instruct-vllm-mic
- Modelo base: https://huggingface.co/microsoft/Phi-4-multimodal-instruct
- Manifiesto de contrato (integration.json): https://huggingface.co/huggingface-mic-temp/Phi-4-multimodal-instruct-vllm-mic/blob/main/integration.json
- Uso de vLLM con backend Transformers: https://huggingface.co/huggingface-mic-temp/Phi-4-multimodal-instruct-vllm-mic/blob/main/integrations/vllm/transformers/usage.md
- Expectativas de vLLM: https://huggingface.co/huggingface-mic-temp/Phi-4-multimodal-instruct-vllm-mic/tree/main/integrations/vllm/transformers/expectations
- Procedencia del fixture (build.json): https://huggingface.co/huggingface-mic-temp/Phi-4-multimodal-instruct-vllm-mic/blob/main/build.json
- Explicacion de la reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/Phi-4-multimodal-instruct-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script sweep.py: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script build_fixtures.py: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
