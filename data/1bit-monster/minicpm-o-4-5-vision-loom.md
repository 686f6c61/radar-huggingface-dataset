# 1bit-MONSTER/minicpm-o-4.5-vision-loom

## Resumen

MiniCPM-o-4.5-visión es un paquete de inferencia publicado por 1bit-MONSTER que empaqueta el modelo multimodal MiniCPM-o-4.5 de OpenBMB (distribuido en formato GGUF) para el runtime AMD Loom sobre GPUs integradas Ryzen AI Max+ 395 "Strix Halo". No es un modelo entrenado desde cero: es una compilación específica de la cuantización Q8_0 del checkpoint oficial, con artefactos propietarios del runtime (programas `.loom` y un fichero `model.json`) que permiten ejecutar el modelo sin modificar los pesos originales.

Su relevancia radica en dos puntos. Por un lado, el autor documenta una anomalía en las cuantizaciones K-quant oficiales del modelo base: todas (Q4_K_S a Q6_K) presentan una divergencia KL media de en torno a 0,40 frente a la referencia F16, mientras que el fichero Q8_0 baja a 0,0192-0,026. Para un modelo multimodal de este tamaño, ese dato condiciona qué rung de cuantización elegir si se quiere preservar el comportamiento del modelo original. Por otro lado, el paquete Loom ofrece benchmarks de rendimiento frente a llama.cpp en hardware Strix Halo, con mejoras de entre el 3 % y el 84 % según la fase de inferencia, lo que lo convierte en una opción a evaluar para despliegues locales en ese tipo de equipo.

El paquete tiene licencia Apache 2.0, está orientado a inferencia local en un único dispositivo integrado (gfx1151) y su fecha de actualización es el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM-o-4.5 de OpenBMB; el paquete no la detalla) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks de Loom miden hasta 32 000 tokens de contexto) |
| Tipos de cuantizacion | GGUF: F16 (referencia), Q8_0 (paquete publicado), Q6_K, Q5_K_M, Q4_K_M, Q4_K_S (estos rungs se miden en la model card, no se empaquetan) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con envoltorio Loom: `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no describe la arquitectura del modelo subyacente ni sus datos de entrenamiento; solo identifica el checkpoint base como `OpenBMB/MiniCPM-o-4_5-gguf` y el fichero exacto de referencia: `MiniCPM-o-4_5-F16.gguf` (sha256 `d1e6984531bab1962d8bc73da4b6dffc5c2d9b0da336603943df04100e57c3de`, perplejidad 15,8196 ± 0,82508 sobre wikitext-2-raw). La información de arquitectura interna, composición del dataset, uso de RLHF/DPO o innovaciones técnicas del modelo (atención lineal, decodificación especulativa, modo de pensamiento) no está en la model card y, por tanto, no se puede verificar aquí.

Lo que sí documenta el autor es el proceso de cuantización y la metodología de evaluación: la referencia F16 se puntúa con `llama-perplexity --kl-divergence` (fork propio de llama.cpp en el commit `345dbad3c`, en CPU con `-ngl 0 -t 4`, 16 ventanas × 512 tokens de wikitext-2-raw). Sobre esa referencia se mide la KL media y el porcentaje de coincidencia en el top-1 token. El autor observa que los K-quants oficiales del modelo base daban ~0,40 de KLD sin mejorar al subir de bits, mientras que el Q8_0 llegaba a 0,0192; no se aclara la causa de esa anomalía. El Q8_0 fue verificado en una ejecución de 80 chunks con un 95,87 % ± 0,14 % de coincidencia top-1 (error estándar agrupado por chunks de 0,52 %), lo que le hace superar su umbral del 95 %.

## Capacidades

- Generación de texto y conversación por turnos: la card muestra una petición `/v1/chat/completions` con el rol `user` y texto plano.
- Multimodal de visión: el nombre del paquete y la etiqueta `vision` indican modalidad visual, aunque la model card no detalla qué tareas de visión cubre (OCR, descripción de imagen, etc.).
- Modo de pensamiento opcional: la card menciona un parámetro `enable_thinking` en `chat_template_kwargs`, con valor `false` en el ejemplo; la etiqueta interna que usa el modelo no está documentada en la card.
- Servidor HTTP compatible con OpenAI (`/v1/chat/completions`), con nombre de modelo `openbmb/MiniCPM-o-4_5`.
- Cuantización Q8_0: 8,71 GB de peso en disco, menos de la mitad del F16 (16,38 GB).
- No se documentan en la card capacidades de tool calling, agentes, multilingüismo, audio u otras.

## Casos de uso

- Asistente multimodal local en hardware Strix Halo: el paquete está construido y medido específicamente en Ryzen AI Max+ 395 (gfx1151). Se usaría con `loom-serve --device=amdgpu://` y `--pool_backing=fixed`, ideal para un asistente personal que combine texto e imagen sin depender de la nube.
- Chat conversacional con plantilla de tool use: el servidor expone `/v1/chat/completions` con `chat_template_kwargs`, por lo que se puede integrar detrás de un cliente compatible con la API OpenAI para prototipos y entornos de pruebas.
- Evaluación de cuantizaciones: la tabla de KLD y coincidencia top-1 permite usar el Q8_0 como referencia aproximada al F16 cuando no se quiere cargar los 16,38 GB. Sirve para workflows de eval de prompts en los que el coste de memoria importa.
- Despliegue en servidor de desarrollo con GPU integrada: los benchmarks de prefill (1690-1751 tok/s a ~1,1-2,2k tokens) hacen que el paquete sea viable para razonamiento de contexto medio en una máquina de escritorio con Strix Halo.
- Investigación sobre cuantización multimodal: el paquete documenta un caso raro (K-quants oficiales con KLD plana ~0,40) que puede ser objeto de estudio con la misma instrumentación (`llama-perplexity --kl-divergence`).
- Inferencia offline en máquina sin GPU dedicada: el paquete se ejecutó en CPU para medir KLD (`-ngl 0 -t 4`), lo que confirma que existe un camino de ejecución sin aceleración, útil para servidores sin GPU NVIDIA/AMD dedicada (con latencia mucho mayor).

