# 1bit-MONSTER/playable1-loom

## Resumen

Playable1-loom es un paquete de inferencia distribuido por el usuario 1bit-MONSTER que empaqueta el checkpoint GGUF cuantizado `Playable1-q4_k_m.gguf` del modelo base `playable/Playable1` en el formato nativo de Loom (archivos `.loom` y una tarjeta `model.json`), un runtime de ejecucion orientado a GPUs AMD. El modelo original, Playable1, es un modelo de lenguaje generativo de tipo transformer cuyos datos de arquitectura, numero de parametros y longitud de contexto no se detallan en la informacion disponible.

El paquete no modifica el GGUF original: actua como una capa de despliegue optimizada para hardware AMD Ryzen AI Max+ 395 ("Strix Halo"), generada con el flujo `loom-skills` y servida mediante `loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia actual reside en que demuestra inferencia competitiva frente a llama.cpp sobre GPU integrada AMD: segun las mediciones del autor, Loom supera a llama.cpp ROCm entre un 3 % y un 61 % en decodificacion y hasta un 114 % en prefill, acercandose al 91 % del techo roofline en decodificacion de prompt corto.

El autor advierte explicitamente que la calidad de la cuantizacion no alcanza su propio umbral: el GGUF Q4_K_M mide un 93,1 % de coincidencia en top-1 (KLD medio de 0,0222) frente a una referencia BF16, por debajo del 95 % que exigen para promocionar una cuantizacion. Es, por tanto, un paquete de interes principalmente para evaluacion de rendimiento en Strix Halo, no para cargas de produccion sensibles a la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante; inference via llama.cpp GGUF) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | Al menos 32k tokens (se evalua decodificacion y prefill a 32k) |
| Tipos de cuantizacion | Q4_K_M (paquete principal, 4,68 GB); Q3_K_M (3,80 GB, vecino inferior); BF16 (referencia convertida localmente) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (empaquetado en archivos `.loom` + `model.json`) |

## Arquitectura y entrenamiento

Playable1 es un modelo de lenguaje generativo compatible con el formato GGUF de llama.cpp. No se publica informacion sobre su arquitectura interna (atencion, capas, dimenciones), datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco consta la existencia de cabeza MTP ni drafter especulativo asociado: el autor indica explicitamente que no hay bloque de drafting en `llm_config.json` porque el GGUF no incluye cabeza MTP y no existe drafter especifico para este modelo.

La innovacion que aporta este paquete es el envoltorio Loom, un sistema de compilacion y runtime para modelos de linguaje sobre GPUs AMD. Los archivos `.loom` contienen programas compilados y un preset de ejecucion (pool de memoria fija, opciones de spin activo en espera de completions GPU) que `loom-serve` ejecuta sobre IREE. En el flujo de instalacion se recomienda `--materialize=copy` para copiar los ficheros a disco y `completion_spin_ns=4294967295` para activar espera activa, opcion usada en las mediciones del autor. El paquete no entrena ni modifica el modelo: solo cambia el motor de inferencia.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Inferencia de chat multi-turno con prompts largos: el autor evalua prefill y decodificacion con contextos de hasta 32k tokens.
- Servicio concurrente: soporta al menos 4 streams paralelos con un rendimiento agregado medido de 178,9 tok/s.
- Despliegue en hardware AMD Strix Halo (Ryzen AI Max+ 395) con GPU integrada vía ROCm.
- No consta soporte de tool calling, function calling, agentes, vision, audio ni modo razonamiento.
- Capacidades multilingues: no disponible.
- No consta modo de thinking ni etiquetas think.

## Casos de uso

- Chat local sobre CPU/GPU integrada AMD: el paquete esta disenado para servir un LLM cuantizado en un Ryzen AI Max+ 395 sin GPU dedicada, con 47,7 tok/s en decodificacion de prompt corto y 44,9 tok/s a 2k de contexto, suficiente para asistentes interactivos en local.
- Procesamiento de documentos largos en local: el prefill a 16k alcanza 1598,1 tok/s (frente a 747,7 de llama.cpp), lo que hace viable ingerir articulos, contratos o informes de decenas de miles de tokens con baja latencia inicial.
- Prototipos y demos de la API de OpenAI en entornos sin nube: al exponer `http://127.0.0.1:8080/v1/chat/completions` con el esquema estandar, permite probar aplicaciones escritas contra la API de OpenAI sin cambios de codigo.
- Evaluacion comparativa de motores de inferencia: el paquete incluye una metodologia reproducible (mismo GGUF, misma maquina, mismos prompts) para comparar Loom frente a llama.cpp ROCm en decodificacion, prefill y concurrencia.
- Servicio multi-cliente con baja concurrencia: 4 streams simultaneos agregan 178,9 tok/s (un 26 % mas que llama.cpp), adecuado para pequenas oficinas o equipos donde varios usuarios comparten una unica maquina.
- Aplicaciones de resumen o generacion de contenido con tolerancia a errores moderados: dado que la cuantizacion Q4_K_M no supera el umbral de calidad del autor (93,1 % top-1), es apropiado para usos exploratorios y no para tareas donde un token distinto en top-1 degrade el resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si hay datos de calidad de cuantizacion y rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Mean KLD vs BF16 (Q4_K_M) | 0,0222 |
| Coincidencia top-1 vs BF16 (Q4_K_M) | 93,06 ± 0,40 % (por debajo del umbral del 95 %) |
| Mean KLD vs BF16 (Q3_K_M) | 0,0689 |
| Coincidencia top-1 vs BF16 (Q3_K_M) | 88,23 ± 0,50 % |
| Perplejidad BF16 de referencia (wikitext-2) | 12,1590 ± 0,58229 |

