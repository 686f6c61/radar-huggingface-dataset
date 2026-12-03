# doji-tech/tiny-random-Qwen3ForCausalLM-GGUF

## Resumen

`doji-tech/tiny-random-Qwen3ForCausalLM-GGUF` es un modelo de pruebas publicado por doji-tech: un `Qwen3ForCausalLM` de solo 2 capas con pesos aleatorios, convertido a formato GGUF de llama.cpp. No es un modelo entrenado ni destinado a producción; su propósito es servir como fixture de validación para el paquete de Unity `tools.doji.transformers`, que implementa inferencia de transformers en C#. Con 7.971.040 parámetros y un repositorio de 0,1 GB, su interés es puramente técnico: permite verificar la corrección numérica de una implementación de inferencia GGUF comparando logits y tokens contra referencias generadas con llama.cpp.

El modelo emplea la arquitectura Qwen3 (atención con 4 cabezas de query y 2 de key/value de tamaño 16, más las RMS norms de query y key propias de Qwen3) y reutiliza el tokenizador de `Qwen/Qwen3.5-0.8B` con el pre-tokenizador `qwen35`. Se distribuye en tres variantes de cuantización (F32, BF16 y Q8_0) bajo licencia Apache 2.0. La salida es texto aleatorio por construcción, ya que los pesos no han sido entrenados.

