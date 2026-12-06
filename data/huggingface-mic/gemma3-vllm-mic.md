# huggingface-mic/gemma3-vllm-mic

## Resumen

`huggingface-mic/gemma3-vllm-mic` es un artefacto de prueba (fixture) publicado por el usuario `huggingface-mic`, no un modelo de lenguaje utilizable. Se trata de una version reducida artificialmente del checkpoint `google/gemma-3-4b-it`, con solo 17.226.816 parametros y pesos aleatorios (semilla 17), disenada para validar contratos de integracion y expectativas de frameworks de inferencia como vLLM y Transformers. El repositorio esta etiquetado explicitamente como `test-artifact` para excluirlo de las busquedas de modelos candidatos.

La relevancia de este tipo de artefactos es tecnica y de ingenieria: permite a los mantenedores de frameworks ejecutar pruebas de integracion, comprobar la compatibilidad de nombres de tensores, validar el manejo de procesadores y verificar la sensibilidad de las entradas del contrato sin necesidad de descargar ni ejecutar el modelo completo de 4B parametros. El fixture conserva la misma arquitectura (`Gemma3ForConditionalGeneration`) y los mismos nombres de tensores que el checkpoint real, pero con la profundidad de las capas de texto y vision reducida a 2.

No debe confundirse con un modelo entrenado: los pesos son aleatorios y no producen salidas coherentes. Cualquier uso en produccion, evaluacion de calidad o generacion real de texto es inapropiado. Su valor reside exclusivamente en el desarrollo y testeo de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3ForConditionalGeneration (transformer multimodal, version reducida) |
| Parametros totales | 17.226.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el fixture no declara ventana efectiva; hereda configuracion reducida) |
| Tipos de cuantizacion | no disponibles en el repo; pesos guardados en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture replica la arquitectura `Gemma3ForConditionalGeneration` del modelo base `google/gemma-3-4b-it`, que combina un transformer de texto con un encoder de vision. Para reducir el tamano, se aplico la regla generica de reduccion de `sweep.py` del repositorio `transformers-mic`: `text num_hidden_layers` fijado en 2 y `vision num_hidden_layers` fijado en 2. Los ficheros de procesador (tokenizer, chat template, preprocessor config, generation config, special tokens map, etc.) se copiaron byte a byte desde el checkpoint original, de modo que el contrato de tokenizacion y preprocesado es identico al real.

No hubo entrenamiento. Los pesos se inicializaron aleatoriamente con semilla 17 y se validaron mediante una puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato debia mover los logits al menos 0,001 (la mas debil fue `attention_mask:all_ones`, con 0,268). El modelo es finito en float32, bfloat16 y float16 para forward, perdida y gradientes. Los tensores conservan los mismos nombres que el checkpoint real, lo que permite validar cargadores y mapeos de pesos.

## Capacidades

- Ejecucion de pruebas de integracion de frameworks (vLLM, Transformers) con un coste de descarga y computo minimo.
- Validacion de contratos de entrada: tokenizacion, chat template, preprocessor de vision y generation config copiados del modelo real.
- Verificacion de mapeo de nombres de tensores y carga de pesos en bfloat16, float16 y float32.
- Comprobacion de sensibilidad de entradas (attention mask y demas entradas del contrato).
- No genera texto coherente: los pesos son aleatorios.
- No soporta tool calling, agentes, razonamiento ni capacidades multilingues reales.
- No dispone de modo thinking ni de capacidades de audio.

## Casos de uso

- Pruebas de integracion en CI/CD de vLLM: cargar el fixture para verificar que el pipeline de inferencia acepta la arquitectura Gemma3 y los ficheros de procesador sin descargar el modelo de 4B parametros.
- Validacion de cargadores de Transformers: comprobar que `Gemma3ForConditionalGeneration` se instancia correctamente y que los nombres de tensores coinciden con el checkpoint real.
- Test de regresion de tokenizer y chat template: al copiarse byte a byte desde `google/gemma-3-4b-it`, permite verificar que el pipeline de preprocesado no rompe el contrato del modelo original.
- Desarrollo de herramientas de cuantizacion: usar el fixture para probar rutinas de conversion a bfloat16, float16 y float32 sin coste de GPU.
- Validacion de puertas de sensibilidad: reproducir el gate de perturbacion de entradas para asegurar que los cambios en el contrato se detectan.
- Pruebas de empaquetado y publicacion en Hugging Face: verificar la estructura de repositorio, hashes de ficheros y manifiesto `integration.json` en pipelines de publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de prueba con pesos aleatorios, no procede evaluacion de calidad (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (17,2M parametros, ~34 MB de pesos) mas overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU para pruebas de carga.
- Opciones de despliegue: vLLM (objetivo declarado del fixture), Transformers, y potencialmente llama.cpp/Ollama si se convierte, aunque no es el proposito.
- Latencia y throughput: no disponibles; al ser un fixture, las cifras no son representativas de ningun modelo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| huggingface-mic/gemma3-vllm-mic | 17,2M | no disponible | Fixture de test | no disponible | Hugging Face |
| google/gemma-3-4b-it | 4B | no disponible en esta ficha | Modelo multimodal real | Gemma Terms of Use | Hugging Face |
| Fixtures equivalentes de otros modelos | variable | no disponible | Test de integracion | no disponible | Hugging Face |

La comparativa relevante es con el modelo base `google/gemma-3-4b-it`: el fixture comparte arquitectura, nombres de tensores y ficheros de procesador, pero no pesos ni capacidades. Frente a otros fixtures de la familia `huggingface-mic`, la diferencia esta en la clave de fixture (`20d96aad0182`) y en el conjunto de checkpoints cubiertos.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no produce salidas coherentes ni utiles para generacion, razonamiento o codigo.
- Etiquetado como `test-artifact`: no debe usarse en produccion ni en evaluaciones de calidad.
- Licencia no declarada en el repositorio: no se puede asumir uso comercial; consultar la licencia del modelo base `google/gemma-3-4b-it` (Gemma Terms of Use) para cualquier derivado.
- Contexto efectivo no disponible: la configuracion reducida no refleja la ventana real del modelo base.
- Idiomas no declarados: no hay garantia de comportamiento multilingue.
- Riesgo de confusion: por el nombre y la etiqueta `gemma3`, podria confundirse con un modelo funcional; verificar siempre la etiqueta `test-artifact` antes de integrarlo.
- No apto para fine-tuning con propositos de calidad: los gradientes son finitos, pero los pesos iniciales no son significativos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic/gemma3-vllm-mic
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Manifiesto de contrato: https://huggingface.co/huggingface-mic/gemma3-vllm-mic/blob/main/integration.json
- Uso en Transformers: https://huggingface.co/huggingface-mic/gemma3-vllm-mic/blob/main/integrations/transformers/usage.md
- Expectativas de Transformers: https://huggingface.co/huggingface-mic/gemma3-vllm-mic/tree/main/integrations/transformers/expectations
- Procedencia del fixture: https://huggingface.co/huggingface-mic/gemma3-vllm-mic/blob/main/build.json
- Explicacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/gemma3-vllm-mic.html
- Repositorio transformers-mic (sweep.py): https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
