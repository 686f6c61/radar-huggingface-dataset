# Lanilen/Qwen4-35B-A3B-Expert-Predictor

## Resumen

Qwen4-35B-A3B Expert Predictor es un artefacto auxiliar, no un modelo de lenguaje, desarrollado por el usuario Lanilen para su fork `polaris` de llama.cpp. Su funcion es predecir que expertos MoE del modelo base Qwen4-35B-A3B se van a activar en los proximos tokens, de modo que el motor de inferencia pueda mantener en cache los expertos correctos y reducir los intercambios entre CPU y GPU. El modelo base Qwen4-35B-A3B es un transformer MoE de Qwen con 40 capas MoE, 256 expertos por capa y 8 expertos enrutados por token, con `n_embd = 2048`.

El predictor se entrena sobre trazas de enrutamiento reales extraidas de una cuantizacion GGUF del modelo base, y se distribuye en formato propietario `.moepred` junto a vectores de verificacion `.vec`. La version v2 mejora sustancialmente las tasas de acierto frente a la heuristica en vivo, con incrementos de entre 6 y 13 puntos porcentuales segun el presupuesto de cache, y permite reducir los intercambios de expertos hasta un 42% en pruebas en vivo.

Es relevante porque aborda un cuello de botella concreto del despliegue de modelos MoE grandes en hardware de consumo: el trafico de expertos entre memoria y GPU. Al predecir con antelacion que expertos se necesitaran, permite ejecutar Qwen4-35B-A3B en GPUs de 8 a 16 GB con velocidades de generacion superiores y menor presion de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de expertos MoE (arch v2) para llama.cpp `polaris`; no es un modelo de lenguaje |
| Parametros totales | No disponible (artefacto de 27 MB, 18 MB y vectores de 11 MB y 6.8 MB) |
| Parametros activos | No aplica (no es MoE en si; predice el enrutamiento del MoE base) |
| Longitud de contexto | No disponible (depende del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | No aplica; formato propietario `.moepred` y `.vec` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.moepred` (predictor) y `.vec` (vectores de test) |

## Arquitectura y entrenamiento

El predictor es un modelo auxiliar de arquitectura v2 que opera sobre taps de estados ocultos en las capas 13 y 26 del modelo base, con horizontes de prediccion de 128 y 512 tokens. Se entrena sobre 320 trazas de enrutamiento que suman 7,53 millones de tokens totales, 4,30 millones de tokens de asistente y 12.907 respuestas procedentes de 39 fuentes. Las trazas se extrajeron de la cuantizacion `unsloth/Qwen4-35B-A3B-GGUF` en `UD-Q4_K_XL` con los taps mencionados. El conjunto incluye 120 sesiones multiturno generadas por el modelo (40 con `reasoning_effort=off`, 40 con `low` y 40 con `high`, con muestreo oficial de Qwen4: temperatura 1.0, top_p 0.95, top_k 20) y 200 paquetes de corpus diversos con teacher forcing que cubren agentes de codigo (OpenHands, SWE-smith, SWE-gym), Q&A de codigo (Magicoder, CodeFeedback, Evol, Glaive, OpenCode, OSS-Instruct), matematicas (MetaMath, Orca-Math), tool calling (Hermes), chat multilingue y prosa (WildChat EN/internacional, Wikipedia DE/EN/ES/FR), chat general (SmolTalk, Tulu-3, UltraChat, OpenHermes), noticias y documentacion. La particion es de 8.585 respuestas de entrenamiento, 2.174 de validacion y 2.148 de test reservadas (cada quinta traza por fuente queda fuera).

La innovacion principal es el uso de un predictor de inicio (`start-v2`) que estima el enrutamiento a partir del texto del turno antes de calcular el prompt, combinado con el predictor principal (`pred-v2`) que refina la prediccion durante la generacion. El motor `polaris` incorpora ademas MTP (multi-token prediction) integrado en Q4 y un modo de cache hot-spare con relleno de 64 expertos. La verificacion con `llama-moe-predictor-check` sobre 24 vectores da diferencias maximas de 1,86e-07 (CPU, 14600KF) y 1,71e-07 (Vulkan, R9700) con top-128 al 100% y latencias de 1,72 ms y 1,82 ms por prediccion.

## Capacidades

- Prediccion de enrutamiento de expertos MoE para las 40 capas del modelo base Qwen4-35B-A3B.
- Prediccion de inicio a partir del texto del turno antes de ejecutar el prompt (start predictor).
- Prediccion en linea durante la generacion con horizontes de 128 y 512 tokens.
- Soporte de verificacion reproducible mediante vectores de test y la herramienta `llama-moe-predictor-check`.
- Compatibilidad con cache hot-spare, relleno de 64 expertos y MTP integrado en el fork `polaris`.
- No genera texto, no razona, no responde preguntas: es exclusivamente un componente de aceleracion.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en GPU de 8 GB: el predictor permite mantener una cache de unos 4,5 GiB con 56 de 256 expertos por capa y alcanza un 79,0% de acierto de inicio, reduciendo los intercambios a 1,6 por token frente a 4,6 sin predictor.
- Despliegue en GPU de 12 GB: con una cache de 6,5 GiB y 81 expertos por capa se obtiene un 87,8% de acierto y una velocidad de generacion de 37,28 tok/s con `pred-v2 + start-v2`, frente a 35,81 tok/s sin predictor.
- Configuracion de doble GPU de 16 GB: con cache de 10 GiB y 125 expertos por capa se alcanza un 95,7% de acierto y 96,2% en replay, adecuado para servir el modelo con contexto largo.
- Servicio de inferencia con llama-server: el ejemplo de la model card muestra como arrancar con `--moe-cache-predictor` y `--moe-cache-predictor-start` junto a `--spec-type draft-mtp` para combinar prediccion y decodificacion especulativa.
- Reduccion de latencia en cargas multiturno con cambios de tema: el start predictor recorta los intercambios restantes al inicio de la respuesta de 844 a 438 (-48%), lo que beneficia a asistentes conversacionales con prompts largos.
- Investigacion sobre enrutamiento MoE: las trazas y los vectores permiten reproducir experimentos de prediccion de expertos y evaluar heuristicas alternativas con la herramienta de verificacion incluida.
- Optimizacion de pipelines de agentes de codigo: al entrenarse con corpus de OpenHands, SWE-smith y SWE-gym, el predictor esta ajustado a cargas de agentes que alternan tool calling y generacion de codigo.

## Benchmarks y rendimiento

Resultados offline sobre 2.148 respuestas de test reservadas, agregados sobre las 40 capas, con `UD-Q4_K_XL` y aproximadamente 1,99 MiB por experto:

| Presupuesto de cache | Expertos/capa | Start H=128 (live → v2) | Oracle H=128 | Start H=512 (live → v2) | Replay 1,7 swaps/tok (live+refill64 → v2) |
|---|---:|---:|---:|---:|---:|
| ~4,5 GiB (GPU 8 GB) | 56/256 (22%) | 67,2% → 79,0% (+11,8 pts) | 87,9% | 62,7% → 75,9% (+13,2 pts) | 75,4% (4,6/tok) → 80,4% (1,6/tok) |
| ~6,5 GiB (GPU 12 GB) | 81/256 (32%) | 77,8% → 87,8% (+10,0 pts) | 95,3% | 73,4% → 85,1% (+11,7 pts) | 84,3% (5,2/tok) → 88,8% (1,6/tok) |
| ~10 GiB (dual GPU 16 GB) | 125/256 (49%) | 89,5% → 95,7% (+6,2 pts) | 99,8% | 86,1% → 94,1% (+8,0 pts) | 92,3% (6,9/tok) → 96,2% (1,6/tok) |

Start predictor sobre 1.525 respuestas reservadas y 2.240 slots agregados: 58,4% antes del turno, 67,2% en vivo al inicio de la respuesta, 75,0% con start v2 (+16,6 pts antes de calcular el prompt; 75,8% en turnos de hasta 256 tokens) y 78,8% con el predictor principal v2 al final del prompt. Reduce los intercambios restantes al inicio de la respuesta de 844 a 438 (-48%).

Benchmarks en vivo con `1920X + R9700`, `UD-Q4_K_XL`, 6 prompts con cambio de tema y `polaris 182f1aa79`:

| Cache | Configuracion | Hit rate (ub<=32) | Prompt hits (ub>32) | Swaps (MiB/tok) | Velocidad |
|---|---|---:|---:|---:|---:|
| 6500 MiB | Hot spare simple (`nopred`, temp=0) | 81,25% | 39,85% | 19.833 (24,1 MiB/tok) | 35,81 tok/s |
| 6500 MiB | `pred-v2` (gain=8, temp=0) | 81,82% | 38,01% | 14.139 (17,1 MiB/tok) | 36,72 tok/s (+2,5%) |
| 6500 MiB | `pred-v2 + start-v2` (gain=8, temp=0) | 84,29% (+3,04 pts) | 47,72% (+7,9 pts) | 11.714 (14,0 MiB/tok, -42%) | 37,28 tok/s (+4,1%) |
| 6500 MiB | `pred-v2` + MTP Q4 `dmax=1` (temp=1,0) | 81,85% | 37,76% | 14.909 (16,7 MiB/tok) | 49,57 tok/s (83,7% acc) |
| 4500 MiB | Hot spare simple (`nopred`, temp=0) | 71,62% | 25,49% | 17.831 (21,6 MiB/tok) | 34,44 tok/s |
| 4500 MiB | `pred-v2` (gain=8, temp=0) | 74,70% | 24,64% | 13.887 (16,8 MiB/tok) | 35,25 tok/s (+2,4%) |
| 4500 MiB | `pred-v2 + start-v2` (gain=8, temp=0) | 76,64% (+5,02 pts) | 35,15% (+9,7 pts) | 11.020 (13,3 MiB/tok, -39%) | 35,41 tok/s (+2,8%) |
| 4500 MiB | `pred-v2` + MTP Q4 `dmax=1` (temp=1,0) | 74,62% | 23,79% | 14.531 (16,2 MiB/tok) | 46,55 tok/s (83,3% acc) |

## Requisitos de hardware

- VRAM para el predictor: despreciable; los ficheros `.moepred` ocupan 27 MB y 18 MB.
- VRAM para el modelo base: entre 4,5 GiB y 10 GiB de cache de expertos segun configuracion, mas el resto de pesos y KV cache.
- GPU recomendadas segun la model card: RTX 4070 Ti de 12 GB, RX 480 de 8 GB, o configuracion dual de 16 GB.
- Cabe en GPU de consumo: si, con cuantizacion `UD-Q4_K_XL` y cache hot-spare ajustada.
- Opciones de despliegue: exclusivamente `llama-server` del fork `Lanilen/llama.cpp` rama `polaris` en el commit `182f1aa79` o posterior. No es compatible con vLLM, TGI ni Ollama estandar.
- Latencia del predictor: 1,72 ms por prediccion en CPU (14600KF) y 1,82 ms en Vulkan (R9700) para `pred-v2`; 0,90 ms y 1,61 ms para `start-v2`.
- Throughput observado: 35,41 a 37,28 tok/s con `pred-v2 + start-v2` segun cache; hasta 49,57 tok/s combinando con MTP Q4.

## Comparativa con modelos similares

No disponible. No se conocen predictores de expertos MoE publicos equivalentes para llama.cpp en la informacion proporcionada. La comparacion natural seria contra la heuristica en vivo del propio fork (`live/p`) y contra el oraculo, cuyos resultados ya se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde consultas; sin el fork `polaris` y el modelo base Qwen4-35B-A3B no hace nada.
- Dependencia estricta de version: requiere `Lanilen/llama.cpp` rama `polaris` en el commit `182f1aa79` o posterior, que incluye el soporte upstream `model: qwen4 (#33626)`.
- Solo valido para Qwen4-35B-A3B con la cuantizacion y configuracion descritas; no es transferible a otros modelos MoE.
- Los aciertos del predictor no son perfectos: en el mejor caso offline alcanza 95,7% con 10 GiB de cache y baja a 79,0% con 4,5 GiB, por lo que sigue habiendo fallos de cache.
- El rendimiento en vivo depende del hardware y del patron de cambio de tema; las cifras de la model card son de un equipo concreto (`1920X + R9700`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion independiente por la comunidad.
- No se documentan sesgos, comportamiento multilingue ni riesgos de alucinacion del modelo base en esta ficha, ya que el artefacto no genera contenido.
- Licencia Apache 2.0 permite uso comercial, pero la licencia del modelo base Qwen4-35B-A3B debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lanilen/Qwen4-35B-A3B-Expert-Predictor
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de llama.cpp: https://github.com/Lanilen/llama.cpp/tree/polaris
- Cuantizacion de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
