# infosave/Nanbeige4.2-3Bcmf

## Resumen

Nanbeige4.2-3Bcmf es una conversion cuantizada del modelo Nanbeige/Nanbeige4.2-3B al formato CMF (Compact Model Format), un contenedor de un solo fichero servido mediante mmap y ejecutado por un runtime escrito en Rust puro (cortiq). El modelo base es un Looped Transformer de 22 capas fisicas aplicadas dos veces (44 capas virtuales) con re-norm en cada frontera de bucle, disenado como modelo de razonamiento que delibera antes de responder. La conversion la firma el usuario infosave y hereda la licencia Apache-2.0 del modelo original de Nanbeige LLM Lab.

El punto de interes de este repositorio no es el modelo en si, sino el formato y el runtime: un unico fichero `.cmf` de 2.4 GB en cuantizacion q4t que se ejecuta sin Python, con backend nativo Metal en Apple Silicon, CUDA en NVIDIA y Vulkan/DX12 en Linux y Windows. En una RTX A5000 alcanza 106 tok/s en decodificacion y 2995 tok/s de prefill con 4096 tokens de prompt; en un MacBook Air M4 fanless rinde 22.4 tok/s en decodificacion y 181 tok/s de prefill a 512 tokens.

Es relevante ahora por dos motivos: demuestra que un modelo de razonamiento de ~4.17B parametros reales (por el vocabulario de 166k con embeddings no atados) cabe en 2.6 GB de RAM en ejecucion y corre en portatiles y moviles, y valida un camino de despliegue alternativo a llama.cpp/vLLM basado en un runtime Rust de un solo binario con API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (22 capas fisicas x 2 pasadas = 44 capas virtuales, re-norm en cada frontera de bucle) |
| Parametros totales | 4.17B reales (el checkpoint base se etiqueta como "3B"; el vocabulario de 166k con embeddings no atados anade ~1.0B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; la model card reporta mediciones con prompts de 4096 tokens |
| Tipos de cuantizacion | q4t (formato CMF); el conversor `cortiq convert` acepta el flag `--quant q4t` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | CMF (fichero unico `nanbeige42-3b-q4t.cmf`, ~2.4 GB, servido por mmap) |

## Arquitectura y entrenamiento

El modelo base es un Looped Transformer: 22 capas fisicas que se ejecutan dos veces, dando 44 capas virtuales efectivas, con una re-normalizacion en cada frontera de bucle. El runtime cortiq ejecuta el bucle de forma nativa en lugar de desenrollarlo en el grafo. Cada token paga por 44 pasadas de capa, lo que supone aproximadamente 6.3 G de operaciones multiply-accumulate, equivalentes a un modelo denso de ~6B. A eso se suma un vocabulario de 166k con embeddings no atados que anade ~1.0B de parametros, de modo que el checkpoint real contiene 4.17B.

La model card de este repositorio no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). Lo unico que se indica es que se trata de un modelo de razonamiento que "piensa antes de responder" y que conserva ciertas rarezas propias tras la cuantizacion, incluido un opener de razonamiento sobre el que el modelo es muy seguro. La fidelidad de la conversion se verifico contra una referencia en PyTorch float32 construida a partir del codigo de modelado upstream: mismo argmax y mismo orden top-5 en el mismo prompt, con logits q4t dentro de ~2 respecto a la referencia.

## Capacidades

