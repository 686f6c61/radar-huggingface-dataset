# huggingface-mic-temp/internvl-vllm-mic

## Resumen

internvl-vllm-mic es un artefacto de prueba (test artifact) publicado por la organizacion huggingface-mic-temp. No es un modelo utilizable en produccion: se trata de una version reducida artificialmente del checkpoint OpenGVLab/InternVL3-1B-hf, generada para validar la integracion de la arquitectura InternVL con el motor de inferencia vLLM. El repositorio empaqueta pesos "slim" de 9.973.120 parametros, el manifiesto de contrato de integracion y las expectativas de framework que vLLM debe cumplir al cargar este tipo de modelo.

La relevancia es puramente de ingenieria: sirve como fixture reproducible para tests de integracion continua del ecosistema Transformers/vLLM. El modelo conserva la arquitectura InternVLForConditionalGeneration (vision tower mas decoder de texto) pero con solo 2 capas en cada componente, y los pesos son aleatorios (semilla 17) en lugar de entrenados. Los ficheros de procesador (tokenizer, preprocessor, chat template) se copian byte a byte del InternVL3-1B-hf original, de modo que el pipeline de preprocesado es identico al real.

Por tanto, cualquier evaluacion de capacidades, calidad o rendimiento sobre este repositorio carece de sentido: los logits no codifican conocimiento. Su valor esta en verificar contratos de carga, nombres de tensores, dtypes (bfloat16 por defecto, con soporte finito en float32 y float16) y comportamiento del backend de vLLM antes de ejecutar tests contra el checkpoint completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InternVLForConditionalGeneration (vision encoder + decoder de texto, transformer) |
| Parametros totales | 9.973.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; soporte finito verificado tambien en float32 y float16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo replica la clase InternVLForConditionalGeneration del checkpoint OpenGVLab/InternVL3-1B-hf, pero con la configuracion reducida mediante la regla generica de sweep.py del repositorio transformers-mic: 2 capas en el modulo de vision y 2 capas en el modulo de texto. Mantiene exactamente los mismos nombres de tensores que el checkpoint real, de forma que las herramientas de carga y los sharding maps de vLLM se ejercitan con la misma topologia de parametros.

No hubo entrenamiento. Los pesos se inicializan aleatoriamente con semilla 17 y se aceptaron porque superaron la puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato desplaza los logits al menos 0,001 (el caso mas debil, `pixel_values:halve`, produce 0,00977). Los ficheros de procesador (added_tokens.json, chat_template.jinja, generation_config.json, merges.txt, preprocessor_config.json, processor_config.json, special_tokens_map.json, tokenizer.json, tokenizer_config.json, vocab.json) se copian byte a byte del modelo base. El fixture se identifica con la clave 5034ca06cb0c y cubre todos los checkpoints cuyos ficheros de procesador son identicos y cuya config coincide tras el shrink.

## Capacidades

- Carga y ejecucion en vLLM con dos backends documentados: el backend Transformers y el codigo de modelo propio de vLLM.
- Verificacion de contrato de integracion: manifiesto en integration.json con expectativas de framework por backend.
- Ejercicio del pipeline de vision-lenguaje: preprocesado de imagenes (pixel_values) y texto con el processor original de InternVL3-1B-hf.
- Validacion de nombres de tensores y dtypes: forward, loss y gradientes finitos en float32, bfloat16 y float16.
- No soporta generacion de texto con conocimiento, razonamiento, codigo, matematicas, tool calling ni capacidades agenticas: los pesos son aleatorios y no codifican ninguna habilidad.
- No hay capacidades multilingues reales; el tokenizer es el del modelo base, pero el modelo no produce salidas coherentes.

## Casos de uso

