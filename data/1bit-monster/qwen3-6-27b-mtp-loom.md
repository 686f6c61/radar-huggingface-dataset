# 1bit-MONSTER/qwen3.6-27b-mtp-loom

## Resumen

`1bit-MONSTER/qwen3.6-27b-mtp-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) para el checkpoint GGUF `Qwen3.6-27B-Q5_K_M.gguf` del repositorio `unsloth/Qwen3.6-27B-MTP-GGUF`, publicado por el usuario 1bit-MONSTER. No se trata de un modelo entrenado desde cero, sino de una distribución empaquetada y optimizada del modelo Qwen3.6-27B en su variante MTP, cuantizada en Q5_K_M, orientada al runtime Loom sobre GPU AMD integrada.

El paquete está generado específicamente para el APU AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) mediante el flujo `loom-skills`, e incorpora decodificación especulativa DFlash y una configuración de servidor (`loom-serve`) con pool de memoria fijo. La relevancia actual reside en que documenta de forma medida y reproducible la degradación por cuantización frente al BF16 de referencia (KLD y coincidencia top-1), y compara el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina.

La licencia declarada es Apache 2.0, heredada del repositorio base. El repositorio tiene 153 descargas y 0 likes en el momento de la consulta, con última actualización el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante MTP; detalles de capas y atención no disponibles) |
| Parametros totales | 27B (según el nombre del checkpoint base `Qwen3.6-27B-MTP`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el benchmark evalúa prefill hasta 32k tokens) |
| Tipos de cuantizacion | Q5_K_M (paquete principal); en la escalera medida del repo base: BF16, Q8_0, Q6_K, Q5_K_M, UD-Q4_K_XL, Q3_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json` para el runtime Loom) |

Datos adicionales del paquete, extraídos de la model card:

| Parametro | Valor |
|---|---|
| Tamaño del GGUF Q5_K_M | 19,83 GB |
| sha256 del Q5_K_M | `ffb9a0f8…` (prefijo) |
| Modelo base | `unsloth/Qwen3.6-27B-MTP-GGUF` (revisión `5cb35eb3`) |
| Runtime recomendado | `hrx-loom==0.3.0` (`loom-fetch`, `loom-serve`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 (gfx1151) |
| Decodificación especulativa | DFlash, profundidad 3 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-27B en su variante MTP (multi-token prediction, según la nomenclatura del checkpoint base `unsloth/Qwen3.6-27B-MTP-GGUF`). La información disponible no detalla el número de capas, las dimensiones ocultas, el esquema de atención ni el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). No hay datos publicados en esta ficha sobre innovaciones de entrenamiento propias de este paquete.

Este repositorio no aporta entrenamiento nuevo: es un empaquetado del GGUF ya cuantizado. La contribución técnica principal es la escalera de medición de fidelidad de cuantización frente al BF16 de referencia, obtenida con `llama-perplexity --kl-divergence` desde un fork de llama.cpp en el commit `345dbad3c`, en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de `wikitext-2-raw` (sha256 `173c87a53759e0201f33e0ccf978e510c2042d7f2cb78229d9a50d79b9e7dd08`). La referencia es el BF16 en dos shards (54,66 GB), con perplejidad 7,3300 ± 0,29242 y 100,000 % de coincidencia top-1 consigo mismo.

La regla de selección declarada es "el cuantizado más pequeño que supera el 95 % de coincidencia top-1 por al menos un error estándar". Con ella, se elige Q5_K_M (96,62 ± 0,28 %) y se descarta UD-Q4_K_XL (95,03 ± 0,34 %), que supera el umbral por menos que su error.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional: la model card indica que el pensamiento está desactivado por defecto en el ejemplo y se controla con `enable_thinking` en `chat_template_kwargs` (etiquetas think del modelo base).
- Decodificación especulativa con DFlash a profundidad 3 sobre el mismo checkpoint, lo que prácticamente duplica la velocidad de decode respecto al modo sin drafting.
- Servicio concurrente: se miden 4 streams simultáneos con agregado de decode.
- Soporte de tool calling, function calling y uso como agente: no disponible en la información proporcionada.
- Capacidades de visión, audio o multimodal: no disponible; no hay indicios de que existan.
- Idiomas: no disponible, no se documenta cobertura multilingüe.

## Casos de uso

