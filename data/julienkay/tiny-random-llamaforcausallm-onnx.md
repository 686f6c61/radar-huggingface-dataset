# julienkay/tiny-random-LlamaForCausalLM-onnx

## Resumen

`julienkay/tiny-random-LlamaForCausalLM-onnx` es un modelo de prueba publicado por el desarrollador julienkay, consistente en un `LlamaForCausalLM` de solo 2 capas con pesos aleatorios y atencion de consultas agrupadas (GQA), exportado a ONNX plano con operaciones estandar y opset 17. No es un modelo entrenado: no ha visto datos y su salida es texto aleatorio. Su unica finalidad es servir como fixture de tests para el paquete de Unity [tools.doji.transformers](https://github.com/julienkay/tools.doji.transformers), que implementa inferencia de transformers dentro del motor Unity a traves de Unity Inference Engine.

El interes tecnico del repositorio no esta en el modelo en si, sino en su rol como referencia de formato: reproduce exactamente la interfaz de entradas y salidas de las exportaciones de Optimum (`input_ids`, `attention_mask`, `position_ids`, `past_key_values.{i}.key/value` como entradas; `logits` y `present.{i}.key/value` como salidas), lo que permite validar el pipeline de inferencia sin depender de pesos reales ni de descargas grandes. El repositorio ocupa practicamente 0 GB y las descargas registradas son 43, coherente con su naturaleza de artefacto de test.

Adicionalmente, el repositorio incluye carpetas con tokenizers sin modificar de otros modelos (GPT-2, Qwen2.5, Phi-3 y CLIP) para las pruebas de tokenizacion del paquete. Este modelo no debe evaluarse como un modelo de lenguaje utilizable en produccion: es un componente de infraestructura de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama, 2 capas, con grouped-query attention (GQA) |
| Parametros totales | no disponible (modelo "tiny" de test; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion ONNX en precision original, sin cuantizacion declarada) |
| Idiomas soportados | no disponible (los pesos son aleatorios; el tokenizer asociado es el de SmolLM2-135M-Instruct) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, operaciones estandar), con tokenizers en formato Hugging Face |

## Arquitectura y entrenamiento

El modelo es un `LlamaForCausalLM` reducido a 2 capas con atencion de consultas agrupadas y pesos inicializados aleatoriamente. No ha sido entrenado con datos: no hay corpus, ni numero de tokens, ni fases de RLHF/DPO. La exportacion se realizo con el script `tools/causal_lm/make_models.py tiny` del repositorio del paquete, generando un grafo ONNX con operaciones estandar (sin operadores personalizados) y opset 17, pensado para ser consumido por Unity Inference Engine.

La innovacion relevante es la fidelidad de la interfaz: el grafo acepta `input_ids`, `attention_mask`, `position_ids` y las claves/valores de cache (`past_key_values.{i}.key/value`), y devuelve `logits` y el cache actualizado (`present.{i}.key/value`), replicando el contrato de las exportaciones de Optimum. Esto permite ejecutar el prompt y cada token nuevo con el mismo modelo y validar la gestion de KV cache en el runtime de Unity. El tokenizer utilizado es el de `HuggingFaceTB/SmolLM2-135M-Instruct`, por lo que el vocabulario y las reglas de tokenizacion corresponden a ese modelo, no a los pesos aleatorios.

## Capacidades

- Generacion de texto aleatorio: el modelo produce secuencias sin coherencia semantica, util solo para verificar que el pipeline de inferencia funciona de extremo a extremo.
- Validacion de KV cache: permite comprobar la correcta propagacion de `past_key_values` y `present` entre pasos de decodificacion.
- Prueba de exportacion ONNX: sirve como referencia de un grafo con operaciones estandar y opset 17 compatible con Unity Inference Engine.
- Prueba de tokenizers: el repositorio incluye tokenizers de GPT-2, Qwen2.5, Phi-3 y CLIP para tests de tokenizacion del paquete.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No tiene capacidades multilingues reales: el tokenizer subyacente es multilingue en la medida en que lo sea SmolLM2, pero los pesos no codifican ningun idioma.

