# mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX

## Resumen

Qwen4-35B-A3B-REAP128-6bit-MLX es una cuantizacion experimental en formato MLX del modelo multimodal Qwen/Qwen4-35B-A3B, preparada por el usuario mchen04 para inferencia en Apple Silicon mediante la libreria mlx-vlm. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de tipo Mixture of Experts (MoE) con capacidades de vision y lenguaje (pipeline image-text-to-text), disenado para tareas de comprension de imagen y generacion de texto. Esta edicion concreta aplica cuantizacion de 6 bits con group size 64 y una poda de expertos REAP que retiene 128 expertos, reduciendo el peso residente en memoria respecto a las ediciones sin podar.

La relevancia de esta variante radica en su enfoque de despliegue en hardware de consumo: mantiene la tabla de embeddings n-gram PLE en un almacen externo mmap (ple-store.json) para que no consuma memoria GPU cableada, y ofrece un peso residente de 15,14 GiB con un pico de memoria MLX de 17,14 GiB. Esto la hace viable en equipos Apple Silicon de gama alta, como el M4 Mac Mini referenciado en las etiquetas del repositorio.

No obstante, el autor marca explicitamente esta edicion como experimental y no verificada: falla en una prueba de texto no vista sobre el planeta mas grande (no cierra en 256 tokens) y todas las ediciones podadas con REAP confunden un circulo azul con un "ovalo azul" en un fixture deterministico de vision. Es, por tanto, una pieza de evaluacion tecnica mas que un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language), formato MLX |
| Parametros totales | 19.367.565.203 (pesos en safetensors del checkpoint cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con tabla PLE externa en mmap (ple-store.json) |
| Poda de expertos | REAP128 (128 expertos retenidos), calibracion con 96 muestras de gsm8k_train + wikitext2_train + mbpp_train, semilla 42 |
| Tamano en disco | 31,87 GiB |
| Pesos residentes | 15,14 GiB |
| Pico de memoria MLX | 17,14 GiB |
| Libreria | mlx-vlm |
| Estado | experimental (no verificado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con capacidad multimodal (comprension de imagen y texto). Esta edicion no reentrena el modelo: parte de la revision upstream 849378c8db0d4537b7c6731738147378729d8920 y aplica dos transformaciones. Primero, una cuantizacion de 6 bits con group size 64 sobre los pesos. Segundo, una poda de expertos REAP (saliency pruning) guiada por una formula de norma de activacion de experto ponderada por el router (con renormalize_router_weights=True), calibrada sobre 96 muestras de gsm8k_train, wikitext2_train y mbpp_train con semilla 42, reteniendo 128 expertos y dejando un manifiesto reproducible en reap_manifest.json.

La innovacion tecnica mas destacable es la gestion de la tabla de embeddings n-gram PLE: se mantiene en un almacen externo mmap referenciado desde text_config.ple_storage, de modo que no ocupa memoria GPU cableada. Esto explica la diferencia entre el tamano en disco (31,87 GiB) y los pesos residentes (15,14 GiB). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y comprension de lenguaje en el modelo base, preservadas segun el autor.
- Comprension de imagenes (image-text-to-text): identificacion de formas y contenido visual, con limitaciones documentadas en las ediciones podadas.
- Razonamiento y matematicas: la calibracion de la poda incluye gsm8k y mbpp, lo que sugiere uso previsto en tareas de razonamiento y codigo.
- Generacion de codigo: el modelo base se asocia a tareas de programacion (mbpp en calibracion), aunque no se detallan capacidades especificas.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion.

## Casos de uso

- Evaluacion de tecnicas de poda y cuantizacion: investigadores pueden usar esta edicion para medir el impacto de REAP128 a 6 bits frente a las ediciones sin podar del mismo autor, comparando el fixture deterministico de vision y las pruebas de texto.
- Despliegue en Apple Silicon de gama alta: con 17,14 GiB de pico de memoria MLX, encaja en equipos con memoria unificada suficiente (por ejemplo, M4 Mac Mini con 24 o 32 GB), permitiendo prototipos locales de vision-lenguaje.
- Prototipado de asistentes multimodales: para demos internas de descripcion de imagenes y respuesta a preguntas sobre contenido visual, asumiendo las limitaciones de precision documentadas.
- Investigacion sobre almacenamiento externo de embeddings: el esquema de tabla PLE en mmap sirve como referencia para disenar despliegues que separen pesos residentes de tablas de gran tamano.
- Experimentacion con calibracion de poda: el manifiesto reproducible (semilla 42, 96 muestras) permite replicar y variar el proceso de seleccion de expertos.
- Benchmarking de fidelidad tras cuantizacion: util para comparar la degradacion de tareas de razonamiento (gsm8k) y codigo (mbpp) entre 4, 6 y 8 bits dentro de la familia de releases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta pruebas cualitativas: fallo en un prompt de texto sobre el planeta mas grande (sin cerrar en 256 tokens), confusion de "circulo azul" por "ovalo azul" en el fixture de vision en las cinco ediciones podadas, y repeticion en decodificacion greedy hasta el limite de 256 tokens en la edicion BF16 sin perdida.

## Requisitos de hardware

- VRAM/pico de memoria MLX: 17,14 GiB (pesos residentes 15,14 GiB; tamano en disco 31,87 GiB).
- Hardware objetivo: Apple Silicon; las etiquetas mencionan M4 Mac Mini.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de al menos 24 GB (recomendable 32 GB para margen).
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX y esta pensado para Apple Silicon; no se documenta soporte CUDA.
- Opciones de despliegue: mlx-vlm (libreria indicada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Pico de memoria | Licencia | Estado |
|---|---|---|---|---|---|---|
| REAP128 6-bit (esta ficha) | 19,37B en checkpoint | no disponible | 6 bits | 17,14 GiB | apache-2.0 | experimental |
| Qwen4-35B-A3B-6bit-MLX (sin podar) | no disponible | no disponible | 6 bits | 8,96 GiB | apache-2.0 | verificado |
| Qwen4-35B-A3B-REAP192-6bit-MLX | no disponible | no disponible | 6 bits | 8,96 GiB | apache-2.0 | verificado |
| Qwen4-35B-A3B-4bit-MLX (sin podar) | no disponible | no disponible | 4 bits | 9,70 GiB | apache-2.0 | verificado |

La comparativa se limita a la propia familia de releases del autor, ya que no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental y no verificado: el autor indica que falla en un prompt de texto no visto (planeta mas grande) sin cerrar en 256 tokens.
- Degradacion en vision: todas las ediciones podadas con REAP confunden un circulo azul con un "ovalo azul" en el fixture deterministico.
- Repeticion en decodificacion greedy: documentada en la edicion BF16, con riesgo de bucles hasta el limite de tokens.
- Poda agresiva: REAP128 retiene 128 expertos, lo que puede reducir la calidad frente a REAP192 o las ediciones sin podar.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible: limita la planificacion de cargas con contexto largo.
- Dependencia de mlx-vlm y Apple Silicon: no hay soporte documentado para CUDA ni otros runtimes.
- Licencia apache-2.0: permite uso comercial, pero el estado experimental desaconseja produccion sin validacion propia.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion BF16 sin perdida: https://huggingface.co/mchen04/Qwen4-35B-A3B-BF16-MLX
- Edicion 4 bits sin podar: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Edicion 6 bits sin podar: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Edicion 8 bits sin podar: https://huggingface.co/mchen04/Qwen4-35B-A3B-8bit-MLX
- Edicion REAP192 4 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Edicion REAP192 6 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX
- Edicion REAP192 8 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- Edicion REAP128 4 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
