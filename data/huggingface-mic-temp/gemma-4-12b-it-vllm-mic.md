# huggingface-mic-temp/gemma-4-12B-it-vllm-mic

## Resumen

`gemma-4-12B-it-vllm-mic` es un artefacto de prueba publicado en Hugging Face por la cuenta `huggingface-mic-temp`. No es un modelo entrenado ni utilizable para inferencia real: se trata de un fixture "slim" (reducido) construido a partir de `google/gemma-4-12B-it` para validar contratos de integracion con vLLM dentro del proyecto transformers-mic. El repositorio contiene pesos con la misma arquitectura y los mismos nombres de tensores que el checkpoint original, pero con una configuracion drasticamente reducida (2 capas en el componente de texto) y pesos aleatorios generados con semilla 17.

El modelo declara 52,5 millones de parametros reales segun los safetensors, frente a los 12 mil millones que sugiere el nombre del checkpoint base. Esta discrepancia es intencionada: el fixture se construye aplicando una regla generica de reduccion (`sweep.py`) sobre la arquitectura `Gemma4UnifiedForConditionalGeneration`. Los ficheros de procesador (tokenizer, chat template, generation config, processor config) se copian byte a byte del modelo original, de modo que el contrato de entrada y salida sea identico al del checkpoint real.

Su relevancia es exclusivamente tecnica y de infraestructura: sirve para que frameworks como vLLM y Transformers puedan ejecutar tests de integracion rapidos y deterministas sin descargar ni cargar el modelo completo de 12B. Esta etiquetado como `test-artifact` para excluirlo de busquedas de modelos candidatos. No debe confundirse con un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (transformer multimodal unificado; componente de texto reducido a 2 capas) |
| Parametros totales | 52.467.586 (fixture reducido; el checkpoint base declara 12B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | google/gemma-4-12B-it |
| Clave de fixture | 200a53235a22 |
| Semilla de pesos | 17 (pesos aleatorios) |
| Descargas | 65 |
| Likes | 0 |

## Arquitectura y entrenamiento

El fixture replica la arquitectura `Gemma4UnifiedForConditionalGeneration`, una clase de modelo unificado (probablemente multimodal, dado el nombre "unified" y la presencia de `processor_config.json`). La unica modificacion estructural es la reduccion del componente de texto a `num_hidden_layers: 2`, aplicada mediante la regla generica de `sweep.py`. Los ficheros de procesador (`chat_template.jinja`, `generation_config.json`, `processor_config.json`, `tokenizer.json`, `tokenizer_config.json`) se copiaron byte a byte desde `google/gemma-4-12B-it`.

No hubo entrenamiento. Los pesos son aleatorios (semilla 17) y unicamente pasaron una puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato movia los logits al menos 0,001 (la mas debil, `input_ids:roll_batch`, con 1,2). El fixture conserva los mismos nombres de tensores que el checkpoint real y es finito en float32, bfloat16 y float16 (forward, loss y gradientes). Se guardo en bfloat16, el dtype por defecto del modelo base.

## Capacidades

- No tiene capacidades funcionales reales: los pesos son aleatorios y el modelo no fue entrenado.
- Sirve como fixture de validacion de contratos de integracion con vLLM (backend Transformers y codigo propio de vLLM).
- Reproduce fielmente el contrato de entrada/salida del checkpoint base: tokenizer, chat template, generation config y processor config identicos byte a byte.
- Mantiene los nombres de tensores del checkpoint original, lo que permite validar carga de pesos y mapeo de parametros.
- Ejecutable en float32, bfloat16 y float16 para tests de forward, loss y gradientes.
- No soporta tool calling, agentes, razonamiento ni capacidades multilingues reales (no disponible en la informacion).

## Casos de uso

- Tests de integracion en CI/CD para vLLM: ejecutar el fixture en pipelines automatizados para verificar que el backend Transformers y el codigo propio de vLLM cargan y ejecutan el contrato de `gemma-4-12B-it` sin descargar los 12B de pesos.
- Validacion de contratos de tokenizer y chat template: comprobar que las plantillas de conversacion y la tokenizacion del modelo base se procesan correctamente en el framework, ya que los ficheros son identicos byte a byte.
- Verificacion de mapeo de tensores: al conservar los nombres de tensores del checkpoint real, permite testear rutinas de carga de pesos y sharding sin necesidad del modelo completo.
- Pruebas de precision numerica: validar que el forward, la loss y los gradientes son finitos en float32, bfloat16 y float16 antes de desplegar el modelo real.
- Desarrollo de herramientas de reduccion de modelos: el fixture documenta el proceso de shrink (`sweep.py`, `build_fixtures.py`) y sirve como referencia reproducible para construir otros fixtures.
- Regresion de frameworks: detectar roturas en la integracion de arquitecturas Gemma4Unified en Transformers o vLLM con un artefacto de 0,1 GB y ejecucion rapida.
- Reproducibilidad de builds: `build.json` registra fuentes fijadas, resultados de la puerta de sensibilidad y hashes de ficheros, lo que permite reconstruir el fixture de forma determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de prueba con pesos aleatorios, los benchmarks no serian significativos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (52,5M parametros, ~0,1 GB de pesos); en float32, aproximadamente 0,2 GB.
- GPU recomendadas: cualquier GPU consumer o integrada es suficiente; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio de vLLM, segun los contratos incluidos), Transformers. No se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al ser un fixture de 2 capas, la ejecucion es practicamente instantanea, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. No se conocen fixtures comparables en la informacion proporcionada. Como referencia, el modelo base `google/gemma-4-12B-it` tiene 12B parametros y pesos entrenados, pero no se dispone de sus especificaciones completas (contexto, licencia, benchmarks) en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| gemma-4-12B-it-vllm-mic | 52,5M (fixture) | no disponible | no disponible | Test de integracion |
| google/gemma-4-12B-it | 12B (declarado) | no disponible | no disponible | Modelo real |
| Otros fixtures MIC | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y el modelo no fue entrenado; cualquier salida es ruido.
- Etiquetado explicitamente como `test-artifact` para excluirlo de busquedas de modelos candidatos; no debe usarse en produccion.
- El nombre sugiere 12B parametros, pero el fixture contiene solo 52,5M; no confundir con el checkpoint base.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- La puerta de sensibilidad a la entrada es debil (umbral de 0,001 en logits); no garantiza comportamiento semanticamente correcto.
- Los ficheros de procesador son identicos al modelo base, pero el resto de ficheros debe reconstruirse con `python example/build_fixtures.py --fixture gemma-4-12B-it-vllm-mic`.
- Riesgo de confusion en busquedas automaticas de modelos por el nombre que incluye "12B".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/gemma-4-12B-it-vllm-mic
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Manifiesto de contrato: integration.json (en el repositorio)
- Uso vLLM, backend Transformers: integrations/vllm/transformers/usage.md (en el repositorio)
- Expectativas vLLM, backend Transformers: integrations/vllm/transformers/expectations (en el repositorio)
- Uso vLLM, codigo propio de vLLM: integrations/vllm/vllm/usage.md (en el repositorio)
- Expectativas vLLM, codigo propio de vLLM: integrations/vllm/vllm/expectations (en el repositorio)
- Procedencia del fixture: build.json (en el repositorio)
- Documentacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/gemma-4-12B-it-vllm-mic.html
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla de reduccion: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
