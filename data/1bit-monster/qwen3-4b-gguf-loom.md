# 1bit-MONSTER/Qwen3-4B-GGUF-loom

## Resumen

Qwen3-4B-GGUF-loom es un paquete de despliegue para el motor HRX/Loom de AMD que permite ejecutar el modelo Qwen3-4B (en su versión GGUF Q6_K, sin modificar el checkpoint original) sobre APUs AMD Ryzen AI Max+ 395, nombre en clave Strix Halo (gfx1151). Lo publica el usuario 1bit-MONSTER dentro del ecosistema hrx-loom, que proporciona programas `.loom` y un fichero `model.json` para que `loom-serve` cargue directamente los pesos descargados de forma verificada (sha256) desde el repositorio de origen.

El objetivo no es entrenar un modelo nuevo, sino ofrecer una receta reproducible de inferencia local con aceleración AMD sin certificación CUDA. Su aportación principal es una metodología empírica de selección de cuantización: entre las versiones medidas, Q6_K es la más pequeña que supera el umbral del 95 % de coincidencia de token top-1 respecto a BF16 (95,613 ± 0,143 % en una ejecución de 80 fragmentos), mientras que Q4_K_M no lo consigue (90,809 ± 0,452 %). Con decodificación especulativa DFlash alcanza 80,1 tok/s de generación y 2,7-2,8 ktok/s de prefill en ese hardware.

Es relevante porque la familia Qwen3-4B es una opción habitual para despliegue local en equipos de gama alta sin GPU dedicada, y este paquete documenta con detalle los límites de fidelidad de cada nivel de cuantización y las cifras de rendimiento reales en una plataforma AMD concreta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (herencia del modelo base; detalle de capas y atención no disponible en la información proporcionada) |
| Parametros totales | 4B (según denominación del modelo base Qwen3-4B; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF: Q6_K (paquete de esta ficha), Q8_0, Q4_K_M y BF16 de referencia |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos y licencia del paquete); el borrador DFlash procede de un repo con licencia MIT |
| Formato de pesos | GGUF (los pesos no residen en este repositorio; `loom-fetch` los descarga del repositorio de origen y verifica sha256) |

## Arquitectura y entrenamiento

La ficha describe un artefacto de despliegue, no un entrenamiento propio: los pesos son el `Qwen3-4B-Q6_K.gguf` sin modificar de `unsloth/Qwen3-4B-GGUF` en la revisión `22c9fc8a`, con sha256 `002b8b61c298976afc2c9c3ca65f9dbb28deba22c4b6381853dfaa92b5690022`. Los programas de ejecución derivan de `loom-fun/ggml-org-Qwen3-4B-loom@b0944ed9`, con el checkpoint reapuntado al repositorio de unsloth. El paquete incluye además la carga de un modelo borrador `Qwen3-4B-DFlash.Q8_0.gguf` de `AtomicChat/Qwen3-4B-DFlash-GGUF` (origen `drafter`, licencia MIT) que se usa para decodificación especulativa con profundidad 3.

Sobre el entrenamiento del modelo base no hay información detallada en la ficha del paquete: se remite a Qwen3-4B y a su versión GGUF publicada por Unsloth. La innovación documentada aquí es la caracterización de fidelidad frente a BF16 mediante divergencia KL y coincidencia top-1 sobre 16 ventanas de 512 tokens de wikitext-2, más una ejecución de asentamiento de 80 fragmentos; y la integración con el motor Loom para Strix Halo, con soporte de especulación DFlash.

## Capacidades

- Generación de texto en el modelo subyacente Qwen3-4B (razonamiento y modo de pensamiento con etiquetas think, según el instrumento de evaluación `--with-reasoning`).
- Ejecución local acelerada en APU AMD Strix Halo (gfx1151) mediante `loom-serve` y el backend HRX.
- Decodificación especulativa con modelo borrador DFlash (profundidad 3), configurable o desactivable (`draft_depth` 0).
- Carga de pesos GGUF verificados por sha256 mediante `loom-fetch`.
- Capacidad de pensamiento activada por defecto en las pruebas de precisión documentadas (greedy, thinking on).
- Soporte multilingüe, tool calling, visión o audio: no disponible en la información proporcionada para esta ficha (atributos heredables del modelo base, no documentados aquí).

