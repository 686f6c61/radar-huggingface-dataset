# baytizzel/NemoChonk-Nano-Q4-M5Pro

## Resumen

NemoChonk-Nano-Q4-M5Pro es una receta reproducible de inferencia local para Apple Silicon publicada por el usuario baytizzel, no un modelo entrenado desde cero. Empaqueta scripts, configuracion y pesos cuantizados en formato GGUF (UD-Q4_K_XL) del modelo `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`, cuyo base original es `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El objetivo es ejecutar un modelo MoE de gran tamano en un Mac con Apple M5 Pro de 48 GB de memoria unificada mediante streaming de expertos desde SSD y una cache Metal de 20 GiB.

La propuesta tecnica se apoya en tres decisiones: usar los pesos upstream sin recuantizar, emplear mmap para los expertos en host y direct-I/O para los fallos de cache, y descartar MTP (multi-token prediction) tras medir que degradaba el rendimiento. Con esta configuracion, el autor reporta 20,26 tok/s en decodificacion corta, 135,6 tok/s en prefill de 4K y recuperacion 3/3 en un prompt real de 129.091 tokens.

Es relevante ahora porque demuestra que un MoE de 95B parametros totales (A7B activos) puede servirse de forma interactiva en hardware de consumo de gama alta con memoria unificada, sin GPU dedicada, algo impracticable con carga completa en memoria. La ficha advierte, no obstante, que la ventana de 262.144 tokens es solo una asignacion: la recuperacion a 256K y 1M no esta validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), segun el modelo base |
| Parametros totales | 95B (segun nomenclatura del modelo base) |
| Parametros activos | 7B (A7B, segun nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens asignados; recuperacion validada hasta 129.091 tokens; 256K y 1M no validados |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); MTP Q8 opcional para experimentos descartados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 95B parametros totales y 7B activos, distribuido por Mistral AI bajo el nombre `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La receta de baytizzel no reentrena ni recuantiza: parte de los pesos UD-Q4_K_XL publicados por Unsloth en la revision `230bd63684ec5070de38c6feecec8ce2767de429` y los ejecuta con un commit fijado de llama.cpp (`79513e8fbb9d1d668b5d5f085789576aa077b061`) compilado con soporte Metal.

La innovacion practica de esta receta es el mecanismo de streaming de expertos: los expertos se mapean en memoria del host via mmap y los fallos de cache se resuelven con direct-I/O, en lugar de usar `-lm dio`, que reservaba un buffer completo de expertos demasiado grande para el equipo. La cache Metal se fija en 20 GiB, tamano que el autor valida como punto de equilibrio entre hit rate y memoria libre (28% minimo libre, sin crecimiento de swap). Se descarta MTP tras medir que MTP1, MTP2 y MTP3 rendian por debajo o dentro del ruido respecto a los controles sin MTP. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y multilingue, con respuesta multilingue verificada en la suite cualitativa (traducciones y lecturas correctas, aunque con truncamiento al final).
- Razonamiento matematico: demostracion matematica correcta en la evaluacion cualitativa del autor.
- Salida JSON exacta: el autor reporta JSON exacto correcto en la prueba cualitativa.
- Creatividad con restriccion de longitud: respuesta creativa que cumplio exactamente el requisito de 100 palabras.
- Recuperacion de informacion en contexto largo: 3/3 needles en 129.091 tokens reales y respuestas de seguimiento correctas sobre todo el contexto.
- API compatible con OpenAI via llama.cpp server (endpoint `/v1/chat/completions`), con parametro `reasoning_effort`.
- Modo de razonamiento configurable (`low`, `high`, `max`); el autor recomienda `low` porque `high` y `max` no entregaron respuesta visible en tres tareas de su suite.
- Capacidad de agentes y tool calling: no disponible en la informacion proporcionada.
- Vision: no validada (receta solo de texto).
- Implementacion de parser de shell: fallo en la evaluacion cualitativa (no llego a respuesta en 4.096 tokens en ningun nivel de esfuerzo).

## Casos de uso

- Inferencia local de un MoE de 95B en un Mac: desarrolladores que quieran ejecutar un modelo de gran tamano sin GPU dedicada pueden usar esta receta con `./scripts/fetch-upstream.sh`, `./scripts/build-engine.sh` y `./scripts/run.sh`, aprovechando el streaming de expertos desde SSD y la cache Metal de 20 GiB.
- Analisis de documentos largos: con recuperacion validada a 129.091 tokens y 17,77 tok/s en decodificacion a esa longitud, el modelo puede responder preguntas sobre contratos, informes o codebases extensos en una sola ventana.
- Asistente tecnico con razonamiento controlado: usando `reasoning_effort=low` en la API compatible con OpenAI, se obtienen explicaciones tecnicas completas con latencia gestionable; el autor verifico que `high` y `max` no son fiables en su suite.
- Generacion de salidas estructuradas: el modelo produce JSON exacto en las pruebas del autor, lo que lo hace adecuado para pipelines que necesiten respuestas parseables sin postprocesado complejo.
- Evaluacion de infraestructura de inferencia: investigadores que estudien tecnicas de streaming de expertos y politicas de cache pueden reproducir los barridos de cache (2, 8, 16, 20, 24 y 28 GiB) documentados en la model card.
- Prototipado de aplicaciones multilingues: el modelo traduce y ofrece lecturas alternativas en respuestas multilingues, aunque con truncamiento ocasional al final; util para demos y pruebas internas, no para produccion sin validacion.
- Benchmarking de hardware Apple Silicon: el panel corto (20,26 tok/s decode, 135,6 tok/s prefill 4K, 25,85 GB de huella de proceso) sirve como referencia reproducible para comparar M5 Pro con otros chips.