Instrumento: `llama-perplexity --kl-divergence`, fork propio en el commit `345dbad3c`, solo CPU (`-ngl 0 -t 4`), 16 ventanas de 512 tokens de wikitext-2-raw.

| Metrica | llama.cpp | Loom | Margen vs llama.cpp | Roofline | % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 46,1 | 47,7 | +3 % | 52,2 | 91 % |
| Decode tok/s, 2k | 36,4 | 44,9 | +23 % | 50,8 | 88 % |
| Decode tok/s, 32k | 20,9 | 33,6 | +61 % | 36,7 | 92 % |
| Prefill tok/s, 1k | 1161,7 | 1921,7 | +65 % | 3305,3 | 58 % |
| Prefill tok/s, 2k | 1126,6 | 1994,1 | +77 % | 3256,0 | 61 % |
| Prefill tok/s, 8k | 1018,6 | 1818,9 | +79 % | 2988,5 | 61 % |
| Prefill tok/s, 16k | 747,7 | 1598,1 | +114 % | 2693,4 | 59 % |
| Prefill tok/s, 32k | 561,4 | 1140,8 | +103 % | 2249,3 | 51 % |
| 4 streams, decode agregado | 142,4 | 178,9 | +26 % | 206,2 | 87 % |

Metodologia: mismo GGUF, misma maquina y sesion, mismos prompts; Loom con espera activa; mediana de una sesion; sin tuning en ninguno de los motores; sin drafting en ninguno de los dos.

## Requisitos de hardware

- VRAM estimada: no disponible directamente; el fichero Q4_K_M ocupa 4,68 GB y el Q3_K_M 3,80 GB, por lo que la memoria necesaria iguala aproximadamente el tamano del peso mas la cache KV para el contexto elegido (el autor evalua contextos de hasta 32k).
- GPU objetivo: AMD Ryzen AI Max+ 395 ("Strix Halo"). No se documentan otros aceleradores.
- Cabria en GPU de consumo? El paquete esta pensado para iGPU Strix Halo; no consta certificacion en GPUs NVIDIA consumer, si bien llama.cpp ejecutaria el GGUF base en cualquier GPU compatible con ese runtime.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), con backend amdgpu (`--device=amdgpu://?completion_spin_ns=4294967295`) y `--pool_backing=fixed`. En hosts con memlock de 8 MiB se recomienda lanzar con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o subir `ulimit -l`. El GGUF subyacente es ejecutable en llama.cpp y, por formato, en herramientas compatibles con GGUF.
- Latencia y throughput: 47,7 tok/s en decode de prompt corto, 33,6 tok/s a 32k; prefill entre 1140,8 y 1994,1 tok/s segun longitud del documento; 178,9 tok/s agregados con 4 streams.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de igual tamano o arquitectura en la informacion proporcionada. La unica comparacion disponible es entre motores de inferencia sobre el mismo modelo:

| Motor | Decode corto | Decode 32k | Prefill 16k | 4 streams |
|---|---|---|---|---|
| llama.cpp ROCm | 46,1 tok/s | 20,9 tok/s | 747,7 tok/s | 142,4 tok/s |
| Loom (este paquete) | 47,7 tok/s | 33,6 tok/s | 1598,1 tok/s | 178,9 tok/s |

## Limitaciones y advertencias

- Calidad de cuantizacion insuficiente segun el propio autor: el Q4_K_M mide 93,1 % de coincidencia top-1 frente a BF16, por debajo de su umbral del 95 %; recomienda usar el checkpoint completo `playable/Playable1` cuando la calidad prime.
- El fichero `Playable1-q4_k_m.gguf` es la unica cuantizacion publicada por `playable/Playable1-GGUF`; no existe una version mayor que compense la perdida de calidad.
- No se documentan sesgos, idiomas, ni datos de entrenamiento del modelo base; evaluar en castellano o en idiomas distintos del ingles no esta validado.
- Riesgo de alucinacion desconocido: no hay benchmarks de fiabilidad ni de taxas de error publicados.
- Requiere entorno AMD Strix Halo y ROCm para el flujo Loom; la instalacion en otros sistemas solo es posible ejecutando el GGUF mediante llama.cpp u otras herramientas GGUF.
- Requisito de memlock: en hosts con limite de 8 MiB hay que usar `systemd-run` con filtro de syscalls o elevar `ulimit -l`.
- Licencia Apache-2.0: permite uso comercial con atribucion; sin embargo, la advertencia de calidad del autor debe considerarse antes de uso en produccion.
- Sin cabeza MTP ni drafter: no se puede activar decodificacion especulativa con este modelo.
- Rendimiento medido en una unica sesion, sin barrido de tuning; los margenes frente a llama.cpp deben tomarse como indicativos.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/playable1-loom
- Modelo base GGUF: https://huggingface.co/playable/Playable1-GGUF
- Checkpoint de referencia BF16: https://huggingface.co/playable/Playable1
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
