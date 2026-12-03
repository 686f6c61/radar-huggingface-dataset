# huggingface-mic/whisper-tiny-mic

## Resumen

`whisper-tiny-mic` es un artefacto de test publicado por la organización `huggingface-mic`, no un modelo entrenado para uso real. Se trata de un fixture "slim" derivado de `openai/whisper-tiny` mediante la herramienta `build_fixtures.py` del repositorio `transformers-mic`, con el objetivo de servir como contrato de integración (Model Integration Contract, MIC) para la ruta de uso `WhisperProcessor + WhisperForConditionalGeneration.generate` en transcripción de inglés por lotes.

El modelo conserva la arquitectura `WhisperForConditionalGeneration` pero con una configuración reducida (2 capas de encoder y 2 de decoder en lugar de las del checkpoint original), lo que resulta en 3.639.104 parámetros totales. Los ficheros de procesador (tokenizer, `preprocessor_config.json`, `generation_config.json`, etc.) se copian byte a byte desde `openai/whisper-tiny`, de modo que el contrato de entrada/salida sea idéntico al del modelo real.

Su relevancia es exclusivamente para el desarrollo y verificación de integraciones de Transformers: permite ejecutar tests de contrato rápidos y deterministas sin descargar los pesos completos de Whisper. El propio autor lo etiqueta como `test-artifact` y pide explícitamente excluirlo de la búsqueda de modelos candidatos. No debe emplearse en producción ni para inferencia real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer, `WhisperForConditionalGeneration`) con configuración reducida: 2 capas de encoder y 2 de decoder |
| Parametros totales | 3.639.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no especificada en la información proporcionada) |
| Tipos de cuantizacion | no disponible (el fixture es finito en float32, bfloat16 y float16) |
| Idiomas soportados | inglés (ruta de uso declarada: "English transcription, batched") |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un `WhisperForConditionalGeneration` con la misma arquitectura que `openai/whisper-tiny` pero con el número de capas reducido mediante la regla genérica de `sweep.py` (encoder_layers=2, decoder_layers=2). Los nombres de tensores coinciden con los del checkpoint real, de modo que el fixture puede cargarse con el mismo código que el modelo original. Los ficheros de procesador (`added_tokens.json`, `generation_config.json`, `merges.txt`, `normalizer.json`, `preprocessor_config.json`, `special_tokens_map.json`, `tokenizer.json`, `tokenizer_config.json`, `vocab.json`) se copian byte a byte desde `openai/whisper-tiny`.

No ha habido entrenamiento en el sentido habitual: el fixture se ha sobreajustado al paso de entrenamiento del contrato durante 200 pasos. Los pesos aleatorios fallaron la puerta de sensibilidad a la entrada (`input_features:reverse` movía los logits solo 8.6e-05, por debajo del umbral de 0.001), por lo que se aplicó este sobreajuste para que el fixture produzca salidas deterministas y verificables en las comprobaciones del contrato. La clave de fixture es `71360928908b`.

## Capacidades

- Generación de transcripciones de audio en inglés mediante `WhisperProcessor` + `WhisperForConditionalGeneration.generate`, en modo por lotes (batched).
- Salidas verificadas por el contrato: `generated_tokens`, `generated_text`, `label_logprobs`, `timestamped_tokens`, `timestamped_text`, `max_length_tokens`, `assisted_tokens`, `longform_tokens`, `continued_longform_tokens`.
- Soporte de decodificación asistida (assisted decoding) a nivel de contrato.
- Soporte de transcripción de audio largo (longform) y longform continuado, según las salidas verificadas.
- Entrenamiento verificable: `training.loss`, `training.gradients`, `training.updated`.
- Comprobación de claves de configuración del extractor de características (`feature_extractor_config_keys`).
- No soporta tool calling, agentes, visión, audio más allá de la transcripción, ni capacidades multilingües (la ruta declarada es solo inglés).

## Casos de uso

