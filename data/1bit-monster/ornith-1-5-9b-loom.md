# 1bit-MONSTER/ornith-1.5-9b-loom

## Resumen

Ornith-1.5-9B-loom es un paquete de despliegue para el runtime Loom (AMD) que empaqueta el checkpoint GGUF `Ornith-1.5-9B-Q8_0.gguf` del modelo base `ornith-ai/Ornith-1.5-9B-GGUF` (9B parametros, pipeline image-text-to-text, licencia MIT). Lo publica el usuario 1bit-MONSTER y su proposito no es entrenar un modelo nuevo, sino ofrecer una distribucion lista para ejecutar en GPUs AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con el stack `hrx-loom` / `loom-serve`, generada con el flujo `loom-skills`.

Su relevancia es doble. Por un lado, documenta una metodologia de seleccion de cuantizacion basada en divergencia KL frente a BF16 sobre wikitext-2-raw, fijando un umbral de 95 % de coincidencia en el top-1; con esa regla, Q8_0 (9,79 GB) es la cuantizacion mas pequena que supera el umbral (98,06 ± 0,22 %), mientras que Q6_K (94,88 %), Q5_K_M (93,85 %) y Q4_K_M (91,79 %) quedan por debajo. Por otro lado, incluye mediciones de rendimiento frente a llama.cpp ROCm en la misma maquina, con ventajas de entre +18 % y +79 % segun la fase (decode o prefill) y el tamano de contexto.

El modelo base maneja entradas de imagen y texto, soporta modo de razonamiento opcional (etiquetas think, desactivable con `enable_thinking`) y usa decodificacion especulativa con MTP como capacidad del runtime. El paquete esta orientado a un hardware concreto y a un runtime concreto, no a un despliegue generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Ornith-1.5; detalles de capas y atencion no disponibles) |
| Parametros totales | 9B (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se miden prefill hasta 32k tokens, lo que sugiere soporte de al menos 32k) |
| Tipos de cuantizacion | Q8_0 (paquete principal), Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (local); referencia BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en `.loom` con `model.json` para Loom) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: no se documentan numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se detalla es la arquitectura de despliegue: el checkpoint GGUF sin modificar se ejecuta bajo Loom (`hrx-loom==0.3.0`, `loom-serve`), un runtime de AMD basado en IREE que sirve el preset `chat` con API compatible con `/v1/chat/completions`. El paquete incluye programas `.loom` y una tarjeta `model.json`.

Las innovaciones tecnicas documentadas pertenecen al runtime y al proceso de cuantizacion, no al modelo: decodificacion especulativa con MTP (listada en tags, aunque la fila de "drafted tokens accepted" aparece como n/a en la tabla de rendimiento), espera activa de completions en GPU (`completion_spin_ns=4294967295`), pool de memoria de respaldo fijo (`--pool_backing=fixed`) y un fork de llama.cpp con `llama-perplexity --kl-divergence` para evaluar cuantizaciones. La referencia BF16 tiene una perplejidad de 10,3369 ± 0,45344 en wikitext-2-raw (16 ventanas de 512 tokens).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional: el endpoint acepta `chat_template_kwargs.enable_thinking` (en el ejemplo se desactiva).
- Procesamiento de imagen y texto (`pipeline: image-text-to-text`, tag `vision`), con entrada multimodal.
- Decodificacion especulativa mediante MTP, declarada en los tags del paquete (sin metricas de aceptacion publicadas).
- Servido como API OpenAI-compatible (`/v1/chat/completions`) mediante `loom-serve`.
- Ejecucion multi-stream: se miden 4 streams concurrentes con decode agregado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas especificamente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente multimodal local en un Ryzen AI Max+ 395: servir el paquete con `loom-serve` y consumir el endpoint `/v1/chat/completions` para consultas de imagen y texto sin salir del equipo, aprovechando el prefill de ~1,6k tok/s medido en Q8_0.
- Procesamiento de documentos largos en local: el prefill medido hasta 32k tokens (1357,9 tok/s en Loom frente a 757,3 en llama.cpp) permite resumir o extraer informacion de documentos extensos con latencia de prefill contenida.
- Evaluacion de cuantizaciones para despliegue: la tabla KLD/top-1 sirve como plantilla reproducible (`llama-perplexity --kl-divergence`, wikitext-2-raw, 16x512 tokens) para decidir que cuantizacion usar en produccion segun un umbral de fidelidad.
- Servicio concurrente de baja escala: con 4 streams y 147 tok/s agregados en decode (Q4_K_M, Loom), es adecuado para un equipo de desarrollo o un prototipo interno con varios usuarios simultaneos.
- Comparativa de motores de inferencia en AMD: el paquete incluye metodologia y numeros frente a llama.cpp ROCm, util para decidir entre Loom y llama.cpp en el mismo hardware (gfx1151).
- Razonamiento con coste controlado: desactivar `enable_thinking` para respuestas rapidas y activarlo solo en consultas que requieran razonamiento, ajustando el consumo de tokens por peticion.
- Base para fine-tuning o cuantizacion adicional: al ser un GGUF MIT con checkpoint BF16 de referencia identificado por sha256, se puede re-cuantizar localmente (como se hizo con Q3_K_M) y verificar la perdida de fidelidad con el mismo instrumento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos publicados son de fidelidad de cuantizacion y de rendimiento del runtime.

Fidelidad de cuantizacion frente a BF16 (wikitext-2-raw, 16 ventanas x 512 tokens, `llama-perplexity --kl-divergence`, CPU `-ngl 0 -t 4`):