- Generacion de texto autoregresiva con pipeline `text-generation`.
- Razonamiento explicito en modo "thinking": el modelo delibera antes de dar la respuesta final, por lo que conviene reservar varios cientos de `--max-tokens`.
- Ejecucion nativa del bucle del Looped Transformer en el runtime, sin desenrollado del grafo.
- Servidor con API compatible con OpenAI (`cortiq serve`), con streaming de tokens.
- Ejecucion en dispositivo movil mediante CMF Mobile (app Flutter), con modo servidor que expone el telefono como endpoint compatible con OpenAI en la red local.
- Backends acelerados por hardware: Metal nativo en Apple Silicon, CUDA en NVIDIA, Vulkan/DX12 en Linux y Windows.
- Conversor incremental que procesa el checkpoint shard a shard, con requisito de disco libre de un shard mas la salida.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia en portatiles sin GPU dedicada: en un MacBook Air M4 fanless el modelo decodifica a 22.4 tok/s con contexto de 64 tokens y consume ~2.6 GB de RAM mas KV cache, lo que lo hace viable para asistentes locales en equipos de 24 GB de memoria unificada sin refrigeracion activa.
- Despliegue en servidor con GPU NVIDIA: con CUDA en una RTX A5000 rinde 106 tok/s en decodificacion y 2995 tok/s de prefill a 4096 tokens (primer token en 1.36 s), adecuado para servicios de chat con prompts largos y requisitos de latencia moderados.
- Chat en dispositivo movil: CMF Mobile carga el fichero de 2.4 GB y permite conversar con streaming de tokens en el propio telefono, util para escenarios sin conectividad o con requisitos de privacidad.
- Endpoint compatible con OpenAI en red local: `cortiq serve` expone el modelo como API, de modo que herramientas existentes que hablan el protocolo de OpenAI pueden apuntar al runtime sin cambios de codigo; el modo servidor de CMF Mobile permite hacer lo mismo desde un telefono.
- Integracion en pipelines sin Python: al ser un binario Rust unico (`cargo install cortiq-cli`), encaja en contenedores minimos y entornos donde no se quiere arrastrar un stack de Python ni dependencias de CUDA/PyTorch para servir el modelo.
- Evaluacion de modelos de razonamiento en hardware modesto: el modelo delibera antes de responder y puede ejecutarse en CPU (9.2 tok/s en M4) o en GPU integrada, lo que permite experimentar con tecnicas de razonamiento en equipos de desarrollo sin acelerador dedicado.
- Prototipado de cuantizacion y formatos: el flujo `cortiq convert --model Nanbeige/Nanbeige4.2-3B --quant q4t --output ...` permite reproducir la conversion y comparar fidelidad frente a la referencia float32, util para equipos que evaluan formatos de pesos alternativos.

## Benchmarks y rendimiento

Rendimiento medido del runtime cortiq sobre este fichero CMF (metodo `cortiq bench --core`, greedy, sin penalizacion de repeticion, mediana de tres ejecuciones):

| Plataforma | Modo | Decodificacion | Prefill / prompt | Primer token |
|---|---|---|---|---|
| RTX A5000 (24 GB), CUDA, cortiq 0.8.96 | GPU | 106.0-106.6 tok/s | 2995 tok/s @ 4096 tokens | 1.36 s |
| RTX A5000, CUDA, tras prompt de 4096 tokens | GPU | 81.3 tok/s | — | — |
| RTX A5000, Vulkan | GPU | 63.4-63.6 tok/s | 254 tok/s @ 4096 tokens | 16.1 s |
| MacBook Air M4 (24 GB), Metal, contexto 64 | GPU | 22.4 tok/s | — | — |
| MacBook Air M4, solo CPU, contexto 64 | CPU | 9.2 tok/s | — | — |
| MacBook Air M4, Metal, contexto 512 | GPU | 17.6 tok/s | 181 tok/s | 2.7 s |
| MacBook Air M4, Metal, contexto 1024 | GPU | 14.2 tok/s | 143 tok/s | — |
| MacBook Air M4, solo CPU, contexto 512 | CPU | — | 86 tok/s | 6.1 s |
| RTX PRO 6000, Vulkan, cortiq 0.5.49 | GPU | 94.2 tok/s | — | — |
| CPU de 48 nucleos | CPU | 23.1 tok/s | — | — |

