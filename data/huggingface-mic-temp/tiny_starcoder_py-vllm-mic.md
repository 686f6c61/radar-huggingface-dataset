# huggingface-mic-temp/tiny_starcoder_py-vllm-mic

## Resumen

`tiny_starcoder_py-vllm-mic` es un artefacto de prueba (fixture) publicado por la cuenta `huggingface-mic-temp`, derivado del modelo base `bigcode/tiny_starcoder_py`. No se trata de un modelo entrenado ni utilizable para inferencia real: es una version "slim" con pesos aleatorios (semilla 17) que reproduce la misma arquitectura y los mismos nombres de tensores que el checkpoint original, pero con una configuracion reducida que da un total de 3.728.768 parametros. Su proposito es servir como fixture de integracion para validar contratos de despliegue con vLLM y el backend de Transformers.

El repositorio incluye los pesos reducidos, ejemplos de uso ejecutables y un directorio de expectativas del framework, todo empaquetado bajo una clave de fixture (`060822cf2757`) que agrupa checkpoints con ficheros de procesador identicos byte a byte y configuracion equivalente tras el proceso de reduccion. La arquitectura resultante es `GPTBigCodeForCausalLM`, la misma familia que el modelo original, pero con hiperparametros reducidos mediante la regla generica de `sweep.py` del proyecto `transformers-mic`.

Es relevante unicamente en el contexto de pruebas de integracion y validacion de pipelines: permite comprobar que el codigo de carga, tokenizacion y ejecucion funciona con vLLM sin necesidad de descargar el checkpoint completo. La model card etiqueta explicitamente el artefacto como `test-artifact` para excluirlo de busquedas de modelos candidatos. No debe confundirse con un modelo de generacion de codigo funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPTBigCodeForCausalLM (transformer decoder-only) |
| Parametros totales | 3.728.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `GPTBigCodeForCausalLM`, la misma que el checkpoint base `bigcode/tiny_starcoder_py`. La configuracion ha sido reducida mediante la regla generica implementada en `sweep.py` del repositorio `huggingface/transformers-mic`, manteniendo la estructura de capas y los nombres de tensores identicos al checkpoint original. Los ficheros del procesador (`generation_config.json`, `merges.txt`, `special_tokens_map.json`, `tokenizer.json`, `tokenizer_config.json`, `vocab.json`) se copiaron byte a byte desde `bigcode/tiny_starcoder_py`.

No hubo entrenamiento. Los pesos son aleatorios con semilla 17 y superaron una puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato movio los logits al menos 0.001 (el caso mas debil, `attention_mask:all_ones`, produjo 0.549). Los pesos son finitos en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. El artefacto se genero con `build_fixtures.py`, y `build.json` registra las fuentes fijadas, los resultados de las puertas y los hashes de los ficheros.

## Capacidades

- No es un modelo funcional: los pesos son aleatorios y no producen texto coherente ni codigo valido.
- Sirve como fixture de integracion para validar la carga del modelo con vLLM y el backend de Transformers.
- Permite verificar el contrato de entradas y salidas (tokenizacion, `attention_mask`, `generation_config`) sin descargar el checkpoint completo.
- Reproduce los nombres de tensores del checkpoint real, lo que facilita probar rutinas de carga y conversion de pesos.
- Compatible con ejecucion en float32, bfloat16 y float16 (forward, loss y gradientes finitos).
- No soporta tool calling, agentes, vision, audio ni modo thinking.
- No tiene capacidades multilingues evaluadas.

## Casos de uso

- Pruebas de integracion con vLLM: el fixture permite validar el flujo de carga del modelo y la generacion con el backend de Transformers sin necesidad de descargar `bigcode/tiny_starcoder_py` completo, reduciendo el coste de CI.
- Validacion de contratos de despliegue: el directorio `integrations/vllm/transformers/expectations` documenta las expectativas del framework, y el fixture sirve para comprobar que una version de vLLM las cumple.
- Test de rutinas de carga de safetensors: al mantener los mismos nombres de tensores que el checkpoint real, se pueden probar funciones de carga, mapeo y validacion de shapes.
- Verificacion de tokenizadores: los ficheros del procesador son identicos byte a byte al original, por lo que sirve para probar pipelines de tokenizacion y `generation_config`.
- Pruebas de estabilidad numerica: el fixture es finito en float32, bfloat16 y float16, lo que permite validar rutas de computo en distintas precisiones.
- Regresion en pipelines de CI/CD: al ser un repositorio de 0.0 GB, se puede incluir en suites de test automatizadas con coste de descarga minimo.
- Validacion de la puerta de sensibilidad a la entrada: el registro en `build.json` permite reproducir y comprobar el criterio de aceptacion del fixture.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de prueba con pesos aleatorios, no tiene sentido evaluar su rendimiento en tareas de generacion de codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (3.7M parametros), practicamente despreciable.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere aceleradores de datacenter.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: vLLM con backend de Transformers (segun la model card), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta.
- Latencia y throughput: no disponibles; al ser un fixture no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_starcoder_py-vllm-mic | 3.728.768 | no disponible | Fixture de test | no disponible | Hugging Face |
| bigcode/tiny_starcoder_py | no disponible en la informacion | no disponible | Generacion de codigo (modelo real) | no disponible en la informacion | Hugging Face |
| Otros fixtures de transformers-mic | variable | no disponible | Validacion de contratos | no disponible | Hugging Face |

La comparativa relevante es con `bigcode/tiny_starcoder_py`, del que este artefacto es una version reducida con pesos aleatorios. No se dispone de datos de benchmarks ni de licencia para ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no genera texto ni codigo coherente. No debe usarse en produccion ni en evaluaciones de calidad.
- Etiquetado como `test-artifact` para excluirlo de busquedas de modelos candidatos; usarlo fuera de contextos de prueba es un error.
- La licencia no esta disponible en la informacion, lo que impide confirmar condiciones de uso comercial.
- No se documentan sesgos porque no hay entrenamiento ni datos reales detras.
- La longitud de contexto no esta disponible; la configuracion reducida puede diferir de la del checkpoint original.
- El repositorio tiene un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar completos o que el empaquetado es minimo; conviene verificar antes de usarlo como fixture.
- No hay garantia de que la configuracion reducida reproduzca el comportamiento del checkpoint real mas alla de la estructura de tensores y el procesador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/tiny_starcoder_py-vllm-mic
- Modelo base: https://huggingface.co/bigcode/tiny_starcoder_py
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de reduccion: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Documentacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/tiny_starcoder_py-vllm-mic.html
