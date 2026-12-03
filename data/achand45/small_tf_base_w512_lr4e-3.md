# achand45/small_tf_base_w512_lr4e-3

## Resumen

`achand45/small_tf_base_w512_lr4e-3` es un transformer decoder-only de tipo OLMo-2 a pequeña escala, desarrollado por el usuario achand45 como modelo base de una colección de experimentos sobre transformers pequeños. Concretamente, es una implementación de `Olmo2ForCausalLM` con 16 capas, anchura de 512, 8 cabezas de atención y anchura de MLP de 2048, entrenada desde cero sobre 500 millones de tokens de texto web del corpus OLMo (un shard de OLMo data, tokenizado con el vocabulario de OLMo-2).

El modelo tiene 169.902.592 parámetros totales (unos 170 millones) y una pérdida de validación (held-out web loss) de 3,772. Se distribuye con licencia CC-BY-4.0 y sin tokenizador propio: el autor indica que debe usarse el tokenizador de `allenai/OLMo-2-0425-1B`. El repositorio ocupa 0,7 GB e incluye `config.json`, `model.safetensors` y un `train_log.jsonl` con el registro de entrenamiento.

Su relevancia es fundamentalmente experimental y educativa: sirve como punto de partida ("base") para una serie de ejecuciones con enmascaramiento (masked runs) dentro de la colección Small transformer del autor. No es un modelo pensado para producción ni para tareas de propósito general, sino para estudiar dinámicas de entrenamiento a pequeña escala con la arquitectura y el vocabulario de OLMo-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Olmo2ForCausalLM) |
| Parametros totales | 169.902.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; depende de la configuración de OLMo-2, pero no se confirma) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor carga en float32) |
| Idiomas soportados | no disponible (entrenado sobre texto web de OLMo; no se declaran idiomas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura OLMo-2 implementada en `transformers` mediante `Olmo2ForCausalLM`: 16 capas, dimensión de modelo 512, 8 cabezas de atención y MLP con anchura 2048. Utiliza el vocabulario de OLMo-2 y, por tanto, requiere el tokenizador de `allenai/OLMo-2-0425-1B` para la tokenización, ya que el repositorio no incluye uno propio.

El entrenamiento se realizó desde cero (no es un fine-tuning) sobre 500 millones de tokens de texto web del corpus OLMo (un único shard, en tokens de OLMo-2), con una tasa de aprendizaje de 4e-3. La pérdida de validación sobre texto web retenido es de 3,772. Según el autor, el modelo "no ha visto datos de personas" y es el punto de partida de todas las ejecuciones enmascaradas de la colección Small transformer. No se documentan en la información disponible fases de RLHF, DPO ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto autoregresiva básica, condicionada al corpus web de OLMo.
- Modelado de lenguaje de propósito general a pequeña escala (pipeline `text-generation`).
- Compatibilidad con la API de `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- Punto de partida para experimentos de enmascaramiento y estudios de entrenamiento (uso previsto por el autor).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles (no se declaran idiomas soportados).

## Casos de uso

- Experimentación académica sobre transformers pequeños: el modelo sirve como línea base para comparar ejecuciones con enmascaramiento dentro de la colección del autor, permitiendo aislar el efecto de distintas estrategias de entrenamiento sobre una arquitectura y un corpus fijos.
- Estudio de dinámicas de entrenamiento a escala reducida: con 170 M de parámetros y 500 M de tokens, es viable reproducir el entrenamiento completo en hardware modesto y analizar curvas de pérdida a partir de `train_log.jsonl`.
- Enseñanza de arquitecturas tipo OLMo-2: al usar `Olmo2ForCausalLM` y el vocabulario de OLMo-2, permite ilustrar la implementación de un decoder-only moderno con un coste computacional bajo.
- Generación de texto de baja exigencia en entornos de prueba: puede usarse para validar pipelines de inferencia (carga, tokenización con el tokenizador de OLMo-2, generación) antes de escalar a modelos mayores.
- Investigación sobre tokenizadores: al no incluir tokenizador propio, es útil para estudiar el efecto de reutilizar el vocabulario de OLMo-2 en modelos de menor tamaño.
- Baseline para ablaciones de arquitectura: modificando anchura, número de capas o cabezas y reentrenando sobre el mismo shard, se puede comparar contra este modelo como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la pérdida de validación sobre texto web retenido: 3,772.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,68 GB solo para pesos (170 M parámetros × 4 bytes), más memoria para activaciones y caché KV; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- En float16/bfloat16: unos 0,34 GB para pesos; cuantizaciones de 8 o 4 bits reducirían aún más el requisito, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); también cabe en CPU.
- Cabe holgadamente en GPU consumer e incluso en entornos integrados con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (carga indicada por el autor con `dtype=torch.float32`); al ser un modelo estándar de `transformers`, es compatible con frameworks de inferencia habituales, aunque no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| achand45/small_tf_base_w512_lr4e-3 | 169,9 M | no disponible | CC-BY-4.0 | Hugging Face | Base experimental OLMo-2 a pequeña escala |
| allenai/OLMo-2-0425-1B | ~1 B | no disponible en la informacion | Apache-2.0 (modelo OLMo-2 original) | Hugging Face | Modelo de referencia del que se toma arquitectura y tokenizador |
| Modelos tipo GPT-2 small | ~124 M | 1024 tokens (referencia habitual) | MIT (variantes) | Hugging Face | Alternativa de tamaño comparable; distinta arquitectura y tokenizador |

La comparación con alternativas de la misma categoría (transformers pequeños de ~100-200 M de parámetros) es limitada porque no se han publicado benchmarks para este modelo. El competidor más directo conceptualmente es OLMo-2-0425-1B, del que hereda arquitectura y vocabulario, pero con un orden de magnitud menos de parámetros.

## Limitaciones y advertencias

- Modelo base experimental: no ha pasado por fases de alineación (RLHF/DPO) y no está pensado para uso en producción.
- Entrenado solo con 500 M tokens de un único shard de texto web de OLMo; la cobertura temática y lingüística es muy limitada.
- Riesgo elevado de alucinación y de generación incoherente en comparación con modelos entrenados a mayor escala.
- No se declaran idiomas soportados; el rendimiento fuera del inglés (y en general) no está caracterizado.
- No incluye tokenizador propio: es obligatorio usar el de `allenai/OLMo-2-0425-1B`, lo que introduce una dependencia externa.
- Longitud de contexto no documentada; no debe asumirse una ventana larga.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para tales fines.
- No se documentan sesgos específicos, pero al entrenarse sobre texto web es probable que herede sesgos del corpus OLMo.
- El nombre del repositorio sugiere hiperparámetros concretos (anchura 512, learning rate 4e-3); cambios en la configuración de carga pueden alterar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/achand45/small_tf_base_w512_lr4e-3
- Colección Small transformer: https://huggingface.co/collections/achand45/small-transformer-6b0c56b8e2e7a5eed7a66e00
- Tokenizador de referencia (OLMo-2-0425-1B): https://huggingface.co/allenai/OLMo-2-0425-1B
