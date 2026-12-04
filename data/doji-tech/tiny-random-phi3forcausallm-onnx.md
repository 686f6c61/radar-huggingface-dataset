# doji-tech/tiny-random-Phi3ForCausalLM-onnx

## Resumen

`doji-tech/tiny-random-Phi3ForCausalLM-onnx` es un modelo de prueba publicado por el desarrollador doji-tech. No se trata de un modelo entrenado para producir lenguaje util, sino de una reproduccion a escala minima de la arquitectura `Phi3ForCausalLM` con pesos aleatorios, exportada a ONNX plano con operaciones estandar (opset 17). Su proposito es servir como fixture de tests para el paquete de Unity `tools.doji.transformers`, que implementa inferencia de transformers dentro del motor Unity mediante el Unity Inference Engine.

El modelo conserva la estructura de entradas y salidas de las exportaciones de Optimum: `input_ids`, `attention_mask`, `position_ids` y las claves/valores de cache `past_key_values.{i}.key/value` como entradas, y `logits` junto con `present.{i}.key/value` como salidas. Esto permite validar el pipeline completo de generacion autorregresiva (prefill mas decodificacion token a token con cache KV) sin necesidad de descargar pesos de gran tamano. El tokenizador asociado es el de `microsoft/Phi-3-mini-4k-instruct` (revision `f39ac1d28e925b323eae81227eaba4464caced4e`, licencia MIT).

