# 1bit-MONSTER/qwen3-vl-4b-instruct-loom

## Resumen

`1bit-MONSTER/qwen3-vl-4b-instruct-loom` es un empaquetado en formato Loom (programas `.loom` y tarjeta `model.json`) del checkpoint GGUF `Qwen3VL-4B-Instruct-Q8_0.gguf`, derivado de `Qwen/Qwen3-VL-4B-Instruct-GGUF`. El modelo subyacente es un modelo multimodal de vision-lenguaje de 4.000 millones de parametros de la familia Qwen3-VL, orientado a tareas image-text-to-text. El autor del empaquetado es `1bit-MONSTER`, y el paquete se ha generado con el flujo de trabajo `loom-skills` sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (GPU Radeon 8060S).

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de una distribucion optimizada para el runtime Loom sobre hardware AMD integrado. La tarjeta documenta de forma medible el efecto de la cuantizacion: frente a la referencia F16 (8,05 GB), la cuantizacion Q8_0 (4,28 GB) alcanza un 98,38 % de coincidencia en el token top-1 y una divergencia KL media de 0,0018, superando el umbral del 95 % fijado por el autor, mientras que Q4_K_M (2,50 GB) queda por debajo con un 91,20 %. El paquete incluye ademas mediciones comparativas de rendimiento frente a llama.cpp ROCm en la misma maquina.

La licencia declarada es Apache 2.0 y el pipeline es `image-text-to-text`. El contexto, los idiomas soportados y los parametros activos no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-VL, multimodal vision-lenguaje) |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se miden escenarios de hasta 32k tokens en los benchmarks de rendimiento) |
| Tipos de cuantizacion | Q8_0 (paquete principal, 4,28 GB); se comparan F16, Q4_K_M y Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3-VL-4B-Instruct ni su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion y validacion realizado por el autor del empaquetado: se parte del checkpoint F16 de referencia (`Qwen3VL-4B-Instruct-F16.gguf`, sha256 `4a6fb1ed...`, perplejidad 12,7328 ± 0,61283) y se evaluan distintas cuantizaciones con `llama-perplexity --kl-divergence` de un fork de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de `wikitext-2-raw`.

La regla de seleccion aplicada es "la cuantizacion medida mas pequena que supere el 95 % de coincidencia top-1". Con esa regla, Q8_0 (98,38 ± 0,20 %) es la elegida y Q4_K_M (91,20 ± 0,44 %) queda descartada. Tambien se midio una cuantizacion Q3_K_M generada localmente sin imatrix (2,07 GB, 83,09 ± 0,59 % de coincidencia, KLD 0,1609), que queda muy por debajo del umbral. No se menciona ninguna innovacion de arquitectura propia; el paquete no modifica el checkpoint GGUF.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Procesamiento de imagenes junto con texto, segun el pipeline y los tags `vision` e `image-text-to-text`.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Ejecucion en GPU AMD mediante el runtime Loom (dispositivo `amdgpu://`) con espera activa de finalizacion (`completion_spin_ns`).
- Soporte de multiples flujos concurrentes: se miden 4 streams en paralelo con un rendimiento agregado de 276,7 tok/s en Loom.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo de razonamiento extendido, audio ni multilingueismo especifico.

## Casos de uso

