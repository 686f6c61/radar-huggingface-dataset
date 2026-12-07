# huggingface-mic-temp/gemma-2-2b-it-vllm-mic

## Resumen

`gemma-2-2b-it-vllm-mic` es un artefacto de prueba publicado por la cuenta `huggingface-mic-temp`, un repositorio temporal vinculado al proyecto transformers-mic de Hugging Face. No es un modelo entrenado ni utilizable para inferencia real: es un "fixture" reducido que reproduce la arquitectura `Gemma2ForCausalLM` con solo 16.458.304 parámetros (frente a los aproximadamente 2.600 millones del modelo base `google/gemma-2-2b-it`), pensado para validar contratos de integración con vLLM y con el backend de Transformers.

El artefacto conserva los nombres de tensores del checkpoint original, copia byte a byte los ficheros de procesador (tokenizer, `generation_config.json`, `special_tokens_map.json`, etc.) y carga pesos aleatorios con semilla 0 en bfloat16. Su propósito es servir como banco de pruebas reproducible para comprobar que una integración concreta (en este caso, vLLM) se comporta igual con un modelo diminuto que con el real, sin necesidad de descargar ni ejecutar los pesos completos.

Es relevante únicamente en el contexto de desarrollo e integración de frameworks de inferencia: permite ejecutar tests de contrato en CI con un repositorio de 0,1 GB y tiempos de carga mínimos. Cualquier uso como modelo de lenguaje es inapropiado, ya que sus pesos son aleatorios y no ha recibido entrenamiento alguno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma2ForCausalLM (transformer decoder-only, variante Gemma 2) |
| Parametros totales | 16.458.304 (fixture reducido; el modelo base tiene ~2,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de la config del base, no verificada) |
| Tipos de cuantizacion | no disponible; pesos guardados en bfloat16 |
| Idiomas soportados | no disponibles (tokenizer copiado del base Gemma 2) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture replica la arquitectura `Gemma2ForCausalLM` con una configuración reducida: `num_hidden_layers = 2`, aplicando la regla genérica de reducción de `sweep.py` del repositorio transformers-mic. Mantiene los mismos nombres de tensores que el checkpoint real de `google/gemma-2-2b-it`, de modo que cualquier código que cargue el modelo real puede cargar el fixture sin cambios en el mapeo de pesos. Los ficheros de procesador (`tokenizer.json`, `tokenizer.model`, `tokenizer_config.json`, `special_tokens_map.json`, `generation_config.json`) se copiaron byte a byte del modelo base.

No hubo entrenamiento. Los pesos son aleatorios con semilla 0 y superaron una puerta de sensibilidad a la entrada: cada perturbación de las entradas del contrato movía los logits al menos 0,001 (la más débil, `input_ids:roll_batch`, con 0,271). El modelo es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. La clave de fixture `4f84c440641f` agrupa todos los checkpoints cuyos ficheros de procesador son idénticos y cuya config coincide tras la reducción.

## Capacidades

- No dispone de capacidades reales de generación de texto, razonamiento, código, matemáticas o visión: los pesos son aleatorios.
- Sirve como contrato de integración para vLLM (backend Transformers y código propio de vLLM) y para el backend de Transformers.
- Permite validar la carga de safetensors, el mapeo de nombres de tensores y la compatibilidad del tokenizer con el modelo base.
- Útil para tests de CI que comprueben forward pass, backward pass y estabilidad numérica en float32, bfloat16 y float16.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma funcional.
- Capacidades multilingües: no aplicables (tokenizer heredado, pero sin pesos entrenados).

## Casos de uso

