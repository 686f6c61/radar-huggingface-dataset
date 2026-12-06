# huggingface-mic-temp/Qwen2-VL-2B-Instruct-vllm-mic

## Resumen

Qwen2-VL-2B-Instruct-vllm-mic es un artefacto de prueba publicado por la cuenta `huggingface-mic-temp` dentro del proyecto transformers-mic. No es un modelo usable: se trata de un fixture "slim" de 10.055.808 parametros que reproduce la arquitectura, los nombres de tensores y los ficheros de procesador del checkpoint real `Qwen/Qwen2-VL-2B-Instruct`, pero con pesos aleatorios (semilla 17). Su proposito es servir como banco de pruebas reproducible para validar contratos de integracion de frameworks de inferencia, en este caso vLLM, sin necesidad de descargar ni ejecutar el modelo completo.

El repositorio incluye el manifiesto de contrato (`integration.json`), documentacion de uso y expectativas para el backend Transformers y para el codigo de modelo propio de vLLM, y la procedencia del fixture (`build.json`). El modelo se ha reducido aplicando la regla generica de `sweep.py` del repositorio transformers-mic, dejando `num_hidden_layers` en 2 en la torre de texto. Los ficheros de procesador (tokenizer, chat template, configuracion de generacion, preprocessor config) se copian byte a byte del checkpoint original.

La relevancia de este artefacto es exclusivamente de ingenieria: permite a los mantenedores de vLLM y de Transformers verificar que la carga, el forward, las perdidas y los gradientes se comportan de forma finita en float32, bfloat16 y float16, y que las perturbaciones de las entradas mueven los logits por encima de un umbral minimo (0,001). Esta etiquetado como `test-artifact` para mantenerlo fuera de las busquedas de modelos candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2VLForConditionalGeneration (transformer multimodal texto + vision) |
| Parametros totales | 10.055.808 (fixture slim; el modelo base real tiene ~2.200 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2-VL-2B-Instruct soporta contexto largo, pero el fixture no documenta un valor propio) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el fixture declara finitud en float32, bfloat16 y float16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el fichero `LICENSE` se copia del modelo base, pero no se especifica el tipo) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture conserva la clase `Qwen2VLForConditionalGeneration` del modelo base, es decir, un transformer multimodal con torre de vision y torre de texto, pero con la torre de texto reducida a 2 capas (`text num_hidden_layers 2`) mediante la regla generica de reduccion de `sweep.py`. Los nombres de tensores coinciden exactamente con los del checkpoint real, de modo que cualquier codigo de carga que funcione con el original deberia funcionar con el fixture. Los pesos son aleatorios (semilla 17) y no ha habido entrenamiento: el fixture supero una puerta de sensibilidad a la entrada en la que cada perturbacion de las entradas del contrato movia los logits al menos 0,001 (la mas debil, `pixel_values:halve`, produjo 0,0537).

Los ficheros de procesador se copiaron byte a byte del checkpoint `Qwen/Qwen2-VL-2B-Instruct`: `LICENSE`, `chat_template.json`, `generation_config.json`, `merges.txt`, `preprocessor_config.json`, `tokenizer.json`, `tokenizer_config.json` y `vocab.json`. El fixture se guardo en bfloat16, el dtype con el que carga por defecto el modelo base, y se verifico que el forward, la perdida y los gradientes son finitos en float32, bfloat16 y float16. La clave de fixture es `1f9abfa93ec7` y cubre todos los checkpoints cuyos ficheros de procesador son identicos byte a byte y cuya config coincide tras la reduccion.

## Capacidades

- No es un modelo funcional: los pesos son aleatorios y no producen texto, codigo ni respuestas coherentes.
- Verificacion de contratos de carga en vLLM con backend Transformers y con el codigo de modelo propio de vLLM.
- Comprobacion de que los nombres de tensores y la configuracion reducida son compatibles con el checkpoint real.
- Pruebas de forward, perdida y gradientes en float32, bfloat16 y float16.
- Pruebas de sensibilidad de entradas multimodales (perturbaciones de `pixel_values` y entradas de texto) mediante el umbral de 0,001 sobre los logits.
- Reutilizacion de los ficheros de procesador y del chat template del modelo base para pruebas de tokenizacion y plantillas de conversacion.
- No soporta tool calling, agentes, razonamiento multilingue ni ninguna capacidad generativa real, porque no ha sido entrenado.

## Casos de uso

