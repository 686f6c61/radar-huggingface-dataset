# julienkay/tiny-random-Phi3ForCausalLM-GGUF

## Resumen

`julienkay/tiny-random-Phi3ForCausalLM-GGUF` es un artefacto de pruebas, no un modelo de lenguaje utilizable. Se trata de una red `Phi3ForCausalLM` de solo 2 capas con pesos aleatorios (2.072.736 parametros en total), convertida al formato GGUF de llama.cpp para servir como fixture de tests del paquete de Unity [tools.doji.transformers](https://github.com/julienkay/tools.doji.transformers). El autor lo deriva del modelo ONNX `doji-tech/tiny-random-Phi3ForCausalLM-onnx` y reutiliza el tokenizer sentencepiece de `microsoft/Phi-3-mini-4k-instruct`.

Su proposito es verificar que la implementacion de inferencia GGUF en C# del paquete Unity produce logits y tokens identicos a las referencias generadas con llama.cpp. Genera texto aleatorio por construccion: los pesos no han sido entrenados, por lo que no aprende ningun patron linguistico ni resuelve ninguna tarea real.

Es relevante unicamente para desarrolladores que integren el motor de inferencia de Unity y necesiten validar la correccion numerica de su pipeline de carga y ejecucion de GGUF. No debe confundirse con un modelo Phi-3 funcional: comparte arquitectura y tokenizer, pero no capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Phi-3 (`phi3` en GGUF), 2 capas, pesos aleatorios |
| Parametros totales | 2.072.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el tokenizer asociado soporta 4k, pero el modelo de prueba no declara contexto propio) |
| Tipos de cuantizacion | F32 (`model-f32.gguf`), BF16 con normas F32 (`model-bf16.gguf`), Q8_0 con normas F32 (`model-q8_0.gguf`) |
| Idiomas soportados | no disponible (no entrenado; tokenizer sentencepiece de Phi-3-mini) |
| Licencia | MIT |
| Formato de pesos | GGUF (generado con `convert_hf_to_gguf.py` de llama.cpp, commit `244640b7f26e2a7301b27a24edc4f7feaf97d52f`) |

## Arquitectura y entrenamiento

La arquitectura declarada en los ficheros GGUF es `phi3`, correspondiente a un transformer decoder-only con atencion causal. En este caso concreto se reduce a 2 capas y aproximadamente 2,07 millones de parametros, sin ningun proceso de entrenamiento: los pesos se inicializan de forma aleatoria mediante `tools/causal_lm/make_models.py tiny --arch phi3` del repositorio del paquete Unity. No hay datos de entrenamiento, ni tokens procesados, ni fases de RLHF, DPO o SFT.

El tokenizer es el modelo sentencepiece (`tokenizer model: llama`) de `microsoft/Phi-3-mini-4k-instruct`, bajo licencia MIT. La conversion a GGUF se realizo con tres variantes de tipo de tensor (F32, BF16 y Q8_0) para cubrir distintos caminos de codigo del motor de inferencia. El repositorio incluye ademas logits y tokens de referencia generados con llama.cpp, que actuan como oraculo en los tests unitarios. No hay innovaciones tecnicas propias: es un vehiculo de validacion.

## Capacidades

- Generacion de texto aleatorio: produce secuencias sin coherencia linguistica, util solo para comprobar que el pipeline emite tokens.
- Verificacion de paridad numerica: permite comparar logits del motor Unity frente a las referencias de llama.cpp en F32, BF16 y Q8_0.
- Validacion de carga de tokenizer: ejercita la ruta de carga del tokenizer sentencepiece embebido en el GGUF.
- Pruebas de integracion en Unity: sirve como asset de test dentro del paquete `Doji.AI.Transformers`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No tiene capacidades multilingues reales: el tokenizer cubre varios idiomas, pero el modelo no genera lenguaje significativo en ninguno.

## Casos de uso

- Tests unitarios del motor de inferencia: cargar `model-q8_0.gguf` con `AutoModelForCausalLM.FromGguf` y comparar los logits obtenidos contra las referencias incluidas en el repositorio para detectar regresiones numericas.
- Validacion de cuantizacion: ejecutar las tres variantes (F32, BF16, Q8_0) y comprobar que las desviaciones entre tipos de tensor se mantienen dentro de las tolerancias esperadas.
- Integracion continua del paquete Unity: usar el modelo como fixture ligero (el repositorio ocupa 0,0 GB) en pipelines de CI para verificar que la compilacion C# y la carga GGUF funcionan en cada commit.
- Pruebas de tokenizer: validar la ruta de decodificacion sentencepiece comparando los tokens de referencia con los generados por `AutoTokenizer.FromGguf`.
- Desarrollo de nuevas rutas de carga GGUF: al ser un modelo minimo de 2 capas, aislar errores de parseo del formato sin la complejidad de un modelo grande.
- Docencia y ejemplos de integracion: demostrar el flujo `FromGguf` en C# con un artefacto de tamano despreciable frente a descargar un Phi-3 real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo genera texto aleatorio, por lo que cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en cualquier cuantizacion (2,07 M de parametros; F32 ~8 MB, Q8_0 ~2 MB), despreciable frente a los overheads del runtime.
- GPU recomendadas: cualquiera; no requiere aceleracion. Funciona en CPU sin problema.
- Cabe en cualquier GPU consumer, incluida una iGPU o incluso ejecucion puramente en CPU.
- Opciones de despliegue: llama.cpp (formato nativo), motor `Doji.AI.Transformers` en Unity, y cualquier runtime compatible con GGUF que soporte arquitectura `phi3`. vLLM y TGI no estan pensados para este caso de uso.
- Latencia y throughput: no disponibles; al ser un modelo de 2 capas el coste esta dominado por el overhead de carga y no por el computo.

## Comparativa con modelos similares

No disponible. No existen alternativas publicas equivalentes en la categoria de "fixture de test GGUF con arquitectura Phi-3"; los modelos comparables serian otros tiny-random de Hugging Face, pero no se dispone de datos de rendimiento ni de especificaciones verificables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo funcional: los pesos son aleatorios y la salida es texto sin sentido. No debe desplegarse en produccion bajo ninguna circunstancia.
- No tiene sesgos medibles porque no ha aprendido de datos, pero tampoco ofrece ninguna garantia de comportamiento linguistico.
- Riesgo de confusion: el nombre incluye "Phi3ForCausalLM" y reutiliza el tokenizer de Phi-3-mini, lo que puede llevar a error si se descubre por busqueda sin leer la model card.
- Sin contexto declarado propio: no se especifica ventana de atencion para este artefacto.
- Licencia MIT: permite uso comercial del artefacto, pero al no ser un modelo entrenado no aporta valor comercial alguno; el tokenizer subyacente es de Microsoft bajo MIT.
- Solo 242 descargas y 0 likes: comunidad practicamente inexistente; sin soporte ni mantenimiento mas alla del repositorio del paquete Unity.
- Fecha de creacion en el repositorio (2026-11-25) posterior a la fecha actual de referencia; conviene verificar la vigencia del artefacto antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/julienkay/tiny-random-Phi3ForCausalLM-GGUF
- Modelo origen ONNX: https://huggingface.co/doji-tech/tiny-random-Phi3ForCausalLM-onnx
- Tokenizer de referencia: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Repositorio del paquete Unity: https://github.com/julienkay/tools.doji.transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
