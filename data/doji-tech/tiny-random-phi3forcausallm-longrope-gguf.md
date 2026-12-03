# doji-tech/tiny-random-Phi3ForCausalLM-LongRoPE-GGUF

## Resumen

`doji-tech/tiny-random-Phi3ForCausalLM-LongRoPE-GGUF` no es un modelo de lenguaje utilizable en produccion, sino un artefacto de prueba creado por el desarrollador doji-tech para validar el motor de inferencia del paquete de Unity `tools.doji.transformers`. Se trata de un `Phi3ForCausalLM` de solo 2 capas con pesos aleatorios (2.072.744 parametros totales) empaquetado en formato GGUF de llama.cpp, disenado especificamente para ejercitar la ruta de codigo de LongRoPE, el mecanismo de escalado de RoPE que usan los modelos Phi-3 de contexto largo de Microsoft.

El interes tecnico del artefacto esta en su configuracion de contexto dual: el modelo declara un contexto original de 12 posiciones y un contexto extendido de 48 posiciones mediante factores de escalado cortos y largos (`rope_factors_short` y `rope_factors_long`), de modo que un prompt corto consume los factores cortos y la generacion conmuta a los largos. Esto permite a los desarrolladores del paquete Unity verificar que la implementacion de atencion reproduce correctamente el comportamiento de conmutacion de LongRoPE frente a logits de referencia generados por transformers.

Se publica en tres variantes de precision (F32, BF16 y Q8_0) y reutiliza el tokenizer sentencepiece de `microsoft/Phi-3-mini-4k-instruct` bajo licencia MIT. No debe confundirse con un modelo Phi-3 real: no ha sido entrenado, no tiene capacidades linguisticas y su salida es texto aleatorio. Su relevancia es exclusivamente como fixture de test para ingenieria de inferencia en el ecosistema Unity.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Phi-3 (`Phi3ForCausalLM`), 2 capas, con LongRoPE |
| Parametros totales | 2.072.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12 posiciones (corto) / 48 posiciones (largo) mediante factores LongRoPE |
| Tipos de cuantizacion | F32, BF16 (matrices BF16 con norms F32), Q8_0 (matrices Q8_0 con norms F32) |
| Idiomas soportados | no disponible (tokenizer de Phi-3-mini-4k-instruct; el modelo genera texto aleatorio) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp, arquitectura `phi3`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la topologia de Phi-3 (`Phi3ForCausalLM`) truncada a 2 capas y con pesos inicializados aleatoriamente. No ha pasado por entrenamiento alguno: no hay preentrenamiento, ni ajuste supervisado, ni RLHF/DPO. Su unico proposito es servir de fixture reproducible para los tests del paquete Unity `tools.doji.transformers`.

La innovacion relevante no esta en el modelo sino en como se serializa el escalado de contexto. Los ficheros GGUF contienen los factores de escalado de RoPE en los tensores `rope_factors_short` y `rope_factors_long`, y el factor de atencion en `phi3.rope.scaling.attn_factor`. Con un contexto original de 12 posiciones y uno extendido de 48, el motor de inferencia debe aplicar los factores cortos para prompts cortos y conmutar a los largos durante la generacion, lo que convierte al artefacto en un banco de pruebas de esa logica. La conversion se realizo con `convert_hf_to_gguf.py` de llama.cpp (commit `244640b7f26e2a7301b27a24edc4f7feaf97d52f`) en tres outtypes distintos.

## Capacidades

- No dispone de capacidades linguisticas reales: genera texto aleatorio por construccion.
- Sirve como fixture de validacion de inferencia GGUF en el motor de Unity `tools.doji.transformers`.
- Ejercita la ruta de codigo de LongRoPE con conmutacion de factores cortos a largos durante la generacion.
- Permite verificar la paridad de logits y tokens frente a referencias generadas por transformers.
- Valida la carga del tokenizer sentencepiece de Phi-3-mini-4k-instruct desde el propio fichero GGUF.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.
- No tiene capacidades multilingues evaluables.

## Casos de uso

- Test de regresion del motor de inferencia: el paquete `tools.doji.transformers` compara los logits y tokens generados por su implementacion C# con las referencias almacenadas en el repositorio, detectando desviaciones en la atencion o en el escalado de RoPE.
- Validacion de la conmutacion LongRoPE: con prompts de distinta longitud se comprueba que el motor aplica `rope_factors_short` en contexto corto y `rope_factors_long` al superar las 12 posiciones, un caso dificil de cubrir con modelos reales por su coste.
- Pruebas de carga de GGUF en Unity: al ser un fichero de pocos megabytes, permite iterar rapidamente sobre el parser GGUF y la gestion de tensores sin depender de modelos de varios GB.
- Verificacion de las tres rutas de cuantizacion: los ficheros F32, BF16 y Q8_0 permiten comprobar que el motor deserializa correctamente cada tipo de tensor y que las norms se mantienen en F32 en las variantes reducidas.
- Integracion continua del paquete: al ser un artefacto pequeno y determinista, encaja como test automatizado en pipelines de CI sin requerir GPU ni grandes volumenes de descarga.
- Pruebas del tokenizer embebido: valida la extraccion y uso del tokenizer sentencepiece de Phi-3 desde el propio GGUF, un paso critico antes de abordar modelos Phi-3 reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo no ha sido entrenado y genera texto aleatorio, por lo que cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en cualquiera de las tres variantes, dado el tamano del repositorio (0.0 GB) y los 2,07 M de parametros.
- GPU recomendadas: ninguna en particular; funciona en CPU sin problema y en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o profesional (A100, H100) sin aprovecharlas.
- Cabe en cualquier GPU consumer y en dispositivos embebidos; el cuello de botella es el motor de inferencia, no el modelo.
- Opciones de despliegue: llama.cpp y el motor propio de Unity `tools.doji.transformers` (`AutoModelForCausalLM.FromGguf`). No esta pensado para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; al ser un modelo de test no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doji-tech/tiny-random-Phi3ForCausalLM-LongRoPE-GGUF | 2,07 M | 12 / 48 (LongRoPE) | Fixture de test para Unity | MIT | Hugging Face (GGUF) |
| microsoft/Phi-3-mini-4k-instruct | 3,8 B | 4.096 | Modelo instructivo real | MIT | Hugging Face |
| microsoft/Phi-3-mini-128k-instruct | 3,8 B | 131.072 | Modelo instructivo de contexto largo con LongRoPE | MIT | Hugging Face |

La comparativa con Phi-3-mini es pertinente solo por compartir arquitectura y tokenizer: el artefacto de doji-tech reproduce la topologia y el escalado LongRoPE de Phi-3 a escala minima para tests, mientras que los modelos de Microsoft son modelos entrenados y utilizables. No se conocen otros fixtures publicos equivalentes en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo utilizable: genera texto aleatorio y no responde a instrucciones.
- Los pesos son aleatorios; no ha habido entrenamiento ni ajuste de ningun tipo.
- El contexto es de 12 y 48 posiciones, insuficiente para cualquier tarea real.
- No hay datos de sesgos, alucinacion o comportamiento multilingue porque no hay comportamiento aprendido.
- La licencia MIT permite uso comercial del artefacto, pero no aporta ninguna funcionalidad de produccion.
- No debe desplegarse como servicio de generacion de texto ni confundirse con un Phi-3 real.
- Depende de la implementacion concreta de LongRoPE de llama.cpp (commit especifico); cambios en el formato pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doji-tech/tiny-random-Phi3ForCausalLM-LongRoPE-GGUF
- Repositorio del paquete Unity: https://github.com/julienkay/tools.doji.transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Tokenizer de referencia: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