## Casos de uso

- Inferencia local en portátiles o mini-PCs con AMD Ryzen AI Max+ 395: `loom-serve` con el preset `chat` y `--pool_backing=fixed` permite servir el modelo desde la memoria unificada de la APU sin GPU dedicada, con ~98,6 tok/s de generación en peticiones cortas.
- Bucle de razonamiento con modo thinking: el modelo soporta modo de pensamiento (etiquetas think) y la evaluación de esta ficha se hizo con thinking activado, apto para tareas que requieren trazas de razonamiento intermedias.
- Asistentes de chat de baja latencia: un TTFT mediano de 31,86 ms en la ruta Loom favorece experiencias conversacionales interactivas en local sin servicios en la nube.
- Procesado de prompts largos con contexto corto favorable: el prefill medido (2.272-2.880 tok/s según modo y longitud) hace viable procesar prompts de 1-2k tokens en menos de un segundo antes de generar.
- Despliegue reproducible con auditoría de integridad: `loom-fetch` descarga y verifica sha256 de los pesos en el momento del despliegue, útil en entornos con requisitos de trazabilidad de artefactos.
- Evaluación comparativa de cuantizaciones: la metodología KLD y coincidencia top-1 documentada permite a desarrolladores elegir el nivel de cuantización que cumple un umbral de calidad dado (aquí Q6_K como punto de equilibrio).
- Aceleración especulativa en generación larga: con DFlash a profundidad 3 la generación sube de 54,37 a 80,10 tok/s en secuencias de 300 tokens, útil en tareas de generación larga como resúmenes o redacción.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (16 ventanas de 512 tokens de wikitext-2, CPU `-ngl 0 -t 4`, `llama-perplexity --kl-divergence`):

| Fichero | Tamano | KLD medio vs BF16 | Top-1 coincidente |
|---|---|---|---|
| Qwen3-4B-BF16.gguf (referencia) | 8,05 GB | 0,0000 | 100,000 % |
| Qwen3-4B-Q6_K.gguf (esta ficha) | 3,31 GB | 0,010028 | 95,931 ± 0,309 % (16 fragmentos); 95,613 ± 0,143 % en 80 fragmentos |
| Qwen3-4B-Q8_0.gguf | 4,28 GB | 0,001430 | 98,162 ± 0,210 % |
| Qwen3-4B-Q4_K_M.gguf | 2,50 GB | 0,045711 | 90,809 ± 0,452 % |

Rendimiento en AMD Ryzen AI Max+ 395 (gfx1151), `perf.py` de loom-benchmark:

| Paquete | Modo | Decode tok/s (300 tokens) | Decode tras prompt de ~2k | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|---|
| Q6_K (esta ficha) | DFlash, profundidad 3 | 80,10 | 75,75 | 2.737,3 | 2.766,3 |
| Q6_K (esta ficha) | sin borrador | 54,37 | 48,45 | 2.780,1 | 2.880,7 |
| Q8_0 | DFlash, profundidad 3 | 74,13 | 72,78 | 2.985,3 | 3.104,0 |
| Q8_0 | sin borrador | 47,81 | 42,97 | 3.069,2 | 3.146,7 |
| Q4_K_M | DFlash, profundidad 3 | 98,52 | 87,83 | 2.923,6 | 3.023,7 |
| Q4_K_M | sin borrador | 72,27 | 53,79 | 2.074,8 | 2.032,4 |

Puerta de comparación en hrx-loom 0.3.0:

| Brazo | TTFT (ms) | pp512 (tok/s) | tg128 (tok/s) | tg a 4k (tok/s) |
|---|---|---|---|---|
| Esta ficha (loom-serve) | 31,86 (29,4-59,6) | 2.272,3 (1.659,2-2.362,3) | 98,58 (87,8-110,0) | 56,82 (56,5-59,8) |
| Ruta llama.cpp-HRX (referencia) | 62,72 (49,8-424,1) | 2.432,03 (916,8-2.901,1) | 72,69 (65,0-73,3) | 56,29 (54,1-57,2) |

En la puerta de precisión (greedy, thinking on, 512 tokens x 8 prompts, `--with-reasoning`), tanto esta ficha como la ruta de referencia marcan 0,0 % de división frente a un árbitro CPU; Loom no devuelve logprobs, por lo que no se mide KLD en ese brazo.