El techo teorico en M4 se situa en torno a 31 tok/s: a q4t se leen ~3.9 GB de pesos por token y el M4 mueve ~120 GB/s de ancho de banda, de modo que 22.4 tok/s representa aproximadamente el 72% de ese limite. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: ~2.6 GB en ejecucion mas la KV cache, con un fichero de pesos de ~2.4 GB en q4t.
- GPU recomendadas: RTX A5000 (24 GB) con CUDA para el mejor rendimiento medido; RTX PRO 6000 por Vulkan; cualquier GPU Apple Silicon con Metal.
- Cabe en GPU de consumo: si, el fichero de 2.4 GB entra en GPUs de 8 GB o menos; el cuello de botella es el ancho de banda de memoria, no la capacidad.
- Cabe en CPU: si, con 9.2 tok/s en un M4 y 23.1 tok/s en un CPU de 48 nucleos.
- Opciones de despliegue: cortiq-cli (Rust puro, `cargo install cortiq-cli`, requiere >= 0.5.35), con `cortiq run` para CLI y `cortiq serve` para API compatible con OpenAI; backend CUDA con `--features cuda`; CMF Mobile para Android/iOS via Flutter. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 106 tok/s de decodificacion y 1.36 s de primer token con prompt de 4096 en RTX A5000 con CUDA; 2.7 s de primer token con prompt de 512 en M4 con Metal; 6.1 s en CPU.
- Nota de version: se requiere cortiq >= 0.5.35; versiones anteriores decodifican este fichero a ~9 tok/s y tardan 40 s en ingerir un prompt de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.2-3Bcmf (este) | 4.17B reales (etiquetado 3B) | no disponible (medido a 4096 tokens) | CMF / cortiq (Rust) | Apache-2.0 | Hugging Face, 3229 descargas |
| Nanbeige/Nanbeige4.2-3B (base) | 4.17B reales | no disponible | safetensors / PyTorch | Apache-2.0 | Hugging Face |
| Alternativas de ~3-4B densos | no disponible | no disponible | GGUF, safetensors | variable | no disponible |

La comparativa con modelos de terceros no esta disponible en la informacion proporcionada: no se aportan datos de rendimiento ni especificaciones de modelos alternativos de la misma categoria. La unica comparacion documentada es frente al checkpoint base del que deriva, del que se diferencia exclusivamente en el formato de almacenamiento y en el runtime de ejecucion.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al tratarse de una conversion de formato, los sesgos del checkpoint original se conservan intactos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible. Al ser un modelo de razonamiento, el opener de razonamiento puede aparecer de forma muy marcada y conviene reservar suficientes tokens de salida.
- Idiomas soportados: no disponible. No hay garantia documentada de cobertura multilingue.
- Longitud de contexto: no se declara un maximo explicito; las mediciones llegan a 4096 tokens de prompt, pero no se especifica si el modelo soporta mas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los pesos son propiedad de Nanbeige LLM Lab y este repositorio solo cambia el formato de almacenamiento; conviene revisar los terminos del modelo base.
- Dependencia de runtime: el fichero CMF solo se ejecuta con cortiq >= 0.5.35; versiones anteriores degradan el rendimiento a ~9 tok/s. No es compatible con llama.cpp, vLLM ni Ollama.
- El cuello de botella es el ancho de banda de memoria (~3.9 GB de pesos leidos por token en q4t), no la potencia de calculo; en equipos con menos de ~120 GB/s el rendimiento cae proporcionalmente.
- La cuantizacion q4t introduce una desviacion de ~2 en los logits respecto a la referencia float32; el argmax y el orden top-5 se mantienen en las pruebas realizadas, pero no se garantiza equivalencia numerica exacta.
- El repositorio ocupa 12.0 GB pese a que el fichero q4t pesa 2.4 GB, presumiblemente por artefactos adicionales; hay que tenerlo en cuenta al planificar el espacio en disco.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/infosave/Nanbeige4.2-3Bcmf
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Repositorio del formato CMF y runtime cortiq: https://github.com/infosave2007/cmf
- CMF Mobile (app Flutter): https://github.com/infosave2007/cmfmobile
- Crate cortiq-core en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
