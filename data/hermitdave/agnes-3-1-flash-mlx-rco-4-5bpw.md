# hermitdave/Agnes-3.1-Flash-MLX-RCO-4.5bpw

## Resumen

Agnes-3.1-Flash-MLX-RCO-4.5bpw es una cuantizacion de 4,5 bits por peso del modelo Agnes-3.1-Flash (BF16), realizada por el usuario hermitdave con el pipeline de precision mixta RCO/oQ y reordenada para su uso en MLX. El modelo base es un MoE de la familia Qwen4-exp con atencion lineal gated-deltaNet intercalada con atencion completa, y presenta una ventana de contexto de 1 millon de tokens.

La version cuantizada se distribuye como safetensors fragmentados (37 shards de transformer y 11 shards de ngram/PLE, alrededor de 36,5 GiB en total) con la asignacion de bits por tensor registrada en `config.json`. La relevancia de esta ficha radica en que ofrece una alternativa ejecutable en Apple Silicon mediante MLX para un modelo que, en BF16, seria inviable en hardware de consumo.

No obstante, conviene tener presente que el modelo base tiene un vocabulario de 248.320 tokens, 256 expertos (8 activos por token) y un layout especifico (`qwen4_exp`) que no es compatible con transformers estandar; esto condiciona tanto el despliegue como la evaluacion de la calidad resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Qwen4-exp con atencion lineal gated-deltaNet intercalada con atencion completa cada 4 capas; hyper-connection (`hc_count` 4, rango bajo 256); componente ngram/PLE (`ple_layer_ids` `[2]`) |
| Parametros totales | no disponible (el recuento no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | no disponible (la model card indica 8 expertos activos de 256 por token, sin cifra absoluta de parametros activos) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | ~4,5 bits por peso efectivos, `group_size` 64, afin; 4-bit en bloques MoE (gate/up/down), shared expert y PLE; 6-bit en algunos mixers de hyper-connection; 8-bit en embeddings, `lm_head`, indexer de atencion, `k_proj`, `in_proj_a` y `shared_expert_gate` |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | Safetensors fragmentado (37 shards de transformer + 11 shards ngram/PLE), layout MLX/qwen4_exp; requiere el port qwen4_exp de mlx-lm o oMLX |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina 48 capas con 256 expertos en configuracion MoE (8 expertos activos por token), dimension oculta de 2048, 16 cabezas de atencion y 2 KV heads con `head_dim` 256, y un vocabulario de 248.320 tokens. La parte de atencion es hibrida: capas de atencion lineal gated-deltaNet intercaladas con atencion completa cada cuarta capa, complementadas con hyper-connection de 4 vias con rango bajo 256 y un componente ngram/PLE cuyas capas activas se indexan en `ple_layer_ids: [2]`. Este diseno busca reducir el coste de atencion para permitir contextos de 1 M de tokens.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si se uso RLHF o DPO); esos datos pertenecen a la ficha del modelo Agnes-3.1-Flash y no se detallan en esta cuantizacion. La innovacion tecnica concreta de esta version es el pipeline RCO/oQ: una asignacion mixta de bits por tensor, guiada por una matriz de importancia fusionada (`hermitdave/Agnes-3.1-Flash-imatrix`, capturada sobre Agnes BF16 con el corpus v6 de Bartowski) y una base de errores por bloque. La validacion reportada es una equivalencia de layout: un re-etiquetado (`oqlayout`) del build es numericamente identico (KL 0,0000 / top-1 100 % sobre 2×512 tokens), lo que confirma que el reordenamiento es sin perdida, pero no que la cuantizacion iguale al BF16.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de hasta 1.000.000 de tokens.
- Razonamiento y generacion de codigo: capacidades implicitas del modelo base Agnes-3.1-Flash; no se documentan resultados especificos en la model card de esta cuantizacion.
- Uso de modelos MoE con 8 expertos activos por token, pensado para eficiencia en inferencia respecto a un modelo denso equivalente.
- Atencion lineal hibrida (gated-deltaNet) que reduce el coste computacional en secuencias largas.
- Soporte de tool calling / function calling y comportamiento de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`; otros idiomas no estan declarados.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en Apple Silicon: gracias al formato MLX y a los 4,5 bpw, el modelo puede cargarse en equipos con memoria unificada amplia usando mlx-lm (port qwen4_exp) u oMLX, sin necesidad de GPUs dedicadas.
- Procesamiento de documentos largos en ingles: la ventana de 1 M de tokens permite analizar informes, expedientes o repositorios completos en una sola pasada, con atencion lineal hibrida para controlar el coste.
- Prototipado en investigacion academica: al ser una cuantizacion sobre un modelo Apache-2.0, sirve como banco de pruebas para experimentos de evaluacion de cuantizacion o de atencion hibrida en entornos de laboratorio con pocos recursos.
- Resumen y extraccion de informacion en corpus extensos: el componente ngram/PLE y los 1 M de contexto facilitan tareas de resumenes sobre libros, actas o conjuntos de normas.
- Evaluacion comparativa de tecnicas de cuantizacion mixta: el modelo sirve como caso de estudio para medir el efecto de 4-bit, 6-bit y 8-bit por tipo de tensor frente al BF16, dado que la model card documenta explicitamente la asignacion de bits.
- Generacion de texto asistida en pipelines de datos: puede usarse como motor de generacion de corpus sinteticos o de aclaraciones de datos en ingles, siempre que el hardware soporte el qwen4_exp port.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la equivalencia de layout (KL 0,0000 y top-1 100 % sobre 2×512 tokens), que no mide la calidad de la cuantizacion frente al BF16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma precisa; el repo ocupa 39,2 GB (la model card indica ~36,5 GiB de pesos), por lo que se necesita memoria unificada o VRAM de al menos ~40 GB para cargar todos los shards en MLX.
- GPUs recomendadas: no aplica directamente, ya que el formato es MLX (Apple Silicon); para usar este modelo en GPU NVIDIA/AMD se necesitaria una version en otro formato (GGUF, etc.), no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no en GPUs consumer convencionales de NVIDIA; si en equipos Apple Silicon con memoria unificada de 64 GB o superior (la propia model card menciona una maquina de 64 GB en la captura de la imatrix).
- Opciones de despliegue: mlx-lm con el port qwen4_exp o oMLX; no es compatible con transformers estandar, vLLM, llama.cpp, Ollama ni TGI con los archivos tal como se distribuyen.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-MLX-RCO-4.5bpw | no disponible (MoE de 256 expertos, 8 activos; 48 capas, hidden 2048) | 1 M tokens | ~4,5 bpw, mixta (4/6/8-bit) | Apache-2.0 | MLX safetensors (qwen4_exp) |
| Agnes-3.1-Flash (BF16) | no disponible | 1 M tokens | BF16 | Apache-2.0 | safetensors BF16 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada otros modelos con la misma arquitectura qwen4_exp y el mismo formato MLX para establecer una comparativa numerica con modelos parecidos.

## Limitaciones y advertencias

- La cuantizacion a ~4,5 bpw es con perdida frente al BF16; no consta ninguna evaluacion independiente de perplejidad o de tareas downstream para esta version.
- Solo se declara soporte de ingles; el uso en otros idiomas no esta garantizado.
- El modelo requiere el port qwen4_exp de mlx-lm o oMLX: tensores fusionados `mlp.switch_mlp`, mixers de hyper-connection y shards ngram no se cargan con transformers estandar.
- El tamano (~36,5 GiB) exige hardware con memoria unificada de 64 GB o mas; no es viable en portatiles o equipos con menos memoria.
- La matriz de importancia se capturo deshabilitando la capa n-gram PLE (no puede convivir con los hidden states transportados en una maquina de 64 GB); afecta a la calibracion, no a los pesos que se distribuyen, que incluyen los shards ngram.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de terceros (Agnes-AI) y se recomienda revisar la ficha del base por si existieran condiciones adicionales no reflejadas en la model card de esta cuantizacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validacion de la comunidad.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/hermitdave/Agnes-3.1-Flash-MLX-RCO-4.5bpw
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Dataset de calibracion (imatrix): https://huggingface.co/hermitdave/Agnes-3.1-Flash-imatrix
