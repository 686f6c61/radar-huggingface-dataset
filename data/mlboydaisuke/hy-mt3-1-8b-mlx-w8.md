# mlboydaisuke/Hy-MT3-1.8B-MLX-w8

## Resumen

Hy-MT3-1.8B-MLX-w8 es una version cuantizada a 8 bits en formato MLX del modelo tencent/Hy-MT3-1.8B, publicada por el usuario mlboydaisuke. Se trata de una conversion reproducible orientada a la comparacion de runtimes en Apple Silicon dentro del proyecto edge-llm-bench, que exige que cada runtime almacene los grupos de pesos con el mismo numero de bits para que la comparacion sea justa.

El modelo base pertenece a la familia Hy-MT3 de Tencent, con arquitectura densa de tipo hunyuan_v1_dense y aproximadamente 1.8 mil millones de parametros. La conversion emplea cuantizacion afin con 8 bits y group_size de 32 en todas las capas lineales del cuerpo y en el token embedding, mientras que la cabeza de salida queda atada al embedding y los tensores pequenos (129, como las normas) se mantienen en bfloat16.

Su relevancia es acotada: no es un modelo nuevo ni un entrenamiento, sino una distribucion de pesos lista para ejecutar con mlx-lm en Macs con Apple Silicon, con anchos de cuantizacion identicos a los de las versiones int8 de litert-community y Q8_0 de la familia GGUF de Tencent, lo que permite benchmarks cruzados de runtimes sobre el mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo hunyuan_v1_dense) |
| Parametros totales | 1.8B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (afina, group_size 32) en capas lineales y embedding; bfloat16 en tensores pequenos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base tencent/Hy-MT3-1.8B, etiquetado como hunyuan_v1_dense, es decir, un transformer denso de aproximadamente 1.8 mil millones de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta conversion no los detalla.

La innovacion tecnica de esta publicacion es exclusivamente el proceso de cuantizacion: se parte de la revision 3e6f986e50bc409f31168973183bf653b236174d del modelo base y se aplica `mlx_lm.convert` con cuantizacion afin a 8 bits y group_size 32 mediante un predicado que afecta a todos los modulos con metodo `to_quantized`. Los tensores pequenos (129, como las normas) quedan en bfloat16. El resultado son anchos de cuantizacion equivalentes a los de `Hy-MT3-1.8B_int8.litertlm` y `Hy-MT3-1.8B-Q8_0.gguf`, lo que habilita comparaciones de rendimiento entre runtimes (MLX, LiteRT-LM, llama.cpp) sobre el mismo modelo y la misma precision efectiva.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Modo de razonamiento configurable: la plantilla de chat admite el parametro `enable_thinking` (etiquetas think), que puede activarse o desactivarse en tiempo de inferencia.
- Ejecucion nativa en Apple Silicon mediante mlx-lm (probado con mlx-lm 0.32.2 en un Apple M4 Max).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Benchmarking de runtimes en Apple Silicon: el proposito declarado es alimentar edge-llm-bench, comparando MLX frente a LiteRT-LM y llama.cpp con pesos de 8 bits en todos los casos. Se usaria ejecutando el mismo prompt y max-tokens en cada runtime y midiendo latencia y throughput.
- Prototipado local de asistentes conversacionales en Mac: con 2.0 GB de repo y cuantizacion de 8 bits, el modelo cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon, permitiendo iterar sobre prompts y plantillas de chat sin GPU dedicada.
- Evaluacion de modelos pequenos para despliegue en el borde: sirve como referencia de calidad de un modelo de 1.8B en tareas de generacion de texto antes de decidir si se adopta la familia Hy-MT3 en productos con restricciones de memoria.
- Generacion de texto con modo de razonamiento controlado: el flag `enable_thinking` permite comparar calidad y coste computacional entre respuestas directas y respuestas con cadena de razonamiento en el mismo modelo.
- Integracion en pipelines de inferencia local con mlx-lm: la API de linea de comandos (`mlx_lm.generate`) facilita incluirlo en scripts de evaluacion automatica o en pruebas de regresion de calidad.
- Base para conversiones adicionales: al estar en safetensors MLX, puede recuantizarse a 4 bits u otros group_size con `mlx_lm.convert` para explorar el compromiso calidad/memoria en hardware con menos RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag benchmark y el proyecto edge-llm-bench, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 2.0 GB, por lo que la inferencia con pesos de 8 bits requiere del orden de 2 GB de memoria para los pesos, mas el overhead de contexto y activaciones (no cuantificado en la informacion disponible).
- GPU recomendadas: Apple Silicon exclusivamente, dado que el formato MLX solo se ejecuta en chips de Apple; probado en un Apple M4 Max.
- Cabe en consumer GPU: no en GPU NVIDIA/AMD mediante MLX; para esas plataformas habria que usar las versiones GGUF (Q8_0) o int8 de LiteRT.
- Opciones de despliegue: mlx-lm 0.32.2 (comando `mlx_lm.generate --model mlboydaisuke/Hy-MT3-1.8B-MLX-w8 --prompt "Hello" --max-tokens 256 --chat-template-config '{"enable_thinking": false}'`). No aplica vLLM, llama.cpp, Ollama ni TGI para este formato concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| mlboydaisuke/Hy-MT3-1.8B-MLX-w8 | 1.8B (no verificado) | No disponible | 8 bits, group_size 32 | Apache-2.0 | MLX (Apple Silicon) |
| litert-community/Hy-MT3-1.8B (`_int8.litertlm`) | 1.8B | No disponible | 8 bits equivalente | Apache-2.0 (heredada) | LiteRT-LM |
| tencent/Hy-MT3-1.8B-GGUF (`Q8_0`) | 1.8B | No disponible | 8 bits equivalente | Apache-2.0 | llama.cpp y derivados |
| tencent/Hy-MT3-1.8B (original) | 1.8B | No disponible | Sin cuantizar | Apache-2.0 | Multiples |

Las tres variantes cuantizadas comparten anchos de bits por grupo, de modo que las diferencias de rendimiento observadas en edge-llm-bench reflejan el runtime y no la precision de los pesos. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion de terceros (mlboydaisuke), no una publicacion oficial de Tencent; la calidad depende de la fidelidad de la cuantizacion respecto al modelo base.
- El recuento de parametros de 1.8B procede del nombre del modelo y no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- La cuantizacion a 8 bits introduce una perdida de precision no cuantificada en la model card; no hay evaluaciones que midan la degradacion frente al modelo original.
- Formato MLX: solo ejecutable en Apple Silicon con mlx-lm; no es portable a GPU NVIDIA/AMD ni a CPU x86 sin reconversion.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni comportamiento en contextos largos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base tencent/Hy-MT3-1.8B y de los datos de entrenamiento subyacentes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion comunitaria.
- Las capacidades de tool calling, agentes y multimodalidad no estan documentadas; no deben asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Hy-MT3-1.8B-MLX-w8
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Version GGUF oficial: https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF
- Version LiteRT-LM: https://huggingface.co/litert-community/Hy-MT3-1.8B
- Proyecto de benchmarking: https://github.com/john-rocky/edge-llm-bench
