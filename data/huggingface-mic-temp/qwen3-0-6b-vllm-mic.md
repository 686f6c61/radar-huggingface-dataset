# huggingface-mic-temp/Qwen3-0.6B-vllm-mic

## Resumen

Qwen3-0.6B-vllm-mic es un artefacto de prueba publicado por el usuario huggingface-mic-temp, derivado del modelo Qwen/Qwen3-0.6B de Alibaba. No es un modelo entrenado ni utilizable para inferencia real: se trata de un "fixture" reducido que conserva la arquitectura Qwen3ForCausalLM pero con solo 2 capas ocultas y 9.798.080 parametros, frente a los aproximadamente 596 millones del modelo base.

Su proposito es servir como contrato de integracion para validar el comportamiento de frameworks (concretamente vLLM, con backend Transformers y con el codigo propio de vLLM) frente a los pesos reales de Qwen3-0.6B. Incluye el manifiesto de contrato (integration.json), documentacion de uso y expectativas del framework, y un registro de procedencia (build.json). Los pesos son aleatorios (semilla 17) y pasaron una puerta de sensibilidad de entrada que garantiza que perturbaciones en las entradas mueven los logits al menos 0.001.

Es relevante unicamente en el contexto de ingenieria de pruebas y CI de frameworks de inferencia: permite verificar que las integraciones cargan, ejecutan y respetan el contrato sin necesidad de descargar el checkpoint completo. La model card lo etiqueta explicitamente como `test-artifact` para excluirlo de busquedas de modelos candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, version reducida a 2 capas ocultas) |
| Parametros totales | 9.798.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los ficheros de procesador copiados del base incluyen LICENSE, pero la licencia del artefacto no se declara) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El artefacto replica la arquitectura Qwen3ForCausalLM del modelo base, pero con la configuracion reducida mediante la regla generica de sweep.py del repositorio transformers-mic: `num_hidden_layers` fijado en 2. Conserva los mismos nombres de tensores que el checkpoint real, de modo que cualquier codigo que espere un Qwen3-0.6B puede cargarlo sin cambios en el grafo.

No hubo entrenamiento. Los pesos son aleatorios con semilla 17 y se validaron mediante una puerta de sensibilidad de entrada: cada perturbacion de las entradas del contrato desplaza los logits al menos 0.001 (el caso mas debil, `attention_mask:all_ones`, produce 0.517). Los ficheros de procesador (LICENSE, generation_config.json, merges.txt, tokenizer.json, tokenizer_config.json, vocab.json) se copiaron byte a byte desde Qwen/Qwen3-0.6B. El fixture esta guardado en bfloat16, el dtype por defecto del modelo base, y es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. La clave del fixture es `a7406aa3460b` y cubre todos los checkpoints cuyos ficheros de procesador son identicos byte a byte y cuya config coincide tras el proceso de reduccion.

## Capacidades

- No es un modelo funcional: no genera texto coherente, no razona, no escribe codigo ni resuelve matematicas.
- Sirve como contrato ejecutable para validar la carga y ejecucion de Qwen3-0.6B en vLLM (backend Transformers y codigo propio de vLLM).
- Permite verificar el manejo de `attention_mask`, inputs del contrato y propagacion de gradientes en pipelines de prueba.
- Conserva la interfaz de tokenizer y config del modelo base, por lo que ejercita el mismo camino de procesado de texto.
- No soporta tool calling, agentes, vision, audio ni modo thinking de forma real; su unica funcion es la validacion de integracion.
- Multilingue solo en la medida en que el tokenizer copiado lo sea; el modelo en si no produce salidas linguisticas utiles.

## Casos de uso

- CI de vLLM: ejecutar el fixture en la suite de integracion continua para comprobar que el backend Transformers y el codigo propio de vLLM cargan un checkpoint Qwen3 sin descargar los 0.6B parametros completos.
- Validacion de contratos de framework: usar integration.json y el directorio de expectativas para verificar que los cambios en el codigo de carga no rompen la interfaz esperada.
- Pruebas de regresion de tokenizer: al copiar byte a byte los ficheros de procesador del base, permite detectar cambios en el pipeline de tokenizacion sin coste de almacenamiento.
- Pruebas de dtype y estabilidad numerica: comprobar que forward, loss y gradientes son finitos en float32, bfloat16 y float16 en entornos de CI con recursos limitados.
- Desarrollo de herramientas de reduccion de modelos: sirve como ejemplo reproducible del proceso de shrink documentado en el enlace de procedencia, util para construir fixtures de otros checkpoints.
- Verificacion de sensibilidad de entradas: la puerta de sensibilidad (desplazamiento minimo de logits de 0.001) puede reutilizarse como test de que una integracion propaga correctamente las entradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de prueba con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (9,8M parametros, aproximadamente 20 MB de pesos), aunque el consumo real depende del runtime y del contexto.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el cuello de botella es el framework, no el modelo. Se puede ejecutar en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio), y en general cualquier runtime que cargue safetensors con arquitectura Qwen3ForCausalLM.
- Latencia y throughput: no disponibles; al ser un fixture de 2 capas, los tiempos seran minimos y no representativos del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-vllm-mic | 9,8M | no disponible | Fixture de prueba para integracion vLLM | no disponible | Hugging Face (huggingface-mic-temp) |
| Qwen/Qwen3-0.6B | ~596M | no disponible en la informacion | Modelo real de generacion de texto | no disponible en la informacion | Hugging Face (Qwen) |
| Otros fixtures de transformers-mic | variable (reducidos) | no disponible | Artefactos de prueba de contratos | no disponible | Hugging Face (huggingface-mic-temp) |

La comparativa relevante es contra el modelo base: el fixture conserva arquitectura, tokenizer y nombres de tensores, pero reduce capas y sustituye los pesos por ruido aleatorio. No compite en calidad con ningun modelo de produccion.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y las salidas no tienen significado linguistico.
- No debe desplegarse en produccion ni usarse para evaluar calidad, sesgos o capacidades del modelo base.
- La licencia del artefacto no se declara; los ficheros de procesador copiados incluyen el LICENSE del modelo base, pero su aplicacion al fixture no esta explicitada.
- El contexto maximo, los idiomas y las cuantizaciones no estan documentados; no deben asumirse los del modelo base sin verificar la config reducida.
- El proceso de reduccion cambia `num_hidden_layers` a 2, por lo que el comportamiento numerico no reproduce el del checkpoint completo.
- El repositorio figura con tamano 0.0 GB y 90 descargas; es un artefacto temporal de la organizacion huggingface-mic-temp, sin garantia de permanencia.
- Cualquier integracion validada con este fixture debe revalidarse contra Qwen/Qwen3-0.6B antes de dar por buena la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huggingface-mic-temp/Qwen3-0.6B-vllm-mic
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Proceso de reduccion del fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/Qwen3-0.6B-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Script de sweep: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
