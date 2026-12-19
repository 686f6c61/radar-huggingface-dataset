# 1bit-MONSTER/qwen3-vl-8b-instruct-loom

## Resumen

`1bit-MONSTER/qwen3-vl-8b-instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) construido sobre el checkpoint GGUF sin modificar `Qwen3VL-8B-Instruct-Q4_K_M.gguf` del repositorio oficial `Qwen/Qwen3-VL-8B-Instruct-GGUF`. No es un modelo entrenado desde cero ni un fine-tune: es un empaquetado de inferencia optimizado para GPU AMD Ryzen AI Max+ 395 ("Strix Halo") mediante el runtime Loom de ROCm, generado con el flujo de trabajo `loom-skills`.

El modelo subyacente es Qwen3-VL-8B-Instruct, un modelo multimodal de 8.000 millones de parametros de la familia Qwen3-VL que procesa imagen y texto (pipeline `image-text-to-text`). El interes de este paquete concreto es de infraestructura: ofrece un servidor compatible con la API de OpenAI (`/v1/chat/completions`) con mejoras medidas frente a llama.cpp ROCm en la misma maquina y con el mismo GGUF, especialmente en prefill (hasta +84 % en documentos de 2k tokens).

El autor advierte explicitamente de que el paquete incumple su propio umbral de calidad: la cuantizacion Q4_K_M sobre la que se construye obtiene un 90,7 % de coincidencia top-1 frente al F16 de referencia, por debajo del 95 % que exigen. El archivo Q8_0 del mismo repositorio si supera el umbral (97,8 %) y hay una reconstruccion del paquete sobre el pendiente de publicar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-VL; no se detalla en la informacion proporcionada) |
| Parametros totales | 8B (segun el identificador del modelo base, Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se miden rendimientos con contextos de hasta 32k tokens) |
| Tipos de cuantizacion | Q4_K_M (paquete), Q8_0 (recomendada por el autor), F16 (referencia), Q3_K_M (vecino inferior) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (empaquetado como paquete Loom con `model.json` y programas `.loom`) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Lo unico documentado es el pipeline multimodal `image-text-to-text` y el hecho de que el paquete envuelve el GGUF sin modificar `Qwen3VL-8B-Instruct-Q4_K_M.gguf` (5,03 GB) del repositorio `Qwen/Qwen3-VL-8B-Instruct-GGUF`, revision `f982a075`.

La innovacion tecnica relevante esta en la capa de inferencia, no en el modelo: Loom ejecuta el GGUF sobre GPU AMD con espera activa de finalizacion (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`), y expone un servidor compatible con OpenAI. El autor publica una medicion de divergencia KL frente al F16 de referencia usando `llama-perplexity --kl-divergence` de su fork de llama.cpp (`345dbad3c`), en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de `wikitext-2-raw`. No se indica decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter para este modelo exacto.

## Capacidades

- Generacion de texto y procesamiento de imagen y texto (pipeline `image-text-to-text`), integrando ambos en una conversacion.
- Servidor compatible con la API de OpenAI: endpoint `/v1/chat/completions` con mensajes de rol `user`.
- Concurrencia: el paquete soporta al menos 4 peticiones en paralelo con agregacion de throughput (medido en las pruebas de rendimiento).
- Contextos largos: se han medido prefill con documentos de 1k, 2k, 8k, 16k y 32k tokens, y decodificacion tras un contexto de ~32k tokens.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking ni audio.

## Casos de uso

- Servidor local multimodal en hardware AMD Strix Halo: el paquete esta pensado para ejecutar Qwen3-VL-8B-Instruct sobre una APU Ryzen AI Max+ 395 con el runtime Loom, ofreciendo la API de OpenAI en `127.0.0.1:8080` para aplicaciones existentes sin cambios de cliente.
- Procesamiento de documentos largos con imagen: las mediciones de prefill con documentos de 8k a 32k tokens (1268,5 y 811,0 tok/s respectivamente) lo hacen adecuado para tareas donde se ingiere un documento extenso antes de responder, como extraccion de informacion de PDFs escaneados o informes con tablas.
- Asistencia sobre capturas y diagramas: al aceptar imagen y texto en el mismo mensaje, sirve para describir capturas de pantalla, leer diagramas de arquitectura o transcribir interfaces en un flujo de desarrollo local.
- Atencion al cliente o chat multi-turno en local: el modelo mantiene conversaciones con contexto de hasta 32k tokens medidos, lo que permite historiales largos sin salir del equipo del usuario.
- Evaluacion comparativa de motores de inferencia: el paquete incluye una metodologia reproducible (mismo GGUF, misma maquina, mismos prompts) para comparar Loom frente a llama.cpp ROCm, util para equipos que deciden su stack de despliegue.
- Despliegue sin root en hosts con memlock limitado: la documentacion indica el arranque con `systemd-run --user` y `SystemCallFilter=~io_uring_setup` para entornos donde no se puede elevar `ulimit -l`, lo que facilita su uso en estaciones de trabajo compartidas.

## Benchmarks y rendimiento

Calidad de cuantizacion frente al F16 de referencia (`Qwen3VL-8B-Instruct-F16.gguf`, sha256 `2715c1a0…`, PPL 9,7721 ± 0,43202; 16 ventanas x 512 tokens de `wikitext-2-raw`, CPU, `llama-perplexity --kl-divergence`, fork `345dbad3c`):