- Inferencia local en equipos Strix Halo: el paquete está pensado para ejecutar un modelo de 27B en un APU AMD Ryzen AI Max+ 395 con 19,83 GB de pesos Q5_K_M, un escenario en el que la memoria unificada del APU y el runtime Loom permiten servir el modelo sin GPU dedicada.
- Asistente conversacional en local con API OpenAI: desplegando `loom-serve` se expone un endpoint `/v1/chat/completions` que cualquier cliente compatible con OpenAI puede consumir, con razonamiento desactivable para reducir latencia en respuestas simples.
- Procesamiento de documentos largos: con prefill medido de 526-529 tok/s a ~1k y ~2k de prompt (y 426 tok/s a 32k en la medición comparable sobre UD-Q4_K_XL), el modelo es viable para ingerir documentos extensos en tareas de resumen o extracción.
- Prototipado de aplicaciones de IA sin coste de API: al ser Apache 2.0 y ejecutarse en local, sirve para desarrollar y depurar integraciones (chat, resumen, clasificación simple) antes de mover cargas a producción.
- Evaluación comparativa de runtimes de inferencia: el paquete incluye mediciones reproducibles Loom frente a llama.cpp ROCm (decode +42 % en prompt corto, prefill +73 % en documento de 1k), lo que lo convierte en una referencia para validar configuraciones en AMD integrada.
- Servicio multiusuario ligero: con 4 streams agregando 46,7 tok/s de decode y activación de memoria fija (`--pool_backing=fixed`), es adecuado para pequeños grupos de usuarios internos con cargas de baja concurrencia.
- Investigación sobre cuantización de precisión mixta: la tabla KLD/top-1 de BF16 a Q3_K_M permite a investigadores estudiar el impacto de la cuantización en un modelo de 27B con datos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tipo MMLU, HumanEval o GSM8K en la información disponible. Los únicos datos medidos son de fidelidad de cuantización y de rendimiento de inferencia, que se recogen a continuación.

Fidelidad de cuantización respecto al BF16 de referencia (wikitext-2-raw, `llama-perplexity --kl-divergence`, CPU):

| Fichero | Tamaño | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| `Qwen3.6-27B-BF16-00001-of-00002.gguf` (referencia) | 54,66 GB (2 shards) | 0,0000 | 100,00 % |
| `Qwen3.6-27B-Q8_0.gguf` | 29,05 GB | 0,0008 | 98,78 ± 0,17 % |
| `Qwen3.6-27B-Q6_K.gguf` | 22,88 GB | 0,0046 | 97,30 ± 0,25 % |
| `Qwen3.6-27B-Q5_K_M.gguf` (este paquete) | 19,83 GB | 0,0074 | 96,62 ± 0,28 % |
| `Qwen3.6-27B-UD-Q4_K_XL.gguf` | 17,91 GB | 0,0130 | 95,03 ± 0,34 % (error agrupado 0,30 % sobre 16 chunks) |
| `Qwen3.6-27B-Q3_K_M.gguf` | 13,82 GB | 0,0536 | 90,91 ± 0,45 % (por debajo del criterio) |

Rendimiento Loom sobre este paquete Q5_K_M (Ryzen AI Max+ 395, gfx1151, 2026-12-17, `loom-benchmark perf.py`, hrx-loom 0.3.0):

| Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|
| Con DFlash, profundidad 3 | 22,61 | 22,63 | 526,3 | 529,3 |
| Sin drafting (`draft_depth` 0) | 11,57 | 11,41 | 535,0 | 539,0 |

Loom frente a llama.cpp ROCm (medido sobre el paquete anterior `UD-Q4_K_XL`, no re-medido sobre Q5_K_M):

| Métrica | llama.cpp | Loom | Ventaja vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 18,1 | 25,7 | +42 % | 13,3 | 193 % |
| Decode tok/s, contexto 2k | 15,4 | 22,4 | +45 % | 13,2 | 170 % |
| Decode tok/s, contexto 32k | 14,4 | 18,7 | +30 % | 11,8 | 158 % |
| Prefill tok/s, documento 1k | 294,1 | 509,0 | +73 % | 880,4 | 58 % |
| Prefill tok/s, documento 2k | 295,0 | 498,8 | +69 % | 876,9 | 57 % |
| Prefill tok/s, documento 8k | 303,9 | 509,7 | +68 % | 856,7 | 59 % |
| Prefill tok/s, documento 16k | 286,6 | 477,3 | +67 % | 831,1 | 57 % |
| Prefill tok/s, documento 32k | 261,3 | 426,0 | +63 % | 784,3 | 54 % |
| 4 streams, decode agregado tok/s | 38,4 | 46,7 | +22 % | 52,9 | 88 % |

Notas metodológicas declaradas por el autor: misma máquina, misma sesión, mismos prompts y el mismo GGUF; Loom se sirve con espera activa y su preset por defecto, llama.cpp ROCm con sus parámetros por defecto más los argumentos de servidor indicados; sin barrido de ajuste en ninguno de los dos motores; la tabla comparativa usa DFlash a profundidad 3 en Loom frente a llama.cpp sin drafting, por lo que las elecciones de decodificación no son idénticas en ambos motores. Los porcentajes de roofline superiores al 100 % están marcados por el propio autor con un símbolo que no se explica en el fragmento disponible.