## Benchmarks y rendimiento

Panel corto medido en M5 Pro 48 GB, una peticion a la vez, decodificacion greedy, alimentacion de red electrica, powermode 2:

| Metrica | Resultado |
|---|---:|
| Decodificacion corta | 20,26 tok/s |
| Decodificacion reportada por el servidor | 20,18 tok/s |
| Prefill 4K | 135,6 tok/s sobre 2.785 tokens reales |
| Prefill 16K | 152,6 tok/s sobre 10.832 tokens reales |
| Seguimiento con cache | 0,47 s sobre 2.785 tokens cacheados |
| Huella del proceso | 25,85 GB |
| Memoria | presion normal, 28% minimo libre, sin crecimiento de swap |

Barrido de cache de expertos:

| Cache | Decodificacion corta | Hit rate tipo decode | Minimo libre |
|---:|---:|---:|---:|
| 2 GiB (control) | 9,52 / 9,41 tok/s | 48,39% | 72-73% |
| 8 GiB | 13,99 tok/s | 76,49% | 60% |
| 16 GiB | 17,76 tok/s | 89,24% | 43% |
| 20 GiB | 20,26 tok/s | no disponible | 28% |
| 24 GiB (solo 8K) | 20,19 tok/s | 93,40% | 26% |
| 28 GiB | detenido | no disponible | 19% |

Validacion de contexto largo:

| Prompt real | Recuperacion | Prefill en frio | Seguimientos | Decode en contexto |
|---:|---:|---:|---|---:|
| 21.550 tokens | 3/3 | 149,1 tok/s | desactivados en el primer smoke | no disponible |
| 129.091 tokens | 3/3 | 127,2 tok/s | 2/2 correctos, cacheados, contexto completo | 17,77 tok/s |

Experimentos MTP descartados: MTP2 19,79 tok/s, MTP3 17,32 tok/s, MTP1 20,68 tok/s (dentro del ruido de los controles). No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 48 GB en Apple M5 Pro es la configuracion validada; la huella del proceso medida es de 25,85 GB y la cache de expertos recomendada es de 20 GiB.
- Almacenamiento: la descarga de los dos shards UD-Q4_K_XL es de aproximadamente 54 GB, mas espacio libre en SSD interno para la cache upstream.
- GPU: no aplica GPU dedicada; requiere Apple Silicon con Metal. No hay datos de compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos para GPUs de consumo; la receta esta disenada para memoria unificada de Apple Silicon.
- Despliegue: llama.cpp con Metal (commit fijado), servidor local en `localhost:8000` con API compatible con OpenAI; scripts `fetch-upstream.sh`, `build-engine.sh` y `run.sh`; variables de entorno `NANO_ROOT`, `LLAMA_SOURCE`, `NANO_CONTEXT`, `NANO_CACHE_MIB` y `PORT`.
- Latencia y throughput: 20,26 tok/s en decodificacion corta, 135,6 tok/s en prefill 4K, 127,2 tok/s en prefill de 129K y 17,77 tok/s de decode a 129K; seguimientos largos en 2,64 s y 0,64 s.
- Requisitos de software: macOS en Apple silicon con Metal, CMake, toolchain C/C++, Python 3, Git, `sha256sum` y Hugging Face CLI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento local | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-Q4-M5Pro (esta receta) | 95B totales / 7B activos | 262.144 asignados, 129.091 validados | 20,26 tok/s en M5 Pro 48 GB | MIT | Hugging Face, 0 descargas, 0 likes |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B totales / 7B activos | no disponible | pesos upstream UD-Q4_K_XL | no disponible | Hugging Face (upstream de esta receta) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | no disponible | modelo base original |
| Otros modelos locales ajustados comparados por el autor | no disponible | no disponible | el autor indica que esta receta es mas lenta que otros modelos locales ajustados probados | no disponible | no disponible |

## Limitaciones y advertencias

- La ventana de 262.144 tokens es una asignacion de memoria, no una prueba de que el modelo responda correctamente a 256K o 1M; solo 129.091 tokens estan validados.
- `reasoning_effort=high` y `max` no produjeron respuesta visible en tres tareas de la suite del autor; se recomienda `low`.
- La implementacion de un parser de shell fallo en todos los niveles de esfuerzo (sin respuesta en 4.096 tokens).
- La respuesta multilingue se trunco cerca del final en la prueba cualitativa.
- Vision no validada; la receta es solo de texto.
- La cache de 24 GiB fallo la puerta de memoria tras una asignacion de 262K y un prefill de 4K; 28 GiB se detuvo con 19% de memoria libre.
- El rendimiento medido es especifico de un M5 Pro de 48 GB con alimentacion de red y powermode 2; no hay garantia de que Macs mayores igualen esas cifras.
- La receta no esta publicada, respaldada ni afiliada a Mistral, Mistral AI, Unsloth ni ggml-org; es una receta comunitaria no oficial.
- Los resultados cualitativos son un diagnostico pequeno, no una clasificacion universal de inteligencia.
- La licencia MIT aplica a esta receta; no se especifica la licencia del modelo base en la informacion disponible, por lo que el uso comercial del modelo subyacente debe verificarse por separado.
- No hay datos sobre sesgos conocidos, riesgo de alucinacion ni idiomas soportados.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/baytizzel/NemoChonk-Nano-Q4-M5Pro
- Pesos upstream: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: `mistralai/NemoChonk-Nano-95B-A7B-Preview` (sin URL directa en la informacion proporcionada)
- llama.cpp (commit fijado): https://github.com/ggml-org/llama.cpp/tree/79513e8fbb9d1d668b5d5f085789576aa077b061
- Notas cualitativas: `results/QUALITATIVE.md` dentro del repositorio