- Descripcion y etiquetado de imagenes en local: el modelo acepta pares imagen-texto y puede generar descripciones o etiquetas; al ejecutarse sobre una GPU integrada AMD (Radeon 8060S) con 4,28 GB de pesos, es adecuado para flujos de vision por computador en equipos sin GPU dedicada de gran VRAM.
- Asistente multimodal en estacion de trabajo con Strix Halo: el paquete incluye preset de Loom y servidor compatible con OpenAI, por lo que se puede desplegar un endpoint local de chat con imagenes sin depender de servicios en la nube.
- Procesamiento de documentos largos con imagenes: los benchmarks de prefill cubren prompts de hasta 32k tokens (1.084,3 tok/s en Loom a 32k), lo que permite analizar documentos extensos con contenido visual en una sola pasada.
- Servicio de inferencia multiusuario ligero: con 4 streams concurrentes y 276,7 tok/s agregados en Loom, es viable para un pequeno equipo interno que consulte el modelo en paralelo.
- Evaluacion comparativa de runtimes: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm en el mismo hardware y con el mismo GGUF, gracias a la metodologia documentada.
- Prototipado de aplicaciones vision-lenguaje: al ser un modelo de 4B en Q8_0 con licencia Apache 2.0, se puede integrar en prototipos comerciales sin restricciones de licencia y con requisitos de memoria moderados.
- Canalizacion de captions automaticos en pipelines de datos: el modelo puede generar texto a partir de imagenes en lote, y su tamano permite ejecutarlo en la misma maquina que otros procesos (los benchmarks se midieron con carga de fondo en 32 nucleos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan metricas de fidelidad de cuantizacion y de rendimiento de inferencia.

Fidelidad de cuantizacion frente a F16 (referencia, 8,05 GB, PPL 12,7328 ± 0,61283):

| Fichero | Tamano | KLD media vs F16 | Coincidencia top-1 |
|---|---|---|---|
| F16 (referencia) | 8,05 GB | 0,0000 | 100,00 % |
| Q8_0 (paquete de esta ficha) | 4,28 GB | 0,0018 | 98,38 ± 0,20 % |
| Q4_K_M (paquete anterior) | 2,50 GB | 0,0546 | 91,20 ± 0,44 % |
| Q3_K_M local sin imatrix | 2,07 GB | 0,1609 | 83,09 ± 0,59 % |

Rendimiento Loom frente a llama.cpp ROCm (medido sobre el paquete Q4_K_M anterior, no re-medido en Q8_0; AMD Ryzen AI Max+ 395 con Radeon 8060S, 32 nucleos, carga de fondo):

| Metrica | llama.cpp | Loom | Margen | Roofline | % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 73,2 | 78,5 | +7 % | 91,5 | 86 % |
| Decode tok/s, contexto 2k | 50,0 | 67,0 | +34 % | 81,8 | 82 % |
| Decode tok/s, contexto 32k | 28,4 | 29,5 | +4 % | 31,6 | 93 % |
| Prefill tok/s, documento 1k | 1686,6 | 3060,0 | +81 % | 5792,5 | 53 % |
| Prefill tok/s, documento 2k | 1373,1 | 3030,4 | +121 % | 5575,0 | 54 % |
| Prefill tok/s, documento 8k | 1202,4 | 2159,2 | +80 % | 4550,2 | 47 % |
| Prefill tok/s, documento 16k | 823,4 | 1702,3 | +107 % | 3654,5 | 47 % |
| Prefill tok/s, documento 32k | 614,8 | 1084,3 | +76 % | 2622,2 | 41 % |
| 4 streams, decode agregado | 203,5 | 276,7 | +36 % | 347,2 | 80 % |

## Requisitos de hardware

- VRAM/memoria para inferencia: el fichero Q8_0 ocupa 4,28 GB; la referencia F16 ocupa 8,05 GB. Con Q4_K_M (2,50 GB) o Q3_K_M (2,07 GB) el requisito baja, a costa de perdida de fidelidad medida.
- GPU objetivo documentada: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 ("Strix Halo"), mediante el runtime Loom con dispositivo `amdgpu://`.
- No se documentan pruebas en A100, H100 ni RTX 4090. Al ser un GGUF, es compatible en principio con llama.cpp en GPU NVIDIA, pero no hay mediciones en la informacion disponible.
- Opciones de despliegue: `loom-serve` (runtime Loom, con `--pool_backing=fixed` y `completion_spin_ns=4294967295`), y llama.cpp ROCm como alternativa medida. No se mencionan vLLM, Ollama ni TGI.
- En hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.
- Latencia y throughput: 78,5 tok/s de decode en prompt corto, 67,0 tok/s a 2k de contexto, 29,5 tok/s a 32k, y 3060 tok/s de prefill en documento de 1k (valores Loom sobre el paquete Q4_K_M anterior; no re-medidos en Q8_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/qwen3-vl-4b-instruct-loom (Q8_0) | 4B | no disponible | 98,38 % top-1 vs F16; 78,5 tok/s decode (Strix Halo) | Apache 2.0 | Hugging Face, 197 descargas |
| Qwen/Qwen3-VL-4B-Instruct-GGUF (base oficial) | 4B | no disponible | referencia F16, PPL 12,7328 | Apache 2.0 (heredada) | Hugging Face |
| 1bit-MONSTER/qwen3-vl-8b-instruct-loom | 8B | no disponible | no disponible | no disponible | Hugging Face (variante de mayor tamano) |

No se dispone de datos de benchmarks de calidad para comparar con alternativas de la misma categoria (por ejemplo, otros modelos vision-lenguaje de 4B); no disponible.

## Limitaciones y advertencias

- El paquete es una cuantizacion Q8_0: introduce una divergencia medida de KLD 0,0018 y un 98,38 % de coincidencia top-1 frente a F16, por lo que no es identico al modelo original.
- El rendimiento reportado (Loom vs llama.cpp) se midio sobre el paquete Q4_K_M anterior, no sobre el Q8_0 de esta ficha, y en una maquina con carga de fondo (load average 4,23 a 6,77 en 32 nucleos), por lo que los valores son un suelo y no condiciones de maquina en reposo.
- La comparativa con llama.cpp se hizo con una unica sesion (mediana de 1) y sin barrido de ajustes en ninguno de los dos motores; los argumentos del servidor llama.cpp ROCm no se registraron.
- No hay datos de sesgos, alucinacion, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el empaquetado Loom depende de `hrx-loom[hf]==0.3.0` y del runtime Loom; no se detallan las condiciones de uso del runtime.
- El despliegue en hosts con memlock bajo requiere configuracion adicional (`systemd-run` o `ulimit -l`), lo que puede complicar la puesta en produccion.
- La fecha de creacion del paquete (2026-12-02) y la actualizacion (2026-12-19) son posteriores a la fecha de esta ficha; conviene verificar el estado actual del repositorio.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/1bit-MONSTER/qwen3-vl-4b-instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Variante de 8B del mismo autor: https://huggingface.co/models?other=base_model%3Afinetune%3AQwen%2FQwen3-VL-8B-Instruct-GGUF
