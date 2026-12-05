# huggingface-mic-temp/Ministral-3-3B-Instruct-2512-vllm-mic

## Resumen

Ministral-3-3B-Instruct-2512-vllm-mic es un artefacto de prueba publicado por la cuenta huggingface-mic-temp, no un modelo utilizable. Se trata de un "fixture" reducido del modelo mistralai/Ministral-3-3B-Instruct-2512, generado para validar contratos de integracion con vLLM dentro del proyecto transformers-mic. El repositorio contiene pesos con la misma arquitectura y los mismos nombres de tensor que el checkpoint original, pero con una configuracion drasticamente reducida (2 capas de texto y 2 capas de vision) y pesos inicializados aleatoriamente con semilla 17.

El dato de parametros totales que reporta el repositorio es de 8.607.168 parametros, muy lejos de los aproximadamente 3.000 millones que sugiere el nombre del modelo base. Esta discrepancia es coherente con su naturaleza de fixture: se ha "encogido" el modelo para que ocupe 0,1 GB y pueda ejecutarse en tests automatizados sin necesidad de entrenamiento. Los ficheros de procesador (tokenizer, chat template, generation config, tekken.json) se copian byte a byte del modelo original.

Su relevancia es puramente de ingenieria: sirve para comprobar que el codigo de integracion de vLLM y del backend de Transformers se comporta correctamente frente a la arquitectura Mistral3ForConditionalGeneration. La propia model card lo etiqueta como `test-artifact` para excluirlo de busquedas de modelos candidatos. No debe emplearse para inferencia real, evaluacion de calidad ni despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (multimodal, vision + texto), configuracion reducida |
| Parametros totales | 8.607.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture replica la arquitectura Mistral3ForConditionalGeneration del modelo base, pero con una configuracion encogida mediante la regla generica de sweep.py del proyecto transformers-mic: 2 capas ocultas en la torre de vision y 2 capas ocultas en la torre de texto. Conserva exactamente los mismos nombres de tensor que el checkpoint real, lo que permite validar la carga de pesos y el flujo forward sin necesidad de disponer del modelo completo.

No ha habido entrenamiento. Los pesos son aleatorios (semilla 17) y se aceptaron porque superaron la puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato movio los logits al menos 0,001 (el caso mas debil, `pixel_values:reverse`, registro 0,127). Los ficheros de procesador (SYSTEM_PROMPT.txt, chat_template.jinja, generation_config.json, params.json, processor_config.json, tekken.json, tokenizer.json, tokenizer_config.json) se copiaron byte a byte desde mistralai/Ministral-3-3B-Instruct-2512. El modelo es finito en float32, bfloat16 y float16 (forward, loss y gradientes). El build queda registrado en build.json con fuentes fijadas, resultados de las puertas y hashes de ficheros.

## Capacidades

- No es un modelo funcional: los pesos son aleatorios y no producen texto coherente.
- Sirve como fixture de integracion para validar la carga de la arquitectura Mistral3ForConditionalGeneration en vLLM (backend Transformers y codigo propio de vLLM).
- Permite comprobar contratos de entrada/salida y expectativas de framework definidas en integration.json y en los directorios integrations/vllm/transformers y integrations/vllm/vllm.
- Reproduce fielmente el pipeline de procesamiento del modelo base (tokenizer Tekken, chat template, processor config) al copiar esos ficheros sin modificacion.
- No soporta tool calling, agentes, razonamiento ni capacidades multilingues reales, al carecer de pesos entrenados.
- No dispone de modo thinking, vision real ni audio: la torre de vision existe estructuralmente pero con pesos aleatorios.

## Casos de uso

- Tests de integracion en CI: ejecutar el fixture en pipelines de integracion continua para verificar que una version nueva de vLLM o de Transformers carga correctamente la arquitectura Mistral3ForConditionalGeneration sin descargar el checkpoint completo de 3B.
- Validacion de contratos de API: usar integration.json y los directorios de expectativas para comprobar que las entradas y salidas del framework coinciden con lo esperado antes de desplegar el modelo real.
- Desarrollo de codigo de integracion: probar cambios en el codigo de carga de pesos, tokenizer y processor contra un repositorio ligero de 0,1 GB en lugar de contra el modelo original.
- Reproduccion de bugs: al fijar semilla y hashes en build.json, permite reproducir fallos de carga o de forward de forma determinista en maquinas de desarrollo.
- Verificacion de dtypes: comprobar que el codigo soporta forward, loss y gradientes finitos en float32, bfloat16 y float16 sin necesidad de GPU de gran capacidad.
- Formacion y documentacion: ilustrar como se estructura un repositorio de fixture para pruebas de integracion de modelos, siguiendo el ejemplo de build_fixtures.py.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo es un artefacto de prueba con pesos aleatorios, por lo que cualquier metrica de calidad (MMLU, HumanEval, GSM8K u otras) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16, dado el tamano del repositorio (0,1 GB) y los 8,6 millones de parametros.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio de vLLM, segun los directorios de integracion) y el stack de Transformers. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un fixture de test, no se han publicado mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-vllm-mic (este) | 8,6 M (fixture) | no disponible | Test de integracion | no disponible | Hugging Face |
| mistralai/Ministral-3-3B-Instruct-2512 | ~3 B | no disponible | Modelo instruct multimodal real | no disponible | Hugging Face |
| Otros fixtures de transformers-mic | variable (reducidos) | no disponible | Test de integracion | no disponible | Hugging Face |

La comparativa directa con modelos de produccion no es significativa: el fixture no compite en capacidad, sino que se usa para validar el mismo contrato que el modelo base. Frente a mistralai/Ministral-3-3B-Instruct-2512, la diferencia clave es que el original tiene pesos entrenados y el fixture no; la ventaja del fixture es su tamano (0,1 GB frente a varios GB) y su reproducibilidad determinista para tests.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y la salida no tiene significado. No debe usarse para inferencia, evaluacion ni produccion.
- La model card lo etiqueta explicitamente como `test-artifact` para excluirlo de busquedas de modelos candidatos.
- El numero de parametros (8,6 M) no corresponde al del modelo base (~3 B); no debe confundirse el fixture con el checkpoint real.
- No se dispone de informacion sobre licencia, idiomas soportados ni contexto, por lo que no puede evaluarse su uso comercial.
- Los ficheros de procesador se copian del modelo base, pero al no haber entrenamiento no se garantiza ningun comportamiento linguistico.
- Cualquier metrica de calidad, sesgo o alucinacion es inaplicable; el fixture solo valida contratos tecnicos.
- Para reconstruir el resto de ficheros es necesario ejecutar `python example/build_fixtures.py --fixture Ministral-3-3B-Instruct-2512-vllm-mic`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huggingface-mic-temp/Ministral-3-3B-Instruct-2512-vllm-mic
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Proyecto transformers-mic: https://github.com/huggingface/transformers-mic
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla de encogimiento (sweep.py): https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Explicacion del encogimiento del fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/Ministral-3-3B-Instruct-2512-vllm-mic.html
