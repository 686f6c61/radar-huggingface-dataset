# litert-community/Nanbeige4.2-3B

## Resumen

Nanbeige4.2-3B en formato LiteRT-LM es la version cuantizada para ejecucion en dispositivo (on-device) del modelo Nanbeige4.2-3B, publicada por la comunidad litert-community. El modelo original lo desarrolla Nanbeige y se distribuye bajo licencia Apache-2.0. Resuelve el problema de ejecutar un modelo de razonamiento de clase 3B en telefonos, portatiles y CPUs sin depender de la nube, mediante el runtime LiteRT de Google (el nuevo nombre de TensorFlow Lite) y el formato `.litertlm`.

La caracteristica tecnica mas destacable es que el modelo es un transformer con bucles: sus 22 capas se ejecutan dos veces por token (`num_loops=2`), de modo que el coste computacional por token equivale aproximadamente al de un modelo de clase 8B, aunque los pesos se almacenan una sola vez. La version publicada usa cuantizacion int4 con bloques de 32 y recorte optimo OCTAV, embeddings en int8 y una cache KV de 4096 tokens distribuida en 44 slots (22 capas x 2 bucles), con un tamano de fichero de unos 2,4 GB.

Su relevancia actual radica en que demuestra que un modelo de razonamiento con modo de pensamiento puede ejecutarse en un iPhone 17 Pro (8/8 en una prueba de correccion tanto en GPU Metal como en CPU) y en un Galaxy S26 con backend GPU, manteniendo un 90,0% en GSM8K frente al 94,0% de la referencia en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (22 capas compartidas, `num_loops=2`, equivalente a 44 ejecuciones de capa por token) |
| Parametros totales | Clase 3B (cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (cache KV con 44 slots: 22 capas x 2 bucles) |
| Tipos de cuantizacion | int4 blockwise (bloque 32) con recorte optimo OCTAV, simetrico; embeddings en int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (runtime LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo es un transformer con pesos compartidos entre iteraciones: 22 capas unicas que se ejecutan dos veces por token. En la exportacion a LiteRT-LM el bucle se desenrolla, generando 44 ejecuciones de capa sobre 22 capas con pesos compartidos y un slot de cache KV por cada par (bucle, capa), lo que duplica el calculo y la cache pero no el almacenamiento. El modelo base es Nanbeige/Nanbeige4.2-3B; la version de litert-community es una conversion cuantizada a int4/blockwise-32 con OCTAV y embeddings int8.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el template de chat abre automaticamente el bloque de razonamiento del modelo (etiquetas think), de forma que el modelo arranca ya dentro de su fase de razonamiento. El 2026-09-21 se actualizo el template de chat para aceptar la forma de content-parts 0.18, manteniendo identicos los pesos, el tokenizador y los metadatos del ejecutor.

## Capacidades

- Generacion de texto en modo conversacional (ChatML, con parada por ChatML stop).
- Razonamiento explicito mediante modo de pensamiento: el template abre el bloque de razonamiento automaticamente y el modelo lo cierra de forma limpia (etiquetas think).
- Razonamiento matematico: 0-shot CoT evaluado en GSM8K con muestreo oficial (tamano de muestra n=50).
- Ejecucion local en dispositivo (on-device) via LiteRT-LM, tanto en CPU como en GPU (Metal en Apple, LiteRT GPU en Android).
- Inferencia en navegador con WebGPU mediante el demo de LiteRT-LM.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Vision o audio: no disponibles (etiqueta de pipeline text-generation).

## Casos de uso

- Aplicaciones moviles con inferencia local sin conexion: el fichero `model_fp32act.litertlm` (2,58 GB) se carga en Android via `com.google.ai.edge.litert:litert` y en iOS, permitiendo razonamiento multi-paso sin enviar datos a la nube, con la cache KV de 4096 tokens como ventana de contexto.
- Demos web de IA en el navegador: el demo oficial de LiteRT-LM carga `model_fp32act.litertlm` con WebGPU, util para prototipado rapido sin instalar dependencias.
- Asistente de resolucion de problemas matematicos en portatil: con un 90,0% en GSM8K (0-shot CoT) en CPU, es adecuado para tareas de matematicas basicas por pasos en un Mac con Metal, donde alcanza 39,7 tok/s de decodificacion.
- Evaluacion de calidad de modelos on-device en movil: el modelo sirve como referencia de razonamiento para un dispositivo concreto, ya que 8/8 preguntas de control pasan tanto en GPU como en CPU en un iPhone 17 Pro.
- Integracion en pipelines de dispositivos edge con Android 16: `model_fp32act.litertlm` delega los 4716 operadores en 2 subgrafos sobre LiteRT GPU con 2691 MiB de pico en un Galaxy S26, viable para apps de asistencia en tiempo real.
- Prototipado de aplicaciones de chat con modo de razonamiento: el template abre el bloque de razonamiento automaticamente, apto para tareas que exigen mostrar o registrar el proceso de decision.
- Ejecucion en CPU de portatiles Apple sin aceleracion: `model.litertlm` funciona en CPU (12,5 tok/s de decodificacion en M4 Max) para escenarios sin GPU disponible.

## Benchmarks y rendimiento

| Build | GSM8K (n=50, 0-shot CoT, muestreo oficial) |
|---|---|
| bf16 (transformers 4.51, referencia) | 94,0% (47/50) |
| int4 `.litertlm` (LiteRT-LM CPU) | 90,0% (45/50) |

Rendimiento de inferencia (`litert-lm benchmark`, litert-lm 0.15.0, `-p 256 -d 256 --runs 3`, max-num-tokens 4096, Apple M4 Max):

| Dispositivo | Backend | Prefill (256) | Decode | TTFT | Pico |
|---|---|---|---|---|---|
| Apple M4 Max (macOS) | CPU | 56 tok/s | 12,5 tok/s | 4,74 s | no disponible |
| Apple M4 Max (macOS) | GPU (Metal), `model_fp32act.litertlm` | 409 tok/s | 39,7 tok/s | 0,67 s | no disponible |
| iPhone 17 Pro | GPU (Metal) y CPU | no disponible | no disponible | no disponible | no disponible |

Notas de rendimiento publicadas: la variacion de filas GPU es de aproximadamente el 1% entre invocaciones; las filas CPU son mas ruidosas (un control de 1B mostro 29,0-33,3 tok/s en seis ejecuciones, por lo que la columna CPU se considera precisa en +-7%). En el iPhone 17 Pro, `model_fp32act.litertlm` responde 8/8 preguntas de control en GPU Metal y 8/8 en CPU, con inicializacion del motor de 6,77 s y 2,53 s respectivamente (medicion del 2026-08-28); esas cifras miden correccion, no throughput, y la prueba uso el muestreador por defecto (determinista), no la configuracion recomendada de temperatura 0.6 / top_k 20 / top_p 0.95.

Galaxy S26 (SM-S942Q / SM8850, Android 16), `litert_lm_advanced_main` de litert-lm 0.16.0 con `--backend=gpu --sampler_backend=cpu`:

| Fichero | Backend GPU | Delegacion | Pico |
|---|---|---|---|
| `model_fp32act.litertlm` | ejecuta | 4716 / 4716 operadores en 2 subgrafos sobre LiteRT GPU | 2691 MiB |
| `model.litertlm` | no ejecuta | 4716 / 4716 operadores delegados, luego `<unk>` en generacion | 1580 MiB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: `model.litertlm` ocupa unos 2,4 GB (fichero de ~2,58 GB); pico medido de 2691 MiB en GPU de Galaxy S26 con `model_fp32act.litertlm` y 1580 MiB con `model.litertlm` (aunque este ultimo no completa la generacion en GPU).
- GPUs recomendadas: Apple M4 Max (Metal) con 39,7 tok/s de decodificacion y 409 tok/s de prefill; GPU LiteRT en Samsung Galaxy S26 (Android 16); GPU Metal en iPhone 17 Pro; CPUs de Apple M4 Max (12,5 tok/s) y CPU de iPhone 17 Pro (funcional, sin cifra de throughput).
- Cabe en GPU de consumo: si, en telefonos y portatiles Apple; no hay datos de RTX 4090, A100 ni H100 en la informacion disponible.
- Opciones de despliegue: LiteRT-LM (runtime `litert-lm` 0.15.0/0.16.0, CLI `litert-lm benchmark`, `litert_lm_advanced_main`), KTX en Android (`com.google.ai.edge.litert:litert`), demo web con WebGPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,67 s en GPU Metal y 4,74 s en CPU (M4 Max); inicializacion del motor de 6,77 s en GPU y 2,53 s en CPU en iPhone 17 Pro.
- Nota de coste: el bucle hace que el modelo consuma aproximadamente el doble de computo por token que un 3B normal, por lo que se esperan tasas de decodificacion de clase 8B en CPU.

## Comparativa con modelos similares

No hay datos de modelos comparables en la informacion proporcionada; no se dispone de cifras de parametros, contexto, rendimiento ni licencia de alternativas de la misma categoria en el material consultado.

| Criterio | Nanbeige4.2-3B (LiteRT-LM) | Alternativas |
|---|---|---|
| Parametros | Clase 3B (22 capas, 2 bucles) | No disponible |
| Contexto | 4096 tokens | No disponible |
| Rendimiento | GSM8K 90,0% (int4) / 94,0% (bf16) | No disponible |
| Licencia | Apache-2.0 | No disponible |
| Disponibilidad | Hugging Face (litert-community/Nanbeige4.2-3B) | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; el modelo emplea modo de razonamiento, pero no hay datos de evaluacion de fidelidad.
- Limitaciones de contexto: la cache KV es de 4096 tokens (44 slots), cifra que acota la longitud maxima de contexto en esta build.
- Limitaciones de idioma: los idiomas soportados no estan disponibles en la model card, por lo que no puede asumirse cobertura multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y aviso de cambios; no se indican restricciones adicionales.
- Caveats de produccion:
  - `model.litertlm` no ejecuta en el backend GPU de Galaxy S26 (delegacion completa pero `<unk>` en generacion); para GPU Android debe usarse `model_fp32act.litertlm`.
  - `model.litertlm` no ha sido probado en iPhone 17 Pro.
  - El coste por token es aproximadamente el doble que el de un 3B convencional por el bucle doble.
  - La prueba de correccion en iPhone uso el muestreador por defecto; no es un resultado de la configuracion recomendada (temperatura 0.6 / top_k 20 / top_p 0.95).
  - Una fila anterior de la model card (iPhone 17 Pro, CPU, 3,2 tok/s) fue retirada porque no se conservo el log; el aparente fallo de arranque en iOS se debio a un watchdog de 20 s (`0x8BADF00D`) por un bug de la app de pruebas, no al modelo.
  - La precision de las mediciones CPU es de aproximadamente +-7%.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Nanbeige4.2-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Fichero `model_fp32act.litertlm`: https://huggingface.co/litert-community/Nanbeige4.2-3B/blob/main/model_fp32act.litertlm
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=hf://litert-community/Nanbeige4.2-3B/model_fp32act.litertlm
- Benchmark de runtimes en Android (referencia citada): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
