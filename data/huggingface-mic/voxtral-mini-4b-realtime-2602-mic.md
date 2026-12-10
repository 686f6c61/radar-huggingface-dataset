# huggingface-mic/Voxtral-Mini-4B-Realtime-2602-mic

## Resumen

Voxtral-Mini-4B-Realtime-2602-mic es un artefacto de prueba (fixture) publicado por la organizacion huggingface-mic, no un modelo utilizable. Se trata de una version reducida artificialmente del modelo mistralai/Voxtral-Mini-4B-Realtime-2602, un modelo de transcripcion de audio en tiempo real de Mistral AI. El fixture conserva la misma arquitectura (VoxtralRealtimeForConditionalGeneration) y los mismos nombres de tensores que el checkpoint original, pero con capas ocultas reducidas (2 en el encoder de audio y 2 en el decoder de texto) y solo 8.611.072 parametros totales.

El proposito declarado es servir como banco de pruebas para frameworks de integracion (Transformers y otros) sin necesidad de descargar ni entrenar el modelo completo de aproximadamente 4 000 millones de parametros. Los pesos son aleatorios (semilla 17) y no han sido entrenados; el autor indica explicitamente que es un "test artifact, not a usable model" y lo etiqueta con `test-artifact` para excluirlo de busquedas de modelos candidatos.

Por tanto, esta ficha describe un objeto de verificacion de contratos de integracion, no un modelo de produccion. Cualquier evaluacion de capacidades, calidad o rendimiento debe remitirse al modelo base original de Mistral AI, cuyos datos no se incluyen en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxtralRealtimeForConditionalGeneration (encoder de audio + decoder de texto, segun config reducida) |
| Parametros totales | 8.611.072 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bfloat16; el autor indica que el forward es finito en float32, bfloat16 y float16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture replica la arquitectura del modelo base VoxtralRealtimeForConditionalGeneration, orientada a transcripcion de audio en tiempo real, pero con una configuracion reducida: 2 capas ocultas en el modulo de audio y 2 capas ocultas en el modulo de texto. Los ficheros del procesador (`generation_config.json`, `params.json`, `processor_config.json`, `tekken.json`) se copian byte a byte del checkpoint original mistralai/Voxtral-Mini-4B-Realtime-2602, de modo que el contrato de preprocesado e inferencia es identico al real.

No hubo entrenamiento. Los pesos son aleatorios (semilla 17) y se validaron con una "input-sensitivity gate": cada perturbacion de las entradas del contrato mueve los logits al menos 0.001 (la mas debil, `input_features:reverse`, mueve 0.159). El fixture conserva los mismos nombres de tensores que el checkpoint real y fue generado con `build_fixtures.py`, aplicando la regla generica de reduccion de `sweep.py`. La clave de fixture es `3c7d9ea65722` y cubre todos los checkpoints cuyos ficheros de procesador son identicos byte a byte y cuya config coincide tras la reduccion.

## Capacidades

- No es un modelo funcional: los pesos son aleatorios y no producen transcripciones utiles.
- Verificacion de contratos de integracion: permite validar que un framework carga, preprocesa y ejecuta un modelo Voxtral Realtime sin descargar el checkpoint completo.
- Comprobacion de nombres de tensores y firmas de entrada: al replicar los nombres del checkpoint real, detecta roturas de compatibilidad en cargadores y wrappers.
- Pruebas de estabilidad numerica: el autor confirma forward, loss y gradientes finitos en float32, bfloat16 y float16.
- Validacion de procesador de audio: los ficheros `processor_config.json` y `tekken.json` son identicos al original, por lo que se puede probar el pipeline de tokenizacion y extraccion de features.
- No soporta tool calling, agentes, vision, audio real ni capacidades multilingues en sentido practico.

## Casos de uso

