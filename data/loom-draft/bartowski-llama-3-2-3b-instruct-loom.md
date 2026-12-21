# loom-draft/bartowski-Llama-3.2-3B-Instruct-loom

## Resumen

`loom-draft/bartowski-Llama-3.2-3B-Instruct-loom` es un paquete de despliegue para AMD Loom del checkpoint GGUF `bartowski/Llama-3.2-3B-Instruct-GGUF` en cuantizacion Q4_K_M, es decir, del modelo Llama 3.2 3B Instruct de Meta. No es un modelo nuevo ni un fine-tuning: el autor (loom-draft) ha generado, con la herramienta `loom-port`, un conjunto de programas `.loom` y una tarjeta `model.json` que permiten ejecutar ese GGUF sin modificar sobre el runtime ROCm `hrx-system` (hrx-loom), orientado a GPU AMD Strix Halo.

El interes practico del paquete es el rendimiento medido frente a llama.cpp ROCm en Strix Halo a 85 W: gana un 11 % en decodificacion con 2k de contexto y un 121 % con 32k, aunque pierde entre un 24 % y un 87 % en prefill segun la longitud del documento. Es un artefacto experimental: el propio autor lo marca como "draft runtime" y advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo sin compilar `loom-serve` desde un commit concreto de loom-port.

