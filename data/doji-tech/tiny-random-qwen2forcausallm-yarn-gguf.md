# doji-tech/tiny-random-Qwen2ForCausalLM-YaRN-GGUF

## Resumen

tiny-random-Qwen2ForCausalLM-YaRN-GGUF es un modelo de prueba publicado por doji-tech, no un modelo destinado a uso productivo. Se trata de un Qwen2ForCausalLM de 2 capas y pesos aleatorios, exportado a formato GGUF de llama.cpp para validar el motor de inferencia del paquete de Unity tools.doji.transformers. Su interes no es la calidad de generacion, sino servir como referencia reproducible para tests de integracion de decodificacion y de escalado de contexto.

El modelo aplica YaRN rope scaling con factor 4 sobre una ventana original de 64 posiciones, extendiendola hasta 256 posiciones. Con head size 8 y rope theta 10000, YaRN mantiene la primera frecuencia, interpola parcialmente la segunda e interpola por completo el resto. Emplea el tokenizador de Qwen/Qwen2.5-0.5B-Instruct bajo licencia Apache 2.0.

Con 4.880.672 parametros totales y un repositorio de aproximadamente 0,1 GB, es un artefacto ligero pensado para verificar que una implementacion de inferencia carga correctamente pesos, metadatos de rope scaling y logits de referencia. Es relevante para desarrolladores que trabajan en motores de inferencia alternativos y necesitan casos de prueba pequenos y deterministas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM), 2 capas |
| Parametros totales | 4.880.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 posiciones originales, 256 posiciones con YaRN (factor 4) |
| Tipos de cuantizacion | F32, BF16 (matrices BF16 y normas F32), Q8_0 (matrices Q8_0 y normas F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model-f32.gguf, model-bf16.gguf, model-q8_0.gguf) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Qwen2 con dos capas, pesos inicializados de forma aleatoria y sin entrenamiento. El modelo incorpora rope scaling de tipo YaRN con factor 4 y original_context_length de 64, de modo que la ventana efectiva pasa a 256 posiciones. Los metadatos de escalado se almacenan en las claves qwen2.rope.scaling.type, qwen2.rope.scaling.factor y qwen2.rope.scaling.original_context_length del GGUF.

No hubo entrenamiento, ajuste supervisado ni RLHF: los pesos son aleatorios por diseno. La generacion de los ficheros se realizo con el script tools/causal_lm/make_models.py del repositorio del paquete (comando tiny --arch qwen2_yarn --no-onnx) y la conversion a GGUF con convert_hf_to_gguf.py de llama.cpp en el commit 244640b7f26e2a7301b27a24edc4f7feaf97d52f, con outtype f32, bf16 o q8_0. El tokenizador procede de Qwen/Qwen2.5-0.5B-Instruct. La innovacion tecnica relevante es la inclusion de logits y tokens de referencia generados por make_models.py gguf-references para comparar la salida del motor bajo prueba.

## Capacidades

- Generacion de texto aleatorio: el modelo produce salida sin coherencia semantica, util solo para verificar el flujo de inferencia.
- Carga de pesos en tres precisiones (F32, BF16, Q8_0) para probar rutas de cuantizacion distintas.
- Validacion de escalado de contexto: permite comprobar la correcta aplicacion de YaRN y la extension de 64 a 256 posiciones.
- Verificacion de metadatos GGUF: las claves de rope scaling pueden leerse y contrastarse contra los logits de referencia.
- Integracion con Unity: pensado para el paquete tools.doji.transformers mediante AutoModelForCausalLM.FromGguf y AutoTokenizer.FromGguf.
- Compatibilidad con endpoints: etiquetado como endpoints_compatible en Hugging Face.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Test de integracion de motores de inferencia: sirve para comprobar que un motor carga un GGUF Qwen2 con metadatos YaRN y produce los logits esperados frente a las referencias del repositorio.
- Validacion de cuantizacion: comparar las salidas de model-f32.gguf, model-bf16.gguf y model-q8_0.gguf permite detectar errores en la implementacion de dequantizacion de cada tipo de tensor.
- Pruebas de escalado de contexto en CI: al tener una ventana original de 64 y una extendida de 256, se puede verificar en integracion continua que la interpolacion de frecuencias rope se aplica segun el factor 4.
- Desarrollo de bindings de Unity: el paquete tools.doji.transformers puede usar este modelo para tests automatizados de carga y generacion sin depender de pesos grandes ni de descargas costosas.
- Verificacion de tokenizadores: al reutilizar el tokenizador de Qwen2.5-0.5B-Instruct, permite probar la ruta de tokenizacion desde GGUF con un vocabulario real.
- Pruebas de regresion en pipelines de conversion: util para validar que una version nueva de convert_hf_to_gguf.py reproduce los mismos metadatos y tensores que la version de referencia.
- Docencia y demostraciones: ejemplo minimo para explicar el formato GGUF y el escalado YaRN sin necesidad de hardware dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo genera texto aleatorio y no esta destinado a tareas evaluables.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquiera de las tres precisiones; el repositorio completo ocupa aproximadamente 0,1 GB.
- GPU recomendadas: cualquier GPU con soporte de llama.cpp o de un motor GGUF compatible; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en cualquier GPU consumer e incluso en CPU, dado el tamano de 4,88 millones de parametros.
- Opciones de despliegue: llama.cpp, motores GGUF compatibles y el paquete de Unity tools.doji.transformers. No se documenta soporte especifico de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; al ser un modelo de prueba, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doji-tech/tiny-random-Qwen2ForCausalLM-YaRN-GGUF | 4,88 M | 64 original / 256 con YaRN | Test de motores de inferencia | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5 B | 32.768 (modelo base del tokenizador) | Instruct generalista | Apache 2.0 | Hugging Face |
| Modelos tiny-random de Hugging Face (familia de pruebas) | variable, del orden de millones | variable | Test de pipelines | variable | Hugging Face |

La comparativa es limitada: no existen alternativas publicas equivalentes con YaRN y referencias de logits para el mismo proposito en la informacion disponible.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no ha sido entrenado y su salida carece de sentido; no debe usarse para ninguna tarea real de generacion.
- Riesgo de alucinacion: total por construccion, ya que no existe conocimiento aprendido.
- Contexto muy reducido: 256 posiciones incluso con YaRN, insuficiente para cualquier caso practico.
- Idiomas: no se documenta ningun soporte linguistico real pese a usar el tokenizador de Qwen2.5.
- Licencia: Apache 2.0 permite uso comercial del artefacto, pero su unica utilidad es el test de software; el tokenizador hereda la licencia Apache 2.0 de Qwen.
- Produccion: no apto. Cualquier uso en produccion seria un error de seleccion de modelo.
- Dependencia de version: los metadatos y tensores estan ligados al commit concreto de llama.cpp indicado; cambios en el conversor pueden alterar la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doji-tech/tiny-random-Qwen2ForCausalLM-YaRN-GGUF
- Repositorio del paquete Unity: https://github.com/julienkay/tools.doji.transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Tokenizador de origen: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
