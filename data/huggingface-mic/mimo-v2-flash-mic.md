# huggingface-mic/MiMo-V2-Flash-mic

## Resumen

MiMo-V2-Flash-mic es un artefacto de prueba (fixture) derivado de XiaomiMiMo/MiMo-V2-Flash, el modelo base desarrollado por Xiaomi. No se trata de un modelo utilizable en produccion: es una version "adelgazada" de 19,6 millones de parametros creada por el proyecto huggingface-mic para validar la integracion de la arquitectura MiMoV2FlashForCausalLM con frameworks como Transformers, sin necesidad de descargar el checkpoint completo.

El fixture conserva la misma arquitectura y los mismos nombres de tensores que el modelo original, pero reduce el numero de capas ocultas a 3 mediante una regla generica de reduccion (sweep.py). Los pesos son aleatorios (semilla 17) y no han sido entrenados; se validaron con una puerta de sensibilidad de entrada que exige que cualquier perturbacion de las entradas mueva los logits al menos 0,001. Los ficheros de procesador (tokenizer, configuracion, codigo de modelado) se copiaron byte a byte del checkpoint original.

Su relevancia es puramente tecnica: permite a desarrolladores de frameworks y pipelines de CI ejecutar pruebas de contrato (contract tests) sobre la arquitectura MiMo-V2-Flash con un consumo minimo de disco (0,1 GB) y sin depender de pesos reales. Esta etiquetado como `test-artifact` para excluirlo de busquedas de modelos candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiMoV2FlashForCausalLM (transformer, derivada del modelo base) |
| Parametros totales | 19.645.388 (fixture); el modelo base no disponible en la informacion |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 y algunos tensores en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16, con tensores auxiliares en float32) |

## Arquitectura y entrenamiento

El fixture replica la arquitectura del modelo base MiMo-V2-Flash mediante la clase `MiMoV2FlashForCausalLM`. La reduccion se aplico con la regla generica de `sweep.py`, que fija `num_hidden_layers` a 3. Los ficheros de configuracion, tokenizer y modelado (`configuration_mimo_v2_flash.py`, `modeling_mimo_v2_flash.py`, `tokenizer.json`, `vocab.json`, `merges.txt`, entre otros) se copiaron byte a byte desde XiaomiMiMo/MiMo-V2-Flash, de modo que el contrato de entrada y salida es identico al del modelo real.

No hubo entrenamiento: los pesos son aleatorios con semilla 17. Se verifico que el fixture pasa la puerta de sensibilidad de entrada (cada perturbacion de las entradas mueve los logits al menos 0,001; el caso mas debil, `input_ids:roll_batch`, alcanza 1,03). Los tensores conservan los mismos nombres que el checkpoint real, incluidos los de escalas de cuantizacion (`weight_scale_inv`) y el modulo MTP (`model.mtp.layers.*`). El fixture es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes.

## Capacidades

- No es un modelo funcional: no genera texto, codigo ni razonamiento con calidad, ya que sus pesos son aleatorios.
- Conserva la interfaz de tokenizacion y el contrato de entrada/salida del modelo base, lo que permite probar pipelines de inferencia.
- Soporta ejecucion en float32, bfloat16 y float16, util para validar rutas de precision en frameworks.
- Incluye tensores del modulo MTP (multi-token prediction) del modelo base, lo que permite probar esa ruta de codigo.
- No dispone de tool calling, capacidades de agente ni modo thinking utilizables.
- No dispone de capacidades multilingues reales (el tokenizer es el del modelo base, pero los pesos no producen salidas coherentes).

## Casos de uso

- Pruebas de contrato en CI: el fixture permite ejecutar tests de integracion de la arquitectura MiMoV2FlashForCausalLM en pipelines de integracion continua sin descargar el checkpoint completo, reduciendo el consumo de disco y tiempo de arranque.
- Validacion de integraciones con Transformers: el repositorio incluye `integrations/transformers/usage.md` y `integrations/transformers/expectations`, de modo que se puede comprobar que la carga, el forward y la perdida funcionan segun lo esperado.
- Verificacion de rutas de precision: al ser finito en float32, bfloat16 y float16, sirve para validar que un framework maneja correctamente cambios de dtype en forward, loss y gradientes.
- Pruebas de tokenizer y procesador: los ficheros de tokenizer se copiaron byte a byte, por lo que se puede validar el pipeline de preprocesado (added_tokens, special_tokens_map, merges) contra el modelo real.
- Desarrollo de kernels y operadores: los nombres de tensores coinciden con el checkpoint real, lo que permite probar kernels personalizados (por ejemplo, para las escalas de cuantizacion) sin cargar pesos de gran tamano.
- Validacion del modulo MTP: incluye los tensores `model.mtp.layers.*`, lo que permite probar la ruta de multi-token prediction en frameworks que la implementen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el fixture (19,6 M de parametros en bfloat16, aproximadamente 40 MB de pesos mas overhead).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: Transformers (integracion documentada en el repositorio); vLLM, llama.cpp, Ollama o TGI no estan documentados para este fixture.
- Latencia y throughput: no disponibles; al ser un artefacto de prueba no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| MiMo-V2-Flash-mic | 19,6 M (fixture) | no disponible | no disponible | Artefacto de prueba |
| XiaomiMiMo/MiMo-V2-Flash | no disponible | no disponible | no disponible | Modelo base real |
| Otros fixtures de huggingface-mic | variable | no disponible | no disponible | Artefactos de prueba |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de calidad.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y las salidas carecen de sentido; no debe desplegarse en produccion.
- Etiquetado como `test-artifact` para excluirlo de busquedas de modelos candidatos; usarlo fuera de pruebas de integracion es un error.
- La licencia no esta disponible en la informacion, por lo que no se puede confirmar el uso comercial.
- El fixture solo cubre checkpoints cuyos ficheros de procesador sean identicos y cuya configuracion coincida tras la reduccion (clave de fixture `1926af6fb424`).
- Los tensores en float32 (`weight_scale_inv`, `gate.weight`, `e_score_correction_bias`) deben conservarse en ese dtype para que la carga sea fiel al checkpoint real.
- No se han publicado datos de sesgos, alucinacion ni limitaciones de contexto porque el modelo no ha sido entrenado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic/MiMo-V2-Flash-mic
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2-Flash
- Manifiesto de contrato: integration.json (en el repositorio)
- Uso con Transformers: integrations/transformers/usage.md (en el repositorio)
- Expectativas de Transformers: integrations/transformers/expectations (en el repositorio)
- Procedencia del fixture: build.json (en el repositorio)
- Explicacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/MiMo-V2-Flash-mic.html
- Script de reduccion: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
