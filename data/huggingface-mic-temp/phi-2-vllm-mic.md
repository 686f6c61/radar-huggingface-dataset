# huggingface-mic-temp/phi-2-vllm-mic

## Resumen

`phi-2-vllm-mic` es un artefacto de prueba publicado por la organizacion `huggingface-mic-temp`, no un modelo utilizable. Se trata de una version reducida ("slim fixture") del modelo `microsoft/phi-2`, generada para validar contratos de integracion con vLLM y con el backend de Transformers. El repositorio incluye pesos reducidos, ejemplos de uso ejecutables y un directorio de expectativas de framework, todo ello pensado para pruebas automatizadas de integracion.

El fixture conserva la arquitectura `PhiForCausalLM` del modelo original pero con una configuracion drasticamente menor: 2 capas ocultas y 6.671.616 parametros totales, frente a los aproximadamente 2.700 millones del phi-2 real. Los pesos son aleatorios (semilla 17) y no han pasado por ningun proceso de entrenamiento; solo superaron una comprobacion de sensibilidad a las entradas (cada perturbacion de las entradas del contrato movio los logits al menos 0,001).

Su relevancia es exclusivamente de ingenieria: sirve para verificar que una integracion con vLLM o Transformers carga, ejecuta y produce salidas finitas con la misma estructura de tensores que el checkpoint real. Esta etiquetado como `test-artifact` precisamente para excluirlo de busquedas de modelos candidatos. No debe emplearse para inferencia real, generacion de texto ni ninguna tarea de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhiForCausalLM (transformer decoder-only, version reducida) |
| Parametros totales | 6.671.616 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo replica la arquitectura `PhiForCausalLM` del checkpoint `microsoft/phi-2`, pero con una configuracion reducida mediante la regla generica de `sweep.py` del repositorio `transformers-mic`: `num_hidden_layers` igual a 2. Los nombres de tensores coinciden exactamente con los del checkpoint real, y los ficheros de procesador (tokenizer, `generation_config.json`, `special_tokens_map.json`, `vocab.json`, `merges.txt`, `added_tokens.json`, entre otros) se copiaron byte a byte desde `microsoft/phi-2`.

No hubo entrenamiento. Los pesos son aleatorios con semilla 17 y se guardaron en float16, el dtype con el que carga por defecto `microsoft/phi-2`. El fixture es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. La comprobacion de sensibilidad a entradas exigio que cada perturbacion moviera los logits al menos 0,001; la mas debil fue `attention_mask:all_ones` con 0,838. El proceso de construccion esta documentado en `build_fixtures.py` y los hashes y fuentes fijadas en `build.json`.

## Capacidades

- No tiene capacidades de generacion de texto utiles: los pesos son aleatorios y no han sido entrenados.
- No soporta tool calling ni function calling de forma funcional.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues reales (el tokenizer es el de phi-2, pero el modelo no produce lenguaje coherente).
- No dispone de modo thinking, vision ni audio.
- Su unica funcion es servir como fixture de integracion: carga con vLLM y con el backend de Transformers, ejecuta forward con la misma estructura de tensores que phi-2 y produce salidas finitas en los dtypes indicados.

## Casos de uso

- Pruebas de integracion con vLLM: cargar el fixture en un pipeline de CI para verificar que la version de vLLM en uso acepta la configuracion y los nombres de tensores de phi-2 sin descargar el checkpoint completo.
- Validacion del backend de Transformers: comprobar que `PhiForCausalLM` se instancia y ejecuta correctamente con la configuracion reducida, detectando regresiones en la implementacion del modelo.
- Verificacion de contratos de framework: usar el directorio `integrations/vllm/transformers/expectations` para comparar las expectativas declaradas con el comportamiento observado.
- Pruebas de dtypes: confirmar que forward, loss y gradientes son finitos en float32, bfloat16 y float16 antes de desplegar el modelo real.
- Desarrollo de utilidades de tokenizacion: al copiar los ficheros de procesador byte a byte de phi-2, sirve para probar cargas de tokenizer y `generation_config` sin el peso completo.
- Reproducibilidad de fixtures: reconstruir el artefacto con `python example/build_fixtures.py --fixture phi-2-vllm-mic` y comparar hashes con `build.json` para auditar cambios en el pipeline de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de prueba con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16 (6,67 M parametros); cabe en cualquier GPU consumer.
- GPU recomendadas: no aplica para uso real; cualquier GPU con soporte de float16 sirve para ejecutar el fixture.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de VRAM.
- Opciones de despliegue: vLLM (backend Transformers) y Transformers, segun el contrato del repositorio. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phi-2-vllm-mic | 6,67 M | no disponible | Fixture de integracion | no disponible | Hugging Face |
| microsoft/phi-2 | ~2.700 M | 2.048 tokens | Modelo de lenguaje real | MIT (segun el modelo original) | Hugging Face |
| Fixtures de otros modelos en transformers-mic | variable (reducidos) | no disponible | Pruebas de contrato | no disponible | Hugging Face |

La comparacion relevante es con `microsoft/phi-2`: mismo tokenizer y misma estructura de tensores, pero con 2 capas en lugar de 32 y pesos aleatorios. El fixture no es un sustituto funcional del modelo base en ningun escenario de inferencia.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y la salida no tiene sentido linguistico.
- No debe desplegarse en produccion ni emplearse para evaluar calidad, sesgos o alucinacion.
- La licencia no esta declarada en la informacion disponible; el modelo base phi-2 se distribuye bajo MIT, pero el fixture no especifica terminos propios.
- El repositorio tiene un tamano de 0,0 GB y solo 60 descargas, lo que confirma su naturaleza de artefacto interno.
- La etiqueta `test-artifact` existe para excluirlo de busquedas de modelos candidatos; ignorarla puede llevar a seleccionarlo por error.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no genera lenguaje funcional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huggingface-mic-temp/phi-2-vllm-mic
- Modelo base: https://huggingface.co/microsoft/phi-2
- Documentacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/phi-2-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de barrido: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
