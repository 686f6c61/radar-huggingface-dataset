# huggingface-mic-temp/gemma-3n-E2B-it-vllm-mic

## Resumen

`gemma-3n-E2B-it-vllm-mic` es un artefacto de prueba (fixture) publicado por la organización `huggingface-mic-temp`, no un modelo entrenado ni utilizable. Se trata de una versión "adelgazada" del modelo `google/gemma-3n-E2B-it` de Google, reducida a 51.492.912 parámetros (frente a los aproximadamente 2.000 millones del original) mediante la regla genérica de reducción de `sweep.py` del repositorio `transformers-mic`. Su propósito es servir como fixture de integración para validar el contrato de ejecución de vLLM con el modelo Gemma 3n.

El repositorio conserva la arquitectura `Gemma3nForConditionalGeneration` pero con solo 4 capas ocultas en la torre de texto, pesos aleatorios (semilla 17) y los ficheros de procesador copiados byte a byte del checkpoint real de Google. Los pesos aleatorios superaron una puerta de sensibilidad a la entrada: cada perturbación de las entradas del contrato movió los logits al menos 0,001, de modo que no fue necesario entrenamiento alguno para que el fixture fuese funcional a efectos de prueba.

Es relevante ahora porque los equipos que integran Gemma 3n en vLLM necesitan fixtures ligeros y deterministas que reproduzcan los nombres de tensores, la configuración y el procesador del modelo real sin descargar ni ejecutar los pesos completos. Sin embargo, no debe confundirse con un modelo de producción: está etiquetado explícitamente como `test-artifact` para excluirlo de búsquedas de modelos candidatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Gemma3nForConditionalGeneration` (transformer multimodal, config reducida) |
| Parámetros totales | 51.492.912 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat16 (guardado por defecto); float32 y float16 verificados como finitos |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture reproduce la clase `Gemma3nForConditionalGeneration` del modelo original de Google, pero con la configuración reducida por la regla genérica de `sweep.py`: la torre de texto queda con `num_hidden_layers = 4`. Los nombres de tensores coinciden exactamente con los del checkpoint real, lo que permite validar el mapeo de pesos y la carga del modelo en vLLM sin necesidad de los pesos completos. Los ficheros de procesador (`chat_template.jinja`, `generation_config.json`, `preprocessor_config.json`, `processor_config.json`, `special_tokens_map.json`, `tokenizer.json`, `tokenizer.model`, `tokenizer_config.json`) se copiaron byte a byte desde `google/gemma-3n-E2B-it`, de modo que el pipeline de tokenización y preprocesado es idéntico al del modelo de referencia.

No hubo entrenamiento. Los pesos son aleatorios con semilla 17 y se validaron mediante una puerta de sensibilidad a la entrada: cada perturbación de las entradas del contrato provocó un cambio en los logits de al menos 0,001 (el caso más débil, `attention_mask:all_ones`, produjo 0,118). El fixture se guardó en bfloat16, el dtype con el que carga por defecto el modelo original, y se verificó que la forward pass, la pérdida y los gradientes son finitos en float32, bfloat16 y float16. El repositorio incluye además un manifiesto de contrato (`integration.json`), expectativas de vLLM para el backend de Transformers y para el código propio de vLLM, y metadatos de procedencia (`build.json`) con fuentes fijadas y hashes de ficheros.

## Capacidades

- No es un modelo funcional: al tener pesos aleatorios, no genera texto coherente ni razona.
- Sirve como fixture de integración para validar la carga de `Gemma3nForConditionalGeneration` en vLLM.
- Reproduce los nombres de tensores del checkpoint real, útil para probar mapeos de pesos.
- Incluye el procesador y el tokenizador reales de Gemma 3n E2B-it, por lo que valida el pipeline de tokenización.
- Permite probar el contrato de uso de vLLM con backend de Transformers y con el código propio de vLLM.
- Verificado como finito en float32, bfloat16 y float16 (forward, pérdida y gradientes).
- No soporta tool calling, agentes, visión ni capacidades multilingües reales, al carecer de pesos entrenados.

## Casos de uso

- Validación de integración en vLLM: cargar el fixture con el backend de Transformers y con el código propio de vLLM para comprobar que el contrato de ejecución se cumple antes de usar los pesos completos de Gemma 3n E2B-it.
- Pruebas de CI/CD de pipelines de inferencia: al ocupar 0,1 GB, el fixture se puede descargar y ejecutar en runners de integración continua sin GPU de gran capacidad, verificando que el mapeo de pesos y la configuración son correctos.
- Desarrollo de herramientas de conversión de formatos: sirve para probar scripts que convierten safetensors a GGUF u otros formatos, ya que conserva los nombres de tensores del modelo real.
- Validación de tokenizadores y plantillas de chat: al copiar byte a byte los ficheros de procesador de Gemma 3n E2B-it, permite probar plantillas de chat y tokenización sin depender del checkpoint completo.
- Pruebas de sensibilidad y determinismo: la puerta de sensibilidad a la entrada documentada permite verificar que las perturbaciones de entrada afectan a los logits, útil para tests de regresión en frameworks de inferencia.
- Reproducción de entornos de investigación: investigadores que necesitan reproducir el contrato de Gemma 3n en entornos con recursos limitados pueden usar el fixture para validar su infraestructura antes de escalar al modelo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (51,5 M de parámetros), aunque el modelo no produce salidas útiles.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU, dado el tamaño reducido.
- Cabe en cualquier GPU consumer y en la mayoría de entornos CPU.
- Opciones de despliegue: vLLM (backend de Transformers y código propio de vLLM, según el contrato del repositorio), y potencialmente llama.cpp u Ollama si se convierte el formato.
- Latencia y throughput: no disponibles; al ser un fixture de prueba, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Propósito |
|---|---|---|---|---|---|
| `gemma-3n-E2B-it-vllm-mic` (este) | 51,5 M (reducido) | no disponible | no disponible | Hugging Face | Fixture de prueba |
| `google/gemma-3n-E2B-it` | ~2.000 M (aproximado) | no disponible | Gemma Terms of Use (según el modelo base) | Hugging Face | Modelo multimodal de producción |
| `google/gemma-3n-E4B-it` | ~4.000 M (aproximado) | no disponible | Gemma Terms of Use | Hugging Face | Modelo multimodal de producción |

La comparación con otros fixtures de la organización `huggingface-mic-temp` no está disponible en la información proporcionada. El único comparable directo es el modelo base del que deriva, `google/gemma-3n-E2B-it`, del que este fixture hereda arquitectura, procesador y nombres de tensores pero no los pesos entrenados.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y las salidas no tienen sentido.
- Etiquetado como `test-artifact` para excluirlo de búsquedas de modelos candidatos; no debe desplegarse en producción.
- La licencia no está disponible en la información proporcionada; el modelo base se distribuye bajo Gemma Terms of Use, pero no se confirma que este fixture herede dicha licencia.
- No se dispone de información sobre sesgos, alucinaciones o limitaciones idiomáticas, al no ser un modelo entrenado.
- El contexto máximo no está documentado en la información disponible.
- El repositorio solo incluye pesos, uso y expectativas; otros ficheros deben regenerarse con `python example/build_fixtures.py --fixture gemma-3n-E2B-it-vllm-mic`.
- Cualquier uso comercial debe verificar previamente la licencia aplicable al modelo base y al fixture.

## Enlaces

- [Hugging Face: huggingface-mic-temp/gemma-3n-E2B-it-vllm-mic](https://huggingface.co/huggingface-mic-temp/gemma-3n-E2B-it-vllm-mic)
- [Modelo base: google/gemma-3n-E2B-it](https://huggingface.co/google/gemma-3n-E2B-it)
- [Manifiesto de contrato (integration.json)](integration.json)
- [Uso de vLLM con backend de Transformers](integrations/vllm/transformers/usage.md)
- [Expectativas de vLLM con backend de Transformers](integrations/vllm/transformers/expectations)
- [Uso de vLLM con código propio de vLLM](integrations/vllm/vllm/usage.md)
- [Expectativas de vLLM con código propio de vLLM](integrations/vllm/vllm/expectations)
- [Procedencia del fixture (build.json)](build.json)
- [Cómo se redujo el fixture](https://huggingface-mic-mic-coverage.static.hf.space/shrink/gemma-3n-E2B-it-vllm-mic.html)
- [Repositorio transformers-mic (sweep.py)](https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py)
- [Repositorio transformers-mic (build_fixtures.py)](https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py)