- Integracion continua de vLLM: el fixture se descarga en pipelines de CI para ejecutar pruebas de carga y forward sin necesidad de descargar los ~4,4 GB del checkpoint real, reduciendo tiempo y ancho de banda.
- Validacion de contratos de framework: los mantenedores comparan `integration.json` y el directorio de expectativas para detectar regresiones cuando cambia el codigo de carga de modelos multimodales.
- Pruebas de compatibilidad de nombres de tensores: al coincidir exactamente con el checkpoint real, sirve para verificar que una refactorizacion del cargador sigue mapeando cada parametro correctamente.
- Pruebas de precision numerica: se ejecuta el forward en float32, bfloat16 y float16 para comprobar que no aparecen NaN ni infinitos en ninguna de las tres precisiones.
- Pruebas de sensibilidad a entradas: se perturban `pixel_values` y las entradas de texto para confirmar que los logits responden por encima del umbral, lo que valida que el pipeline multimodal esta conectado correctamente.
- Pruebas de tokenizer y chat template: al copiarse byte a byte del modelo base, permite validar plantillas de conversacion y tokenizacion sin cargar los pesos reales.
- Reproducibilidad de experimentos: `build.json` registra fuentes fijadas, resultados de las puertas y hashes de ficheros, de modo que cualquier tercero puede reconstruir el fixture con `python example/build_fixtures.py --fixture Qwen2-VL-2B-Instruct-vllm-mic`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un fixture con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K, etc.) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 para los 10,1 millones de parametros del fixture; el modelo base real requiere del orden de 4-5 GB en bfloat16.
- GPU recomendadas: cualquier GPU consumer moderna sirve para el fixture; para el modelo base se recomienda una GPU con al menos 8 GB de VRAM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte de bfloat16 o float16 (por ejemplo, RTX 3060 en adelante).
- Opciones de despliegue: vLLM (backend Transformers y codigo de modelo propio), y por extension cualquier cargador compatible con safetensors y la clase `Qwen2VLForConditionalGeneration`.
- Latencia y throughput: no disponibles; al ser un fixture de 2 capas, los tiempos no son representativos del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| Qwen2-VL-2B-Instruct-vllm-mic (este) | 10,1 M (fixture) | no disponible | no disponible | Artefacto de prueba para contratos de vLLM |
| Qwen/Qwen2-VL-2B-Instruct | ~2,2 B | contexto largo (valor no disponible en esta ficha) | no disponible en la informacion proporcionada | Modelo multimodal real para inferencia |
| Otros fixtures de transformers-mic | variable (reducidos) | no disponible | no disponible | Pruebas de integracion de otros modelos |

La comparacion relevante es con el checkpoint original: el fixture no sustituye al modelo base en produccion, solo reproduce su estructura para pruebas. Frente a otros fixtures del mismo proyecto, la diferencia esta en el modelo cubierto y en la clave de fixture.

## Limitaciones y advertencias

- Pesos aleatorios: las salidas no tienen significado; no debe usarse para generar texto, responder preguntas ni ninguna tarea real.
- Etiquetado como `test-artifact`: esta excluido deliberadamente de las busquedas de modelos candidatos y no debe promocionarse como modelo.
- Licencia no disponible: el fichero `LICENSE` se copia del modelo base, pero la ficha no especifica su contenido; verificar antes de cualquier uso.
- Contexto e idiomas no documentados para el fixture; no asumir los valores del modelo base sin comprobarlos.
- El fixture solo cubre checkpoints con ficheros de procesador identicos byte a byte y config coincidente tras la reduccion; no es un sustituto general del modelo base.
- No apto para produccion: no hay garantia de calidad, sesgos ni alucinaciones medibles, porque no ha habido entrenamiento.
- La reduccion a 2 capas en la torre de texto cambia el comportamiento numerico respecto al modelo completo, por lo que los resultados de las pruebas no son extrapolables en rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/Qwen2-VL-2B-Instruct-vllm-mic
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Manifiesto de contrato: https://huggingface.co/huggingface-mic-temp/Qwen2-VL-2B-Instruct-vllm-mic/blob/main/integration.json
- Uso en vLLM (backend Transformers): https://huggingface.co/huggingface-mic-temp/Qwen2-VL-2B-Instruct-vllm-mic/blob/main/integrations/vllm/transformers/usage.md
- Expectativas en vLLM (backend Transformers): https://huggingface.co/huggingface-mic-temp/Qwen2-VL-2B-Instruct-vllm-mic/tree/main/integrations/vllm/transformers/expectations
- Uso en vLLM (codigo de modelo propio): https://huggingface.co/huggingface-mic-temp/Qwen2-VL-2B-Instruct-vllm-mic/blob/main/integrations/vllm/vllm/usage.md
- Expectativas en vLLM (codigo de modelo propio): https://huggingface.co/huggingface-mic-temp/Qwen2-VL-2B-Instruct-vllm-mic/tree/main/integrations/vllm/vllm/expectations
- Procedencia del fixture: https://huggingface.co/huggingface-mic-temp/Qwen2-VL-2B-Instruct-vllm-mic/blob/main/build.json
- Como se redujo el fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/Qwen2-VL-2B-Instruct-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de reduccion: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
