# 1bit-MONSTER/minicpm-v-4.5-loom

## Resumen

MiniCPM-V-4.5-loom es un paquete de despliegue en formato Loom (`.loom`) generado por 1bit-MONSTER a partir del checkpoint GGUF oficial `OpenBMB/MiniCPM-V-4_5-gguf`, en su variante `MiniCPM-V-4_5-Q8_0.gguf`. No es un modelo nuevo ni un reentrenamiento: es una redistribución del GGUF sin modificar, empaquetado con los programas y la tarjeta `model.json` que necesita el runtime Loom para ejecutarse sobre GPUs AMD (en concreto, Ryzen AI Max+ 395 "Strix Halo", gfx1151).

El paquete está pensado para servir el modelo multimodal MiniCPM-V 4.5 con `loom-serve` mediante una API compatible con OpenAI (`/v1/chat/completions`). El autor documenta una escalera de cuantizaciones medida con `llama-perplexity --kl-divergence` frente al F16 de referencia, y elige Q8_0 (8,71 GB) por ser la cuantización más pequeña que supera su umbral de 95 % de coincidencia en el top-1 token (97,67 ± 0,24 %).

Su relevancia es práctica: permite ejecutar MiniCPM-V 4.5 en hardware AMD de consumo o integrado con un rendimiento medido frente a llama.cpp ROCm (hasta +82 % en prefill a 16k y +21 % en decodificación a 2k de contexto, según las cifras del propio autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (heredada del modelo base OpenBMB/MiniCPM-V-4_5) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las mediciones del paquete llegan hasta 32k tokens de contexto) |
| Tipos de cuantizacion | Q8_0 (paquete principal, 8,71 GB); en la escalera medida: F16 (16,38 GB), Q6_K (6,72 GB), Q5_K_M (5,85 GB), Q4_K_M (5,03 GB), Q3_K_M local (4,12 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`MiniCPM-V-4_5-Q8_0.gguf`), empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

Este repositorio no aporta información sobre la arquitectura ni el entrenamiento del modelo subyacente: es un paquete de despliegue que envuelve el checkpoint GGUF `MiniCPM-V-4_5-Q8_0.gguf` de OpenBMB sin modificarlo. Los detalles de arquitectura, datos de entrenamiento y fases de alineación deben consultarse en la model card del modelo base `OpenBMB/MiniCPM-V-4_5-gguf`.

Lo específico de este paquete es la metodología de selección de cuantización. El autor generó una escalera de cuantizaciones partiendo del F16 de referencia (`MiniCPM-V-4_5-F16.gguf`, sha256 `c39be9a5…`, PPL 8,4371 ± 0,33234) y midió la divergencia KL y la coincidencia en el top-1 token con `llama-perplexity --kl-divergence` de su fork de llama.cpp en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw. Los resultados: Q8_0 obtiene KLD 0,0015 y 97,67 ± 0,24 % de coincidencia top-1; Q6_K baja a 93,55 ± 0,39 %, Q5_K_M a 92,45 ± 0,41 %, Q4_K_M a 90,07 ± 0,47 % y Q3_K_M local (sin imatrix) a 82,92 ± 0,59 %. Con el criterio de superar el 95 % de coincidencia, Q8_0 es la cuantización más pequeña aceptada.

El paquete se generó en un AMD Ryzen AI Max+ 395 con el flujo de trabajo `loom-skills`, y el runtime Loom (hrx-loom 0.3.0) soporta la opción de decodificación especulativa en su configuración, aunque en las mediciones publicadas no se usó drafter (no hay bloque draft en `llm_config.json`, sin cabeza MTP en el GGUF).

## Capacidades