Es relevante ahora porque facilita el desarrollo y la integración continua de motores de inferencia alternativos (en este caso, el ecosistema Unity/C#) sin necesidad de descargar modelos grandes, y porque documenta de forma explícita el proceso de conversión y la generación de referencias numéricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 (`Qwen3ForCausalLM`), 2 capas, pesos aleatorios |
| Parametros totales | 7.971.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, BF16, Q8_0 |
| Idiomas soportados | no disponible (tokenizador de Qwen3.5-0.8B, pre-tokenizador `qwen35`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`model-f32.gguf`, `model-bf16.gguf`, `model-q8_0.gguf`) |

Detalles adicionales de arquitectura: 4 cabezas de query y 2 cabezas de key/value de dimensión 16, con las RMS norms de query y key de Qwen3. Repositorio de 0,1 GB, 388 descargas.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con el grafo de `Qwen3ForCausalLM` reducido a 2 capas. La atención usa 4 cabezas de query y 2 de key/value de tamaño 16 (atención con grupos de query, GQA), e incorpora las RMS norms de las cabezas de query y key características de Qwen3. El tokenizador proviene de `Qwen/Qwen3.5-0.8B` (Apache 2.0) con pre-tokenizador `qwen35`.

No hay entrenamiento: los pesos son aleatorios. El modelo se generó con `tools/causal_lm/make_models.py tiny --arch qwen3` del repositorio del paquete y se convirtió con `convert_hf_to_gguf.py` de llama.cpp (commit `244640b7f26e2a7301b27a24edc4f7feaf97d52f`) usando `--outtype f32`, `bf16` y `q8_0`. Las referencias de logits y tokens para los tests se generan con `tools/causal_lm/make_models.py gguf-references --f32`. No hubo RLHF, DPO ni preentrenamiento.

## Capacidades

- Generación de texto aleatorio: no produce lenguaje coherente, ya que los pesos no están entrenados.
- Validación de motores de inferencia: sirve para comprobar la corrección numérica de la carga de GGUF, el tokenizador, la atención GQA y las RMS norms frente a referencias de llama.cpp.
- Pruebas de cuantización: las tres variantes (F32, BF16, Q8_0) permiten verificar la equivalencia aproximada entre tipos de tensor.
- Integración en C#/Unity mediante `Doji.AI.Transformers` (`AutoModelForCausalLM.FromGguf`, `AutoTokenizer.FromGguf`).
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso de forma funcional.
- Capacidades multilingües: no aplicables (salida aleatoria); el tokenizador cubre el vocabulario de Qwen3.5-0.8B.

## Casos de uso

- Test de integración continua del motor de inferencia: ejecutar el modelo en cada commit del paquete `tools.doji.transformers` y comparar logits/tokens con las referencias F32 para detectar regresiones numéricas.
- Validación de la implementación de GGUF en C#: cargar `model-q8_0.gguf` y comprobar que el parseo de metadatos, tensores y tokenizador coincide con lo que produce llama.cpp.
- Verificación de atención GQA: con 4 cabezas de query y 2 de key/value, el modelo ejercita el camino de atención agrupada sin coste computacional relevante.
- Pruebas de cuantización: comparar la salida de las variantes F32, BF16 y Q8_0 para medir la desviación introducida por cada tipo de tensor en el pipeline propio.
- Desarrollo en Unity sin GPU dedicada: el tamaño de 0,1 GB permite iterar en entornos de escritorio o móviles de gama media con tiempos de carga mínimos.
- Docencia y demostración de conversión HF a GGUF: el modelo card documenta el comando exacto y el commit de llama.cpp, lo que lo convierte en un ejemplo reproducible del proceso de conversión.
- Pruebas de tokenizador: validar el pre-tokenizador `qwen35` y el vocabulario heredado de Qwen3.5-0.8B en la implementación propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios, cualquier métrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en cualquiera de las tres variantes (7,97 M de parámetros; el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: ninguna en particular; cabe en cualquier GPU consumer, iGPU o incluso ejecución en CPU.
- Cabe en GPU consumer: sí, en todas (RTX 4090, RTX 3060, GTX 1650, integradas).
- Opciones de despliegue: llama.cpp, así como el motor propietario `Doji.AI.Transformers` para Unity/C#. vLLM, TGI y Ollama no están indicados en la información disponible.
- Latencia y throughput: no disponibles; por el tamaño, se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Formato |
|---|---|---|---|---|---|
| doji-tech/tiny-random-Qwen3ForCausalLM-GGUF | 7,97 M | no disponible | Fixture de test (pesos aleatorios) | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-0.8B | ~0,8 B (no confirmado) | no disponible | Modelo real de propósito general; origen del tokenizador | Apache 2.0 (según model card) | safetensors (no confirmado) |
| Modelos "tiny-random" de transformers (p. ej. tiny-random-LlamaForCausalLM) | del orden de millones | no disponible | Fixtures de test para librerías | normalmente Apache 2.0 | safetensors |

La comparación con alternativas de la misma categoría (fixtures de test) es limitada: no se dispone de datos de rendimiento ni de contexto de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo funcional: los pesos son aleatorios y la salida es texto sin sentido. No debe usarse en producción, atención al cliente, generación de código ni ninguna tarea real.
- Sesgos: no evaluables; al no estar entrenado, no refleja sesgos de datos, pero tampoco ofrece ninguna garantía de comportamiento.
- Alucinación: total por construcción; cualquier salida es aleatoria.
- Contexto e idiomas: no documentados; el tokenizador hereda el vocabulario de Qwen3.5-0.8B, pero no hay información sobre longitud máxima soportada.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo carece de utilidad comercial más allá de pruebas internas.
- Dependencia de un commit concreto de llama.cpp (`244640b`) para reproducir las referencias; cambios posteriores en el conversor pueden alterar los resultados esperados.
- El modelo está etiquetado como `test` y `unity`; su mantenimiento depende del proyecto `tools.doji.transformers` y podría quedar obsoleto.

## Enlaces

- Hugging Face: https://huggingface.co/doji-tech/tiny-random-Qwen3ForCausalLM-GGUF
- Repositorio del paquete Unity: https://github.com/julienkay/tools.doji.transformers
- llama.cpp (conversor `convert_hf_to_gguf.py`): https://github.com/ggml-org/llama.cpp
- Tokenizador de origen: https://huggingface.co/Qwen/Qwen3.5-0.8B