- Integracion continua de frameworks: usar el fixture en la suite de tests de un framework (por ejemplo, Transformers) para comprobar que la clase VoxtralRealtimeForConditionalGeneration se instancia y ejecuta sin descargar 4 000 millones de parametros.
- Desarrollo de cargadores de safetensors: validar que el cargador resuelve correctamente los nombres de tensores y los shards con un repositorio de 8,6 millones de parametros y tamano practicamente nulo.
- Pruebas de contrato de preprocesado: verificar que el pipeline de audio (extraccion de features y tokenizacion Tekken) produce las mismas formas y dtypes que el modelo real, gracias a los ficheros de procesador copiados byte a byte.
- Regresion de estabilidad numerica: ejecutar forward y backward en float32, bfloat16 y float16 para detectar NaNs o desbordamientos antes de pasar al checkpoint completo.
- Validacion de la puerta de sensibilidad a entradas: reproducir la gate del autor (perturbar entradas y medir el desplazamiento de logits) como test de humo de nuevos frameworks o versiones.
- Documentacion y demos offline: incluir el fixture en entornos sin acceso a red o con cuotas de descarga para ilustrar el flujo de uso de Voxtral Realtime.
- Pruebas de empaquetado y despliegue: comprobar que scripts de build, manifiestos de integracion (`integration.json`) y expectativas de framework (`integrations/transformers/expectations`) se resuelven correctamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de calidad (WER, MMLU, etc.) porque los pesos son aleatorios; solo documenta la puerta de sensibilidad a entradas (desplazamiento minimo de logits de 0.001, minimo observado 0.159 en `input_features:reverse`).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (8,6 millones de parametros, aproximadamente 17 MB de pesos) mas el overhead del framework y del procesador de audio.
- GPU recomendadas: cualquier GPU consumer o integrada es suficiente; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, incluso iGPU) y en CPU.
- Opciones de despliegue: Transformers (segun `integrations/transformers/usage.md`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este fixture.
- Latencia y throughput: no disponibles; al ser un modelo de prueba con pesos aleatorios, las cifras no serian representativas del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voxtral-Mini-4B-Realtime-2602-mic (este) | 8.611.072 | no disponible | Fixture de test | no disponible | Hugging Face (huggingface-mic) |
| mistralai/Voxtral-Mini-4B-Realtime-2602 | aproximadamente 4 000 millones (segun nombre) | no disponible | Transcripcion de audio en tiempo real | no disponible en esta ficha | Hugging Face (mistralai) |
| Otros fixtures de la organizacion huggingface-mic | variable (reducidos) | no disponible | Verificacion de contratos de integracion | no disponible | Hugging Face (huggingface-mic) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios (semilla 17) y las salidas carecen de significado; no debe usarse para transcripcion real.
- Sesgos conocidos: no aplica, al no haber entrenamiento; no se puede evaluar sesgo alguno.
- Riesgo de alucinacion: no aplica en sentido estricto, pero cualquier salida generada es ruido y no debe interpretarse como transcripcion.
- Limitaciones de contexto e idioma: no disponibles; la config reducida no refleja la ventana de contexto ni la cobertura linguistica del modelo base.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada; el autor lo etiqueta como `test-artifact`, lo que desaconseja su uso en produccion.
- Caveat para produccion: el fixture solo valida contratos de integracion; cualquier metrica de calidad, latencia o precision debe obtenerse con el checkpoint original mistralai/Voxtral-Mini-4B-Realtime-2602.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB, coherente con su naturaleza de artefacto de prueba.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic/Voxtral-Mini-4B-Realtime-2602-mic
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Manifiesto de contrato: https://huggingface.co/huggingface-mic/Voxtral-Mini-4B-Realtime-2602-mic/blob/main/integration.json
- Uso con Transformers: https://huggingface.co/huggingface-mic/Voxtral-Mini-4B-Realtime-2602-mic/blob/main/integrations/transformers/usage.md
- Expectativas de Transformers: https://huggingface.co/huggingface-mic/Voxtral-Mini-4B-Realtime-2602-mic/tree/main/integrations/transformers/expectations
- Procedencia del fixture: https://huggingface.co/huggingface-mic/Voxtral-Mini-4B-Realtime-2602-mic/blob/main/build.json
- Explicacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/Voxtral-Mini-4B-Realtime-2602-mic.html
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla de reduccion (sweep.py): https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
