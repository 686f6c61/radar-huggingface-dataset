# huggingface-mic/qwen2-audio-vllm-mic

## Resumen

`huggingface-mic/qwen2-audio-vllm-mic` no es un modelo entrenado, sino un *fixture* de pruebas publicado por el equipo `huggingface-mic` para validar la integración de arquitecturas de audio en frameworks de inferencia (concretamente vLLM y Transformers). Se construye a partir de la arquitectura de `Qwen/Qwen2-Audio-7B` (`Qwen2AudioForConditionalGeneration`), pero con una configuración reducida: 2 capas en el codificador de audio y 2 capas en el decoder de texto, lo que da un total de 20.258.816 parámetros.

El repositorio empaqueta pesos "slim", el manifiesto de contrato (`integration.json`), expectativas de framework y la procedencia del fixture (`build.json`). Los pesos son aleatorios (semilla 17), no entrenados, y los ficheros del procesador (tokenizer, preprocessor, generation config) son copia byte a byte de los del checkpoint real `Qwen/Qwen2-Audio-7B`.

Su relevancia es acotada: sirve para que mantenedores de frameworks verifiquen que la carga de pesos, el mapeo de nombres de tensores y el flujo forward de un modelo de audio funcionan sin descargar los ~15 GB del checkpoint original. Está etiquetado explícitamente como `test-artifact` para excluirlo de búsquedas de modelos candidatos. No debe usarse para inferencia real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2AudioForConditionalGeneration (transformer multimodal audio-texto, encoder + decoder) |
| Parametros totales | 20.258.816 (fixture reducido; el modelo base real tiene ~8.2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en float32; verificados finitos en float32, bfloat16 y float16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2-Audio-7B |
| Capas (config reducida) | audio encoder_layers = 2, text num_hidden_layers = 2 |
| Semilla de pesos | 17 (pesos aleatorios, no entrenados) |
| Tamano del repo | 0.1 GB |
| Etiquetas | mic, test-artifact |

## Arquitectura y entrenamiento

La arquitectura es la de `Qwen2AudioForConditionalGeneration`: un codificador de audio que procesa `input_features` y un decoder de texto tipo transformer que genera tokens condicionados por la representación acústica. El fixture conserva exactamente los mismos nombres de tensores que el checkpoint real de Qwen2-Audio-7B, de modo que cualquier código que cargue el modelo original debería cargar el fixture sin cambios en el mapeo de pesos.

No hay entrenamiento. Los pesos son aleatorios con semilla 17 y se validaron mediante un *gate* de sensibilidad a la entrada: cada perturbación de las entradas del contrato desplazó los logits al menos 0.001 (la más débil, `input_features:halve`, con 0.463). El *shrink* se aplicó con la regla genérica de `sweep.py` del repositorio `transformers-mic`. Los ficheros del procesador (`generation_config.json`, `merges.txt`, `preprocessor_config.json`, `tokenizer.json`, `tokenizer_config.json`, `vocab.json`) se copiaron byte a byte del modelo base. El fixture se guarda en float32, el dtype con el que carga por defecto Qwen2-Audio-7B, y se verificó que forward, loss y gradientes son finitos en float32, bfloat16 y float16.

## Capacidades

- Carga de pesos compatible con el checkpoint real: mismos nombres de tensores que `Qwen/Qwen2-Audio-7B`.
- Ejecución del flujo forward de un modelo audio-texto (`input_features` → logits) en Transformers y en el camino de vLLM.
- Validación de integración: el directorio `integrations/transformers/expectations` recoge las expectativas del framework sobre entradas y salidas.
- Verificación de estabilidad numérica en float32, bfloat16 y float16 (forward, loss, gradientes).
- No soporta generación de texto útil: los pesos son aleatorios y la salida no tiene significado semántico.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües reales.
- No es un modelo de visión ni de audio utilizable en producción; su función es exclusivamente de prueba.

## Casos de uso

- Pruebas de integración en vLLM: cargar el fixture para verificar que el *loader* de `Qwen2AudioForConditionalGeneration` resuelve correctamente los nombres de tensores sin descargar el checkpoint de ~15 GB.
- CI de Transformers: ejecutar el flujo forward con el procesador real (tokenizer y preprocessor copiados del modelo base) para detectar regresiones en el pipeline de audio.
- Validación de contratos de framework: comparar la salida del fixture con las expectativas registradas en `integrations/transformers/expectations` para asegurar que cambios en la API no rompen la interfaz.
- *Smoke tests* en entornos con recursos limitados: el repo ocupa 0.1 GB y 20.3M parámetros, por lo que cabe en cualquier máquina de desarrollo o runner de CI.
- Verificación de estabilidad numérica: comprobar que forward, loss y gradientes son finitos en float32, bfloat16 y float16 antes de desplegar cambios en el modelo real.
- Reproducibilidad de fixtures: reconstruir el artefacto con `python example/build_fixtures.py --fixture qwen2-audio-vllm-mic` y contrastar hashes con `build.json`.
- Auditoría de procedencia: revisar `build.json` para confirmar qué ficheros del procesador se copiaron del checkpoint original y qué configuración se aplicó al *shrink*.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un fixture con pesos aleatorios, cualquier métrica de calidad (MMLU, HumanEval, GSM8K, etc.) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (20.3M parámetros ≈ 81 MB de pesos, más overhead de activaciones y del procesador de audio).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; también funciona en CPU.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU y CPU.
- Opciones de despliegue: Transformers (camino principal documentado en `integrations/transformers/usage.md`), vLLM (el fixture es "vLLM-compatible" según la model card).
- Latencia y throughput: no disponibles; al ser un modelo de 2+2 capas, la latencia será muy baja, pero irrelevante para producción porque las salidas no son válidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| huggingface-mic/qwen2-audio-vllm-mic | 20.3M (fixture) | no disponible | Fixture de pruebas | no disponible | Hugging Face |
| Qwen/Qwen2-Audio-7B | ~8.2B | no disponible en esta ficha | Modelo audio-texto real | no disponible en esta ficha | Hugging Face |
| Otros fixtures `*-mic` de huggingface-mic | variable (slim) | no disponible | Pruebas de integracion | no disponible | Hugging Face |

La comparación relevante es contra el propio checkpoint base: el fixture reproduce la arquitectura y los nombres de tensores, pero no el comportamiento. Cualquier comparación de rendimiento o calidad con modelos de audio-texto reales (Qwen2-Audio-7B, Whisper, SALMONN, etc.) no procede.

## Limitaciones y advertencias

- Pesos aleatorios (semilla 17): las salidas no tienen significado; no usar para inferencia, evaluación ni demostraciones.
- Etiquetado como `test-artifact`: excluido intencionadamente de búsquedas de modelos candidatos.
- Configuración reducida (2 capas de audio, 2 de texto): no representa la capacidad del modelo base.
- Licencia no disponible: no se puede asumir ningún permiso de uso comercial.
- Idiomas no disponibles: no se puede confirmar cobertura multilingüe.
- Longitud de contexto no disponible en la información proporcionada.
- El repositorio no incluye todos los ficheros reconstruibles: la model card indica que hay que regenerar algunos con `build_fixtures.py`.
- Riesgo de confusión: el nombre incluye "qwen2-audio" y podría llevar a error si se descubre fuera de contexto; verificar siempre la etiqueta `test-artifact` antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic/qwen2-audio-vllm-mic
- Modelo base: https://huggingface.co/Qwen/Qwen2-Audio-7B
- Manifiesto de contrato: `integration.json` (en el repo)
- Uso en Transformers: `integrations/transformers/usage.md` (en el repo)
- Expectativas de Transformers: `integrations/transformers/expectations` (en el repo)
- Procedencia del fixture: `build.json` (en el repo)
- Explicación del *shrink*: https://huggingface-mic-mic-coverage.static.hf.space/shrink/qwen2-audio-vllm-mic.html
- Script de barrido: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construcción: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