- Test de contrato en CI para Transformers: el fixture permite ejecutar la suite de integración de Whisper en cada PR sin descargar el checkpoint completo, verificando que `WhisperProcessor` y `generate` producen las salidas esperadas.
- Verificación de regresiones en el pipeline de transcripción: al fijar el repositorio por revisión, cualquier cambio en el código de Transformers que altere `generated_tokens` o `generated_text` se detecta de forma determinista.
- Validación de decodificación asistida: las salidas `assisted_tokens` permiten comprobar que la ruta de assisted decoding sigue funcionando tras refactorizaciones.
- Pruebas de audio largo: `longform_tokens` y `continued_longform_tokens` permiten testear el chunking y la continuación de transcripciones sin coste de cómputo elevado.
- Test de entrenamiento y retropropagación: `training.loss`, `training.gradients` y `training.updated` verifican que el grafo de entrenamiento es finito y actualiza pesos en float32, bfloat16 y float16.
- Validación de compatibilidad de procesador: `feature_extractor_config_keys` comprueba que la configuración del extractor de características coincide con la esperada por el framework.
- Desarrollo de nuevas integraciones (por ejemplo, un backend de inferencia alternativo): el manifiesto `integration.json` define puntos de entrada, variantes y reglas de comparación reutilizables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas de calidad (WER, MMLU, etc.); el fixture está sobreajustado a un paso de entrenamiento concreto y no pretende reproducir el rendimiento de `openai/whisper-tiny`.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 3,6 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en float32 para los pesos, más overhead del procesador de audio).
- GPU recomendadas: cualquiera; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: Transformers (ruta declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles; al ser un fixture de test, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Naturaleza |
|---|---|---|---|---|---|
| `huggingface-mic/whisper-tiny-mic` | 3.639.104 | no disponible | no disponible | Hugging Face | Fixture de test (no usable) |
| `openai/whisper-tiny` | ~39 M | ventana de audio de 30 s | MIT (según el checkpoint original) | Hugging Face, Transformers | Modelo real de ASR |
| `hf-internal-testing/mic-whisper-tiny-slim` | no disponible | no disponible | no disponible | Hugging Face | Fixture slim interno equivalente |

La comparación relevante es con `openai/whisper-tiny`: mismo procesador y misma arquitectura, pero con un orden de magnitud menos de parámetros y sin capacidad real de transcripción. Frente a `hf-internal-testing/mic-whisper-tiny-slim`, este repositorio empaqueta además el manifiesto de contrato y las expectativas de framework.

## Limitaciones y advertencias

- No es un modelo utilizable: el autor lo declara explícitamente como `test-artifact` y pide excluirlo de la búsqueda de modelos. Las transcripciones que produzca no son fiables.
- Sobreajustado a un paso de entrenamiento concreto (200 pasos); no generaliza a entradas arbitrarias.
- La puerta de sensibilidad a la entrada solo se superó tras el sobreajuste; los pesos aleatorios no la pasaban.
- Idiomas: solo inglés en la ruta de uso declarada.
- Licencia no especificada en la información disponible; verificar antes de cualquier redistribución.
- Un pase de fixture y un pase de checkpoint real tienen alcances distintos: el contrato establece acuerdo sobre entradas fijas y un runtime registrado, no corrección sobre entradas arbitrarias.
- Sesgos y alucinaciones: no aplica de forma significativa al no ser un modelo de producción, pero cualquier salida debe tratarse como no fiable.
- No usar en pipelines de producción, atención al cliente ni generación de código.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic/whisper-tiny-mic
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Fixture slim interno: https://huggingface.co/hf-internal-testing/mic-whisper-tiny-slim
- Manifiesto de contrato: https://huggingface.co/huggingface-mic/whisper-tiny-mic/blob/main/integration.json
- Uso con Transformers: https://huggingface.co/huggingface-mic/whisper-tiny-mic/blob/main/integrations/transformers/usage.md
- Expectativas de Transformers: https://huggingface.co/huggingface-mic/whisper-tiny-mic/tree/main/integrations/transformers/expectations
- Procedencia del fixture: https://huggingface.co/huggingface-mic/whisper-tiny-mic/blob/main/build.json
- Explicación del shrink: https://huggingface-mic-mic-coverage.static.hf.space/shrink/whisper-tiny-mic.html
- Repositorio `transformers-mic`: https://github.com/huggingface/transformers-mic
- Script `sweep.py`: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script `build_fixtures.py`: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