Por tanto, su relevancia no es la calidad de generacion (produce texto aleatorio por diseno), sino la de ser un artefacto de referencia para verificar la correccion de implementaciones de inferencia ONNX de arquitecturas Phi-3 en entornos con recursos limitados o embebidos, como el runtime de Unity. El repositorio ocupa 0.0 GB y acumula 31 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Phi-3 (`Phi3ForCausalLM`), 2 capas, pesos aleatorios |
| Parametros totales | no disponible (modelo "tiny" de prueba, sin cifra publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (hereda el tokenizador de Phi-3-mini-4k-instruct, pero no se declara ventana efectiva) |
| Tipos de cuantizacion | no disponible (exportacion ONNX en precision original, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (el tokenizador es multilingue por herencia de Phi-3, pero el modelo no genera lenguaje coherente) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, operaciones estandar) |

## Arquitectura y entrenamiento

La arquitectura es un decoder-only transformer con la topologia de `Phi3ForCausalLM` reducida a 2 capas y pesos inicializados aleatoriamente. No ha habido entrenamiento: el modelo no ha visto datos y su salida es texto aleatorio, tal y como declara el autor en la model card. La exportacion se realizo con el script `tools/causal_lm/make_models.py tiny --arch phi3` del repositorio del paquete `tools.doji.transformers`.

El interes tecnico esta en el formato de exportacion. Se usa ONNX plano con operaciones estandar y opset 17, sin operadores personalizados, lo que maximiza la compatibilidad con runtimes genericos. La firma del grafo replica la de las exportaciones de Optimum para modelos causales: entradas `input_ids`, `attention_mask`, `position_ids` y la cache KV por capa (`past_key_values.{i}.key/value`), y salidas `logits` y `present.{i}.key/value`. Un unico grafo cubre tanto el prefill del prompt como la generacion de cada token nuevo, lo que simplifica la integracion en el motor de inferencia de Unity. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa, logicamente por tratarse de un artefacto de test.

## Capacidades

- No genera lenguaje coherente: los pesos son aleatorios y la salida es texto sin sentido por diseno.
- Ejecucion de inferencia autorregresiva completa con cache KV, valida para probar el ciclo prefill + decodificacion.
- Compatibilidad con la firma de exportacion de Optimum, lo que permite validar cargadores y wrappers que esperan ese contrato de entradas/salidas.
- Tokenizacion mediante el tokenizador de `microsoft/Phi-3-mini-4k-instruct`, util para verificar el pipeline de tokenizacion multilingue de Phi-3.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma funcional.
- No dispone de modo thinking, vision ni audio.
- Sirve como caso de prueba de integracion en Unity Inference Engine y en cualquier runtime ONNX que soporte opset 17.

## Casos de uso

- Test de integracion en Unity: validar que el paquete `tools.doji.transformers` carga un grafo ONNX con la firma de Optimum y ejecuta el bucle de generacion dentro del motor, sin coste de descarga de pesos reales.
- Verificacion de cache KV: comprobar que las salidas `present.{i}.key/value` se reinyectan correctamente como `past_key_values.{i}.key/value` en la siguiente iteracion, detectando errores de indexacion por capa.
- Pruebas de CI en el repositorio del paquete: ejecutar la suite de tests en entornos sin GPU y con almacenamiento minimo, ya que el repositorio ocupa 0.0 GB.
- Validacion de compatibilidad de opset: comprobar que un runtime ONNX concreto (Unity Inference Engine, ONNX Runtime, etc.) acepta un grafo de opset 17 con operaciones estandar y sin custom ops.
- Pruebas de tokenizador: verificar la integracion del tokenizador de Phi-3-mini-4k-instruct (revision fijada) en pipelines de preprocesado y postprocesado.
- Benchmark de sobrecarga del runtime: medir el coste fijo de arranque, carga de grafo y orquestacion del bucle de decodificacion con un modelo de 2 capas, aislando ese coste del coste de computo de un modelo real.
- Pruebas de regresion de exportacion: comparar la firma de un nuevo exportador contra este artefacto de referencia para asegurar que se mantiene el contrato de entradas y salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido y no se reporta.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2 capas y pesos aleatorios el grafo es minimo, aunque no se publica el numero exacto de parametros ni el tamano del archivo ONNX.
- GPU recomendadas: no requiere GPU; esta pensado para ejecutarse en CPU dentro de Unity o en cualquier runtime ONNX.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: Unity Inference Engine (objetivo principal), ONNX Runtime, y cualquier runtime compatible con ONNX opset 17 y operaciones estandar.
- Latencia y throughput: no disponibles; al ser un modelo de 2 capas la latencia sera dominada por la sobrecarga del runtime, no por el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Formato |
|---|---|---|---|---|---|
| doji-tech/tiny-random-Phi3ForCausalLM-onnx | no disponible (tiny, 2 capas) | no disponible | Fixture de test para inferencia ONNX en Unity | MIT | ONNX |
| microsoft/Phi-3-mini-4k-instruct | 3.8B | 4K | Modelo instruct real | MIT | safetensors, GGUF, ONNX |
| Otros "tiny-random" de Hugging Face (p. ej. variantes de prueba de Llama o GPT-2) | variable, tipicamente <10M | no disponible | Fixtures de test | variable | safetensors, ONNX |

La comparativa relevante es con el modelo del que hereda arquitectura y tokenizador, `microsoft/Phi-3-mini-4k-instruct`, y con otros artefactos "tiny-random" usados como fixtures. Frente al primero, este modelo solo comparte topologia y tokenizador, no capacidades. Frente a otros fixtures, su valor diferencial es la firma de exportacion compatible con Optimum y el enfoque explicito en Unity.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo genera texto sin sentido y no debe usarse para ninguna tarea de produccion.
- No se han publicado datos sobre sesgos, porque no ha habido entrenamiento con datos.
- El riesgo de alucinacion es total por definicion: toda la salida es inventada.
- No se declara ventana de contexto efectiva ni idiomas soportados; el tokenizador es multilingue por herencia, pero el modelo no produce lenguaje.
- La licencia MIT permite uso comercial del artefacto, pero su unica utilidad comercial razonable es como fixture de test.
- No se publican cifras de parametros, tamano de archivo ONNX ni variantes cuantizadas, lo que limita la planificacion de recursos.
- El tokenizador asociado pertenece a `microsoft/Phi-3-mini-4k-instruct` (MIT); conviene fijar la revision indicada para reproducibilidad.
- No debe confundirse con un modelo Phi-3 funcional: la etiqueta `phi3` en los tags indica arquitectura, no capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doji-tech/tiny-random-Phi3ForCausalLM-onnx
- Repositorio del paquete de Unity: https://github.com/julienkay/tools.doji.transformers
- Tokenizador de referencia: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