| Fichero | Tamano | KLD medio vs BF16 | Same top-1 |
|---|---|---|---|
| Ornith-1.5-9B-BF16.gguf (referencia) | 18,41 GB | 0,0000 | 99,97 % (contra sus propios logits) |
| Ornith-1.5-9B-Q8_0.gguf (este paquete) | 9,79 GB | 0,0041 | 98,06 ± 0,22 % |
| Ornith-1.5-9B-Q6_K.gguf | 7,56 GB | 0,0193 | 94,88 ± 0,34 % |
| Ornith-1.5-9B-Q5_K_M.gguf | 6,64 GB | 0,0220 | 93,85 ± 0,38 % |
| Ornith-1.5-9B-Q4_K_M.gguf | 5,78 GB | 0,0424 | 91,79 ± 0,43 % |
| Ornith-1.5-9B-local-Q3_K_M.gguf | 4,73 GB | 0,2226 | 79,53 ± 0,63 % |

Rendimiento del paquete Q8_0 en Loom (Ryzen AI Max+ 395, gfx1151, 2026-12-20, greedy sin drafter):

| Metrica | Valor |
|---|---|
| Decode tok/s (300 tokens) | 37,88 |
| Decode tok/s tras prompt de ~2k (256 tokens) | 39,83 |
| Prefill tok/s (~1,1k) | 1637,3 |
| Prefill tok/s (~2,2k) | 1694,8 |

Comparativa Loom vs llama.cpp ROCm, medida sobre el paquete anterior Q4_K_M (no re-medida en Q8_0):

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 47,2 | 60,0 | +27 % |
| Decode tok/s, contexto 2k | 41,8 | 50,7 | +21 % |
| Decode tok/s, contexto 32k | 38,6 | 45,5 | +18 % |
| Prefill tok/s, doc 1k | 963,2 | 1488,5 | +55 % |
| Prefill tok/s, doc 8k | 914,6 | 1577,3 | +72 % |
| Prefill tok/s, doc 32k | 757,3 | 1357,9 | +79 % |
| 4 streams, decode agregado | 116,9 | 147,0 | +26 % |

## Requisitos de hardware

- VRAM/memoria para inferencia: el fichero Q8_0 ocupa 9,79 GB, por lo que se necesita al menos ~10 GB de memoria accesible por la GPU mas margen para KV cache y buffers; el BF16 de referencia ocupa 18,41 GB. Las cuantizaciones inferiores van de 4,73 GB (Q3_K_M) a 7,56 GB (Q6_K).
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con el runtime Loom. No se documentan otras GPU.
- GPU consumer: no hay datos de ejecucion en GPUs NVIDIA consumer (RTX 4090, etc.) en esta ficha; el paquete esta construido especificamente para Loom sobre AMD.
- Despliegue: `hrx-loom[hf]==0.3.0` (`loom-fetch`, `loom-serve`) con `--device=amdgpu://`, `--pool_backing=fixed` y `completion_spin_ns=4294967295`. En hosts con memlock de 8 MiB hay que lanzar con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o subir `ulimit -l`.
- Alternativa de despliegue: al ser un GGUF estandar, el checkpoint puede servirse con llama.cpp ROCm (es el motor de comparacion usado en la model card).
- Latencia y throughput: 37,88-39,83 tok/s de decode y 1637-1695 tok/s de prefill en Q8_0 sobre Strix Halo; 60,0 tok/s de decode en prompt corto con Q4_K_M en Loom.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma familia o tamano en la informacion proporcionada. La unica comparativa disponible es entre cuantizaciones del mismo modelo y entre motores de inferencia (Loom frente a llama.cpp), ya recogidas arriba.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ornith-ai/Ornith-1.5-9B-GGUF (base, BF16) | 9B | no disponible | PPL 10,3369 en wikitext-2-raw | MIT | Hugging Face |
| Ornith-1.5-9B-Q4_K_M.gguf (paquete anterior) | 9B | no disponible | 91,79 % same top-1; 60,0 tok/s decode (Loom) | MIT | Hugging Face |
| Otros modelos de 9B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete esta acoplado a un hardware y un runtime concretos (AMD Strix Halo, gfx1151, `hrx-loom==0.3.0`); fuera de ese entorno el valor anadido del `.loom` se pierde y habria que usar el GGUF subyacente con otro motor.
- Las metricas de rendimiento comparativas Loom vs llama.cpp se midieron sobre Q4_K_M, no sobre el Q8_0 que distribuye esta tarjeta; no son extrapolables sin re-medir.
- La comparativa usa una unica sesion (mediana de 1) y sin barrido de ajustes en ninguno de los dos motores; la varianza no esta caracterizada.
- La fila de decodificacion especulativa aparece como "n/a": no hay evidencia publicada de aceptacion de tokens con MTP en este paquete.
- La cuantizacion Q8_0 casi duplica el tamano de Q4_K_M (9,79 GB frente a 5,78 GB) a cambio de +6,3 puntos de coincidencia top-1; en entornos con poca memoria puede no ser la opcion practica.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad, veracidad ni seguridad del modelo base.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no hay garantia documentada de rendimiento en castellano.
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion; no obstante, el modelo base y sus dependencias de runtime deben verificarse por separado.
- El ejemplo de peticion usa `enable_thinking: false`; con el modo de razonamiento activo el consumo de tokens y la latencia aumentan de forma no cuantificada en la informacion disponible.
- En hosts con memlock bajo (8 MiB) el arranque requiere el rodeo con `systemd-run` o subir `ulimit -l`, lo que complica el despliegue en contenedores o servicios gestionados.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/ornith-1.5-9b-loom
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
