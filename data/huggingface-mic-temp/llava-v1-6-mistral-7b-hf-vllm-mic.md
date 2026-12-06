# huggingface-mic-temp/llava-v1.6-mistral-7b-hf-vllm-mic

## Resumen

`llava-v1.6-mistral-7b-hf-vllm-mic` es un artefacto de prueba (fixture) publicado en Hugging Face por la organizacion `huggingface-mic-temp`, no un modelo entrenado ni utilizable para inferencia real. Se trata de una version reducida artificialmente del modelo multimodal LLaVA-NeXT basado en Mistral 7B (`llava-hf/llava-v1.6-mistral-7b-hf`), con solo 4,3 millones de parametros en lugar de los aproximadamente 7.600 millones del original. Su proposito es servir como fixture de integracion para validar contratos de ejecucion en vLLM y en el backend de Transformers.

El repositorio combina los pesos reducidos con manifiestos de contrato (`integration.json`), documentacion de uso por framework y expectativas de comportamiento, de modo que los desarrolladores de vLLM y Transformers pueden verificar que su codigo de carga y ejecucion funciona correctamente sin necesidad de descargar ni ejecutar el checkpoint completo. La arquitectura se mantiene (`LlavaNextForConditionalGeneration`), pero con solo 2 capas en el encoder visual y 2 capas en el modelo de texto.

Es relevante exclusivamente en el contexto de ingenieria de frameworks: no debe confundirse con un modelo de vision-lenguaje funcional. El autor lo etiqueta explicitamente como `test-artifact` y lo excluye de las busquedas de modelos candidatos. Cualquier evaluacion de capacidades, calidad o rendimiento sobre este repositorio carece de sentido, ya que los pesos son aleatorios (semilla 17) y nunca se entrenaron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlavaNextForConditionalGeneration (vision encoder + modelo de lenguaje, reducido) |
| Parametros totales | 4.328.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en float16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El fixture replica la arquitectura LLaVA-NeXT del checkpoint base `llava-hf/llava-v1.6-mistral-7b-hf`, que combina un encoder visual con un modelo de lenguaje Mistral 7B. Para reducir el tamano, se aplico la regla generica de `sweep.py` del repositorio `transformers-mic`: el encoder visual queda con 2 capas ocultas y el modelo de texto con 2 capas ocultas. Los nombres de tensores coinciden exactamente con los del checkpoint real, lo que permite validar rutas de carga sin ambiguedad. Los ficheros del procesador (`tokenizer.json`, `tokenizer.model`, `preprocessor_config.json`, `processor_config.json`, `chat_template.json`, entre otros) se copiaron byte a byte desde el modelo original.

No hubo entrenamiento. Los pesos son aleatorios con semilla 17 y se aceptaron porque superaron una puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato movia los logits al menos 0,001 (el caso mas debil, `pixel_values:halve`, produjo 0,0491). El modelo es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. El fixture se identifica con la clave `8a5fee7fc6c7` y cubre todos los checkpoints cuyos ficheros de procesador sean identicos byte a byte y cuya config coincida tras el proceso de reduccion.

## Capacidades

- No es un modelo funcional: no genera texto, no razona, no procesa imagenes de forma util.
- Sirve como fixture de integracion para validar la carga y ejecucion de `LlavaNextForConditionalGeneration` en vLLM (tanto con backend Transformers como con el codigo propio de vLLM).
- Permite verificar contratos de entrada/salida: formas de tensores, nombres de parametros, comportamiento del procesador y sensibilidad de logits ante perturbaciones.
- No dispone de soporte real de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al carecer de pesos entrenados.
- No incluye modo thinking, vision real ni audio: el encoder visual existe estructuralmente pero sus pesos son aleatorios.

## Casos de uso

- Validacion de integracion en vLLM: cargar el fixture con el backend Transformers y con el codigo nativo de vLLM para comprobar que ambas rutas producen formas de salida coherentes sin descargar el checkpoint de 7B.
- Pruebas de CI/CD en frameworks: ejecutar tests de regresion de carga de modelos multimodales en pipelines de integracion continua con un artefacto de pocos megabytes.
- Verificacion de contratos de procesador: comprobar que los ficheros de tokenizer y preprocessor copiados byte a byte se cargan correctamente en distintas versiones de Transformers.
- Desarrollo de herramientas de inspeccion de modelos: validar utilidades que leen nombres de tensores y configuraciones de `LlavaNextForConditionalGeneration` sin coste de almacenamiento.
- Reproduccion de fixtures: reconstruir el artefacto con `python example/build_fixtures.py --fixture llava-v1.6-mistral-7b-hf-vllm-mic` y comparar hashes registrados en `build.json`.
- Pruebas de robustez numerica: verificar que forward, loss y gradientes son finitos en float32, bfloat16 y float16 en el entorno de destino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de prueba con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K, etc.) seria meaningless y no se reporta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los 4,3 millones de parametros en float16 (el repositorio ocupa 0,0 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio), Transformers con `LlavaNextForConditionalGeneration`. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un fixture de test no se caracterizan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-v1.6-mistral-7b-hf-vllm-mic | 4,3 M | no disponible | Fixture de test | no disponible | Hugging Face |
| llava-hf/llava-v1.6-mistral-7b-hf | ~7,6 B | no disponible en esta ficha | Vision-lenguaje real | no disponible | Hugging Face |
| Otros fixtures `*-mic` de huggingface-mic-temp | variable (reducidos) | no disponible | Fixtures de integracion | no disponible | Hugging Face |

La comparacion solo tiene sentido frente al checkpoint base del que deriva: mismo grafo y mismos nombres de tensores, pero con capacidades reales en el original y ninguna en el fixture.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y no han sido entrenados; las salidas carecen de significado.
- Etiquetado como `test-artifact` por el autor para excluirlo de busquedas de modelos candidatos; no debe desplegarse en produccion.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin consultar el repositorio del modelo base.
- Idiomas no disponibles: no procede evaluacion multilingue.
- Contexto no disponible: la configuracion reducida no refleja la ventana del modelo original.
- Riesgo de confusion: el nombre puede llevar a pensar que es el LLaVA-NeXT real; verificar siempre el numero de parametros (4,3 M frente a ~7,6 B).
- Solo cubre checkpoints con procesador byte-identico y config coincidente tras la reduccion; no sustituye pruebas con pesos reales para validar calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/llava-v1.6-mistral-7b-hf-vllm-mic
- Modelo base: https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de reduccion `sweep.py`: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion `build_fixtures.py`: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Documentacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/llava-v1.6-mistral-7b-hf-vllm-mic.html