## Casos de uso

- Test de integracion del runtime de Unity: se carga el ONNX en Unity Inference Engine para verificar que el grafo se importa, se ejecuta y devuelve logits con la forma esperada, sin coste de descarga ni requisitos de GPU.
- Validacion de KV cache en decodificacion autoregresiva: se ejecuta el prompt y despues cada token nuevo reutilizando `past_key_values`, comprobando que las formas y los indices de capa son correctos.
- Pruebas de regresion del exportador: el script `make_models.py tiny` genera este modelo como referencia; cualquier cambio en el exportador puede contrastarse contra este artefacto.
- Test de tokenizers en CI: las carpetas `tokenizers/gpt2`, `tokenizers/qwen2_5`, `tokenizers/phi3` y `tokenizers/clip` permiten validar la implementacion de tokenizacion del paquete contra ficheros oficiales sin modificar.
- Verificacion de compatibilidad de opset: al usar solo operaciones estandar de opset 17, sirve para comprobar que el runtime soporta el conjunto minimo de operadores necesario para un decoder Llama.
- Docencia y prototipado de pipelines ONNX: util para demostrar el flujo completo de exportacion, carga y ejecucion de un causal LM en ONNX sin necesidad de pesos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el modelo tiene 2 capas y el repositorio ocupa 0.0 GB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; cualquier iGPU o CPU es suficiente para los tests.
- Cabe en consumer GPU: si, en cualquier modelo (RTX 4090, RTX 3060, etc.), aunque no es necesario.
- Opciones de despliegue: ONNX Runtime, Unity Inference Engine (objetivo principal), y cualquier runtime compatible con ONNX opset 17. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles; al ser un modelo de 2 capas, la latencia sera del orden de microsegundos a milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| julienkay/tiny-random-LlamaForCausalLM-onnx | 2 capas, tamano no disponible | no disponible | Fixture de test ONNX para Unity | Apache-2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | no disponible en la informacion | Modelo pequeno real para inferencia en dispositivo | Apache-2.0 | Hugging Face |
| Modelos "tiny-random" de Hugging Face (p. ej. variantes de prueba de Llama) | variable, normalmente < 10M | no disponible | Tests de pipelines y tokenizers | variable | Hugging Face |

La comparacion con SmolLM2-135M-Instruct es relevante porque este repositorio reutiliza su tokenizer; sin embargo, SmolLM2 es un modelo entrenado y este no. Frente a otros modelos "tiny-random", la diferencia es la exportacion ONNX explicita con contrato de Optimum y la inclusion de tokenizers de terceros para tests.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no genera texto coherente y no debe usarse para ninguna tarea de NLP real.
- No ha sido entrenado ni alineado; no hay garantia de comportamiento, sesgos medibles ni calidad.
- No es apto para produccion, atencion al cliente, generacion de codigo ni ninguna aplicacion final.
- La licencia Apache-2.0 permite uso comercial del artefacto, pero su unico uso razonable es como fixture de test.
- Los tokenizers incluidos conservan la licencia de su origen (MIT para GPT-2, Phi-3 y CLIP; Apache-2.0 para Qwen2.5), por lo que deben respetarse esas licencias al reutilizarlos.
- No se declaran idiomas soportados ni longitud de contexto; cualquier uso que dependa de estos parametros debe verificarse contra el grafo ONNX.
- El repositorio fue creado y actualizado en noviembre de 2026 segun los metadatos; verificar la fecha antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julienkay/tiny-random-LlamaForCausalLM-onnx
- Repositorio del paquete Unity: https://github.com/julienkay/tools.doji.transformers
- Tokenizer de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Tokenizer GPT-2: https://huggingface.co/openai-community/gpt2
- Tokenizer Qwen2.5: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Tokenizer Phi-3: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Tokenizer CLIP: https://huggingface.co/openai/clip-vit-base-patch32
