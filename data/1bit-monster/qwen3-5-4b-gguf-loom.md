# 1bit-MONSTER/Qwen3.5-4B-GGUF-loom

## Resumen

Qwen3.5-4B-GGUF-loom es un paquete de despliegue (formato Loom: programas `.loom` y `model.json`) publicado por 1bit-MONSTER para ejecutar el modelo Qwen3.5-4B en formato GGUF sobre GPUs AMD mediante la ruta HRX/Loom. No contiene pesos propios: referencia y descarga el archivo `Qwen3.5-4B-Q6_K.gguf` del repositorio upstream `unsloth/Qwen3.5-4B-GGUF` en una revisión fijada, verificando su hash SHA-256. Se trata, por tanto, de una capa de empaquetado y configuración optimizada para hardware concreto, no de un modelo entrenado de novo.

El interés técnico está en la metodología de selección de cuantización y en las mediciones publicadas. El autor aplica una regla explícita: elegir la cuantización más pequeña que supere el 95 % de coincidencia top-1 frente a la referencia BF16 con un margen de al menos un error estándar. Bajo ese criterio, Q6_K (3,53 GB, 96,814 ± 0,275 % de coincidencia top-1) es la elegida, mientras que UD-Q4_K_XL (2,91 GB, 93,21 ± 0,39 %) queda descartada y Q8_0 (4,48 GB, 98,43 ± 0,20 %) se considera sobrada.

El paquete está restringido a AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y se distribuye bajo licencia Apache 2.0, heredada del modelo base. Su relevancia radica en documentar de forma reproducible el compromiso entre tamaño de cuantización, fidelidad de logits y rendimiento en una plataforma de inferencia local con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen3.5-4B, familia Qwen3 / Qwen3.5 / Qwen3.6) |
| Parametros totales | 4B (segun el identificador del modelo base Qwen3.5-4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (paquete principal, 3,53 GB), Q8_0 (4,48 GB), UD-Q4_K_XL (2,91 GB), BF16 de referencia (8,42 GB); DFlash-Q8_0 como drafter |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos no incluidos en el repositorio; se descargan del upstream) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen3.5-4B: la model card se centra exclusivamente en el empaquetado Loom, la seleccion de cuantizacion y las mediciones de rendimiento. Lo que si se documenta es la metodologia de evaluacion de cuantizaciones: se usan logits de referencia del archivo `Qwen3.5-4B-BF16.gguf` (SHA-256 `9e6e2841...`, perplejidad 10,9758 ± 0,48056) y se mide la divergencia KL media y la coincidencia top-1 con `llama-perplexity --kl-divergence` de un fork propio de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), con 16 ventanas de 512 tokens de wikitext-2-raw.

El paquete incorpora además soporte de decodificacion especulativa mediante un drafter externo, `Qwen3.5-4B-DFlash-Q8_0.gguf` del repositorio `magnitudedev/Qwen3.5-4B-DFlash-GGUF` (revisión `0094e74a...`, licencia Apache 2.0), que no forma parte del paquete pero puede cargarse con la misma configuracion. Tambien se referencia el proyector multimodal `mmproj-F16.gguf` del upstream, aunque no se incluye en la tarjeta. Los programas Loom derivan de `loom-fun/unsloth-Qwen3.5-4B-loom@64bf40259`, regenerados con `loom-skills port.sh @618f89e1`.

## Capacidades

- Generacion de texto autoregresiva mediante `loom-serve` con preset `chat`.
- Modo de razonamiento ("thinking") activable: la evaluacion de accuracy se ejecuta con thinking activado y compara tambien el contenido de razonamiento.
- Decodificacion especulativa con drafter DFlash (profundidad 3), que eleva la velocidad de decodificacion de 51,47 a 80,26 tok/s en el paquete Q6_K.
- Carga opcional de proyector multimodal `mmproj-F16.gguf` del upstream (capacidad de vision no verificada en esta tarjeta).
- Ejecucion en ruta HRX GPU (Loom) con fallback GGUF.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes ni multilingues especificas.

## Casos de uso

- Inferencia local en equipos con AMD Ryzen AI Max+ 395 (Strix Halo): el paquete esta calibrado para gfx1151 y permite servir un modelo de 4B con 80,26 tok/s de decodificacion y unos 2800 tok/s de prefill usando memoria unificada, sin GPU discreta.
- Asistentes conversacionales de baja latencia en local: con prefill de ~2800 tok/s y decodificacion de ~78-80 tok/s tras un prompt de ~2k tokens, el modelo es adecuado para chat interactivo con respuestas de 200-300 tokens en pocos segundos.
- Evaluacion reproducible de cuantizaciones: el paquete sirve como referencia metodologica (KLD y coincidencia top-1 frente a BF16) para decidir que cuantizacion desplegar en produccion segun el presupuesto de memoria.
- Prototipado con decodificacion especulativa: la integracion del drafter DFlash permite medir el impacto de la decodificacion especulativa (de 51,47 a 80,26 tok/s, +56 %) en un entorno controlado.
- Despliegue en entornos con requisitos de trazabilidad: la fijacion de revisiones y la verificacion de SHA-256 de los pesos por parte de `loom-fetch` facilitan la reproducibilidad y la auditoria de artefactos.
- Razonamiento con modo thinking en tareas de analisis: la evaluacion del gate engine#3158 compara la salida con razonamiento activado frente a un arbitro en CPU, lo que permite usar el paquete en flujos donde se requiere inspeccionar el razonamiento intermedio.

## Benchmarks y rendimiento

Fidelidad de cuantizacion frente a BF16 (wikitext-2-raw, 16 ventanas x 512 tokens, CPU):