## Requisitos de hardware

- Hardware objetivo: exclusivamente APUs AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) según la ficha ("gated on ... Strix Halo (gfx1151) only").
- Pesos: Q6_K ocupa 3,31 GB; Q8_0 4,28 GB; Q4_K_M 2,50 GB; BF16 8,05 GB. El paquete no incluye los pesos.
- No hay datos sobre ejecución en GPU NVIDIA o consumer dedicadas; el paquete está restringido a la ruta AMD Loom/HRX.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, luego `loom-fetch huggingface:1bit-MONSTER/Qwen3-4B-GGUF-loom:chat --output=Qwen3-4B` y `loom-serve --model=Qwen3-4B --preset=chat --device=amdgpu:// --pool_backing=fixed`.
- Throughput y latencia documentados: ver tablas de la sección de benchmarks (TTFT mediano 31,86 ms; generación de 98,58 tok/s en tg128 y 56,82 tok/s a 4k; pp512 de 2.272,3 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Formato / motor | Coincidencia top-1 vs BF16 | Tamano | Licencia | Estado en esta ficha |
|---|---|---|---|---|---|---|
| Qwen3-4B-Q6_K (esta ficha) | 4B | GGUF / hrx-loom, Strix Halo | 95,613 ± 0,143 % (80 fragmentos) | 3,31 GB | Apache 2.0 | Referencia |
| Qwen3-4B-Q8_0 | 4B | GGUF / hrx-loom, Strix Halo | 98,162 ± 0,210 % | 4,28 GB | Apache 2.0 | Mencionado en la ficha |
| Qwen3-4B-Q4_K_M | 4B | GGUF / hrx-loom, Strix Halo | 90,809 ± 0,452 % (no supera el 95 %) | 2,50 GB | Apache 2.0 | Mencionado en la ficha |
| Qwen3-4B-DFlash (borrador) | no disponible | GGUF / usado como drafter en Loom | No disponible (es el modelo especulativo, no el objetivo) | no disponible | MIT | Repo externo referenciado |

No se compara con otros modelos de 4B fuera de la familia Qwen3 porque la información proporcionada no incluye datos al respecto.

## Limitaciones y advertencias

- Restricción de hardware: la ficha indica explícitamente que está limitada a AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); no hay soporte documentado para otras GPU o CPU.
- Los pesos no están en el repositorio: requieren descarga verificada mediante `loom-fetch` desde el repositorio de origen; sin esa descarga el paquete no es funcional.
- El modo de razonamiento no produce coincidencia bit a bit entre dispositivos: la propia ficha reconoce que ni la ruta de referencia ni el árbitro CPU coinciden en tokens exactos sobre 512 tokens de thinking; la puerta se pasa por empates cercanos (0,022-0,351 nats).
- Loom no devuelve logprobs, por lo que no se puede medir KLD en la ruta de ejecución de esta ficha; solo en la ruta CPU de evaluación.
- Q4_K_M no alcanza el umbral de calidad del 95 % top-1; su uso implica una degradación medible respecto a BF16 (KLD 0,045711).
- Compatibilidad de versión: la tabla de rendimiento principal se midió con hrx-loom 0.2.0 cuyo comando difiere del inicio rápido actual (0.3.0 ya no admite `--parameter_mode=preload`); la puerta de comparación es la medición vigente.
- Sesgos, riesgo de alucinación, soporte multilingüe y restricciones concretas de licencia más allá de Apache 2.0: no disponibles en la información proporcionada.
- La licencia MIT del borrador DFlash aplica solo a ese artefacto auxiliar, no al modelo objetivo.

## Enlaces

- Repositorio del paquete: https://huggingface.co/1bit-MONSTER/Qwen3-4B-GGUF-loom
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3-4B-GGUF
- Modelo borrador DFlash: https://huggingface.co/AtomicChat/Qwen3-4B-DFlash-GGUF
- Proyecto HRX/Loom (ROCm): https://github.com/ROCm/hrx-system
- Cards y programs de referencia: https://huggingface.co/loom-fun
- Familias y punto de inicio del autor: https://huggingface.co/1bit-MONSTER#families y https://huggingface.co/1bit-MONSTER#start-here
