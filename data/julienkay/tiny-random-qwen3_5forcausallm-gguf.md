# julienkay/tiny-random-Qwen3_5ForCausalLM-GGUF

## Resumen

`julienkay/tiny-random-Qwen3_5ForCausalLM-GGUF` es un modelo de pruebas publicado por el desarrollador julienkay (autor del paquete de Unity `tools.doji.transformers`) que reproduce, en formato GGUF, una versión diminuta con pesos aleatorios de la arquitectura `Qwen3_5ForCausalLM`. No es un modelo entrenado ni utilizable para tareas reales: su función es servir como fixture de tests de inferencia para el motor de Unity, verificando que la implementación C#/Unity produce los mismos logits y tokens que llama.cpp.

El modelo consta de 4 capas y 7.996.656 parámetros totales (unos 8 millones), con una particularidad arquitectónica relevante: las capas 0 a 2 emplean atención lineal del tipo Gated DeltaNet y la capa 3 usa atención completa (full attention). Esta mezcla híbrida refleja la arquitectura de la familia Qwen3.5, pero a escala de juguete.

Es relevante únicamente como referencia técnica: permite validar la conversión HF→GGUF, el soporte de la arquitectura `qwen35` en llama.cpp y la paridad numérica de un runtime alternativo (Unity) frente al runtime de referencia. Genera texto aleatorio por diseño, ya que sus pesos son aleatorios y no ha recibido entrenamiento alguno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 3 capas de atención lineal Gated DeltaNet + 1 capa de atención completa (arquitectura GGUF `qwen35`) |
| Parametros totales | 7.996.656 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, BF16, Q8_0 |
| Idiomas soportados | No disponible (tokenizer de Qwen/Qwen3.5-0.8B; el modelo genera texto aleatorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros `model-f32.gguf`, `model-bf16.gguf`, `model-q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo es un `Qwen3_5ForCausalLM` de 4 capas con pesos aleatorios, derivado de `doji-tech/tiny-random-Qwen3_5ForCausalLM-onnx`. Las capas 0 a 2 usan atención lineal Gated DeltaNet (con 2 key heads y 4 value heads en esas capas), mientras que la capa 3 emplea atención completa. Esta combinación híbrida es la innovación técnica que el fixture pretende ejercitar: valida que el runtime reproduce correctamente tanto el mecanismo de atención lineal recurrente como la atención estándar dentro del mismo grafo.

No ha habido entrenamiento, ajuste fino, RLHF ni DPO. Los pesos son aleatorios y el modelo genera texto aleatorio. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` de llama.cpp (commit `244640b7f26e2a7301b27a24edc4f7feaf97d52f`), con `--outtype f32`, `bf16` o `q8_0` y la opción `--no-mtp`. Los ficheros de referencia de logits y tokens para los tests se generan con `tools/causal_lm/make_models.py gguf-references`. El tokenizer proviene de `Qwen/Qwen3.5-0.8B` (Apache 2.0).

## Capacidades

- No tiene capacidades funcionales de generación de texto coherente: produce texto aleatorio por diseño.
- Sirve como fixture de verificación numérica: comparación de logits y tokens frente a las referencias generadas por llama.cpp.
- Valida el soporte de la arquitectura híbrida Gated DeltaNet + full attention en un runtime de inferencia alternativo (Unity, paquete `tools.doji.transformers`).
- Valida la carga de GGUF en tres tipos de tensor (F32, BF16, Q8_0) desde C#.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües reales ni modo thinking, visión o audio.
- Uso previsto: tests automatizados de paridad de inferencia, no despliegue.

## Casos de uso

- Test de paridad numérica en CI: cargar `model-q8_0.gguf` y comparar los logits generados con los ficheros de referencia del repositorio para detectar regresiones en el motor de Unity tras cambios en kernels o en el parser GGUF.
- Validación de la conversión HF→GGUF: reproducir el pipeline `make_models.py tiny --arch qwen3_5` + `convert_hf_to_gguf.py` y comprobar que los tensores resultantes coinciden con los publicados.
- Verificación de soporte de arquitectura `qwen35` en llama.cpp: usar el modelo como caso mínimo para comprobar que el parser reconoce las capas Gated DeltaNet y la capa de atención completa.
- Pruebas de carga de GGUF en C#/Unity: ejercitar `AutoModelForCausalLM.FromGguf(...)` con los tres tipos de tensor para validar la dequantización (Q8_0, BF16) y el manejo de F32.
- Benchmark de overhead de runtime: al ser un modelo de 8 M de parámetros, permite medir el coste fijo de inicialización, carga y decodificación del runtime sin que el cómputo del modelo domine la medición.
- Test de tokenizer: validar la integración del tokenizer de Qwen3.5-0.8B en el pipeline de Unity comprobando que la tokenización de una entrada coincide con la referencia.
- Fixture en suites de terceros: cualquier proyecto que implemente inferencia GGUF puede usar este modelo como caso de prueba ligero (repo de 0,1 GB) sin necesidad de descargar pesos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo genera texto aleatorio, por lo que métricas como MMLU, HumanEval o GSM8K no son aplicables.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en cualquiera de las tres cuantizaciones (8 M de parámetros; el fichero Q8_0 ocupa del orden de decenas de MB y el repo completo 0,1 GB).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer, incluida la gama más baja, y en entornos sin GPU.
- Opciones de despliegue: llama.cpp (formato nativo), paquete Unity `tools.doji.transformers` mediante `AutoModelForCausalLM.FromGguf`. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; al tratarse de un modelo de test, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| julienkay/tiny-random-Qwen3_5ForCausalLM-GGUF | 7.996.656 | No disponible | Fixture de tests de inferencia GGUF | Apache 2.0 | Hugging Face (GGUF) |
| doji-tech/tiny-random-Qwen3_5ForCausalLM-onnx | No disponible | No disponible | Fixture equivalente en formato ONNX | No disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B | No disponible | No disponible | Modelo real de la familia Qwen3.5 (tokenizer de referencia) | Apache 2.0 | Hugging Face |

La comparación con modelos de producción de tamaño similar no es pertinente: este modelo no está entrenado y no compite en tareas de generación. Su equivalente funcional es el fixture ONNX del que deriva.

## Limitaciones y advertencias

- Los pesos son aleatorios: la salida es texto sin sentido y no debe usarse en ninguna aplicación real.
- No ha recibido entrenamiento, por lo que no hay sesgos aprendidos, pero tampoco hay alineación ni filtrado de seguridad.
- No dispone de ventana de contexto documentada ni de comportamiento multilingüe verificado.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero su único uso sensato es como fixture de tests; desplegarlo en producción no aporta valor.
- El modelo depende de la arquitectura `qwen35` y del commit concreto de llama.cpp indicado; cambios en el formato GGUF o en la implementación de Gated DeltaNet pueden invalidar las referencias de logits.
- El tokenizer se toma de Qwen3.5-0.8B; cualquier cambio en ese tokenizer afecta a la paridad de tokens de los tests.
- No se documentan requisitos de memoria, latencia ni límites de contexto, por lo que no debe asumirse ningún comportamiento de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julienkay/tiny-random-Qwen3_5ForCausalLM-GGUF
- Modelo ONNX de origen: https://huggingface.co/doji-tech/tiny-random-Qwen3_5ForCausalLM-onnx
- Repositorio del paquete Unity: https://github.com/julienkay/tools.doji.transformers
- Tokenizer de referencia: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
