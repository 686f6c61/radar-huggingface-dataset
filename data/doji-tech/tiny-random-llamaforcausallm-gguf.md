# doji-tech/tiny-random-LlamaForCausalLM-GGUF

## Resumen

`doji-tech/tiny-random-LlamaForCausalLM-GGUF` es un modelo de prueba publicado por doji-tech, no un modelo de lenguaje destinado a uso real. Se trata de un `LlamaForCausalLM` de dos capas con pesos aleatorios (1.591.456 parametros totales) convertido al formato GGUF de llama.cpp para servir como fixture de tests del paquete de Unity `tools.doji.transformers`. Su proposito es verificar que la implementacion de inferencia en C# de dicho paquete carga correctamente pesos, tokenizador y logits de referencia; el propio autor indica que genera texto aleatorio.

El modelo emplea la arquitectura `llama` con 4 cabezas de consulta y 2 cabezas de clave/valor, y reutiliza el tokenizador de `HuggingFaceTB/SmolLM2-135M-Instruct` con pre-tokenizador `smollm`. Se distribuye en tres variantes de cuantizacion (F32, BF16 y Q8_0) y su licencia es Apache 2.0.

Es relevante unicamente en el contexto de desarrollo e integracion de motores de inferencia GGUF en Unity: permite validar la correccion numerica (logits y tokens de referencia) sin depender de un modelo grande ni de descargas pesadas. No debe evaluarse como modelo de capacidades linguisticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, 2 capas) |
| Parametros totales | 1.591.456 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, BF16, Q8_0 |
| Idiomas soportados | no disponible (tokenizador de SmolLM2-135M-Instruct; genera texto aleatorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`model-f32.gguf`, `model-bf16.gguf`, `model-q8_0.gguf`) |

## Arquitectura y entrenamiento

Es un transformer decoder-only con la arquitectura `llama` en la nomenclatura de GGUF, de solo 2 capas, 4 cabezas de atencion para query y 2 para key/value (GQA), con pesos inicializados aleatoriamente. No ha sido entrenado: no hay dataset, tokens de entrenamiento, RLHF ni DPO. El modelo base en transformers se genera con el script `tools/causal_lm/make_models.py tiny --arch llama` del repositorio del paquete y se convierte con `convert_hf_to_gguf.py` de llama.cpp (commit `244640b7f26e2a7301b27a24edc4f7feaf97d52f`) usando `--outtype f32`, `bf16` o `q8_0`.

El detalle tecnico interesante es que el conversor permuta las filas de los pesos de query y key de cada cabeza, igual que hace para todos los modelos Llama, de modo que estos ficheros sirven para comprobar que una implementacion de inferencia reproduce esa permutacion correctamente. Ademas, el repositorio incluye logits y tokens de referencia generados con `tools/causal_lm/make_models.py gguf-references --f32`, lo que permite tests de equivalencia numerica entre implementaciones.

## Capacidades

- No tiene capacidades linguisticas reales: genera texto aleatorio por construccion.
- Sirve como fixture de validacion de carga de GGUF (tensores, metadatos, tokenizador) en el motor de inferencia de Unity.
- Permite tests de paridad numerica frente a logits de referencia en F32.
- Valida la ruta de tokenizacion con pre-tokenizador `smollm`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Multilingue solo en la medida en que lo sea el tokenizador heredado de SmolLM2-135M-Instruct; sin garantia de calidad.

## Casos de uso

- Tests unitarios de un motor de inferencia GGUF en C#/Unity: cargar `model-q8_0.gguf` con `AutoModelForCausalLM.FromGguf` y comparar la salida con los tokens de referencia incluidos en el repositorio.
- Validacion de la permutacion de pesos query/key: comprobar que la implementacion aplica la misma permutacion que `convert_hf_to_gguf.py`, comparando logits en F32.
- Pruebas de integracion del tokenizador: verificar que `AutoTokenizer.FromGguf` reproduce la tokenizacion del pre-tokenizador `smollm` sobre cadenas de prueba.
- CI de bajo coste: al ocupar practicamente 0 GB y tener 1,59 M de parametros, se puede ejecutar en cada commit sin GPU ni descargas grandes.
- Verificacion de rutas de cuantizacion: comparar las salidas de F32, BF16 y Q8_0 para detectar regresiones en el manejo de tipos de tensor.
- Pruebas de humo de despliegue en llama.cpp: validar que la herramienta de carga acepta los metadatos y la arquitectura `llama` de estos ficheros antes de pasar a modelos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo tiene pesos aleatorios y no esta entrenado, por lo que cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en cualquiera de las tres variantes (1,59 M de parametros; F32 ~6,4 MB, BF16 ~3,2 MB, Q8_0 ~1,6 MB, mas overhead de metadatos y tokenizador).
- GPU: no requiere GPU; funciona en CPU. Cualquier GPU consumer sirve si se quiere probar la ruta acelerada.
- Cabe en cualquier GPU consumer y en dispositivos moviles.
- Despliegue: llama.cpp y cualquier runtime compatible con GGUF; en el caso de este repositorio, el paquete de Unity `tools.doji.transformers` mediante `AutoModelForCausalLM.FromGguf`.
- Latencia y throughput: no disponibles; al ser un modelo de 2 capas, la latencia estara dominada por el overhead de carga y no por el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Formato |
|---|---|---|---|---|---|
| doji-tech/tiny-random-LlamaForCausalLM-GGUF | 1,59 M | no disponible | Fixture de tests para Unity | Apache 2.0 | GGUF |
| doji-tech/tiny-random-LlamaForCausalLM-onnx | no disponible | no disponible | Fixture de tests para ONNX | Apache 2.0 | ONNX |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | no disponible | Modelo pequeno de instrucciones real | Apache 2.0 | safetensors |

La comparacion relevante es con el modelo ONNX del mismo autor, del que deriva, y con SmolLM2-135M-Instruct, del que solo se reutiliza el tokenizador. Frente a modelos de la misma categoria de tamano (por ejemplo, modelos tiny de pruebas como los de `hf-internal-testing`), la diferencia es el empaquetado GGUF con logits de referencia y la orientacion explicita a Unity.

## Limitaciones y advertencias

- No es un modelo funcional: los pesos son aleatorios y la salida es texto sin sentido. No debe usarse en produccion ni para evaluar calidad.
- No hay datos de sesgos porque no hay entrenamiento; cualquier sesgo observado en la salida seria ruido estadistico.
- Riesgo de alucinacion total por definicion: el modelo no tiene conocimiento factual.
- La longitud de contexto no esta documentada en la informacion disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo no aporta ninguna utilidad comercial mas alla de tests de software.
- El tokenizador procede de SmolLM2-135M-Instruct (Apache 2.0); conviene mantener la atribucion si se redistribuye.
- Los ficheros dependen de un commit concreto de llama.cpp para la conversion; cambios futuros en el conversor podrian alterar la equivalencia con los logits de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doji-tech/tiny-random-LlamaForCausalLM-GGUF
- Modelo ONNX del que deriva: https://huggingface.co/doji-tech/tiny-random-LlamaForCausalLM-onnx
- Paquete de Unity: https://github.com/julienkay/tools.doji.transformers
- Tokenizador de origen: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
