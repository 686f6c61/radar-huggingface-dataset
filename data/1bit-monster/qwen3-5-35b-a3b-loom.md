# 1bit-MONSTER/qwen3.5-35b-a3b-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` programs y un `model.json`) para el checkpoint GGUF cuantizado `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf` del modelo Qwen3.5-35B-A3B publicado por unsloth. El autor, 1bit-MONSTER, empaqueta el GGUF sin modificar junto con la configuración necesaria para servirlo con `loom-serve` en hardware AMD Ryzen AI Max+ 395 ("Strix Halo", GPU Radeon 8060S), generado mediante el flujo `loom-skills`.

El interés del paquete está en la selección de la cuantización y en las mediciones de rendimiento frente a llama.cpp ROCm. El autor establece una regla de compromiso: la cuantización más pequeña que supera el 95 % de coincidencia en el token top-1 respecto al BF16 de referencia, con al menos un error estándar de margen. El archivo elegido, UD-Q4_K_XL (22,24 GB), alcanza 95,91 ± 0,31 % de top-1 con una divergencia KL media de 0,0097, frente al 92,87 % de Q3_K_M (16,36 GB), que queda por debajo del umbral.

Es relevante porque documenta con mediciones reproducibles el rendimiento de un modelo MoE de 35B parámetros totales en un equipo de consumo con memoria unificada, incluyendo decodificación especulativa (DFlash, profundidad 3) y datos de prefill hasta 32k tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (el nombre del modelo, A3B, indica un MoE con aproximadamente 3B parametros activos) |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | aproximadamente 3B (inferido del sufijo A3B; no confirmado en la informacion) |
| Longitud de contexto | no disponible de forma explicita; las mediciones cubren hasta 32k tokens de contexto |
| Tipos de cuantizacion | BF16 (referencia, 69,38 GB en 2 shards), Q8_0 (36,90 GB), Q6_K (28,85 GB), Q5_K_M (26,25 GB), UD-Q4_K_XL (22,24 GB, incluida en el paquete), Q3_K_M (16,36 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (paquete Loom con programas `.loom` y `model.json` sobre el GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones de atencion. El identificador Qwen3.5-35B-A3B y las etiquetas del paquete indican un modelo de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos, pero esto no se detalla en la model card.

Lo que si documenta la model card es el proceso de cuantizacion y su evaluacion. El autor mide la divergencia KL media frente al BF16 de referencia usando `llama-perplexity --kl-divergence` de un fork propio de llama.cpp, en CPU (`-ngl 0 -t 4`), con 16 ventanas de 512 tokens de wikitext-2-raw. La referencia BF16 tiene una perplejidad de 7,0099 ± 0,27014. Los resultados por cuantizacion son: Q8_0 con KLD 0,0043 y 97,38 ± 0,25 % de top-1; Q5_K_M con 0,0063 y 96,86 ± 0,27 %; Q6_K con 0,0068 y 96,64 ± 0,28 %; UD-Q4_K_XL con 0,0097 y 95,91 ± 0,31 %; y Q3_K_M con 0,0337 y 92,87 ± 0,40 %. La regla de seleccion descarta Q3_K_M y elige UD-Q4_K_XL como el punto de equilibrio.

## Capacidades

- Generacion de texto conversacional mediante una API compatible con OpenAI (`/v1/chat/completions`), con el nombre de modelo `Qwen/Qwen3.5-35B-A3B`.
- Modo de razonamiento opcional: la peticion de ejemplo desactiva el thinking con `chat_template_kwargs: {"enable_thinking": false}`, lo que implica que el modelo soporta un modo de pensamiento activable.
- Decodificacion especulativa con DFlash, con profundidad de borrador 3 configurada en el preset del paquete.
- Servicio multistream: el paquete y las mediciones cubren 4 peticiones en paralelo con decodificacion agregada.
- Procesamiento de prompts largos: hay mediciones de prefill para documentos de 1k, 2k, 8k, 16k y 32k tokens.
- No hay informacion sobre tool calling, capacidades de agente, vision, audio ni multilingueismo en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en un equipo Strix Halo: el paquete se instala con `pipx install "hrx-loom[hf]==0.3.0"`, se descarga con `loom-fetch` y se sirve con `loom-serve` en la GPU Radeon 8060S, ofreciendo una API compatible con OpenAI en `127.0.0.1:8080`. Es adecuado porque el preset ya incluye la configuracion medida (espera activa de completions y pool de memoria fijo).
- Asistente conversacional con contexto largo: con 74,0 tok/s de decodificacion tras un contexto de 2k tokens y 42,8 tok/s tras 32k, el modelo puede mantener conversaciones multi-turno con historiales extensos en un solo equipo de consumo.
- Procesamiento de documentos largos: el prefill alcanza 2.082,1 tok/s en documentos de 32k tokens (frente a 968,4 tok/s de llama.cpp ROCm), lo que permite resumir o analizar documentos de decenas de miles de tokens con latencias de decenas de segundos.
- Servicio multiusuario ligero: con 4 streams en paralelo se obtienen 167,2 tok/s agregados (frente a 135,4 tok/s de llama.cpp), suficiente para un pequeno grupo de usuarios concurrentes en un unico nodo.
- Evaluacion comparativa de motores de inferencia: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm con el mismo GGUF, las mismas peticiones y la misma maquina, con metodologia documentada.
- Despliegue en entornos sin root: la model card documenta el arranque con `systemd-run --user` y `SystemCallFilter=~io_uring_setup` para hosts con memlock de 8 MiB, lo que facilita el despliegue en maquinas gestionadas sin privilegios.
- Seleccion de cuantizacion para produccion: los datos de KLD y top-1 por cuantizacion permiten elegir el tamano de archivo segun la memoria disponible (de 16,36 GB a 69,38 GB) con una medida objetiva de la perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye mediciones de calidad de cuantizacion y de rendimiento de inferencia.

Calidad de cuantizacion frente al BF16 de referencia (wikitext-2-raw, 16 ventanas de 512 tokens):

| Archivo | Tamano | KLD media vs BF16 | Top-1 identico |
|---|---|---|---|
| BF16 (referencia) | 69,38 GB (2 shards) | 0,0000 | 100,00 % |
| Q8_0 | 36,90 GB | 0,0043 | 97,38 ± 0,25 % |
| Q5_K_M | 26,25 GB | 0,0063 | 96,86 ± 0,27 % |
| Q6_K | 28,85 GB | 0,0068 | 96,64 ± 0,28 % |
| UD-Q4_K_XL (paquete) | 22,24 GB | 0,0097 | 95,91 ± 0,31 % |
| Q3_K_M | 16,36 GB | 0,0337 | 92,87 ± 0,40 % |

Rendimiento de inferencia, Loom frente a llama.cpp ROCm (AMD Ryzen AI Max+ 395 con Radeon 8060S, mismo GGUF y mismas peticiones):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 58,6 | 85,5 | +46 % | 83,3 | 103 % |
| Decode tok/s, contexto 2k | 48,7 | 74,0 | +52 % | 82,1 | 90 % |
| Decode tok/s, contexto 32k | 44,0 | 42,8 | -3 % | 67,2 | 64 % |
| Prefill tok/s, documento 1k | 1359,2 | 2269,4 | +67 % | 8835,7 | 26 % |
| Prefill tok/s, documento 2k | 1324,7 | 2465,2 | +86 % | 8692,1 | 28 % |
| Prefill tok/s, documento 8k | 1322,8 | 2632,4 | +99 % | 7919,6 | 33 % |
| Prefill tok/s, documento 16k | 1154,0 | 2430,7 | +111 % | 7080,6 | 34 % |
| Prefill tok/s, documento 32k | 968,4 | 2082,1 | +115 % | 5842,6 | 36 % |
| 4 streams, decode agregado tok/s | 135,4 | 167,2 | +23 % | 330,9 | 51 % |

Notas metodologicas relevantes: las filas de un solo stream usan DFlash con profundidad 3 en Loom y sin drafting en llama.cpp, por lo que la comparacion no es equivalente en ese aspecto; la fila de 4 streams usa ambos motores sin drafting. Los valores son la mediana de 1 sesion. La maquina tenia una carga media de 4,61 al inicio y 9,4 al final de la sesion, sobre 32 nucleos. Los argumentos del servidor llama.cpp ROCm no se registraron y la build de llama.cpp no se documento.

## Requisitos de hardware

- Memoria para el paquete UD-Q4_K_XL: 22,24 GB de pesos; el preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado, por lo que hay que prever memoria adicional para el pool y el contexto.
- Hardware medido: AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada), sistema Puppy 26.04. El paquete esta orientado a `--device=amdgpu://`.
- GPU consumer: el modelo cuantizado a Q4_K_XL no cabe en GPUs consumer con VRAM dedicada de 24 GB o menos de forma holgada; el escenario previsto es memoria unificada tipo Strix Halo. No hay datos para A100, H100 ni RTX 4090 en la informacion proporcionada.
- Opciones de despliegue: `loom-serve` con `hrx-loom[hf]==0.3.0` (flujo documentado); llama.cpp ROCm se usa como referencia comparativa con el mismo GGUF. No hay informacion sobre vLLM, Ollama o TGI para este paquete.
- Arranque en hosts con memlock de 8 MiB: `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS loom-serve ...` (IREE cae a su proactor POSIX), o elevar `ulimit -l`.
- Ajuste de rendimiento: `completion_spin_ns=4294967295` activa la espera activa de completions en GPU (consume CPU mientras hay trabajo en vuelo); las mediciones de la card usan ese ajuste.
- Latencia y throughput medidos: 85,5 tok/s de decode en prompt corto, 74,0 tok/s con contexto de 2k, 42,8 tok/s con contexto de 32k; prefill de 2.082,1 a 2.632,4 tok/s segun longitud; 167,2 tok/s agregados con 4 streams.

## Comparativa con modelos similares

No hay informacion sobre modelos comparables en la informacion proporcionada. La unica comparacion disponible es entre motores de inferencia (Loom frente a llama.cpp ROCm) usando el mismo modelo, que se recoge en la seccion de benchmarks. Tampoco hay datos de otros modelos MoE de tamano similar (por ejemplo, variantes de Qwen con activacion de 3B) en la informacion suministrada.

## Limitaciones y advertencias

- El paquete no modifica el modelo: cualquier limitacion del Qwen3.5-35B-A3B original (sesgos, alucinacion, idiomas) se hereda sin cambios, y la model card no las documenta.
- La cuantizacion UD-Q4_K_XL introduce una divergencia medible: 95,91 ± 0,31 % de top-1 identico y KLD 0,0097 frente al BF16. Para tareas sensibles a la precision puede ser preferible Q5_K_M, Q6_K o Q8_0.
- Las mediciones de rendimiento son la mediana de una unica sesion, con carga variable de la maquina (media de 4,61 a 9,4 sobre 32 nucleos), por lo que la variabilidad puede ser apreciable.
- La comparacion con llama.cpp no es equivalente en las filas de un solo stream: Loom usa DFlash con profundidad 3 y llama.cpp no usa drafting. Ademas, no se registraron los argumentos del servidor llama.cpp ni la build ROCm.
- En contexto de 32k, Loom rinde un 3 % por debajo de llama.cpp en decode (42,8 frente a 44,0 tok/s), dentro del margen de ruido de ±3 % que el autor considera empate.
- El despliegue depende de un flujo especifico (`hrx-loom`, `loom-fetch`, `loom-serve`) y de un dispositivo `amdgpu://`; no hay informacion sobre portabilidad a otras GPU o a CPU.
- En hosts con memlock de 8 MiB es necesario un arranque especial o elevar `ulimit -l`; sin ello el servicio puede fallar.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras la GPU trabaja; en equipos compartidos puede ser un inconveniente.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al paquete; el modelo base es de unsloth/Qwen y su licencia debe verificarse en el repositorio de origen.
- El repositorio tiene 125 descargas y 0 likes en el momento de la consulta; no hay pipeline declarado ni idiomas documentados.

## Enlaces

- Repositorio del paquete: https://huggingface.co/1bit-MONSTER/qwen3.5-35b-a3b-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-35B-A3B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