- Capacidades heredadas del modelo base MiniCPM-V 4.5 (visión y lenguaje), no detalladas en la información proporcionada.
- Modo de razonamiento opcional controlado por `chat_template_kwargs.enable_thinking`; en los ejemplos del paquete se envía `false` para desactivarlo.
- Servicio de chat mediante API compatible con OpenAI (`POST /v1/chat/completions`), con campo `model` configurable (`openbmb/MiniCPM-V-4_5`).
- Ejecución en GPU AMD mediante `loom-serve` con `--device=amdgpu://`, con espera activa configurable (`completion_spin_ns`) y pool de memoria fijo (`--pool_backing=fixed`).
- Soporte de contexto largo en las pruebas del paquete (hasta 32k tokens de documento en prefill).
- Soporte multilingüe: no disponible.
- Tool calling, function calling y comportamiento agente: no disponible en la información proporcionada.

## Casos de uso

- Servicio local de chat multimodal en equipos AMD Strix Halo: desplegar `loom-serve` con el paquete Q8_0 y exponer `/v1/chat/completions` para aplicaciones cliente compatibles con OpenAI, aprovechando la API estándar sin adaptar el código.
- Procesamiento de documentos largos en local: las mediciones del paquete cubren prefill de documentos de 1k a 32k tokens (802,2 tok/s a 32k con Loom frente a 473,9 tok/s de llama.cpp), lo que permite resumir o consultar documentos extensos en una máquina de escritorio.
- Atención a usuarios con razonamiento desactivable: el paquete permite alternar `enable_thinking` por petición, de modo que se usa el modo de razonamiento solo cuando la tarea lo requiere y se reduce latencia en consultas simples.
- Prototipado y evaluación de cuantizaciones: la escalera medida (F16 a Q3_K_M con KLD y coincidencia top-1) sirve como referencia reproducible para decidir qué cuantización usar según la tolerancia a la pérdida de calidad de cada aplicación.
- Inferencia multi-stream en un mismo servidor: las pruebas a 4 streams (168,2 tok/s agregados con Loom frente a 131,9 tok/s de llama.cpp) indican que el paquete puede atender varias conversaciones concurrentes en una sola GPU integrada.
- Despliegue sin privilegios de root: el paquete documenta arranque con `systemd-run --user` y `SystemCallFilter=~io_uring_setup` para hosts con memlock de 8 MiB, útil en entornos gestionados donde no se puede subir `ulimit -l`.

## Benchmarks y rendimiento

El autor publica dos conjuntos de mediciones. El primero, sobre el paquete Q8_0 actual (2026-12-18, loom-benchmark `perf.py`, AMD Ryzen AI Max+ 395, gfx1151):

| Metrica | Valor |
|---|---|
| Decodificacion tok/s (300 tokens, greedy, sin drafter) | 24,77 |
| Decodificacion tok/s tras prompt de ~2k (256 tokens) | 24,45 |
| Prefill tok/s (~1,1k) | 1615,6 |
| Prefill tok/s (~2,2k) | 1690,5 |

