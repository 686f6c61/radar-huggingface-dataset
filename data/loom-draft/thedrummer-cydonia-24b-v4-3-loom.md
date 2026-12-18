# loom-draft/TheDrummer-Cydonia-24B-v4.3-loom

## Resumen

TheDrummer-Cydonia-24B-v4.3-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `TheDrummer/Cydonia-24B-v4.3-GGUF` (fichero `Cydonia-24B-v4zg-Q4_K_M.gguf`, commit `5f34e78`). Lo publica el usuario `loom-draft` en Hugging Face y su proposito no es entrenar un modelo nuevo, sino traducir el grafo de inferencia del GGUF a programas Loom ejecutables sobre el runtime ROCm/hrx-system, orientados a aceleradores AMD como el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete se distribuye como borrador de runtime: los programas se generaron con `loom-port` en el commit `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e` con backports propios, y la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos. Hasta que exista una release de hrx-loom con esa revision, es necesario compilar `loom-serve` desde el mismo commit de `loom-port` con Bazel.

Su relevancia es acotada pero tecnica: demuestra el flujo de portado automatico de un GGUF cuantizado (Q4_K_M) a un backend alternativo a llama.cpp sobre GPUs AMD integradas, con una API compatible con OpenAI (`/v1/chat/completions`) y una bateria de puertas de correccion (`gates.sh`) que, en esta publicacion, aun no tienen mediciones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Cydonia-24B-v4.3, checkpoint GGUF Q4_K_M) |
| Parametros totales | 24B (segun el nombre del modelo base; no se detalla en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | 40.960 tokens por peticion (valor del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (fichero `Cydonia-24B-v4zg-Q4_K_M.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como `weights.loom` y programas `program/*.loom` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Cydonia-24B-v4.3 (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, RLHF/DPO). Lo que si se detalla es la capa de portado: `loom-port` genera programas `.loom` y un fichero `weights.loom` a partir del GGUF original, junto con `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El generador se ejecuto sin LLM en el bucle ("the generator alone, no LLM in the loop"), lo que implica una traduccion determinista del grafo.

El paquete incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom frente a llama.cpp sobre el mismo GGUF, incluyendo comparacion de log-probs top-5, divergencias token a token y fidelidad de probabilidades frente a una ejecucion f32 de referencia. En esta publicacion todas las puertas aparecen como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de correccion numerica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no aplicable segun la tabla de caracteristicas del paquete.
- Razonamiento / thinking: no aplicable.
- Reasoning effort: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (`sampling`): estado "not determined"; no se ha verificado el comportamiento de temperatura, top_k, semilla ni penalizaciones.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de backends alternativos a llama.cpp en GPUs AMD: el paquete sirve para medir el rendimiento de Loom frente a llama.cpp sobre el mismo GGUF Q4_K_M en Strix Halo (gfx1151), una vez que el runtime compatible este disponible.
- Prototipado de inferencia local en equipos con Ryzen AI Max+ 395: con 24B en Q4_K_M y 40.960 tokens de contexto, el modelo cabe en la memoria unificada de un Strix Halo y permite asistentes locales de documento largo sin GPU dedicada.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/TheDrummer-Cydonia-24B-v4.3-loom` esta previsto para gestores de modelos locales, aunque la version publicada de Lemonade aun no puede servir estos programas.
- Servicio HTTP compatible con OpenAI para herramientas existentes: al exponer `/v1/chat/completions`, se puede conectar a clientes que ya hablan el protocolo de OpenAI sin adaptadores, siempre con una sola peticion concurrente.
- Validacion de correccion numerica de kernels generados: las puertas `golden`, `compare` y `kl` permiten comprobar que los kernels generados producen las mismas probabilidades que llama.cpp y que una ejecucion f32 de referencia.
- Analisis de documentos largos de hasta 40k tokens: resumenes, extraccion de informacion y preguntas sobre contratos o informes que no caben en ventanas de 4k-8k.
- Banco de pruebas para el ecosistema Loom: el paquete documenta versiones de esquema (`loom-card/3`), generador (`7742274`) y commits de dependencias, lo que lo hace util como caso de estudio reproducible del flujo `loom-port` + `loom-fetch` + `loom-serve`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" del paquete indica explicitamente que los resultados para Strix Halo "are not yet re-measured", y todas las puertas de correccion figuran sin medicion registrada.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la informacion proporcionada. El checkpoint es un Q4_K_M de un modelo de 24B; el paquete no publica cifras de memoria del preset.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la seccion de rendimiento del paquete.
- GPU recomendadas: no se listan A100, H100 ni RTX 4090 en la informacion; el runtime es ROCm/hrx-system sobre `amdgpu://`.
- Cabe en GPU de consumo: no confirmado; el unico dispositivo referenciado es un APU AMD con memoria unificada.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete, y Lemonade (aun no compatible con esta version). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva el pool de memoria al inicio en lugar de crecimiento elastico).
- Latencia y throughput: no disponibles; no se han re-medido en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| TheDrummer-Cydonia-24B-v4.3-loom | 24B (base) | 40.960 tokens | Loom (`.loom` + `weights.loom`) | MIT | Paquete de portado para AMD Loom; runtime en borrador; sin mediciones registradas |
| TheDrummer/Cydonia-24B-v4.3-GGUF | 24B (base) | No disponible | GGUF (Q4_K_M) | No disponible en la informacion | Checkpoint de origen, sin modificar; sirve de referencia para llama.cpp |
| llama.cpp (ejecutando el mismo GGUF) | 24B (base) | No disponible | GGUF | No disponible | Referencia de correccion y rendimiento contra la que se valida Loom |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision de ROCm/hrx-system (`4804a0259e`) con backports de `loom-port`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo.
- Sin mediciones de rendimiento: la comparativa frente a llama.cpp no tiene resultados para este paquete.
- Concurrencia de 1 peticion: no apto para cargas concurrentes sin escalado externo.
- Limite de 4.096 tokens de salida por respuesta.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream la tiene.
- Tool calling, razonamiento y decodificacion especulativa marcados como "not applicable".
- Comportamiento de muestreo sin determinar ("not determined"): no hay garantia verificada sobre temperatura, top_k, semilla ni penalizaciones.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin verificar.
- Licencia MIT declarada en la tarjeta, pero la licencia del modelo base Cydonia-24B-v4.3 no se detalla en la informacion proporcionada; conviene verificar la del checkpoint de origen antes de uso comercial.
- Tamano del repo reportado como 0,0 GB en los metadatos de Hugging Face, lo que no refleja el peso real de un Q4_K_M de 24B; los ficheros se descargan mediante `loom-fetch` con comprobacion sha256.
- El paquete depende de un commit concreto del generador (`c78994a957`) y del runtime; cambios de version pueden romper la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/TheDrummer-Cydonia-24B-v4.3-loom
- Modelo base: https://huggingface.co/TheDrummer/Cydonia-24B-v4.3-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (loom.com) y Loom (loom.fr), servicios de grabacion de video y marca de ropa respectivamente, sin relacion con el runtime Loom para IA; no se han incluido como fuentes.
