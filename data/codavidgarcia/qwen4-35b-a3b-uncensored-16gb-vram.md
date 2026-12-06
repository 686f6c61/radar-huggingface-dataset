# codavidgarcia/Qwen4-35B-A3B-Uncensored-16GB-VRAM

## Resumen

Qwen4-35B-A3B Uncensored 16GB VRAM es una cuantizacion extrema en formato GGUF y NInfer del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario codavidgarcia. El objetivo declarado es permitir ejecutar un modelo MoE de gran tamano, con vision y una ventana de contexto de hasta 96K tokens, integramente en una unica GPU consumer de 16 GB de VRAM, como una RTX 4080. Para ello combina la cuantizacion UD-IQ1_M de Unsloth con la edicion de "uncensoring" de benthecarman, que elimina gran parte de los rechazos ante peticiones consideradas borderline.

El modelo conserva la arquitectura MoE del original, con 56.376.690.560 parametros totales segun los safetensors, pero solo activa un subconjunto de expertos por token (de ahi la denominacion A3B). Incorpora ademas una torre de vision para tareas image-text-to-text, una cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla de n-gramas de 11,5 GB que se lee desde disco. El autor reporta entre 205 y 250 tok/s en NInfer y entre 125 y 165 tok/s en llama.cpp sobre una RTX 4080.

La relevancia de esta ficha radica en que demuestra que, con tecnicas agresivas de cuantizacion (IQ1_M), cache KV de 4 bits y offloading selectivo de la tabla de n-gramas, es posible servir un modelo de 56B parametros totales en hardware de consumo, manteniendo un rendimiento en razonamiento cercano al modelo oficial (30/60 en AIME 2025+2026 frente a 31/60). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con torre de vision y cabeza MTP |
| Parametros totales | 56.376.690.560 (segun safetensors) |
| Parametros activos | no disponible (denominacion A3B sugiere ~3B activos, no confirmado) |
| Longitud de contexto | hasta 96K tokens (98304) con cache KV de 4 bits; 64K con INT8 KV |
| Tipos de cuantizacion | UD-IQ1_M (GGUF y NInfer); cache KV en rk4v4-e8 (4 bits) o q8_0/f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (22,3 GB) y .ninfer (11,9 GB) |
| Tamano del repo | 34,3 GB |
| Modelo base | Qwen/Qwen4-35B-A3B, benthecarman/Qwen4-35B-A3B-uncensored, unsloth/Qwen4-35B-A3B-GGUF |
| Libreria | ninfer |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) en el que solo se activan una fraccion de los parametros por token, lo que reduce el coste computacional en inferencia manteniendo una capacidad total de 56,4B parametros. Sobre esa base, Unsloth aplico su cuantizacion dinamica UD-IQ1_M, que asigna distintos niveles de precision por capa para minimizar la perdida de calidad en un presupuesto de bits muy ajustado. benthecarman aplico despues una edicion de "uncensoring" centrada exclusivamente en la atencion, dejando intactos los expertos, el router, la tabla de n-gramas, la torre de vision y la cabeza MTP.

El build incorpora tres innovaciones tecnicas destacables. Primero, una tabla de n-gramas de 11,5 GB que en llama.cpp se mantiene en disco y se lee por filas bajo demanda (opciones `--lazy-mode on` y `-ot per_layer_token_embd=CPU`), lo que permite que un modelo de este tamano quepa en 16 GB. Segundo, una cabeza MTP para decodificacion especulativa, con tasas de aceptacion de 0,55-0,58 en llama.cpp. Tercero, una cache KV cuantizada a 4 bits (rk4v4-e8) que es lo que hace viable el contexto de 96K sin degradar el razonamiento, segun las mediciones del autor (30/60 en AIME tanto con KV de 4 bits como con INT8). No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset original.

## Capacidades

