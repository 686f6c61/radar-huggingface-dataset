# kabcnd/Kenzan-Inkling-2-mini-26B-HexaCore-GGUF

## Resumen

Kenzan-Inkling-2-mini-26B-HexaCore es una cuantizacion hibrida quirurgica del modelo base thinkingmachines/Inkling-2-Mini, un MoE con 26,07B parametros totales y 128 expertos por capa con enrutamiento Top-8 sigmoide. El autor, kabcnd, ha disenado esta build especificamente para ejecutarse en Apple Silicon con 16 GB de memoria unificada sin recurrir a swap, reduciendo el modelo de 52 GB a 9,70 GiB mediante una combinacion de cuantizacion ternaria (Q2_0) y pines Q4_0 selectivos.

La innovacion principal es la arquitectura "HexaCore": el nucleo de 12 capas fisicas se despliega en 48 capas logicas mediante tres pasadas recursivas, y cada capa par del nucleo (6, 8, 10, 12, 14, 16) se ancla en Q4_0 con rotaciones FWHT-128 para evitar la deriva de fase entre pasadas. El resto del modelo (preludio, capas impares del nucleo y coda) usa expertos ternarios de 1,58 bits destilados con alineamiento KL de divergencia.

El resultado es un GGUF de 9,70 GiB que mantiene el backbone (embeddings, RMSNorms, proyecciones de atencion, convoluciones cortas, sesgos de posicion relativa, attention sinks y compuertas de mensaje entre pasadas) en Q8_0/F32/F16, mientras que el controlador de fase adaptativo permite alternar por token entre los esquemas de pasadas [0,2] y [0,1,2] segun el margen de logits del token anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con nucleo recursivo (12 capas fisicas desplegadas en 48 logicas via 3 pasadas), 128 expertos, Top-8 sigmoide, atencion con sconv y attention sinks |
| Parametros totales | 26,07B |
| Parametros activos | no disponible (Top-8 de 128 expertos por capa, calculo no publicado) |
| Longitud de contexto | 2048 tokens (configuracion recomendada en llama-server) |
| Tipos de cuantizacion | Q2_0 ternario (1,58 bits) para expertos, Q4_0 para pines del nucleo, Q8_0/F32/F16 para backbone |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de 9,70 GiB) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con 24 capas fisicas, de las cuales 12 constituyen el nucleo recursivo que se recorre tres veces para producir 48 capas logicas. Cada capa contiene 128 expertos con enrutamiento Top-8 sigmoide. La atencion incorpora convoluciones cortas (sconv) con estado recurrente, sesgos de distancia relativa y attention sinks. El modelo original se distribuye en formato NVFP4.

El proceso de cuantizacion de Kenzan combina tres tecnicas: (1) destilacion ternaria de 1,58 bits con alineamiento KL de divergencia en Stage 2B usando un esqueleto LoRA de rango 16 fusionado, aplicada a preludio (capas 0-5), capas impares del nucleo (7, 9, 11, 13, 15, 17) y coda (18-23); (2) anclaje Q4_0 con rotaciones FWHT-128 y des-intercalado Interleave(dim=1) en las capas pares del nucleo, partiendo directamente de los pesos NVFP4 originales; (3) normalizacion AWQ inv_s_gu en los expertos ternarios. El backbone se mantiene en Q8_0/F32/F16 para preservar la estabilidad numerica.

El runtime requiere un llama.cpp parcheado con soporte para LLM_ARCH_INKLING2, ya que el upstream no reconoce la arquitectura recursiva, el estado recurrente sconv, los sesgos de distancia relativa, los attention sinks ni las rotaciones FWHT-128. El controlador de fase adaptativo (INKLING2_ADAPTIVE=1, margen 1,1, 3 tokens de guarda) conmuta por token entre los esquemas [0,2] y [0,1,2] segun el margen de logits del token previo.

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso gracias al nucleo recursivo de tres pasadas.
- Modo de razonamiento con etiquetas think (heredado del modelo base thinkingmachines/Inkling-2-Mini).
- Generacion de codigo y prosa tecnica (evaluado con perplejidad Code+Prose de 5,2664 sobre 256 tokens).
- Razonamiento bajo demanda con control de fase: Skip-P2 [0,2] para velocidad, [0,1,2] para calidad, y modo adaptativo por token.
- Ejecucion en Apple Silicon con Metal sin swap en 16 GB de memoria unificada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Razonamiento local en portatiles Apple Silicon de 16 GB: el modelo cabe en 9,70 GiB y permite ejecutar un MoE de 26B en un Mac mini M6 base sin swap, habilitando asistentes de razonamiento offline.
- Generacion de codigo en entornos con recursos limitados: la perplejidad Code+Prose de 5,2664 sobre 256 tokens y el modo Skip-P2 a 24,21 t/s permiten autocompletado y generacion de fragmentos en editores locales sin GPU dedicada.
- Prototipado de agentes de razonamiento: el controlador de fase adaptativo conmuta entre rutas rapidas y completas segun la dificultad del token, lo que resulta util para pipelines donde la latencia importa en tokens faciles y la calidad en tokens dificiles.
- Servicio HTTP local con llama-server: el alias kenzan-inkling-2-mini:26b-hexacore y la configuracion -ngl 99 -c 2048 -np 1 permiten exponer el modelo como API compatible en 127.0.0.1:11435 para integracion con herramientas locales.
- Investigacion en cuantizacion ternaria: la build sirve como referencia reproducible de destilacion KL con LoRA de rango 16, rotaciones FWHT-128 y anclaje Q4_0 selectivo sobre pesos NVFP4.
- Evaluacion de arquitecturas recursivas: el despliegue de 12 capas fisicas en 48 logicas con tres pasadas permite estudiar el efecto del numero de pasadas en tareas de razonamiento (BENCH_12 pasa de 8/12 a 9/12 con los pines Q4_0).
- Despliegue en hardware sin GPU dedicada: al requerir solo Metal y memoria unificada, es viable en Mac mini, MacBook Air y MacBook Pro de 16 GB para tareas de generacion de texto en ingles.

