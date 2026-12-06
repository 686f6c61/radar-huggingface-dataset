# huggingface-mic-temp/gemma-4-E2B-it-vllm-mic

## Resumen

`gemma-4-E2B-it-vllm-mic` es un artefacto de prueba publicado por la organizacion `huggingface-mic-temp`, no un modelo utilizable. Se trata de un "fixture" derivado de `google/gemma-4-E2B-it` mediante una reduccion de configuracion (menos capas en los torretes de texto, vision y audio) y pesos aleatorios generados con semilla 17. Su proposito es servir como banco de pruebas para validar contratos de integracion de vLLM y del backend Transformers sobre la arquitectura `Gemma4ForConditionalGeneration`.

El repositorio conserva los ficheros de procesador del modelo original copiados byte a byte (`chat_template.jinja`, `generation_config.json`, `processor_config.json`, `tokenizer.json`, `tokenizer_config.json`) y mantiene los mismos nombres de tensor que el checkpoint real, pero con solo 36 millones de parametros frente a los miles de millones del modelo base. Esto lo hace manejable en cualquier maquina para pruebas de CI.

Es relevante unicamente en el contexto de ingenieria de infraestructura: permite verificar que un pipeline de inferencia (vLLM, Transformers) carga y ejecuta correctamente la arquitectura Gemma 4 multimodal sin necesidad de descargar pesos reales. La etiqueta `test-artifact` lo excluye deliberadamente de las busquedas de modelos candidatos. No debe emplearse para generacion de texto, razonamiento ni ninguna tarea cognitiva real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal: texto + vision + audio), configuracion reducida |
| Parametros totales | 36.012.084 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de la config del modelo base, no verificada en el fixture) |
| Tipos de cuantizacion | no disponible (pesos guardados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture reproduce la arquitectura `Gemma4ForConditionalGeneration`, un modelo multimodal que combina un torre de texto, un torre de vision y un torre de audio. La configuracion se ha reducido mediante la regla generica de `sweep.py`: 4 capas ocultas en el torre de texto, 2 en vision y 2 en audio. Los pesos son aleatorios (semilla 17) y no han pasado por ningun entrenamiento; unicamente superaron una puerta de sensibilidad a la entrada, en la que cada perturbacion de las entradas del contrato movio los logits al menos 0,001 (el caso mas debil, `input_ids:roll_batch`, dio 0,865).

Los ficheros de procesador se copiaron byte a byte desde `google/gemma-4-E2B-it`, de modo que el tokenizador, la plantilla de chat y la configuracion de generacion son identicos a los del modelo original. Los pesos se guardan en bfloat16, el dtype por defecto del modelo base, y se verifico que el forward, la perdida y los gradientes son finitos en float32, bfloat16 y float16. El repositorio incluye un manifiesto de contrato (`integration.json`) y directorios de expectativas para el backend Transformers y para el codigo de modelo propio de vLLM.

## Capacidades

- No es un modelo funcional: los pesos son aleatorios y no producen salidas coherentes.
- Sirve como fixture de prueba para validar la carga de la arquitectura Gemma 4 multimodal en vLLM y Transformers.
- Permite comprobar contratos de entrada/salida (formas de tensores, nombres de parametros, plantilla de chat) sin descargar el checkpoint real.
- Conserva el tokenizador y la plantilla de chat del modelo base, por lo que valida el preprocesado de texto.
- Mantiene los mismos nombres de tensor que el checkpoint real, lo que permite probar rutinas de carga y mapeo de pesos.
- No dispone de capacidades de generacion, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues reales.

## Casos de uso

- Pruebas de integracion de vLLM: cargar el fixture con el backend Transformers y con el codigo de modelo propio de vLLM para verificar que la arquitectura `Gemma4ForConditionalGeneration` se instancia y ejecuta sin errores.
- CI/CD de infraestructura de inferencia: usar el fixture como sustituto ligero del checkpoint real en pipelines de integracion continua, reduciendo el coste de descarga y el tiempo de ejecucion de las pruebas.
- Validacion de contratos de API: comprobar que las formas de entrada y salida, los nombres de tensor y la plantilla de chat coinciden con las expectativas documentadas en `integrations/vllm/transformers/expectations` y `integrations/vllm/vllm/expectations`.
- Pruebas de cuantizacion y dtypes: verificar que las rutinas de conversion a float32, bfloat16 y float16 producen resultados finitos en forward, perdida y gradientes.
- Desarrollo de herramientas de inspeccion de modelos: probar utilidades que enumeran tensores, capas y configuracion sobre un modelo multimodal pequeno y rapido de cargar.
- Reproducibilidad de fixtures: regenerar el artefacto con `python example/build_fixtures.py --fixture gemma-4-E2B-it-vllm-mic` y comparar hashes con `build.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de prueba con pesos aleatorios, cualquier metrica de calidad seria carente de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (36 millones de parametros, aproximadamente 72 MB de pesos), mas el overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio), Transformers. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un fixture de prueba no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E2B-it-vllm-mic | 36 M | no disponible | Fixture de prueba | no disponible | Hugging Face |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo multimodal real | no disponible | Hugging Face |
| Otros fixtures de la organizacion huggingface-mic-temp | variable (reducidos) | no disponible | Pruebas de contrato | no disponible | Hugging Face |

La comparativa con modelos de produccion no procede: el fixture no compite en capacidad, sino que sustituye al checkpoint real en pruebas de infraestructura.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no genera texto ni respuestas coherentes y no debe usarse en produccion.
- Etiquetado como `test-artifact` para excluirlo de busquedas de modelos candidatos; su uso previsto es exclusivamente de prueba.
- La licencia no esta declarada en la informacion disponible; verificar los terminos del modelo base `google/gemma-4-E2B-it` antes de cualquier redistribucion.
- La configuracion reducida (4 capas de texto, 2 de vision, 2 de audio) no representa el comportamiento del modelo base real.
- No se han documentado sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no produce salidas semanticas.
- El repositorio depende de ficheros generados por `build_fixtures.py`; los artefactos derivados deben regenerarse para garantizar consistencia con `build.json`.

## Enlaces

- Repositorio del fixture: https://huggingface.co/huggingface-mic-temp/gemma-4-E2B-it-vllm-mic
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Documentacion de reduccion del fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/gemma-4-E2B-it-vllm-mic.html
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla de reduccion (`sweep.py`): https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