- Generacion de texto y razonamiento multi-paso, incluyendo modo "thinking" con etiquetas think.
- Razonamiento matematico: 30/60 en AIME 2025+2026 con un limite de 8K tokens de pensamiento.
- Generacion de codigo, con rendimiento en HumanEval sin cambios respecto al modelo base segun benthecarman.
- Vision image-text-to-text: torre de vision incluida y cargable en memoria residente.
- Tool calling y function calling, con soporte de turnos de agente con herramientas y razonamiento.
- Decodificacion especulativa mediante cabeza MTP y, opcionalmente, un drafter DFlash2 externo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "uncensored": rechazos reducidos drasticamente ante peticiones borderline (0/8 en el conjunto de prueba del autor).

## Casos de uso

- Despliegue local en estacion de trabajo con una RTX 4080: el modelo cabe integramente en 16 GB con vision y 96K de contexto, lo que permite tener un asistente de codigo y razonamiento en local sin depender de la nube.
- Agentes de codigo con tool calling: los turnos de agente con herramientas y razonamiento alcanzan 203-211 tok/s en NInfer, adecuado para pipelines interactivos de edicion y refactorizacion.
- Analisis de documentos largos con vision: la ventana de 96K y la torre de vision permiten procesar transcripciones, capturas o PDFs extensos en una sola pasada.
- Generacion de codigo en produccion: la compatibilidad con endpoints OpenAI en NInfer y llama-server permite integrarlo en CI/CD o en herramientas tipo IDE mediante API local.
- Investigacion sobre alineacion y seguridad: la edicion uncensored y los datos de HarmBench reportados por benthecarman lo hacen util para estudiar comportamiento de rechazo y robustez ante prompts adversarios.
- Prototipado de bajo coste: al no requerir GPUs de datacenter, sirve para experimentar con un MoE de 56B en entornos de desarrollo con presupuesto limitado.
- Evaluacion de tecnicas de cuantizacion extrema: util para medir el impacto de IQ1_M y cache KV de 4 bits en calidad frente al modelo oficial Q8_0.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (una muestra, limite de 8K tokens de pensamiento en AIME):

| Metrica | Este modelo | Oficial mismo tamano |
|---|---:|---:|
| AIME 2025 + 2026 (60 problemas) | 30/60 | 31/60 |
| Divergencia KL vs oficial Q8_0, prosa | 0,299 | 0,266 |
| Divergencia KL vs oficial Q8_0, codigo | 0,152 | 0,131 |
| Top-1 agreement con oficial Q8_0, prosa | 78,6% | 79,5% |
| Top-1 agreement con oficial Q8_0, codigo | 91,4% | 91,9% |
| Peticiones borderline rechazadas | 0/8 | 1/8 |

Rendimiento medido en una RTX 4080 16 GB (Windows 11, NInfer 2026-12-04.4, vision cargada, MTP activo, 500 tokens generados):

| Escenario | Este modelo, 96K, KV 4 bits | Este modelo, 64K, KV INT8 | Oficial, 96K, KV 4 bits |
|---|---:|---:|---:|
| Codigo, prompt de 15K | no medido | 245 tok/s, 3,3 s | 252 tok/s, 3,2 s |
| Codigo, prompt de 24K | 246 tok/s, 4,9 s | 249 tok/s, 4,9 s | 239 tok/s, 4,7 s |
| Turno de agente con herramientas, 24K | 203-211 tok/s, 4,8 s | 212 tok/s, 4,9 s | 218 tok/s, 4,8 s |

En llama.cpp b12973 sobre la misma GPU: 152-165 tok/s en codigo y 125-133 tok/s en turnos de agente, con 12,5 GB de VRAM y aceptacion MTP de 0,55-0,58. benthecarman reporta ademas HarmBench respondido en 89,6-94,2% (oficial 1,7-3,3%), rechazos en un conjunto de 633 prompts cayendo de ~89% a 0,6-4,1%, MMLU -0,4 puntos sobre 14.042 preguntas y HumanEval sin cambios; el autor de esta ficha no repitio esas pruebas.

