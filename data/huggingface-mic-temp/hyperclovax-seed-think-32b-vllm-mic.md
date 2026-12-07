# huggingface-mic-temp/HyperCLOVAX-SEED-Think-32B-vllm-mic

## Resumen

HyperCLOVAX-SEED-Think-32B-vllm-mic es un artefacto de test publicado por la cuenta huggingface-mic-temp, no un modelo utilizable. Se trata de un "fixture" reducido de 9,8 millones de parametros construido a partir del modelo real naver-hyperclovax/HyperCLOVAX-SEED-Think-32B, que conserva la misma arquitectura (HyperCLOVAXVisionV2ForConditionalGeneration) pero con solo 2 capas ocultas en el componente de texto. Su proposito es servir de contrato ejecutable para validar integraciones con vLLM y el backend de Transformers.

El repositorio empaqueta en un solo lugar los pesos reducidos, ejemplos de uso ejecutables y las expectativas de framework (integration.json, usage.md, expectations), de modo que los mantenedores de vLLM o Transformers puedan comprobar que su implementacion reproduce el comportamiento esperado sobre la arquitectura HyperCLOVAX. Los ficheros de procesador (tokenizer, chat template, generation config) se copian byte a byte del checkpoint original para garantizar fidelidad.

Es relevante unicamente como herramienta de ingenieria: lleva la etiqueta test-artifact para excluirlo de busquedas de modelos candidatos y sus pesos estan sobreajustados al paso de entrenamiento del contrato (100 pasos), por lo que no genera texto coherente. No debe confundirse con el modelo de 32B de Naver, del que solo hereda la estructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperCLOVAXVisionV2ForConditionalGeneration (transformer multimodal reducido) |
| Parametros totales | 9.777.408 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el repo incluye un fichero LICENSE copiado del modelo base) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture replica la clase HyperCLOVAXVisionV2ForConditionalGeneration del checkpoint naver-hyperclovax/HyperCLOVAX-SEED-Think-32B, pero con la configuracion reducida mediante la regla generica de sweep.py: el componente de texto queda en 2 capas ocultas (num_hidden_layers 2). Los nombres de tensor coinciden exactamente con los del checkpoint real, de modo que cualquier cargador que funcione con el original deberia funcionar con el fixture y viceversa. Los ficheros de procesador (tokenizer.json, merges.txt, vocab.json, chat_template.jinja, generation_config.json, processor_config.json, special_tokens_map.json, added_tokens.json) se copian sin modificacion.

No hay entrenamiento real: los pesos se sobreajustan al paso de entrenamiento del contrato (100 pasos) para superar la puerta de sensibilidad a la entrada. Los pesos aleatorios fallaban esa puerta (attention_mask:all_ones movia los logits solo 0,00061 frente a un umbral de 0,001). El fixture se guarda en bfloat16, el dtype por defecto del modelo base, y se verifica que es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. El build queda registrado en build.json con fuentes fijadas, resultados de las puertas y hashes de ficheros.

## Capacidades

- No genera texto coherente: es un artefacto de test con pesos sobreajustados a un unico paso de entrenamiento.
- Sirve como contrato ejecutable para validar la integracion de vLLM con el backend de Transformers sobre la arquitectura HyperCLOVAX.
- Reproduce la interfaz de procesador del modelo base (tokenizer, chat template, generation config) de forma byte a byte.
- Mantiene los mismos nombres de tensor que el checkpoint real, lo que permite probar cargadores y pipelines sin descargar los 32B.
- Verificado como finito en float32, bfloat16 y float16 (forward, loss y gradientes).
- No soporta tool calling, agentes, vision real ni capacidades multilingues mas alla de lo que impone el procesador heredado.

## Casos de uso

- Validacion de integraciones con vLLM: ejecutar el fixture contra la implementacion de vLLM para comprobar que el contrato (integration.json y expectations) se cumple antes de probar con el modelo real de 32B.
- CI de Transformers: usar el fixture en la suite de pruebas para detectar regresiones en la carga de HyperCLOVAXVisionV2ForConditionalGeneration sin coste de GPU.
- Desarrollo de cargadores personalizados: comprobar que un loader propio resuelve los nombres de tensor y el dtype bfloat16 correctamente comparando con el fixture.
- Pruebas de pipeline multimodal: verificar que el processor_config y el chat template se aplican igual que en el modelo base, ya que los ficheros son identicos.
- Reproduccion de builds: reconstruir el fixture con build_fixtures.py y comparar hashes contra build.json para auditar cambios en el contrato.
- Formacion de mantenedores: disponer de un ejemplo minimo y ejecutable de como se define un contrato de framework para un modelo grande sin necesidad de infraestructura de 32B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en bfloat16 para los 9,8M de parametros; cabe en cualquier GPU consumer.
- GPU recomendadas: cualquiera con soporte bfloat16 (RTX 30xx/40xx, A100, H100); tambien CPU para pruebas de carga.
- Cabe en GPU consumer: si, sin restricciones practicas.
- Opciones de despliegue: vLLM (backend Transformers, segun las usage.md del repo), Transformers nativo; llama.cpp y Ollama no estan documentados para esta arquitectura.
- Latencia y throughput: no disponibles; al ser un artefacto de test no se publican mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperCLOVAX-SEED-Think-32B-vllm-mic (este) | 9,8M | no disponible | Fixture de test para contrato vLLM | no disponible | Hugging Face (repo publico) |
| naver-hyperclovax/HyperCLOVAX-SEED-Think-32B | 32B (nominal) | no disponible | Modelo real multimodal de Naver | no disponible | Hugging Face |
| Fixtures equivalentes de otros modelos | variable (reducidos) | no disponible | Contratos de integracion | no disponible | Repos huggingface-mic-temp |

## Limitaciones y advertencias

- No es un modelo usable: los pesos estan sobreajustados a 100 pasos y no producen texto coherente.
- Etiquetado como test-artifact para excluirlo de busquedas de modelos candidatos; no debe desplegarse en produccion.
- La licencia no esta declarada en el repo; el fichero LICENSE copiado del modelo base puede imponer restricciones que deben revisarse antes de cualquier reutilizacion.
- Los datos de contexto, idiomas y cuantizacion no estan disponibles en la informacion proporcionada.
- Solo cubre checkpoints con ficheros de procesador identicos y config coincidente tras el shrink (fixture key 19895956a1a8); no sirve para validar variantes con otro procesador.
- La fidelidad se limita a la interfaz (nombres de tensor, dtype, processor); el comportamiento numerico no representa al modelo de 32B.

## Enlaces

- Repositorio del fixture: https://huggingface.co/huggingface-mic-temp/HyperCLOVAX-SEED-Think-32B-vllm-mic
- Modelo base: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Think-32B
- Como se redujo el fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/HyperCLOVAX-SEED-Think-32B-vllm-mic.html
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla de shrink (sweep.py): https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