| Archivo | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| `Qwen3.5-4B-BF16.gguf` (referencia) | 8,42 GB | 0,0000 | 100,00 % |
| `Qwen3.5-4B-Q6_K.gguf` (paquete de esta tarjeta) | 3,53 GB | 0,004362 | 96,814 ± 0,275 % |
| `Qwen3.5-4B-Q8_0.gguf` | 4,48 GB | 0,0011 | 98,43 ± 0,20 % |
| `Qwen3.5-4B-UD-Q4_K_XL.gguf` | 2,91 GB | 0,0168 | 93,21 ± 0,39 % |

Rendimiento medido en AMD Ryzen AI Max+ 395 (gfx1151), `loom-benchmark perf.py`:

| Paquete | Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|---|
| Q6_K (esta tarjeta) | drafted (DFlash, profundidad 3) | 80,26 | 77,96 | 2800,3 | 2812,6 |
| Q6_K (esta tarjeta) | undrafted | 51,47 | 48,88 | 2810,4 | 2864,1 |
| Q8_0 | drafted (DFlash, profundidad 3) | 75,50 | 69,48 | 2828,9 | 3009,0 |
| Q8_0 | undrafted | 46,37 | 45,31 | 3063,1 | 3128,9 |

Gate de accuracy engine#3158 (greedy, thinking activado, 512 tokens x 8 prompts, comparado tambien el razonamiento, frente a un arbitro en CPU): 0,0 % registrado por la herramienta para esta tarjeta frente al 25,0 % de la ruta de referencia; ignorando espacios en blanco en los bordes del razonamiento (engine#3433), 37,5 % frente a 25,0 %, con los otros cinco splits en diferencias de 0,065-0,397 nats. La referencia es `Qwen3.5-4B-UD-Q4_K_XL.gguf` (SHA-256 `b252c561...`) ejecutado en llama.cpp. No se midio KLD en la ruta Loom porque no devuelve logprobs.

## Requisitos de hardware

- VRAM / memoria: 3,53 GB para los pesos Q6_K; el paquete esta pensado para memoria unificada de Strix Halo (Ryzen AI Max+ 395), no para GPU discreta.
- GPU soportada: exclusivamente AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card ("Gated on AMD Ryzen AI Max+ 395 (gfx1151) only").
- GPU consumer: no se documenta compatibilidad con RTX 4090, A100, H100 ni otras; el paquete es especifico de la ruta HRX/Loom.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch huggingface:1bit-MONSTER/Qwen3.5-4B-GGUF-loom:chat --output=Qwen3.5-4B` y `loom-serve --model=Qwen3.5-4B --preset=chat --device=amdgpu:// --pool_backing=fixed`. Existe fallback GGUF via llama.cpp.
- Latencia y throughput: 80,26 tok/s de decodificacion con DFlash (profundidad 3) y 51,47 tok/s sin drafter; prefill de 2800-2864 tok/s en ventanas de ~1k-2k tokens.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-GGUF-loom (Q6_K, esta tarjeta) | 4B | No disponible | 80,26 tok/s decode (drafted), 96,814 % top-1 vs BF16 | Apache 2.0 | Solo ruta HRX/Loom en Strix Halo |
| Qwen3.5-4B-GGUF-loom (Q8_0, tarjeta anterior) | 4B | No disponible | 75,50 tok/s decode (drafted), 98,43 % top-1 vs BF16 | Apache 2.0 | Solo ruta HRX/Loom en Strix Halo |
| Qwen3.5-4B-UD-Q4_K_XL (upstream, ruta llama.cpp) | 4B | No disponible | 93,21 % top-1 vs BF16; accuracy gate 25,0 % | Apache 2.0 | Generica via llama.cpp |
| Qwen3.5-4B-BF16 (referencia upstream) | 4B | No disponible | 100 % (autoevaluacion), 8,42 GB | Apache 2.0 | Generica |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de hardware: el paquete esta limitado a AMD Ryzen AI Max+ 395 (gfx1151); no es portable a otras GPU sin reempaquetar.
- Los pesos no estan en el repositorio: dependen de la disponibilidad del upstream `unsloth/Qwen3.5-4B-GGUF` en la revision fijada; si el upstream cambia o desaparece, el paquete deja de ser reproducible.
- La cuantizacion Q6_K introduce una divergencia medible (KLD 0,004362, 96,814 % top-1) frente a BF16; para tareas sensibles a la fidelidad de logits, Q8_0 ofrece 98,43 % a cambio de 0,95 GB adicionales.
- La ruta Loom no devuelve logprobs, lo que impide medir KLD directamente en esa ruta y limita la evaluacion a coincidencia textual.
- El resultado de accuracy del gate (0,0 % registrado, 37,5 % ignorando espacios en blanco) muestra sensibilidad a detalles de formato en el contenido de razonamiento; conviene normalizar antes de comparar.
- No se documentan sesgos conocidos, riesgo de alucinacion, limitaciones de contexto ni idiomas soportados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el paquete depende de componentes de terceros (hrx-loom, loom-skills, DFlash) con sus propias licencias (LICENSE-programs.md).
- El modelo base Qwen3.5-4B no se describe en esta tarjeta; para evaluar calidad, seguridad o alineacion hay que consultar la documentacion del upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.5-4B-GGUF-loom
- Modelo base upstream: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Drafter DFlash: https://huggingface.co/magnitudedev/Qwen3.5-4B-DFlash-GGUF
- Repositorio HRX/Loom: https://github.com/ROCm/hrx-system
- Tarjetas y loom-skills de loom-fun: https://huggingface.co/loom-fun
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Issue del gate engine#3158: https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7115828650