El modelo subyacente, Llama 3.2 3B Instruct, es un transformer denso de 3.210 millones de parametros con ventana de 128k en la arquitectura original; el preset de este paquete limita la peticion a 40.960 tokens y la salida a 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct); empaquetado como programas Loom (`.loom`) sobre runtime ROCm hrx-system |
| Parametros totales | 3.210 millones (modelo base Llama 3.2 3B Instruct) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens por peticion en el preset (arquitectura base: 128k) |
| Tipos de cuantizacion | Q4_K_M (GGUF `Llama-3.2-3B-Instruct-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT (etiqueta del repo; el modelo base Llama 3.2 se distribuye bajo Llama 3.2 Community License) |
| Formato de pesos | GGUF de origen, convertido a paquete Loom (`.loom` + `model.json`) |
| Modelo base | `bartowski/Llama-3.2-3B-Instruct-GGUF` |
| Generador | `loom-port` commit `85a695125d`, contra `hrx-system` commit `cffb8e5e85` |
| API | OpenAI-style `/v1/chat/completions` |
| Concurrencia | 1 peticion concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Descargas / likes | 44 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B Instruct, un transformer denso de la familia Llama 3.2 de Meta, con 3.210 millones de parametros y entrenamiento instructivo (SFT y RLHF segun la documentacion publica de Meta). Esta ficha no dispone de datos propios del entrenamiento en la informacion proporcionada: no se indica numero de tokens, composicion del dataset ni si el checkpoint de bartowski introduce cambios respecto al original (bartowski publica normalmente cuantizaciones del checkpoint oficial).

La innovacion de este repositorio no esta en el modelo sino en el runtime. `loom-port` compila el GGUF a programas `.loom` que ejecuta `loom-serve` sobre ROCm (hrx-system), con dos opciones relevantes: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva el pool de memoria completo al arrancar en lugar de crecer de forma elastica. El paquete se ha generado con el generador solo, sin LLM en el bucle. No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional en formato instruct (chat multi-turno via `/v1/chat/completions`).
- Razonamiento basico y matematicas elementales, propio de un modelo de 3B.
- Generacion de codigo en tareas sencillas; no se ha verificado su rendimiento en este empaquetado.
- Tool calling / function calling: el autor lo marca como "not determined" en la tabla de features.
- Modo de razonamiento o thinking: no aplicable en este paquete (no hay etiquetas think).
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Vision: no aplicable. Audio: no aplicable.
- Multilingue: no disponible en la informacion proporcionada (Llama 3.2 soporta oficialmente 8 idiomas, pero el paquete no lo documenta).
- Capacidades del runtime: contexto de 40.960 tokens por peticion, concurrencia de 1 peticion, limite de 4.096 tokens de salida y servidor HTTP compatible con la API de OpenAI.

## Casos de uso

- Asistente conversacional local en un equipo con GPU AMD Strix Halo: el paquete expone un endpoint `/v1/chat/completions` compatible con OpenAI, por lo que cualquier cliente existente (SDK de OpenAI, interfaces tipo chat) funciona apuntando a `http://127.0.0.1:8080` sin adaptadores.
- Analisis de documentos largos en local: el preset admite 40.960 tokens por peticion, lo que permite pasar informes o contratos extensos completos en una sola llamada, aunque el prefill es lento (165,2 tok/s con 32k, un 87 % por debajo de llama.cpp).
- Prototipado de agentes y automatizaciones de bajo coste: un modelo de 3B cuantizado a Q4_K_M cabe en memoria reducida y permite iterar sobre prompts y flujos multi-paso antes de pasar a un modelo mayor; conviene validar antes el soporte de tool calling, que el autor deja sin determinar.
- Servicio de resumenes y clasificacion de texto por lotes en un solo hilo: con 1 peticion concurrente y 70-82 tok/s de decodificacion en contexto corto o medio, es adecuado para procesar colas de documentos secuencialmente sin saturar la GPU.
- Banco de pruebas de rendimiento de runtimes: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm (mismo GGUF, mismo runner, mismas prompts) y enlaces a la ejecucion de CI, lo que lo convierte en una referencia util para comparar motores de inferencia en Strix Halo.
- Evaluacion de la cadena de compilacion Loom: al ser un artefacto "draft" generado por `loom-port`, sirve para probar `loom-serve` compilado desde un commit concreto y verificar la integracion con Lemonade antes de que haya una release estable.
- Generacion de codigo asistida en un IDE local: un modelo instruct de 3B puede completar fragmentos y explicar funciones sencillas sin salida a la nube, siempre que la latencia de prefill no sea critica (1.673,8 tok/s con 1k, un 40 % por debajo de llama.cpp).

## Benchmarks y rendimiento

Rendimiento medido en AMD Strix Halo (DevLab Dispatch runner X2-LA03-S01-D01, limite de 85 W) el 2026-12-19, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y las mismas prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 70,2 | -24 % |
| Decode tok/s, contexto 2k | 82,6 | +11 % |
| Decode tok/s, contexto 32k | 36,7 | +121 % |
| Prefill tok/s, documento 1k | 1.673,8 | -40 % |
| Prefill tok/s, documento 2k | 1.411,3 | -47 % |
| Prefill tok/s, documento 8k | 595,3 | -73 % |
| Prefill tok/s, documento 16k | 318,3 | -82 % |
| Prefill tok/s, documento 32k | 165,2 | -87 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia resumida: mediana de 6 sesiones (cada sesion, mediana de sus muestras: 3 para decode_32k y prefill_8k, 4 para decode_2k, 1 para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin drafting en ninguna fila. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Los valores brutos y los techos de roofline (no calculados) estan en `info.json`.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; un GGUF Q4_K_M de 3B ocupa del orden de 2 GB de pesos, pero el paquete no publica el consumo del pool fijo ni el overhead del runtime.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada); es el unico dispositivo para el que hay mediciones. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el runtime es ROCm/amdgpu y no se documenta soporte para GPUs consumer NVIDIA.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde loom-port `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/bartowski-Llama-3.2-3B-Instruct-loom`), con la salvedad de que las versiones publicadas aun no sirven estos programas. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: ver tabla de benchmarks; decodificacion de 36,7 a 82,6 tok/s y prefill de 165,2 a 1.673,8 tok/s segun longitud, con 1 peticion concurrente.
- Opciones de arranque relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, usa CPU) y `--pool_backing=fixed` (reserva de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom Llama-3.2-3B-Instruct Q4_K_M (este) | 3,21B | 40.960 (preset) | 70,2-82,6 tok/s decode; prefill 165-1.674 tok/s en Strix Halo | MIT (repo) / Llama 3.2 Community License (base) | Paquete Loom, runtime draft |
| Llama-3.2-3B-Instruct Q4_K_M en llama.cpp ROCm | 3,21B | 65.536 (`-c 65536`) | Referencia: gana en prefill (-24 % a -87 % para Loom) y pierde en decode a 2k y 32k | Llama 3.2 Community License | GGUF estandar, ampliamente soportado |
| Llama-3.2-3B-Instruct Q4_K_M en llama.cpp Vulkan | 3,21B | 65.536 | Backend alternativo usado en el calculo del margen | Llama 3.2 Community License | GGUF estandar |
| Otros modelos de 3B (Qwen, Gemma, Phi) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa de calidad frente a otros modelos de 3B no esta disponible: el repositorio solo publica mediciones de throughput del mismo GGUF en dos motores.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra `hrx-system` `cffb8e5e85` y las releases publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card. No hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Sin medicion de calidad: no hay benchmarks de MMLU, HumanEval, GSM8K ni similares; el rendimiento en tareas reales del modelo base no esta validado en este empaquetado.
- Tool calling, sampling y decodificacion especulativa sin determinar o no aplicables; no conviene asumir soporte de function calling en produccion sin probarlo.
- Concurrencia limitada a 1 peticion concurrente y salida maxima de 4.096 tokens; el contexto por peticion es de 40.960 tokens, inferior a los 128k de la arquitectura base.
- Prefill notablemente mas lento que llama.cpp (hasta un 87 % por debajo con 32k), lo que penaliza cargas con prompts largos.
- Licencia: el repo se etiqueta como MIT, pero el modelo base Llama 3.2 esta sujeto a la Llama 3.2 Community License, con sus propios terminos de uso comercial y atribucion; conviene revisar ambos antes de un despliegue comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en el repositorio; son los conocidos de Llama 3.2 3B Instruct, un modelo pequeno con menor fiabilidad factica que modelos mayores.
- Memoria: el modo `--pool_backing=fixed` reserva todo el pool al arrancar; el modo de espera activa (`completion_spin_ns=4294967295`) consume CPU mientras la GPU trabaja.
- Tamano del repo reportado como 0.0 GB y solo 44 descargas: el artefacto tiene muy poca validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Llama-3.2-3B-Instruct-loom
- Modelo base (GGUF): https://huggingface.co/bartowski/Llama-3.2-3B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de CI con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50522982469