## Requisitos de hardware

- VRAM estimada: 16 GB para el build NInfer a 96K con vision; 12,5 GB en llama.cpp con contexto de 64K y KV q8_0.
- GPU recomendadas: RTX 4080 16 GB (medida por el autor); cualquier GPU consumer con 16 GB o mas (RTX 4090, RTX 5080/5090 segun disponibilidad) deberia funcionar con margen.
- Cabe en GPU consumer: si, en tarjetas de 16 GB; con menos VRAM habria que reducir contexto o prescindir de vision.
- Almacenamiento: NVMe SSD imprescindible en llama.cpp, ya que la tabla de n-gramas de 11,5 GB se lee desde disco por filas.
- Opciones de despliegue: NInfer (servidor OpenAI-compatible en el puerto 8080) y llama.cpp (llama-server). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 205-250 tok/s en NInfer y 125-165 tok/s en llama.cpp; tiempo al primer token de 3,3-11,3 s segun prompt y runtime; con cache de prompt reutilizada, 0,03 s al primer token.
- Margen de memoria: quedan 480-570 MB libres a 96K con vision junto a un escritorio Windows usando 1,5-2,3 GB; con menos de ~100 MB libres la decodificacion cae cerca de un 25%.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Este modelo (Qwen4-35B-A3B Uncensored IQ1_M) | 56,4B (MoE) | 96K | 30/60 AIME; 205-250 tok/s RTX 4080 | Apache 2.0 | GGUF y NInfer |
| Qwen4-35B-A3B oficial (referencia de la card) | 56,4B (MoE) | 96K | 31/60 AIME; 239-252 tok/s RTX 4080 | Apache 2.0 | pesos originales |
| benthecarman/Qwen4-35B-A3B-uncensored | 56,4B (MoE) | no disponible | HarmBench 89,6-94,2%; MMLU -0,4 | Apache 2.0 | pesos sin cuantizar |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ1_M) | 56,4B (MoE) | no disponible | base de esta cuantizacion | Apache 2.0 | GGUF |

Las cifras de rendimiento de los modelos comparables provienen de la propia model card y no se han verificado de forma independiente.

## Limitaciones y advertencias

- La cuantizacion IQ1_M introduce divergencia respecto al modelo oficial: KL de 0,299 en prosa frente a 0,266, y Top-1 agreement del 78,6% en prosa. Puede degradar tareas sensibles a matices.
- La edicion uncensored reduce los rechazos a 0,6-4,1% en un conjunto de 633 prompts, lo que implica un riesgo elevado de generar contenido danino, ofensivo o inseguro sin filtros. No es adecuada para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion inherente al modelo base y potencialmente amplificado por la cuantizacion extrema.
- Idiomas soportados no especificados en la informacion disponible.
- El rendimiento depende fuertemente del hardware: con menos de ~100 MB de VRAM libre la decodificacion cae cerca de un 25%; en llama.cpp es necesario mantener el archivo en NVMe y usar micro-batch pequeno (`-ub 512`), ya que con `-ub 4096` el tiempo al primer token se dispara a ~5 minutos.
- El drafter DFlash2 opcional no esta incluido y su release no declara licencia, lo que supone un riesgo legal si se integra en produccion.
- La vision solo se probo en NInfer; en llama.cpp se requiere el `mmproj-F16.gguf` de Unsloth.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo uncensored puede contravenir politicas de plataformas o normativa sectorial; conviene revisar el cumplimiento antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/codavidgarcia/Qwen4-35B-A3B-Uncensored-16GB-VRAM
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion uncensored de benthecarman: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Tabla de n-gramas NInfer v3: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Repositorio NInfer: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer: https://github.com/iamwavecut/ninfer-all/releases
- Guia Qwen4 en NInfer: https://github.com/iamwavecut/ninfer-all/blob/main/docs/qwen4-35b-a3b.md
