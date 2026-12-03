# doji-tech/tiny-random-LlamaForCausalLM-LinearRoPE-GGUF

## Resumen

`tiny-random-LlamaForCausalLM-LinearRoPE-GGUF` es un modelo de juguete publicado por doji-tech, no un modelo de lenguaje utilizable en produccion. Se trata de un `LlamaForCausalLM` de dos capas con pesos aleatorios y escalado de RoPE lineal (factor 4), empaquetado en formato GGUF de llama.cpp. Su unico proposito es servir como fixture de pruebas para el paquete de Unity [tools.doji.transformers](https://github.com/julienkay/tools.doji.transformers), que implementa inferencia de transformers dentro del motor Unity.

El modelo tiene 1.591.456 parametros reales (segun los safetensors de origen) y emplea el tokenizador de HuggingFaceTB/SmolLM2-135M-Instruct bajo licencia Apache 2.0. No ha sido entrenado: genera texto aleatorio por construccion, y la model card lo declara explicitamente. Por tanto, no resuelve ningun problema de NLP; su relevancia es exclusivamente de ingenieria, como artefacto de validacion de pipelines de conversion y carga de GGUF.

Es relevante ahora porque demuestra el flujo completo de conversion de un modelo transformers a GGUF con variantes de cuantizacion (F32, BF16, Q8_0) y con metadatos de escalado de RoPE embebidos, algo util para quien desarrolle o audite herramientas de inferencia en entornos no Python, como Unity o C#.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, 2 capas), RoPE con escalado lineal factor 4 |
| Parametros totales | 1.591.456 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, BF16 (matrices) con normas F32, Q8_0 (matrices) con normas F32 |
| Idiomas soportados | no disponible (tokenizador de SmolLM2-135M-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en el origen, segun el dato de parametros) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo Llama con solo dos capas y pesos inicializados aleatoriamente; no ha habido entrenamiento supervisado, RLHF ni DPO. La innovacion tecnica del artefacto no esta en el modelo sino en el empaquetado: los ficheros GGUF almacenan el escalado de RoPE en las claves `llama.rope.scaling.type` (valor `linear`) y `llama.rope.scaling.factor` (valor 4), lo que permite validar que un motor de inferencia lee y aplica correctamente dichos metadatos.

Los ficheros se generaron con el script `tools/causal_lm/make_models.py tiny --arch llama_linear --no-onnx` del repositorio del paquete y se convirtieron con `convert_hf_to_gguf.py` de llama.cpp (commit `244640b7f26e2a7301b27a24edc4f7feaf97d52f`) usando `--outtype f32`, `bf16` y `q8_0`. Ademas, el script `make_models.py gguf-references --arch llama_linear --f32` produce logits y tokens de referencia para los tests, lo que convierte al modelo en un banco de pruebas de equivalencia numerica entre implementaciones.

## Capacidades

- Generacion de texto aleatorio: el modelo produce salida sin coherencia semantica por construccion; sirve para verificar que el pipeline de inferencia funciona, no para generar contenido util.
- Carga y ejecucion en Unity mediante el paquete tools.doji.transformers (API `AutoModelForCausalLM.FromGguf` y `AutoTokenizer.FromGguf`).
- Validacion de conversion GGUF: comprueba la correcta serializacion de tensores en F32, BF16 y Q8_0.
- Validacion de metadatos de RoPE lineal: permite testear que el motor aplica el factor de escalado 4.
- Comparacion de logits contra referencias: util para tests de regresion numerica entre backends.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no aplicables, al no existir entrenamiento.

## Casos de uso

- Test de integracion en Unity: cargar `model-q8_0.gguf` con `AutoModelForCausalLM.FromGguf` y verificar que la inferencia se ejecuta sin errores en el runtime de Unity antes de integrar modelos reales.
- Validacion de conversores GGUF: usar los tres ficheros (F32, BF16, Q8_0) para comprobar que una herramienta de conversion produce tensores con los tipos y metadatos esperados.
- Test de regresion numerica: comparar los logits del motor propio contra los logits de referencia generados por `make_models.py gguf-references`, detectando desviaciones en la implementacion de atencion o RoPE.
- Verificacion de escalado de RoPE lineal: un desarrollador de motores de inferencia puede comprobar que su implementacion lee `llama.rope.scaling.factor` y aplica el factor 4 correctamente.
- CI/CD de librerias de inferencia: incluir el modelo en la suite de tests automatizados de un proyecto C#/Unity por su tamano minimo (repo de 0,0 GB) y su licencia permisiva.
- Pruebas de tokenizacion: validar la carga del tokenizador de SmolLM2-135M-Instruct desde un fichero GGUF con `AutoTokenizer.FromGguf` en escenarios de integracion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo genera texto aleatorio y no tiene capacidad predictiva que medir.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en cualquiera de las tres variantes (1,59 M de parametros; F32 ~6,4 MB, BF16 ~3,2 MB, Q8_0 ~1,6 MB, mas overhead de runtime).
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Cabe en CPU y en cualquier iGPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una integrada.
- Opciones de despliegue: llama.cpp (formato nativo), el paquete tools.doji.transformers en Unity, y cualquier runtime compatible con GGUF. vLLM, TGI u Ollama no estan indicados en la informacion disponible.
- Latencia y throughput: no disponibles; al ser un modelo de test no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| tiny-random-LlamaForCausalLM-LinearRoPE-GGUF | 1,59 M | no disponible | Fixture de test para Unity/C# | Apache 2.0 |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | no disponible en esta ficha | Modelo instructivo pequeno real | Apache 2.0 |
| Modelos "tiny-random" de transformers (p. ej. tiny-random-LlamaForCausalLM) | ~1-2 M | no disponible | Tests de pipelines HF | Apache 2.0 |

La comparativa con modelos de produccion no es significativa: este artefacto no compite en calidad de generacion con ningun modelo entrenado. Su alternativa natural son otros fixtures aleatorios de Llama, con la diferencia de que este incluye escalado de RoPE lineal y variantes de cuantizacion GGUF.

## Limitaciones y advertencias

- Pesos aleatorios: la salida es texto sin sentido; no debe usarse para ninguna tarea de NLP real.
- No ha sido entrenado ni ajustado, por lo que no tiene conocimiento factual, capacidad de razonamiento ni seguimiento de instrucciones.
- Sesgos: no evaluables, al no existir datos de entrenamiento; el tokenizador hereda las caracteristicas de SmolLM2-135M-Instruct.
- Riesgo de alucinacion: total, en el sentido de que toda la salida es aleatoria.
- Contexto maximo: no documentado; el escalado de RoPE factor 4 sugiere una extension de contexto respecto a la configuracion base, pero no se especifica la ventana efectiva.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo carece de utilidad comercial mas alla de tests; el tokenizador procede de SmolLM2-135M-Instruct, tambien Apache 2.0.
- No apto para produccion: cualquier despliegue orientado a usuarios finales seria un error de uso.
- El repositorio tiene 0,0 GB de tamano reportado y 237 descargas, coherente con un artefacto de test de nicho.

## Enlaces

- Hugging Face: https://huggingface.co/doji-tech/tiny-random-LlamaForCausalLM-LinearRoPE-GGUF
- Repositorio del paquete Unity: https://github.com/julienkay/tools.doji.transformers
- Tokenizador de origen: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- llama.cpp (conversor GGUF): https://github.com/ggml-org/llama.cpp