| Archivo | Tamano | KLD medio vs F16 | Coincidencia top-1 |
|---|---|---|---|
| `Qwen3VL-8B-Instruct-F16.gguf` (referencia) | 16,39 GB | 0,0000 | 100,00 % |
| `Qwen3VL-8B-Instruct-Q8_0.gguf` | 8,71 GB | 0,0031 | 97,84 ± 0,23 % |
| `Qwen3VL-8B-Instruct-Q4_K_M.gguf` (paquete de esta tarjeta) | 5,03 GB | 0,0377 | 90,73 ± 0,45 % |
| `Qwen3VL-8B-Instruct-local-Q3_K_M.gguf` | 4,12 GB | 0,1223 | 84,41 ± 0,57 % |

Rendimiento de inferencia, Loom frente a llama.cpp ROCm (mismo GGUF, misma maquina y sesion, mismos prompts; mediana de 1 sesion, 4 streams: mediana de 1):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 42,5 | 44,6 | +5 % | 48,8 | 91 % |
| Decode tok/s, contexto 2k | 33,7 | 40,6 | +20 % | 45,9 | 88 % |
| Decode tok/s, contexto 32k | 22,3 | 22,9 | +3 % | 24,3 | 94 % |
| Prefill tok/s, documento 1k | 1048,8 | 1475,4 | +41 % | 3087,5 | 48 % |
| Prefill tok/s, documento 2k | 837,9 | 1540,5 | +84 % | 3024,6 | 51 % |
| Prefill tok/s, documento 8k | 721,8 | 1268,5 | +76 % | 2695,2 | 47 % |
| Prefill tok/s, documento 16k | 596,7 | 1061,8 | +78 % | 2353,6 | 45 % |
| Prefill tok/s, documento 32k | 471,5 | 811,0 | +72 % | 1877,5 | 43 % |
| 4 streams, decode agregado tok/s | 131,6 | 169,6 | +29 % | 189,7 | 89 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (APU con memoria unificada); el paquete se sirve con `--device=amdgpu://` bajo ROCm.
- Memoria: el GGUF Q4_K_M ocupa 5,03 GB en disco; la referencia F16 ocupa 16,39 GB y la Q8_0 recomendada 8,71 GB. El paquete usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- No se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con GPU de consumo convencionales; el flujo esta atado a `amdgpu://` y a Loom.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; el autor compara contra llama.cpp ROCm como alternativa. No se mencionan vLLM, Ollama ni TGI.
- En hosts con memlock de 8 MiB, arrancar con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS loom-serve ...` o elevar `ulimit -l`.
- Throughput y latencia estimados: 44,6 tok/s de decode en prompt corto, 40,6 tok/s a 2k de contexto, 22,9 tok/s a 32k, y 169,6 tok/s agregados con 4 streams (cifras medidas en el hardware objetivo).

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen3-vl-8b-instruct-loom` (Q4_K_M) | 8B | no disponible (medido hasta 32k) | 90,73 % top-1 vs F16; 44,6 tok/s decode | apache-2.0 | Hugging Face, 161 descargas |
| `Qwen/Qwen3-VL-8B-Instruct-GGUF` (Q8_0) | 8B | no disponible | 97,84 % top-1 vs F16; 8,71 GB | apache-2.0 | Hugging Face (repositorio oficial) |
| `Qwen/Qwen3-VL-8B-Instruct-GGUF` (F16) | 8B | no disponible | Referencia (100 %); 16,39 GB | apache-2.0 | Hugging Face (repositorio oficial) |
| llama.cpp ROCm sobre el mismo Q4_K_M | 8B | no disponible | 42,5 tok/s decode, 1540,5 tok/s prefill a 2k | MIT (llama.cpp) | Build ROCm |

La comparativa relevante es entre cuantizaciones del mismo modelo y entre motores de inferencia. El paquete Loom no cambia los pesos, solo el runtime; la diferencia de calidad entre Q4_K_M y Q8_0 (90,73 % frente a 97,84 % de coincidencia top-1) es mayor que cualquier diferencia de rendimiento medida entre motores.

## Limitaciones y advertencias

- El propio autor marca el paquete como "below our quality bar": la cuantizacion Q4_K_M vinculada obtiene 90,7 % de coincidencia top-1 frente al F16, por debajo del umbral del 95 %. Para uso con requisitos de calidad recomienda `Qwen3VL-8B-Instruct-Q8_0.gguf` (97,8 %) o el GGUF a precision completa.
- Hay una reconstruccion del paquete sobre Q8_0 en cola (issue #3723); la tarjeta cambiara cuando se publique, por lo que el contenido actual es transitorio.
- El paquete esta atado a hardware AMD Strix Halo y al runtime Loom (`amdgpu://`); no hay evidencia en la informacion disponible de que funcione en otras GPU.
- El rendimiento publicado es la mediana de una sola sesion y sin barrido de ajuste en ninguno de los dos motores; las cifras de llama.cpp corresponden a un build ROCm no registrado.
- No hay decodificacion especulativa disponible para este modelo exacto (sin cabecera MTP en el GGUF ni drafter).
- La licencia apache-2.0 del paquete cubre el empaquetado; el modelo base Qwen3-VL-8B-Instruct se distribuye bajo la misma licencia segun los metadatos, pero no se detallan restricciones adicionales de uso comercial en la informacion disponible.
- No se dispone de datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de seguridad en la informacion proporcionada.
- La ejecucion con `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU; en equipos compartidos puede ser un inconveniente.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3-vl-8b-instruct-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Issue de reconstruccion sobre Q8_0: #3723 (referenciado en la model card)