- Tests de contrato en CI para integraciones con vLLM: ejecutar el fixture en pipelines de integración continua para verificar que la integración carga el modelo, mapea tensores y produce logits finitos sin descargar los 2,6 mil millones de parámetros del base.
- Validación de compatibilidad de tokenizer: comprobar que el pipeline de preprocesado del framework produce los mismos `input_ids` con el fixture que con el checkpoint real, gracias a la copia byte a byte de los ficheros de procesador.
- Pruebas de regresión de backend Transformers frente a vLLM: comparar salidas (logits) entre ambos backends con el mismo fixture para detectar divergencias en la implementación de la arquitectura Gemma 2.
- Desarrollo de nuevas reglas de reducción de modelos: usar el fixture como caso de referencia para validar `sweep.py` y la lógica de shrink aplicada a arquitecturas decoder-only.
- Verificación de estabilidad numérica: ejecutar forward, loss y gradientes en float32, bfloat16 y float16 para asegurar que la integración no produce NaN ni infinitos en ninguno de los dtypes soportados.
- Documentación ejecutable de expectativas de framework: los directorios `integrations/vllm/transformers/expectations` y `integrations/vllm/vllm/expectations` permiten a los contribuidores comprobar el comportamiento esperado de cada backend sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo es un artefacto de prueba con pesos aleatorios, por lo que cualquier métrica de calidad (MMLU, HumanEval, GSM8K) carecería de significado.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en bfloat16 (16,5 M de parámetros); el repositorio ocupa 0,1 GB en disco.
- GPU recomendadas: cualquier GPU con soporte de bfloat16; también funciona en CPU para tests de contrato.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: vLLM (backend Transformers y código propio), Transformers con backend PyTorch; llama.cpp y Ollama no están contemplados en la documentación del fixture.
- Latencia y throughput: no disponibles; al ser un modelo de 2 capas, la latencia será mínima y dominada por el overhead del framework, no por el cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-2-2b-it-vllm-mic | 16,5 M (fixture) | no disponible | Test de contrato vLLM/Transformers | no disponible | Hugging Face (repo temporal) |
| google/gemma-2-2b-it | ~2,6 mil millones | 8.192 tokens (según model card pública de Gemma 2) | Modelo instructivo real | Gemma Terms of Use | Hugging Face |
| Fixtures equivalentes de transformers-mic | variable (reducidos) | no disponible | Tests de contrato de otras arquitecturas | no disponible | Hugging Face (cuenta huggingface-mic-temp) |

La comparación con modelos de la misma categoría (fixtures de test) solo es posible dentro del ecosistema transformers-mic; no hay alternativas públicas equivalentes fuera de ese proyecto.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y no han sido entrenados; cualquier salida de texto será incoherente.
- Etiquetado explícitamente como `test-artifact` para excluirlo de búsquedas de modelos candidatos; no debe desplegarse en producción.
- La licencia no está declarada en el repositorio; el modelo base `google/gemma-2-2b-it` está sujeto a los Gemma Terms of Use, pero la aplicabilidad al fixture no se especifica.
- El repositorio es temporal (`huggingface-mic-temp`) y puede desaparecer o cambiar sin aviso.
- La longitud de contexto no está verificada en la información disponible; se hereda de la configuración del base pero no se documenta en el fixture.
- No se han publicado evaluaciones de sesgo, alucinación o robustez, ni tendrían sentido con pesos aleatorios.
- El uso comercial no está contemplado; el artefacto está pensado para CI y desarrollo de frameworks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/gemma-2-2b-it-vllm-mic
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Manifiesto de contrato (`integration.json`): https://huggingface.co/huggingface-mic-temp/gemma-2-2b-it-vllm-mic/blob/main/integration.json
- Uso de vLLM con backend Transformers: https://huggingface.co/huggingface-mic-temp/gemma-2-2b-it-vllm-mic/blob/main/integrations/vllm/transformers/usage.md
- Expectativas de vLLM con backend Transformers: https://huggingface.co/huggingface-mic-temp/gemma-2-2b-it-vllm-mic/tree/main/integrations/vllm/transformers/expectations
- Uso de vLLM con código propio: https://huggingface.co/huggingface-mic-temp/gemma-2-2b-it-vllm-mic/blob/main/integrations/vllm/vllm/usage.md
- Expectativas de vLLM con código propio: https://huggingface.co/huggingface-mic-temp/gemma-2-2b-it-vllm-mic/tree/main/integrations/vllm/vllm/expectations
- Procedencia del fixture (`build.json`): https://huggingface.co/huggingface-mic-temp/gemma-2-2b-it-vllm-mic/blob/main/build.json
- Explicación del proceso de reducción: https://huggingface-mic-mic-coverage.static.hf.space/shrink/gemma-2-2b-it-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de construcción de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla de reducción (`sweep.py`): https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
