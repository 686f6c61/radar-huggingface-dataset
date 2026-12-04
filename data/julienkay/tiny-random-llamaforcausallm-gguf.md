# julienkay/tiny-random-LlamaForCausalLM-GGUF

## Resumen

`julienkay/tiny-random-LlamaForCausalLM-GGUF` es un modelo de prueba (no un modelo de produccion) publicado por el desarrollador julienkay. Consiste en un `LlamaForCausalLM` de dos capas con pesos aleatorios, exportado a formato GGUF de llama.cpp en tres variantes de precision (F32, BF16 y Q8_0). Su proposito es servir como fixture de tests para el paquete de Unity `tools.doji.transformers`, que implementa inferencia de transformers en C# dentro del motor Unity.

El modelo no ha sido entrenado: genera texto aleatorio a partir de un tokenizador real (el de `HuggingFaceTB/SmolLM2-135M-Instruct`, con pre-tokenizador `smollm`). Con 1.591.456 parametros totales, 4 cabezas de consulta y 2 cabezas de clave/valor, su utilidad es exclusivamente de verificacion: comprobar que la carga de GGUF, la tokenizacion y el calculo de logits en el runtime de Unity coinciden con las referencias generadas por llama.cpp.

Es relevante para desarrolladores que integren inferencia LLM en Unity o en C#, porque documenta un flujo reproducible de conversion (transformers a GGUF mediante `convert_hf_to_gguf.py`) y proporciona logits y tokens de referencia para validar implementaciones. No debe confundirse con un modelo usable para generacion de texto real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, 2 capas) |
| Parametros totales | 1.591.456 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, BF16, Q8_0 (matrices Q8_0, normas F32) |
| Idiomas soportados | no disponible (tokenizador de SmolLM2-135M-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`model-f32.gguf`, `model-bf16.gguf`, `model-q8_0.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es `llama` en el sentido de llama.cpp: un transformer decoder-only de dos capas con 4 cabezas de atencion para query y 2 para key/value (atencion con grouped-query). Los pesos son aleatorios: el modelo se genera con el script `tools/causal_lm/make_models.py tiny --arch llama` del repositorio del paquete, no mediante entrenamiento. Por tanto, no hay datos de entrenamiento, ni tokens procesados, ni fases de RLHF/DPO.

La innovacion tecnica relevante esta en el pipeline de conversion: se parte del modelo `doji-tech/tiny-random-LlamaForCausalLM-onnx`, se convierte con `convert_hf_to_gguf.py` de llama.cpp (commit `244640b7f26e2a7301b27a24edc4f7feaf97d52f`) usando `--outtype f32`, `bf16` o `q8_0`, y el conversor permuta las filas de los pesos de query y key de cada cabeza, igual que hace para todos los modelos Llama. Ademas se generan logits y tokens de referencia con `make_models.py gguf-references --f32` para los tests. El tokenizador es el de SmolLM2-135M-Instruct con pre-tokenizador `smollm`.

## Capacidades

- Generacion de texto aleatorio: no produce texto coherente; su salida es ruido estadistico derivado de pesos sin entrenar.
- Carga y ejecucion en formato GGUF mediante llama.cpp y runtimes compatibles.
- Validacion de tokenizacion: usa el tokenizador real de SmolLM2-135M-Instruct, lo que permite comprobar la implementacion del pre-tokenizador `smollm`.
- Verificacion de logits: incluye referencias de logits y tokens para comparar la salida numerica de implementaciones alternativas.
- Soporte de atencion con grouped-query (4 cabezas query, 2 key/value), util para probar esa ruta de codigo.
- Integracion con Unity a traves de `Doji.AI.Transformers` (`AutoModelForCausalLM.FromGguf`, `AutoTokenizer.FromGguf`).
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Test de integracion en Unity: cargar `model-q8_0.gguf` con `AutoModelForCausalLM.FromGguf` y comparar los logits obtenidos contra las referencias del repositorio para detectar regresiones en el runtime C#.
- Validacion de un conversor propio a GGUF: usar las tres variantes (F32, BF16, Q8_0) para verificar que la cuantizacion de matrices y la preservacion de normas en F32 se implementan correctamente.
- Pruebas de tokenizacion: comprobar que el pre-tokenizador `smollm` produce los mismos IDs que el tokenizador de HuggingFaceTB/SmolLM2-135M-Instruct en textos de prueba.
- Desarrollo de kernels de atencion en C#: el modelo, con 4 cabezas query y 2 key/value, ejercita la ruta de grouped-query attention sin el coste de un modelo grande.
- CI/CD de paquetes de inferencia: al ocupar menos de 0,1 GB, puede incluirse en pipelines de integracion continua para ejecutar tests de carga y forward pass en cada commit.
- Pruebas de compatibilidad entre runtimes: comparar la salida de llama.cpp, del runtime de Unity y de otras implementaciones GGUF sobre el mismo fichero para aislar discrepancias numericas.
- Benchmarking de sobrecarga de carga: medir el tiempo de carga y de inicializacion de un GGUF en Unity con un modelo minimo, aislando el coste fijo del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo no esta entrenado y no tiene sentido evaluarlo en tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en cualquiera de las tres variantes (1,59 M de parametros; F32 ocupa unos 6,4 MB, Q8_0 alrededor de 2 MB).
- GPU recomendadas: cualquier GPU con soporte de llama.cpp; el modelo cabe en memoria de CPU sin problema.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU; tambien funciona en CPU pura.
- Opciones de despliegue: llama.cpp, `llama-cli`, `llama-server`, bindings de Unity (`tools.doji.transformers`) y cualquier runtime que lea GGUF. vLLM y TGI no estan orientados a este caso de uso.
- Latencia y throughput: no disponibles; por el tamano, la latencia estara dominada por la sobrecarga de carga y de inicializacion del runtime, no por el calculo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| julienkay/tiny-random-LlamaForCausalLM-GGUF | 1,59 M | no disponible | Fixture de tests GGUF/Unity | Apache 2.0 | Hugging Face |
| doji-tech/tiny-random-LlamaForCausalLM-onnx | no disponible | no disponible | Fixture de tests en ONNX | no disponible | Hugging Face |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | no disponible | Modelo pequeno real de instrucciones | Apache 2.0 | Hugging Face |

La comparativa con modelos de produccion no es pertinente: este modelo solo es comparable con otros fixtures de test. SmolLM2-135M-Instruct se incluye porque aporta el tokenizador, no porque sea un equivalente funcional.

## Limitaciones y advertencias

- No ha sido entrenado: genera texto aleatorio y no debe usarse para ninguna tarea de lenguaje real.
- Sesgos: no aplica en el sentido habitual; los pesos aleatorios no incorporan sesgos de datos, pero tampoco producen salidas significativas.
- Alucinacion: total por construccion; cualquier salida es ruido.
- Contexto e idiomas: no documentados; el tokenizador subyacente es multilingue, pero el modelo no procesa lenguaje de forma util.
- Licencia Apache 2.0, que permite uso comercial del artefacto, aunque su unica utilidad practica es el test.
- Caveat de produccion: no desplegar en entornos de usuario; su presencia en un pipeline de inferencia real indicaria un error de configuracion.
- El tokenizador procede de SmolLM2-135M-Instruct (Apache 2.0); conviene mantener la atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julienkay/tiny-random-LlamaForCausalLM-GGUF
- Modelo base ONNX: https://huggingface.co/doji-tech/tiny-random-LlamaForCausalLM-onnx
- Tokenizador de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio del paquete Unity: https://github.com/julienkay/tools.doji.transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
