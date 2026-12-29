# 1bit-MONSTER/qwen3.6-27b-loom

## Resumen
Qwen3.6-27B (Q5_K_M) para AMD Loom es un paquete de distribucion (`.loom` y fichero `model.json`) publicado por el usuario 1bit-MONSTER que empaqueta el checkpoint GGUF no modificado `Qwen3.6-27B-Q5_K_M.gguf` del repositorio `unsloth/Qwen3.6-27B-GGUF`. El paquete esta orientado al stack de inferencia Loom sobre hardware AMD, en concreto el "Strix Halo" (Ryzen AI Max+ 395, gfx1151), e incluye configuracion lista para usar via `loom-serve`.

El modelo base Qwen3.6-27B es un transformer denso de 27.000 millones de parametros distribuido en formato GGUF. El valor anadido de este paquete es la seleccion de una cuantizacion concreta (Q5_K_M, 19,51 GB) que cumple un criterio de calidad medido frente al BF16 de referencia: 96,62 +/- 0,28 % de coincidencia en el token top-1 y una KLD media de 0,0074 sobre wikitext-2-raw, superando el umbral del 95 % del autor con al menos un error estandar de margen.

Es relevante porque documenta una comparativa medida de Loom frente a llama.cpp ROCm sobre la misma maquina y el mismo GGUF, con ganancias declaradas de entre el 35 % y el 67 % en decodificacion y prefill, e incluye datos de cuantizacion intermedia (de Q8_0 a Q3_K_M) utiles para elegir el compromiso tamano/calidad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del modelo base; no se detalla en la informacion disponible) |
| Parametros totales | 27B (segun el nombre del modelo base, Qwen3.6-27B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (hay mediciones de prefill a 1k, 2k, 8k, 16k y 32k tokens, y de decodificacion a 32k, lo que sugiere soporte al menos hasta ~32k) |
| Tipos de cuantizacion | Q8_0 (28,60 GB), Q6_K (22,52 GB), Q5_K_M (19,51 GB, la incluida), UD-Q4_K_XL (17,61 GB), Q3_K_M (13,59 GB), BF16 (53,81 GB en 2 shards) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (empaquetado como paquete Loom con fichero `model.json`) |

Ficha del paquete: 112 descargas, 0 likes, creado el 2026-12-02 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna del modelo base Qwen3.6-27B ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Se sabe que se trata de un modelo de 27B parametros del que existe una version BF16 de referencia en dos shards, lo que apunta a un transformer denso en precision nativa bfloat16.

El aporte tecnico de este paquete es de inferencia, no de arquitectura del modelo. Incluye soporte de decodificacion especulativa mediante DFlash con profundidad 3 (`drafted`, depth 3), que sobre el paquete Q5_K_M eleva la decodificacion de 11,46 a 18,74 tokens/s en prompt corto (300 tokens generados) y de 11,22 a 22,57 tokens/s tras un prompt de ~2k, con prefill ligeramente inferior en modo drafted (504,7 y 502,4 tok/s frente a 534,6 y 539,1 tok/s). La cuantizacion Q5_K_M fue elegida con una regla explicita: la cuantizacion mas pequena que supera el umbral del 95 % de coincidencia top-1 con al menos un error estandar de margen, evaluada con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2-raw en CPU (`-ngl 0 -t 4`).

## Capacidades
- Generacion de texto autoregresiva con chat template compatible con API OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional controlable via `chat_template_kwargs` con la etiqueta `enable_thinking` (activado o desactivado en la peticion).
- Decodificacion especulativa DFlash con profundidad configurable (`draft_depth`), habilitada de forma predeterminada en el preset `chat`.
- Inferencia multi-stream: hay mediciones de 4 streams con un agregado de 46,1 tok/s.
- Soporte de tool calling, agentes o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente de chat local en workstation AMD: el paquete arranca con `loom-serve --model=Qwen3.6-27B --device=amdgpu://...` y expone un endpoint compatible con OpenAI que permite integrar un asistente de 27B enteramente en local sobre una Ryzen AI Max+ 395.
- Generacion interactiva de baja latencia: con decodificacion especulativa DFlash activada se obtienen 18,74 tok/s en prompt corto y 22,57 tok/s tras ~2k de contexto, valores utilizables para chat en tiempo real sin GPU discreta.
- Procesamiento de documentos de hasta 32k tokens: el prefill sostenido de ~420 a 500 tok/s en ventanas de 1k a 32k permite resumir o extraer informacion de contratos, informes o expedientes dentro de una misma peticion.
- Servicio multiusuario ligero: 4 streams concurrentes con 46,1 tok/s agregados lo hacen adecuado para un equipo pequeno (por ejemplo, un servidor de desarrollo interno con cuatro usuarios simultaneos).
- Razonamiento con thinking opcional: activando el modo think para tareas de analisis (clasificacion compleja, revision de codigo, planificacion) y desactivandolo para consultas simples, evitando coste de generacion innecesario.
- Evaluacion de cuantizaciones y reproducibilidad: el paquete incluye hashes sha256 y datos KLD/top-1 frente a BF16 (por ejemplo, Q4_K_XL 95,05 % frente a Q5_K_M 96,62 %), lo que sirve para auditorizar la perdida de calidad al desplegar en memoria limitada.
- Prototipado de pipelines sobre hardware AMD: permite medir rendimiento real (prefill, decode, concurrencia) antes de decidir si conviene migrar a llama.cpp, vLLM u otro motor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se aportan metricas de calidad de cuantizacion y de rendimiento de inferencia.

Calidad de cuantizacion (KLD vs BF16, 16 ventanas x 512 tokens de wikitext-2-raw, PPL de referencia 7,3300 +/- 0,29242):

| Fichero | Tamano | KLD media vs BF16 | Top-1 identico |
|---|---|---|---|
| BF16 (referencia, 2 shards) | 53,81 GB | 0,0000 | 100,00 % |
| Q8_0 | 28,60 GB | 0,0008 | 98,78 +/- 0,17 % |
| Q6_K | 22,52 GB | 0,0046 | 97,30 +/- 0,25 % |
| Q5_K_M (este paquete) | 19,51 GB | 0,0074 | 96,62 +/- 0,28 % |
| UD-Q4_K_XL (paquete anterior) | 17,61 GB | 0,0132 | 95,05 +/- 0,34 % |
| Q3_K_M | 13,59 GB | 0,0536 | 90,91 +/- 0,45 % (por debajo del umbral) |

Rendimiento en Ryzen AI Max+ 395 (gfx1151), 2026-12-17, sobre el paquete Q5_K_M:

| Modo | Decode tok/s (300 tokens) | Decode tok/s tras ~2k | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|
| DFlash, depth 3 | 18,74 | 22,57 | 504,7 | 502,4 |
| Sin drafting (depth 0) | 11,46 | 11,22 | 534,6 | 539,1 |

Comparativa Loom vs llama.cpp ROCm (medida sobre el paquete anterior UD-Q4_K_XL, no re-medida en Q5_K_M):

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 18,2 | 24,5 | +35 % |
| Decode tok/s, contexto 2k | 15,4 | 24,2 | +57 % |
| Decode tok/s, contexto 32k | 13,2 | 20,8 | +58 % |
| Prefill tok/s, documento 1k | 296,9 | 497,2 | +67 % |
| Prefill tok/s, documento 32k | 263,3 | 419,8 | +59 % |
| 4 streams, decode agregado | 38,6 | 46,1 | +19 % |

Nota de metodologia: la comparativa no ejecuta la misma politica de drafting en ambos motores (Loom con DFlash depth 3; llama.cpp ROCm sin drafting), y los valores de decodificacion de Loom superan el modelo roofline declarado por el propio autor (181 %), lo que se marca en la tabla original con una nota al pie no incluida en el extracto.

## Requisitos de hardware
- VRAM/GPU compartida: el fichero Q5_K_M ocupa 19,51 GB, por lo que se necesita al menos ~20 GB de memoria grafica (o memoria unificada en APU). El resto de cuantizaciones van de 13,59 GB (Q3_K_M) a 53,81 GB (BF16 en 2 shards).
- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada. Las mediciones de rendimiento se han hecho exclusivamente en esa plataforma.
- GPU NVIDIA o consumer dedicate: no hay datos de compatibilidad ni de rendimiento en A100, H100 o RTX 4090; el paquete apunta a `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` previa instalacion de `hrx-loom[hf]==0.3.0` con `pipx`; descarga con `loom-fetch huggingface:1bit-MONSTER/qwen3.6-27b-loom:chat`. El GGUF base es interoperable con llama.cpp segun los datos de la propia ficha (comparativa contra llama.cpp ROCm con el mismo fichero). No se documenta despliegue con vLLM, Ollama ni TGI.
- Ajuste de ejecucion: recomendado `--pool_backing=fixed` y `completion_spin_ns=4294967295` (espera activa, consume CPU durante el trabajo en GPU). En hosts con 8 MiB de memlock hay que lanzar bajo `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS loom-serve ...` o ampliar `ulimit -l`.
- Latencia/throughput: 11,46-22,57 tok/s en decodificacion segun haya drafting y longitud de contexto; 504,7-539,1 tok/s de prefill en 1k-2k y 419,8 tok/s a 32k (Loom). Con 4 streams: 46,1 tok/s agregados.

## Comparativa con modelos similares
| Modelo / variante | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-Q5_K_M (este paquete) | 27B | >=32k medido | 96,62 % top-1 vs BF16; KLD 0,0074 | Apache-2.0 | 112 descargas; paquete Loom + GGUF upstream |
| Qwen3.6-27B-UD-Q4_K_XL (paquete anterior del mismo autor) | 27B | >=32k medido | 95,05 % top-1; KLD 0,0132; 17,61 GB | Apache-2.0 | Paquete anterior, referencia comparativa |
| Qwen3.6-27B-Q6_K | 27B | >=32k medido | 97,30 % top-1; KLD 0,0046; 22,52 GB | Apache-2.0 | Disponible en el repo base `unsloth/Qwen3.6-27B-GGUF` |
| Qwen3.6-27B-Q3_K_M | 27B | >=32k medido | 90,91 % top-1; KLD 0,0536; 13,59 GB | Apache-2.0 | Disponible en el repo base; por debajo del umbral de calidad del autor |
| Alternativas de otros fabricantes del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Paquete no oficial: es una redistribucion comunitaria de un GGUF de `unsloth/Qwen3.6-27B-GGUF`, no un checkpoint entrenado por el autor. La licencia Apache-2.0 se hereda del modelo base.
- Idiomas soportados no declarados en la informacion disponible; el comportamiento multilingue no esta verificado.
- Sin capacidades declaradas de vision, audio ni tool calling en la ficha.
- Sesgos conocidos y riesgo de alucinacion: no hay evaluacion publicada; el modelo base mantiene los sesgos y alucinaciones propios de un LLM de 27B, agravados por la cuantizacion Q5_K_M (3,38 % de tokens top-1 divergentes respecto al BF16).
- Plataforma limitada: solo hay medidas en AMD Ryzen AI Max+ 395 (gfx1151). No se garantiza funcionamiento ni rendimiento en NVIDIA, ROCm sobre GPU discreta u otros dispositivos.
- La comparativa de rendimiento frente a llama.cpp no esta corregida por diferencia de configuracion (Loom con drafting, llama.cpp sin el) y los valores de decodificacion de Loom superan el roofline declarado (181 %), lo que sugiere que el modelo roofline o la medicion deben revisarse antes de citar esos numeros.
- La tabla comparativa Loom vs llama.cpp se midio con el paquete UD-Q4_K_XL anterior, no con el Q5_K_M incluido; el autor lo advierte explicitamente.
- Requiere incrementar `ulimit -l` o aislar io_uring con systemd en hosts con memlock de 8 MiB; en caso contrario el arranque puede fallar.
- El preset usa espera activa del GPU (`completion_spin_ns=4294967295`), lo que consume CPU y puede interferir con cargas co-ubicadas.
- La longitud de contexto real del modelo base no se declara; los 32k solo estan respaldados por mediciones de prefill y decode a esa longitud.
- Uso comercial permitido bajo Apache-2.0, pero conviene verificar las condiciones del modelo base y de las dependencias (`hrx-loom`, `loom-skills`) antes de produccion.

## Enlaces
- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.6-27b-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.6-27B-GGUF
- Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