## Benchmarks y rendimiento

Resultados verificados por el autor en Apple Mac mini M6 con 16 GB de memoria unificada:

| Variante | Tamano GGUF | BENCH_12 razonamiento | PPL Code+Prose (256 tok) | llama-bench [0,1,2] pp128/tg64 | llama-bench Skip-P2 [0,2] pp128/tg64 | Swap 16 GB |
|---|---|---|---|---|---|---|
| Q2_0-Q8_0 (todo 1,58 bits) | 8,09 GiB | 8/12 (66,7%) | 5,3718 | 300,44 / 19,68 t/s | 406,51 / 26,57 t/s | Ninguno |
| Kenzan HexaCore (pines Q4_0: 6,8,10,12,14,16) | 9,70 GiB | 9/12 (75,0%) | 5,2664 | 286,06 / 18,80 t/s | 384,35 / 24,21 t/s | Ninguno |
| Core 6-17 Q4_0 (nucleo completo 4 bits) | 11,31 GiB | 11/12 (91,7%) | 5,0233 | 278,17 / 8,18 t/s | 375,13 / 13,07 t/s | Si |

En modo adaptativo (INKLING2_ADAPTIVE=1, margen 1,1, 3 tokens de guarda), BENCH_12 se completa en 18,75 s (15,36 t/s end-to-end via HTTP incluyendo prefill del prompt).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,70 GiB para el GGUF, mas overhead de contexto (2048 tokens recomendados); cabe en 16 GB de memoria unificada Apple Silicon sin swap.
- GPU recomendadas: Apple Silicon M-series con Metal (objetivo declarado: Mac mini M6 de 16 GB). No se documenta soporte para GPU NVIDIA o AMD.
- Cabe en GPU consumer: si, en Mac con 16 GB de memoria unificada. No se confirma compatibilidad con RTX 4090 u otras GPU consumer por requerir runtime parcheado con Metal.
- Opciones de despliegue: llama.cpp parcheado con LLM_ARCH_INKLING2 y llama-server; no compatible con vLLM, TGI, Ollama ni llama.cpp upstream sin parche.
- Latencia y throughput: 18,80 t/s en modo estatico [0,1,2], 24,21 t/s en Skip-P2 [0,2], 15,36 t/s end-to-end en modo adaptativo; prefill de 286-406 t/s (pp128).
- Variables de entorno relevantes: INKLING2_ADAPTIVE, INKLING2_ADAPTIVE_MARGIN, INKLING2_GUARD_TOKENS, INKLING2_PHASE_SCHEDULE, INKLING2_STRETCH, INKLING2_STRETCH_MARGIN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kenzan-Inkling-2-mini-26B-HexaCore | 26,07B (MoE, Top-8/128) | 2048 | 9/12 BENCH_12 | Apache 2.0 | GGUF 9,70 GiB | Requiere llama.cpp parcheado, solo Apple Silicon |
| Kenzan-Inkling-2-mini Q2_0-Q8_0 (misma familia) | 26,07B | 2048 | 8/12 BENCH_12 | Apache 2.0 | GGUF 8,09 GiB | Todo ternario, mas rapido (26,57 t/s Skip-P2) |
| Kenzan-Inkling-2-mini Core 6-17 Q4_0 | 26,07B | 2048 | 11/12 BENCH_12 | Apache 2.0 | GGUF 11,31 GiB | Mejor calidad pero hace swap en 16 GB y baja a 13,07 t/s |
| thinkingmachines/Inkling-2-Mini (base) | 26,07B | no disponible | no disponible | no disponible | NVFP4 | Modelo original sin cuantizar, 52 GB |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Requiere un llama.cpp parcheado con LLM_ARCH_INKLING2; el upstream no puede cargar estos GGUF.
- Orientado exclusivamente a Apple Silicon con Metal; no hay soporte documentado para CUDA, ROCm ni CPU.
- La cuantizacion ternaria de 1,58 bits en la mayor parte de expertos introduce perdida de calidad medible: 9/12 en BENCH_12 frente a 11/12 del nucleo completo en Q4_0.
- El contexto recomendado es de solo 2048 tokens; ventanas mayores no estan validadas y pueden provocar swap en 16 GB.
- El autor reconoce que la build esta inspirada en Bonsai-2 y Prism ML, pero no se documenta validacion independiente de los benchmarks.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo ni de robustez.
- La licencia Apache 2.0 permite uso comercial, pero el runtime parcheado y las dependencias de llama.cpp deben verificarse por separado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano declarado de 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente subidos o que el conteo no se ha actualizado.
- El modelo base figura como thinkingmachines/Inkling-2-Mini sin licencia declarada en la informacion disponible; conviene verificar la licencia del base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-Inkling-2-mini-26B-HexaCore-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Prism ML (inspiracion, Bonsai-2): https://huggingface.co/prism-ml
- Ko-fi del autor: https://ko-fi.com/kabcpc
- Descarga directa del GGUF: https://huggingface.co/kabcnd/Kenzan-Inkling-2-mini-26B-HexaCore-GGUF/resolve/main/Kenzan-Inkling-2-mini-26B-HexaCore-Q4_0-M6-16G.gguf