El segundo conjunto corresponde al paquete anterior Q4_K_M (no re-medido en Q8_0) y compara Loom frente a llama.cpp ROCm:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 42,5 | 45,0 | +6 % | 48,8 | 92 % |
| Decode tok/s, contexto 2k | 33,8 | 41,0 | +21 % | 45,9 | 89 % |
| Decode tok/s, contexto 32k | 22,4 | 23,1 | +3 % | 24,3 | 95 % |
| Prefill tok/s, documento 1k | 885,9 | 1498,0 | +69 % | 3087,5 | 49 % |
| Prefill tok/s, documento 2k | 918,1 | 1578,1 | +72 % | 3024,6 | 52 % |
| Prefill tok/s, documento 8k | 764,1 | 1266,6 | +66 % | 2695,2 | 47 % |
| Prefill tok/s, documento 16k | 591,2 | 1075,3 | +82 % | 2353,6 | 46 % |
| Prefill tok/s, documento 32k | 473,9 | 802,2 | +69 % | 1877,5 | 43 % |
| 4 streams, decode agregado tok/s | 131,9 | 168,2 | +28 % | 189,7 | 89 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Metodología declarada: mismo GGUF, misma máquina y sesión, mismos prompts; Loom con espera activa; valores como mediana de 1 sesión (4 streams también mediana de 1); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajustes en ninguno de los dos motores. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 8,71 GB; el F16 de referencia 16,38 GB. La memoria total necesaria depende del contexto y del pool de Loom (`--pool_backing=fixed` reserva el pool por adelantado).
- Hardware medido: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No hay datos de rendimiento en otras GPU.
- GPU consumer: no disponible; el paquete está orientado a AMD con el runtime Loom, no se documenta compatibilidad con NVIDIA ni con GPU de escritorio discretas.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, `pipx install "hrx-loom[hf]==0.3.0"`), con descarga mediante `loom-fetch huggingface:1bit-MONSTER/minicpm-v-4.5-loom:chat --materialize=copy`. El GGUF subyacente puede usarse con llama.cpp, que es el motor de referencia en las comparativas.
- Latencia y throughput: 24,77 tok/s de decodificación y 1615,6 tok/s de prefill (~1,1k) con Q8_0 en Loom; en Q4_K_M, Loom alcanza 45,0 tok/s de decode con prompt corto y 168,2 tok/s agregados con 4 streams.
- Arranque en hosts con memlock de 8 MiB: `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS loom-serve ...`, o subir `ulimit -l`.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|
| `1bit-MONSTER/minicpm-v-4.5-loom` (este) | Paquete Loom + GGUF Q8_0 | 8,71 GB | Apache 2.0 | Runtime Loom sobre AMD; 97,67 % top-1 vs F16 |
| `1bit-MONSTER` paquete Q4_K_M (anterior) | Paquete Loom + GGUF Q4_K_M | 5,03 GB | Apache 2.0 | 90,07 % top-1 vs F16, por debajo del umbral del autor |
| `OpenBMB/MiniCPM-V-4_5-gguf` (base) | GGUF (F16 y otras cuantizaciones) | 16,38 GB (F16) | Apache 2.0 | Checkpoint oficial de referencia; sin empaquetado Loom |
| `OpenBMB/MiniCPM-V-4_5-Q8_0.gguf` (pesos usados) | GGUF Q8_0 | 8,71 GB | Apache 2.0 | Mismos pesos que este paquete, sin los programas `.loom` |

No se dispone de datos de parámetros, contexto ni benchmarks de calidad para establecer comparaciones adicionales con otros modelos multimodales.

## Limitaciones y advertencias

- No es un modelo propio: cualquier limitación del modelo base MiniCPM-V 4.5 (sesgos, alucinación, cobertura de idiomas) aplica íntegramente, y aquí no se documenta ninguna.
- La licencia Apache 2.0 del paquete cubre el empaquetado; conviene verificar la licencia y condiciones del checkpoint base OpenBMB/MiniCPM-V-4_5-gguf antes de uso comercial.
- Las mediciones de rendimiento comparativas con llama.cpp se hicieron sobre el paquete Q4_K_M anterior, no sobre el Q8_0 actual; además son mediana de 1 sesión y sin barrido de ajustes, por lo que la varianza no está caracterizada.
- La build de llama.cpp ROCm usada como referencia no está registrada en la metodología.
- El rendimiento solo está medido en un AMD Ryzen AI Max+ 395 (gfx1151); no hay datos en otras GPU ni en CPU.
- Sin drafter disponible para este modelo exacto: la decodificación especulativa figura como n/a en las mediciones.
- El arranque en hosts con memlock bajo requiere workarounds (`systemd-run` con filtro de syscalls o subir `ulimit -l`).
- El paquete tiene 167 descargas y 0 likes en el momento de la consulta; es un artefacto de comunidad sin validación externa publicada.
- Los datos de arquitectura, parámetros, contexto e idiomas no están en la información proporcionada; no deben asumirse.

## Enlaces

- Repositorio del paquete: https://huggingface.co/1bit-MONSTER/minicpm-v-4.5-loom
- Modelo base GGUF: https://huggingface.co/OpenBMB/MiniCPM-V-4_5-gguf
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
