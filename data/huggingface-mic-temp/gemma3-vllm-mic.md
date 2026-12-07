# huggingface-mic-temp/gemma3-vllm-mic

## Resumen

`gemma3-vllm-mic` es un artefacto de prueba publicado por la organizacion `huggingface-mic-temp` como parte del proyecto transformers-mic. No es un modelo entrenado ni utilizable: se trata de un "fixture" de 17,2 millones de parametros construido a partir de la arquitectura de `google/gemma-3-4b-it` mediante reduccion de capas (2 capas de texto y 2 de vision) y pesos aleatorios con semilla 17. Su proposito es servir como banco de pruebas reproducible para validar contratos de integracion con vLLM y con el backend de Transformers.

El repositorio empaqueta en un unico lugar los pesos reducidos, ejemplos de uso ejecutables y los ficheros de expectativas del framework, de modo que un desarrollador puede comprobar que su pipeline de inferencia (carga de checkpoint, procesado de entradas, forma de los logits) se comporta como se espera con un checkpoint Gemma 3 real, pero sin necesidad de descargar los aproximadamente 8 GB del modelo completo. Los ficheros de procesador (tokenizer, chat template, preprocessor config) se copian byte a byte desde el checkpoint original, lo que preserva la fidelidad del contrato de entrada.

Es relevante unicamente en el contexto de pruebas de integracion y desarrollo de tooling alrededor de Gemma 3. Cualquier uso generativo, de razonamiento o de produccion queda fuera de su alcance por diseno: los pesos son aleatorios y el modelo esta etiquetado explicitamente como `test-artifact` para excluirlo de busquedas de modelos candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3ForConditionalGeneration (transformer multimodal texto+vision, version reducida) |
| Parametros totales | 17.226.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del config reducido; no documentada) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture replica la clase `Gemma3ForConditionalGeneration`, es decir, un transformer multimodal con torre de texto y torre de vision. La reduccion aplicada por la regla generica de `sweep.py` deja el modelo en 2 capas ocultas para texto y 2 para vision, conservando los mismos nombres de tensores que el checkpoint real de `google/gemma-3-4b-it`. Los ficheros de procesador (`tokenizer.json`, `tokenizer.model`, `chat_template.json`, `generation_config.json`, `preprocessor_config.json`, `processor_config.json`, `special_tokens_map.json`, `added_tokens.json`, `tokenizer_config.json`) se copian sin modificacion desde el modelo base.

No hubo entrenamiento. Los pesos se inicializan de forma aleatoria con semilla 17 y se validan mediante una puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato debe mover los logits al menos 0,001. La perturbacion mas debil registrada (`attention_mask:all_ones`) produjo un desplazamiento de 0,268, por encima del umbral. El modelo se guarda en bfloat16 (el dtype por defecto de Gemma 3 4B) y se verifica que es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. La clave del fixture es `20d96aad0182` y cubre todos los checkpoints con ficheros de procesador identicos y config coincidente tras la reduccion.

## Capacidades

- No dispone de capacidades generativas reales: los pesos son aleatorios y no han sido entrenados.
- Ejecuta forward pass con entradas de texto e imagen a traves de la clase `Gemma3ForConditionalGeneration`.
- Reproduce el contrato de entrada de Gemma 3 4B: tokenizacion, chat template y preprocesado de vision identicos al original.
- Sirve para validar integraciones con vLLM (backend Transformers y codigo propio de vLLM) y con Transformers.
- Permite comprobar formas de tensores, dtypes y nombres de parametros frente al checkpoint real.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues funcionales.
- Admite calculo de gradientes y verificacion de finitud numerica en las tres precisiones habituales.

## Casos de uso

- Pruebas de integracion de vLLM: cargar el fixture con el backend Transformers de vLLM y verificar que el pipeline de carga, tokenizacion y generacion de logits no falla antes de pasar al checkpoint real de 4B.
- Validacion de contratos de framework: comparar las expectativas documentadas en `integrations/vllm/transformers/expectations` y `integrations/vllm/vllm/expectations` contra el comportamiento observado en CI, sin descargar 8 GB de pesos.
- Desarrollo de tooling de tokenizacion: al conservar el tokenizer y el chat template byte a byte, permite probar plantillas de prompt y flujos de mensajes con el mismo comportamiento que Gemma 3 4B.
- Pruebas de preprocesado multimodal: ejercitar la torre de vision y el procesador de imagenes con el mismo `preprocessor_config.json` que el modelo real, util para depurar pipelines de entrada.
- CI/CD de bajo coste: integrar el fixture en pipelines de integracion continua que validen cambios en el codigo de inferencia sin consumir GPU de gran memoria ni ancho de banda de descarga.
- Verificacion de exportacion y serializacion: comprobar que scripts de conversion, empaquetado o carga de safetensors manejan correctamente los nombres de tensor y el dtype bfloat16 del checkpoint original.
- Reproducibilidad de fixtures: reconstruir el artefacto con `python example/build_fixtures.py --fixture gemma3-vllm-mic` y contrastar hashes registrados en `build.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo es un artefacto de prueba con pesos aleatorios, por lo que cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (17,2 M de parametros, unos 34 MB de pesos, mas overhead de activaciones y cache).
- GPU recomendadas: cualquier GPU consumer moderna sirve; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio de vLLM, segun los documentos de integracion del repo), Transformers con `Gemma3ForConditionalGeneration`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un fixture, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma3-vllm-mic | 17,2 M | no disponible | Fixture de pruebas | no disponible | Hugging Face |
| google/gemma-3-4b-it | 4 B aprox. | no disponible en esta ficha | Modelo multimodal de produccion | Gemma Terms of Use | Hugging Face |
| Otros fixtures de transformers-mic | variable | no disponible | Pruebas de contrato | no disponible | Hugging Face (org. huggingface-mic-temp) |

La comparacion directa con modelos de la misma categoria no aplica: no existe una categoria de "modelos" para fixtures de prueba. Frente a `google/gemma-3-4b-it`, la diferencia es de tres ordenes de magnitud en parametros y de proposito: uno es un artefacto de validacion, el otro un modelo entrenado.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y no producen texto coherente.
- No debe emplearse en produccion, evaluacion de calidad ni demostraciones.
- No dispone de licencia declarada en la informacion proporcionada; conviene consultar el repositorio antes de cualquier redistribucion.
- El tamano reducido (2 capas de texto y 2 de vision) altera el comportamiento numerico respecto al checkpoint real; no valida rendimiento ni calidad, solo contratos de forma y flujo.
- La longitud de contexto y los idiomas no estan documentados para el fixture.
- Esta etiquetado como `test-artifact` precisamente para excluirlo de busquedas de modelos candidatos; usarlo fuera de ese ambito genera confusion.
- Los enlaces de provenance apuntan a infraestructura estatica de Hugging Face y a un repositorio de GitHub; pueden cambiar sin aviso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/gemma3-vllm-mic
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Manifest de contrato: `integration.json` (en el repo)
- Uso de vLLM con backend Transformers: `integrations/vllm/transformers/usage.md`
- Expectativas de vLLM con backend Transformers: `integrations/vllm/transformers/expectations`
- Uso de vLLM con codigo propio: `integrations/vllm/vllm/usage.md`
- Expectativas de vLLM con codigo propio: `integrations/vllm/vllm/expectations`
- Provenance del fixture: `build.json`
- Documentacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/gemma3-vllm-mic.html
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla de reduccion: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