## Benchmarks y rendimiento

Medido por el autor sobre este paquete Q8_0 (loom-benchmark `perf.py`, AMD Ryzen AI Max+ 395 gfx1151, 2026-12-19, modo greedy sin drafter):

| Métrica | Valor |
|---|---|
| Decode tok/s (300 tokens) | 26,58 |
| Decode tok/s tras prompt de ~2k (256 tokens) | 25,12 |
| Prefill tok/s (~1,1k) | 1690,4 |
| Prefill tok/s (~2,2k) | 1751,7 |

La comparación frente a llama.cpp y frente al roofline se midió sobre el paquete anterior Q4_K_M, no sobre el Q8_0, y no está completamente transcrita en la card:

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 42,4 | 45,0 | +6 % | 48,8 | 92 % |
| Decode tok/s, contexto 2k | 33,9 | 41,0 | +21 % | 45,9 | 89 % |
| Decode tok/s, contexto 32k | 22,4 | 23,1 | +3 % | 24,3 | 95 % |
| Prefill tok/s, documento 1k | 921,7 | 1516,2 | +65 % | 3087,5 | 49 % |
| Prefill tok/s, documento 2k | 837,4 | 1539,6 | +84 % | 3024,6 | 51 % |
| Prefill tok/s, documento 8k | 774 (valor truncado en la card) | no disponible | no disponible | no disponible | no disponible |

Calidad frente a la referencia F16 (`MiniCPM-o-4_5-F16.gguf`, wikitext-2-raw, 16 ventanas × 512 tokens):

