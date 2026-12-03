# doji-tech/tiny-random-Qwen3_5ForCausalLM-GGUF

## Resumen

`tiny-random-Qwen3_5ForCausalLM-GGUF` es un modelo de juguete publicado por doji-tech para probar el paquete de Unity `tools.doji.transformers`, un motor de inferencia que carga ficheros GGUF de llama.cpp dentro del entorno Unity. No es un modelo entrenado: sus pesos son aleatorios y su salida es texto sin sentido. Su utilidad es exclusivamente de validacion tecnica de la cadena de conversion e inferencia.

El modelo reproduce a escala minima la arquitectura declarada como `Qwen3_5ForCausalLM` (identificador `qwen35` en los ficheros GGUF), con 4 capas y unos 8 millones de parametros totales. Las capas 0 a 2 emplean atencion lineal de tipo Gated DeltaNet y la capa 3 usa atencion completa, lo que permite comprobar en Unity el comportamiento de una arquitectura hibrida con dos mecanismos de atencion distintos.

Es relevante unicamente como referencia de pruebas: valida la conversion de transformers a GGUF, la carga de tensores en F32, BF16 y Q8_0, y la comparacion de logits y tokens frente a referencias generadas por el propio autor. No debe usarse para ninguna tarea de generacion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (`qwen35`): 3 capas con atencion lineal Gated DeltaNet y 1 capa con atencion completa; 4 capas en total |
| Parametros totales | 7.996.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, BF16, Q8_0 |
| Idiomas soportados | no disponible (tokenizer de Qwen/Qwen3.5-0.8B; el modelo genera texto aleatorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`model-f32.gguf`, `model-bf16.gguf`, `model-q8_0.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 4 capas con atencion hibrida: las capas 0 a 2 usan atencion lineal Gated DeltaNet, con 2 cabezas de clave y 4 cabezas de valor, y la capa 3 usa atencion completa. El modelo se genero con el script `tools/causal_lm/make_models.py tiny --arch qwen3_5` del repositorio del paquete de Unity, y se convirtio a GGUF con `convert_hf_to_gguf.py` de llama.cpp (commit `244640b7f26e2a7301b27a24edc4f7feaf97d52f`), usando `--outtype f32`, `bf16` o `q8_0` y la opcion `--no-mtp`.

No hubo entrenamiento: los pesos son aleatorios. No se aplico RLHF, DPO ni ajuste alguno. El tokenizer procede de Qwen/Qwen3.5-0.8B (licencia Apache 2.0). La innovacion tecnica relevante no esta en el modelo sino en el flujo de validacion: el autor genera logits y tokens de referencia con `tools/causal_lm/make_models.py gguf-references` para comparar la inferencia en Unity contra los resultados de llama.cpp.

## Capacidades

- Generacion de texto aleatorio: el modelo produce secuencias sin coherencia semantica, util solo para verificar que el pipeline de inferencia funciona.
- Prueba de carga de GGUF en Unity mediante `AutoModelForCausalLM.FromGguf` del paquete Doji.AI.Transformers.
- Validacion de cuantizaciones: permite comparar la salida en F32, BF16 y Q8_0 dentro del mismo entorno.
- Verificacion de arquitecturas hibridas: ejercita tanto atencion lineal Gated DeltaNet como atencion completa en un mismo grafo.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el repo puede servirse a traves de la infraestructura de endpoints de Hugging Face.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Pruebas de integracion en Unity: cargar `model-q8_0.gguf` con `AutoModelForCausalLM.FromGguf` y comprobar que el motor devuelve tokens sin errores antes de integrar modelos reales.
- Validacion de la conversion transformers a GGUF: reproducir el flujo con `convert_hf_to_gguf.py` y comparar los tensores generados con los publicados por el autor.
- Test de regresion de cuantizaciones: ejecutar la misma entrada en F32, BF16 y Q8_0 y verificar que las diferencias de logits se mantienen dentro de los margenes esperados.
- Benchmark de latencia del motor de inferencia: al tener solo 8 millones de parametros, sirve para medir el overhead del runtime de Unity sin que el coste del modelo domine la medicion.
- Prueba de arquitecturas hibridas: verificar que la implementacion de Gated DeltaNet en el motor coincide con la referencia de llama.cpp en las capas 0 a 2.
- CI/CD del paquete `tools.doji.transformers`: usar el modelo como fixture en pruebas automatizadas del repositorio, comparando contra los logits de referencia incluidos.
- Demostracion de carga de GGUF en entornos con recursos minimos: el repo ocupa 0,1 GB y cabe en cualquier maquina de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios, las metricas de calidad (MMLU, HumanEval, GSM8K) no serian significativas.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en Q8_0 (8 millones de parametros), aproximadamente 32 MB en F32.
- GPU recomendadas: cualquier GPU con soporte de compute unificado; el modelo cabe en iGPU y en GPU integradas.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050 o incluso en CPU.
- Opciones de despliegue: llama.cpp, el runtime de Unity `Doji.AI.Transformers` y los endpoints de Hugging Face (etiqueta `endpoints_compatible`). No se documenta soporte especifico para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; al ser un modelo de test, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random-Qwen3_5ForCausalLM-GGUF | 7.996.656 | no disponible | Test de inferencia en Unity | Apache 2.0 | Hugging Face |
| doji-tech/tiny-random-Qwen3_5ForCausalLM-onnx | no disponible | no disponible | Version ONNX del mismo modelo de test | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | Modelo real del que se toma el tokenizer | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables, ya que los tres modelos cumplen funciones distintas y el modelo analizado no esta entrenado.

## Limitaciones y advertencias

- Los pesos son aleatorios: la salida es texto incoherente y no debe usarse en produccion ni en evaluaciones de calidad.
- No se han publicado datos sobre sesgos, pero al no estar entrenado no refleja sesgos de datos; a cambio, tampoco tiene ninguna capacidad linguistica real.
- Riesgo de alucinacion total: cualquier texto generado es ruido estadistico.
- Longitud de contexto no documentada; no se debe asumir ninguna ventana concreta.
- Idiomas no documentados; el tokenizer es el de Qwen3.5-0.8B, pero el modelo no produce lenguaje natural.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero carece de sentido practico fuera de pruebas.
- El modelo depende de la implementacion concreta de llama.cpp en el commit indicado; cambios en el formato GGUF o en `qwen35` pueden romper la compatibilidad.
- No soporta tool calling, agentes ni modo de razonamiento; las etiquetas del repo no deben interpretarse como capacidades funcionales.

## Enlaces

- Hugging Face: https://huggingface.co/doji-tech/tiny-random-Qwen3_5ForCausalLM-GGUF
- Modelo ONNX de origen: https://huggingface.co/doji-tech/tiny-random-Qwen3_5ForCausalLM-onnx
- Repositorio del paquete Unity: https://github.com/julienkay/tools.doji.transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Tokenizer de origen: https://huggingface.co/Qwen/Qwen3.5-0.8B