## Requisitos de hardware

- El paquete Q5_K_M ocupa 19,83 GB en disco; el tamaño de la referencia BF16 es de 54,66 GB en dos shards.
- Hardware medido: AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con memoria unificada; no se documenta la VRAM dedicada ni la memoria asignada.
- VRAM estimada para otros tamaños: no disponible en la información proporcionada. Como orientación basada en el tamaño de los ficheros del propio repositorio, Q8_0 requiere 29,05 GB de memoria para pesos, Q6_K 22,88 GB, UD-Q4_K_XL 17,91 GB y Q3_K_M 13,82 GB, antes de contar caché KV.
- GPU recomendadas: la única documentada es la GPU integrada del Ryzen AI Max+ 395; no se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el despliegue documentado usa el backend AMD a través de `--device=amdgpu://`.
- Opciones de despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, seguido de `loom-fetch huggingface:1bit-MONSTER/qwen3.6-27b-mtp-loom:chat --materialize=copy --output=Qwen3.6-27B` y `loom-serve --model=Qwen3.6-27B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`. También se compara con llama.cpp ROCm sobre el mismo GGUF.
- Ajustes relevantes: `completion_spin_ns=4294967295` activa espera activa (consume CPU mientras hay trabajo en la GPU) y es el ajuste usado en las mediciones de rendimiento; `--pool_backing=fixed` reserva el pool de memoria por adelantado.
- En hosts con memlock de 8 MiB, lanzar `loom-serve` mediante `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS loom-serve ...` (sin root; IREE recurre al proactor POSIX) o subir `ulimit -l`.
- Latencia y throughput: 22,61 tok/s de decode con DFlash (11,57 sin drafting), 526-529 tok/s de prefill a ~1k-2k tokens, y 46,7 tok/s agregados en 4 streams sobre UD-Q4_K_XL.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen3.6-27b-mtp-loom` (Q5_K_M) | 27B | No disponible | 22,61 tok/s decode y ~526 tok/s prefill en Ryzen AI Max+ 395 | Apache 2.0 | Hugging Face, 153 descargas |
| `unsloth/Qwen3.6-27B-MTP-GGUF` (base) | 27B | No disponible | Mismo checkpoint; incluye BF16, Q8_0, Q6_K, Q4_K_XL y Q3_K_M | Apache 2.0 | Hugging Face |
| `1bit-MONSTER` versión anterior con UD-Q4_K_XL | 27B | No disponible | 25,7 tok/s decode y 509 tok/s prefill (Loom), 18,1/294,1 (llama.cpp) | Apache 2.0 | Repositorio del paquete |

Alternativas de otros fabricantes con el mismo tamaño o tarea: no disponible en la información proporcionada. La comparación de rendimiento entre Loom y llama.cpp ROCm está en la sección de benchmarks.

## Limitaciones y advertencias

- Es un paquete de despliegue para un runtime concreto (Loom, `hrx-loom==0.3.0`) orientado a AMD; no se documenta ejecución en CUDA, en llama.cpp UPstream ni en Ollama.
- La ficha no proporciona datos de sesgo, alucinación ni cobertura idiomática; no hay evaluación cualitativa publicada.
- El contexto máximo no está declarado; las mediciones solo llegan a 32k tokens y por encima de ese punto el rendimiento de prefill cae (426 tok/s a 32k frente a 529 tok/s a 2k en el paquete actual).
- La comparativa Loom frente a llama.cpp se realizó sobre el cuantizado anterior (UD-Q4_K_XL), no sobre el Q5_K_M de este paquete, y con opciones de decodificación distintas en cada motor (DFlash en Loom frente a sin drafting en llama.cpp); no son directamente extrapolables.
- Las cifras de rendimiento son medias o medianas de una única sesión por métrica (4 streams: mediana de 1), sin barrido de ajuste, lo que limita su significación estadística.
- El cuantizado Q5_K_M pierde un 3,38 % de coincidencia top-1 frente al BF16; para tareas sensibles a la fidelidad numérica convendría evaluar Q6_K o Q8_0.
- Algunos porcentajes de la tabla comparativa superan el 100 % del roofline calculado y el autor los marca con un símbolo sin explicar en el fragmento disponible.
- El uso comercial está permitido por la licencia Apache 2.0, pero debe verificarse la licencia y las condiciones del modelo base `Qwen3.6-27B-MTP` antes de producción.
- En hosts con memlock por defecto de 8 MiB es necesario el workaround con `systemd-run` o subir `ulimit -l`; sin ello el servidor puede no arrancar.
- La frenética actualización del repositorio (última modificación el 28 de diciembre de 2026) sugiere que el empaquetado y las mediciones pueden cambiar; conviene fijar el sha256 del fichero usado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.6-27b-mtp-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3.6-27B-MTP-GGUF
- Loom / hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