- Tests de integracion continua de vLLM: ejecutar el fixture en cada PR del motor para detectar regresiones en la carga de arquitecturas InternVL sin descargar el checkpoint completo de 1B parametros.
- Validacion de contratos de framework: comparar el comportamiento observado contra las expectativas declaradas en integrations/vllm/transformers/expectations e integrations/vllm/vllm/expectations.
- Pruebas de sharding y nombres de tensores: verificar que los mapeos de parametros del checkpoint real (mismos nombres) se resuelven correctamente antes de escalar a GPUs multiples.
- Smoke tests de preprocesado multimodal: comprobar que el processor copiado byte a byte produce tensores con la forma esperada para pixel_values y tokens de texto.
- Verificacion de dtypes: asegurar que el pipeline soporta bfloat16 por defecto y que forward, loss y gradientes son finitos tambien en float32 y float16.
- Desarrollo de herramientas de inspeccion de modelos: usar un repositorio de 0,0 GB y 10M parametros para iterar rapidamente en utilidades de analisis de safetensors sin coste de almacenamiento.
- Reproducibilidad de fixtures: reconstruir el artefacto con `python example/build_fixtures.py --fixture internvl-vllm-mic` y comparar hashes registrados en build.json.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de prueba con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K, etc.) seria meaningless y no se reporta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 para los 9,97M parametros (mas overhead de activaciones y del processor de vision); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con soporte de bfloat16 o float16; no requiere A100 ni H100. Una GTX 16xx o superior es suficiente.
- Cabe en GPU consumer: si, incluidas iGPU con suficiente memoria compartida para el runtime de vLLM.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio de vLLM, segun la documentacion del repo); otros motores no estan cubiertos por el contrato.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones y, al ser un fixture, no son representativas del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| internvl-vllm-mic (este) | 9,97M | no disponible | Fixture de test para vLLM | no disponible | Hugging Face, 69 descargas |
| OpenGVLab/InternVL3-1B-hf | ~1B | no disponible | Modelo vision-lenguaje real | no disponible | Hugging Face |
| Otros fixtures de transformers-mic | variable (reducidos) | no disponible | Tests de integracion de otras arquitecturas | no disponible | Hugging Face (org huggingface-mic-temp) |

La comparacion con modelos de produccion de la misma categoria (p. ej. otros VLM de ~1B) no procede: este repositorio no es un modelo funcional. Frente a su modelo base, la unica diferencia relevante es el tamano (10M vs ~1B) y que los pesos son aleatorios.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios (semilla 17); las salidas no tienen significado y no deben usarse para inferencia real.
- Etiquetado explicitamente como test-artifact para excluirlo de busquedas de modelos candidatos; no emplear en produccion ni en evaluaciones de calidad.
- Licencia no disponible: no se puede asumir uso comercial permitido; consultar la licencia del modelo base OpenGVLab/InternVL3-1B-hf antes de cualquier reutilizacion.
- El repositorio no incluye todos los ficheros generados: el propio autor indica que el resto debe reconstruirse con el script build_fixtures.py.
- La configuracion reducida (2 capas de vision y 2 de texto) no representa el comportamiento numerico del checkpoint completo; los tests de rendimiento o de calidad no son extrapolables.
- Dependencia de la version de vLLM y Transformers: el contrato esta fijado a las versiones registradas en build.json; cambios de version pueden invalidar las expectativas.
- Riesgo de confusion al buscar "InternVL3-1B": verificar siempre el autor (huggingface-mic-temp) y las tags antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/internvl-vllm-mic
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-1B-hf
- Manifiesto de contrato: integration.json (en el repositorio)
- Uso en vLLM (backend Transformers): integrations/vllm/transformers/usage.md
- Expectativas en vLLM (backend Transformers): integrations/vllm/transformers/expectations
- Uso en vLLM (codigo propio de vLLM): integrations/vllm/vllm/usage.md
- Expectativas en vLLM (codigo propio de vLLM): integrations/vllm/vllm/expectations
- Procedencia del fixture: build.json
- Explicacion del shrink: https://huggingface-mic-mic-coverage.static.hf.space/shrink/internvl-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla de shrink: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