| Fichero GGUF | Tamaño | KLD media vs F16 | Coincidencia top-1 |
|---|---|---|---|
| F16 (referencia) | 16,38 GB | 0,0000 | 100,00 % |
| Q8_0 (paquete) | 8,71 GB | 0,0192 (run de 80 chunks) / 0,0255 (ladder de 16) | 95,87 % ± 0,14 % naive; SE agrupada 0,52 % (80 chunks); 95,42 % ± 0,33 % en 16 chunks |
| Q6_K | 6,72 GB | 0,4414 | 85,93 % ± 0,54 % |
| Q5_K_M | 5,85 GB | 0,4202 | 85,32 % ± 0,55 % |
| Q4_K_M | 5,03 GB | 0,3947 | 83,65 % ± 0,58 % |
| Q4_K_S | 4,80 GB | 0,4063 | 81,28 % ± 0,61 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 8,71 GB para el fichero Q8_0 (frente a 16,38 GB del F16). El paquete Loom materializa una copia de los ficheros en el directorio de salida con `--materialize=copy`, por lo que hay que contar con el doble de espacio durante el fetch.
- GPU objetivo: AMD Ryzen AI Max+ 395 (gfx1151, "Strix Halo"). No se documenta ejecución en NVIDIA/CUDA ni en RTX 4090/A100/H100 en la card.
- VRAM: no se indica explícitamente, pero el fichero pesa 8,71 GB y el benchmark de contexto 32k sugiere que el modelo cabe en la memoria compartida del Strix Halo.
- Memoria de sistema: aviso explícito sobre el límite de `memlock` (8 MiB en un host estándar). En ese caso hay que arrancar con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS loom-serve ...` (sin root; IREE cae al proactor POSIX) o subir `ulimit -l`.
- Longitud de contexto máxima: no disponible (medidos hasta 32 000 tokens).
- Instrumentos: `hrx-loom[hf]==0.3.0`, `loom-fetch`, `loom-serve`. Alternativa: llama.cpp (con la advertencia de que los K-quants oficiales tienen KLD anómala).
- Latencia: decodificación a 26,58 tok/s (greedy, 300 tokens) y prefill a 1690-1751 tok/s en el Q8_0 sobre Strix Halo con `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento medido |
|---|---|---|---|---|---|
| `1bit-MONSTER/minicpm-o-4.5-vision-loom` (esta ficha) | no disponible | no disponible (medido hasta 32k) | Apache 2.0 | Loom en Strix Halo; curl compatible OpenAI | 26,58 tok/s decode; 1690-1751 tok/s prefill a 1-2k |
| `OpenBMB/MiniCPM-o-4_5-gguf` (base, sin modificar) | no disponible | no disponible | Apache 2.0 | GGUF para llama.cpp y otros | Q4_K_S a Q6_K con KLD ~0,40 vs F16; Q8_0 0,026 |
| `MiniCPM-o-4_5` (checkpoint oficial de OpenBMB) | no disponible | no disponible | Apache 2.0 | Formatos originales | no disponible |
| Alternativas de la misma clase | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: no hay en la información proporcionada un modelo estricta-mente comparable en tamaño y tarea (multimodal en GGUF para hardware integrado AMD). La principal comparativa interna es la de las cuantizaciones del propio modelo, reflejada en la tabla de benchmarks.

## Limitaciones y advertencias

- No se documenta procedencia exacta del modelo base en la card, ni el tiempo de entrenamiento, datos o innovaciones técnicas; el paquete no sustituye a la model card del modelo original de OpenBMB.
- La anomalía de KLD en K-quants oficiales (~0,40 en todos los niveles) no se ha investigado en detalle; conviene reevaluar antes de asumir buen comportamiento de Q4_K/Q5_K/Q6_K. El umbral "95 % same top-1" se define con chunk-clustered SE 0,52 % sobre 80 chunks, y es una decisión del autor, no un estándar de la industria.
- Los benchmarks de rendimiento frente a llama.cpp y roofline se obtuvieron sobre Q4_K_M, no sobre el Q8_0: la ventaja declarada (+6 % a +84 %) no está revalidada en este paquete. El benchmark Q8_0 solo tiene un modo (greedy, sin drafter). No hay comparativa frente a vLLM, TGI, Ollama o llama.cpp con el modelo en Q8_0.
- Riesgo de alucinación: no está cuantificado en la card (no hay datos de bench de razonamiento). Por el tamaño del modelo y las cifras de calidad (95,87 % de coincidencia top-1), los residuales de cuantización son pequeños pero no nulos.
- Dependencias técnicas: `hrx-loom[hf]==0.3.0`, `--pool_backing=fixed` y `--device=amdgpu://?completion_spin_ns=4294967295` son necesarios para reproducir las mediciones. En hosts con `memlock` de 8 MiB hay que usar el workaround con `systemd-run` o subir `ulimit -l`. El spin-wait consume CPU mientras la GPU trabaja.
- Compatibilidad limitada: orientado a gfx1151 (Strix Halo). No se documenta ejecución en GPU NVIDIA, en GPUs AMD discretas ni en macOS.
- Licencia Apache 2.0: permisiva para uso comercial. Sin embargo, la card no detalla restricciones ni atribución adicionales.
- Idiomas: no se especifican idiomas soportados; no se puede inferir cobertura multilingüe de esta card.
- Fecha de la card: la mayoría de las mediciones son de diciembre de 2026, por lo que pueden quedar obsoletas frente a versiones posteriores de Loom o de llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-o-4.5-vision-loom
- Modelo base GGUF: https://huggingface.co/OpenBMB/MiniCPM-o-4_5-gguf
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- URL alterna para el fichero de referencia en la card: https://huggingface.co/openbmb/MiniCPM-o-4_5-gguf
- Referencia de evaluación (commit): llama.cpp en `345dbad3c` (no es URL directa; aparece como dato en la card)
