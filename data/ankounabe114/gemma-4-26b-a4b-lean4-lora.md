# ankounabe114/gemma-4-26b-a4b-lean4-lora

## Resumen

El modelo `ankounabe114/gemma-4-26b-a4b-lean4-lora` es un adaptador LoRA entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo mixture-of-experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token. El adaptador ensena al modelo base a generar demostraciones completas en Lean 4 para enunciados de teoremas, una tarea de razonamiento formal que requiere no solo comprension matematica sino tambien conocimiento preciso de la sintaxis y las tacticas de Lean y Mathlib.

El adaptador fue desarrollado por el usuario `ankounabe114` en el contexto de la competicion Halo (pista `ft-gemma`) y se distribuye bajo licencia Apache-2.0, heredada del modelo base. Su relevancia radica en que demuestra que un ajuste fino con LoRA de rango 64 sobre las proyecciones de atencion de un modelo MoE de 26B puede multiplicar por casi tres el rendimiento de partida en miniF2F, pasando de un pass@1 de 0,0792 en el modelo base a 0,2322 en el conjunto de test.

El modelo resuelve el problema de la demostracion automatica de teoremas en Lean 4 sin busqueda ni reintentos: dado un enunciado, genera el archivo completo con la demostracion. Es relevante ahora porque los adaptadores LoRA de bajo coste permiten especializar modelos generalistas de gran tamano en dominios tecnicos muy especificos sin reentrenar el modelo completo, y porque los resultados se publican con un protocolo de evaluacion reproducible sobre miniF2F con Lean 4.9.0-rc1 y Mathlib.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Gemma 4 26B-A4B); adaptador LoRA sobre `q_proj`, `k_proj`, `v_proj` y `o_proj` |
| Parametros totales | 26.000 millones (modelo base); adaptador LoRA de rango 64 (tamano del repo 0,1 GB) |
| Parametros activos | Aproximadamente 4.000 millones (modelo base MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso con vLLM configura `max_model_len=8192`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer con arquitectura mixture-of-experts de 26.000 millones de parametros totales y aproximadamente 4.000 millones activos. El ajuste fino se realiza exclusivamente sobre las proyecciones de atencion del modelo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`) mediante LoRA de rango 64, alpha 128 y dropout 0,05. El entrenamiento usa una tasa de aprendizaje de 1e-4 con schedule coseno, 20 pasos de warm-up, tamano de lote 1 con 4 pasos de acumulacion, filas empaquetadas a 4.096 tokens y semilla 42, durante 2.894 pasos repartidos en dos epocas. Se ejecuto en una sola H100 en Modal con la imagen `halo:hopper-1.3.0`: 3.445 segundos para la primera epoca y 2.905 segundos para la segunda. La segunda epoca es un reinicio en caliente desde el ultimo checkpoint de la primera, que conserva el adaptador y el schedule de learning rate pero no el estado del optimizador, por lo que este arranca de cero y la tasa sigue el coseno de dos epocas desde 5e-5.

Los datos de entrenamiento son 29.681 demostraciones del dataset `ankounabe114/lean-workbook-proofs-minif2f-filtered`, construido a partir de Goedel-LM/Lean-workbook-proofs excluyendo las demostraciones que coinciden con algun problema de miniF2F para evitar contaminacion. La revision del modelo base usada es `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`. El prompt de entrenamiento pide completar un archivo Lean 4 y responder con el archivo completo en un unico bloque `lean4`, sin explicacion adicional. No se menciona el uso de RLHF ni DPO; el entrenamiento es de tipo supervised fine-tuning (SFT) sobre demostraciones.

## Capacidades

- Generacion de demostraciones completas en Lean 4 para enunciados de teoremas de estilo competicion, devolviendo el archivo entero en un bloque `lean4`.
- Razonamiento formal: el modelo debe encadenar tacticas de Lean y Mathlib validas, no solo texto matematico en lenguaje natural.
- Especializacion en demostraciones de tacticas cortas, que es el estilo presente en el dataset Lean-workbook-proofs.
- Generacion de texto general heredada del modelo base Gemma 4 26B-A4B-it (capacidad no evaluada en esta ficha).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Demostracion automatica de teoremas en Lean 4: dado un enunciado de teorema en un archivo Lean, el modelo genera la demostracion completa; es adecuado porque fue entrenado especificamente para esta tarea y evaluado con el checker Lean 4.9.0-rc1 y Mathlib.
- Asistencia a matematicos formales: el modelo puede proponer una demostracion inicial que el investigador revise y refine, reduciendo el tiempo de escritura de tacticas repetitivas en teoremas de estilo competicion.
- Generacion de candidatos para busqueda de demostraciones: al producir una demostracion por problema con pass@1 de 0,2322 en test, puede integrarse en un pipeline que muestree varias demostraciones y las verifique con Lean, usando el modelo como generador de candidatos.
- Construccion de datasets de entrenamiento formal: las demostraciones generadas y verificadas por Lean pueden filtrarse y anadirse a corpus de entrenamiento para otros modelos, dado que el modelo produce archivos completos y verificables.
- Educacion en Lean 4: el modelo puede usarse como herramienta de practica que propone demostraciones completas para ejercicios de miniF2F, que el estudiante compara con la solucion oficial y verifica con el checker.
- Investigacion en ajuste fino eficiente: el adaptador sirve como referencia reproducible (receta `examples/sft/gemma4/gemma4-26b-a4b-lean-workbook-lora.yaml`) para estudiar como LoRA de rango 64 sobre un MoE de 26B especializa el modelo en un dominio formal con un coste de entrenamiento de menos de dos horas en una H100.
- Evaluacion de modelos de razonamiento formal: el protocolo descrito (miniF2F, Lean 4.9.0-rc1, Mathlib en un commit fijo, limite de 300 s, comprobacion de dependencias en `propext`, `Classical.choice` y `Quot.sound`) permite comparar este adaptador con otros modelos de demostracion bajo condiciones identicas.

## Benchmarks y rendimiento

Resultados en miniF2F, una demostracion por problema, media de pass@1 sobre las semillas de muestreo 0, 1 y 2. Una demostracion pasa cuando Lean la acepta. Configuracion de evaluacion: temperatura 1,0, top_p 0,95, max_tokens 4096, vLLM 0.32.0 en una H100; checker Lean v4.9.0-rc1 con Mathlib en el commit `2f65ba7f1a9144b20c8e7358513548e317d26de1`, limite de 300 s por demostracion, y solo cuenta si el teorema depende unicamente de `propext`, `Classical.choice` y `Quot.sound` (por lo que `sorry` y `native_decide` fallan).

| Modelo | valid (244) | test (244) |
|---|---|---|
| Modelo base | no medido | 0,0792 (20, 20, 18 demostraciones) |
| Una epoca | 0,2322 (58, 56, 56) | 0,2309 (59, 58, 52) |
| Dos epocas (este adaptador) | 0,2500 (58, 63, 62) | 0,2322 (59, 55, 56) |

El checkpoint de dos epocas se eligio sobre valid. En test, los dos checkpoints se diferencian en una sola demostracion de 732. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 26.000 millones de parametros totales, por lo que en precision bf16 requiere del orden de 52 GB solo para pesos, mas memoria para KV cache y activaciones; el adaptador LoRA anade 0,1 GB.
- GPU recomendadas: el autor evaluo en una H100; por el tamano del modelo base, se requiere al menos una GPU con 80 GB (H100, A100 80GB) para inferencia en bf16 sin cuantizar.
- Cabe en consumer GPU: no disponible en la informacion proporcionada; con cuantizacion agresiva podria plantearse, pero no se documenta.
- Opciones de despliegue: vLLM con `enable_lora=True` y `max_lora_rank=64`, segun el ejemplo del autor. No se documentan otras opciones (llama.cpp, Ollama, TGI) en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento completo (dos epocas) tardo 6.350 s en una H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | miniF2F test pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 4 26B-A4B + LoRA Lean 4) | 26B totales, ~4B activos | no disponible | 0,2322 | Apache-2.0 | Hugging Face |
| Modelo base Gemma 4 26B-A4B-it | 26B totales, ~4B activos | no disponible | 0,0792 | Apache-2.0 | Hugging Face |
| Otros modelos de demostracion en Lean 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de demostracion formal (por ejemplo, DeepSeek-Prover u otros) en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a este adaptador.

## Limitaciones y advertencias

- Una sola ejecucion de entrenamiento y una sola semilla de entrenamiento; las semillas de muestreo difieren en hasta 7 demostraciones de 244.
- Solo se mide pass@1 con demostracion completa: sin busqueda, sin reintentos y sin retroalimentacion de Lean.
- Alrededor de tres cuartas partes de miniF2F quedan sin resolver, y casi todos los fallos son errores de Lean en la demostracion.
- La segunda epoca subio valid en 13 demostraciones de 732 y test en 1, por lo que su ganancia esta dentro del ruido de semilla en test.
- Las demostraciones de entrenamiento son pruebas de tacticas cortas de enunciados de estilo competicion; no se mide matematica de investigacion, otras versiones de Lean o Mathlib, ni otros prompts distintos al descrito.
- De las demostraciones de entrenamiento, 50 muestreadas se rechequearon en el entorno Lean de evaluacion (49 pasaron, 1 agoto el tiempo); el resto no se rechequeo.
- Riesgo de alucinacion: el modelo puede generar tacticas o lemas inexistentes en Mathlib, lo que produce errores de Lean; el autor indica que casi todos los fallos son de este tipo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, heredada del modelo base; el autor indica que el adaptador sigue la licencia del modelo base.
- Caveat para produccion: el adaptador esta pensado para un prompt y un entorno concretos (Lean 4.9.0-rc1, Mathlib en un commit fijo); cambios de version pueden degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ankounabe114/gemma-4-26b-a4b-lean4-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/ankounabe114/lean-workbook-proofs-minif2f-filtered
- Dataset original Lean-workbook-proofs: https://huggingface.co/datasets/Goedel-LM/Lean-workbook-proofs
- Repositorio de Halo: https://github.com/whitecircle/halo
- Archivo miniF2F de DeepSeek-Prover-V1.5: https://github.com/deepseek-ai/DeepSeek-Prover-V1.5 (commit `2c4ba9119eef74d0d611f494261b2c5bae98c69a`)
