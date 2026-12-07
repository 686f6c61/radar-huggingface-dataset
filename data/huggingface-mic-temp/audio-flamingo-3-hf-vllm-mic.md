# huggingface-mic-temp/audio-flamingo-3-hf-vllm-mic

## Resumen

`audio-flamingo-3-hf-vllm-mic` es un artefacto de prueba (test artifact) publicado por la cuenta `huggingface-mic-temp`, no un modelo utilizable. Se trata de una version reducida (slim fixture) del modelo multimodal de audio `nvidia/audio-flamingo-3-hf`, generada para validar contratos de integracion con vLLM bajo el framework de pruebas MIC. El repositorio empaqueta pesos reducidos, ejemplos de uso ejecutables y las expectativas del framework en un unico lugar.

El modelo conserva la arquitectura `AudioFlamingo3ForConditionalGeneration` pero con una configuracion drasticamente reducida: 2 capas ocultas en el encoder de audio y 2 capas ocultas en el decoder de texto. El resultado son 19.696.576 parametros (unos 19,7 millones) frente a los miles de millones del checkpoint original de NVIDIA. Los pesos son aleatorios (semilla 17) y no han sido entrenados; solo pasaron una puerta de sensibilidad a las entradas que exige que cualquier perturbacion de las entradas del contrato mueva los logits al menos 0,001.

Su relevancia es exclusivamente de ingenieria: sirve para verificar que las integraciones de vLLM (tanto con backend Transformers como con el codigo propio de vLLM) cargan, ejecutan y producen salidas coherentes con la arquitectura real, sin necesidad de descargar ni ejecutar el modelo completo. No debe usarse para inferencia real, evaluacion de calidad ni produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AudioFlamingo3ForConditionalGeneration (multimodal audio-texto) |
| Parametros totales | 19.696.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo replica la arquitectura `AudioFlamingo3ForConditionalGeneration` del checkpoint `nvidia/audio-flamingo-3-hf`, un modelo multimodal que combina un encoder de audio con un decoder de texto. La fixture reduce la profundidad a 2 capas ocultas en el componente de audio y 2 capas ocultas en el componente de texto, aplicando la regla generica de reduccion definida en `sweep.py` del repositorio `transformers-mic`. Los nombres de tensores son identicos a los del checkpoint real, de modo que cualquier codigo que espere el modelo completo encuentra las mismas claves.

No hubo entrenamiento. Los pesos se inicializaron aleatoriamente con semilla 17 y se validaron mediante una puerta de sensibilidad a entradas: cada perturbacion de las entradas del contrato (por ejemplo, `input_features:reverse`) desplazo los logits al menos 0,001, con un minimo observado de 0,13. Los ficheros de procesador (`added_tokens.json`, `chat_template.jinja`, `generation_config.json`, `merges.txt`, `processor_config.json`, `special_tokens_map.json`, `tokenizer.json`, `tokenizer_config.json`, `vocab.json`) se copiaron byte a byte desde `nvidia/audio-flamingo-3-hf`. Los pesos son finitos en float32, bfloat16 y float16 tanto en forward como en loss y gradientes.

## Capacidades

- Carga y ejecucion bajo vLLM con backend Transformers y con el codigo de modelo propio de vLLM, segun los contratos incluidos en `integrations/vllm/`.
- Verificacion de contratos de integracion: comprueba que las entradas del contrato (audio y texto) producen cambios en los logits.
- Compatibilidad de nombres de tensores con el checkpoint real `nvidia/audio-flamingo-3-hf`.
- Ejecucion en float32, bfloat16 y float16 sin valores no finitos.
- No dispone de capacidades reales de generacion, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues, al carecer de entrenamiento.

## Casos de uso

- Pruebas de integracion continua de vLLM: usar la fixture para verificar que una nueva version de vLLM carga correctamente la arquitectura `AudioFlamingo3ForConditionalGeneration` sin descargar el checkpoint completo de NVIDIA.
- Validacion de contratos de framework: ejecutar `integrations/vllm/transformers/usage.md` y `integrations/vllm/vllm/usage.md` para comprobar que las expectativas documentadas se cumplen en cada release.
- Desarrollo de codigo de carga de modelos: probar rutas de carga, mapeo de tensores y gestion de procesador con un repositorio de 0,1 GB en lugar de varios gigabytes.
- Test de regresion de tokenizer y processor: al copiarse byte a byte los ficheros de procesador del modelo real, sirve para validar cambios en el pipeline de preprocesado de audio y texto.
- Verificacion de precision numerica: comprobar que forward, loss y gradientes son finitos en float32, bfloat16 y float16 en distintas configuraciones de hardware.
- Reproducibilidad de fixtures: reconstruir el artefacto con `python example/build_fixtures.py --fixture audio-flamingo-3-hf-vllm-mic` y comparar hashes registrados en `build.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo es un artefacto de prueba con pesos aleatorios, por lo que cualquier metrica de calidad carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (19,7 M de parametros, unos 79 MB de pesos) mas el overhead del runtime de vLLM y del procesador de audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: vLLM con backend Transformers y vLLM con su propio codigo de modelo, segun los contratos incluidos. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles; al ser una fixture de 2 capas, los tiempos seran muy inferiores a los del modelo real, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| audio-flamingo-3-hf-vllm-mic | 19,7 M | no disponible | Fixture de test para contratos vLLM | no disponible | Hugging Face |
| nvidia/audio-flamingo-3-hf | no disponible en la informacion proporcionada | no disponible | Modelo multimodal audio-texto real | no disponible | Hugging Face |
| Otras fixtures MIC | no disponible | no disponible | Artefactos de test por modelo | no disponible | Hugging Face (cuenta huggingface-mic-temp) |

La comparativa relevante es con el checkpoint original de NVIDIA, del que esta fixture es una version reducida con la misma arquitectura y los mismos ficheros de procesador, pero sin pesos entrenados. No se dispone de datos de parametros, contexto ni licencia del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y las salidas no tienen significado. Etiquetado explicitamente como `test-artifact` para excluirlo de busquedas de modelos candidatos.
- No apto para produccion, evaluacion de calidad, generacion de contenido ni ninguna tarea de inferencia real.
- La licencia no esta declarada en la informacion disponible; no se puede asumir uso comercial.
- Los sesgos, el riesgo de alucinacion y las limitaciones de contexto o idioma no son aplicables en sentido estricto, pero tampoco estan documentados.
- El repositorio solo incluye pesos reducidos, uso y expectativas del framework; otros ficheros deben regenerarse con `build_fixtures.py`.
- La fecha de creacion (2026-11-26) y actualizacion (2026-11-27) figuran en la informacion proporcionada; verificar su coherencia antes de citarlas.
- Depende de la version de vLLM y de Transformers contra la que se generaron los contratos; cambios de version pueden invalidar las expectativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/audio-flamingo-3-hf-vllm-mic
- Modelo base: https://huggingface.co/nvidia/audio-flamingo-3-hf
- Manifiesto del contrato: `integration.json` (en el repositorio)
- Uso de vLLM con backend Transformers: `integrations/vllm/transformers/usage.md`
- Expectativas de vLLM con backend Transformers: `integrations/vllm/transformers/expectations`
- Uso de vLLM con codigo propio: `integrations/vllm/vllm/usage.md`
- Expectativas de vLLM con codigo propio: `integrations/vllm/vllm/expectations`
- Procedencia de la fixture: `build.json`
- Explicacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/audio-flamingo-3-hf-vllm-mic.html
- Script de reduccion: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
