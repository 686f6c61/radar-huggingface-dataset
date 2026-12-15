# loom-draft/migtissera-Tess-4.5-27B-loom

## Resumen

`loom-draft/migtissera-Tess-4.5-27B-loom` es un paquete de despliegue para AMD Loom del checkpoint GGUF `migtissera/Tess-4.5-27B-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo: es una adaptacion generada con `loom-port` que traduce el GGUF original a programas `.loom` y una tarjeta `model.json`, pensados para ejecutarse con `loom-serve` sobre GPUs AMD (en concreto, Strix Halo / gfx1151). El autor del paquete es `loom-draft`, y el modelo base es Tess-4.5-27B de migtissera.

El valor practico de este repositorio es servir como runtime alternativo a llama.cpp para hardware AMD, exponiendo una API compatible con OpenAI (`/v1/chat/completions`) con un contexto de 40.960 tokens por peticion y 4.096 tokens maximos de salida. Es relevante ahora porque permite ejecutar un modelo de 27B en cuantizacion Q4_K_M sobre aceleradores AMD de consumo/prosumer (Ryzen AI Max+ 395) sin depender de CUDA.

El estado es de borrador: el runtime publicado (`hrx-loom 0.3.0`) y Lemonade todavia no pueden servir estos programas, y las mediciones de rendimiento y las puertas de correctitud no se han vuelto a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Tess-4.5-27B; el paquete no detalla la arquitectura interna) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | programas `.loom` y `weights.loom` generados a partir de GGUF; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el entrenamiento del modelo base; solo indica que deriva del checkpoint `migtissera/Tess-4.5-27B-GGUF` en su variante `Tess-4.5-27B-Q4_K_M.gguf` (commit `e632461`), sin modificar los pesos. La innovacion tecnica del paquete es el propio pipeline de portado: `loom-port` (commit `40c6eb6cf9`) genera kernels y programas Loom a partir del GGUF, compilados contra ROCm/hrx-system `4804a0259e` con backports de runtime.

El paquete expone un preset de ejecucion con `max_tokens` de 4.096, concurrencia de 1 peticion simultanea y soporte de API estilo OpenAI. La decodificacion especulativa figura como no aplicable, y el soporte de tool calling, razonamiento/thinking, effort de razonamiento y sampling aparece como "no determinado" en la tabla de caracteristicas.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no determinado.
- Razonamiento / thinking y effort de razonamiento: no determinado.
- Sampling (temperature, top_k, seed, penalizaciones): no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo base si la soporta.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local sobre AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y responde por `/v1/chat/completions`, aprovechando el contexto de 40.960 tokens para conversaciones largas sin salir del equipo.
- Procesamiento de documentos extensos en local: con 40.960 tokens de contexto se pueden pasar informes, contratos o articulos completos en una sola peticion para resumen o extraccion, siempre que la salida no supere 4.096 tokens.
- Evaluacion de runtime AMD frente a llama.cpp: el repositorio incluye puertas de correctitud (`golden`, `compare`, `kl`, `sampling`, `agent`, `logits`, `decision`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Integracion en pipelines con interfaz OpenAI: al exponer un endpoint compatible, se puede conectar a clientes y frameworks que ya hablan el protocolo de OpenAI sin adaptar el codigo, aunque con una sola peticion concurrente.
- Prototipado de agentes multi-turno: existe una puerta `agent` y `agent_think_off` para validar bucles de tool calling; en la practica el soporte de tool calling esta sin determinar, por lo que el uso en agentes requiere validacion previa.
- Despliegue en entornos sin CUDA: para equipos con Ryzen AI Max+ 395 (gfx1151) que quieran ejecutar un modelo de 27B en Q4_K_M sin GPU NVIDIA, este paquete ofrece una via nativa AMD.
- Reproduccion de investigacion sobre portado de GGUF a kernels propietarios: los ficheros `REPORT.md`, `info.json` y `model.json.lock` documentan versiones, hashes y comandos de medicion, utiles para auditar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correctitud aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es de 27B en Q4_K_M, lo que en la practica ronda los 16-17 GB de pesos, pero el repositorio no publica cifra oficial.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend `amdgpu://`.
- GPU NVIDIA: no aplicable; el paquete esta generado contra ROCm/hrx-system.
- Cabe en GPU de consumo: si, en Strix Halo (memoria unificada); no hay datos para otras consumer GPU.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/migtissera-Tess-4.5-27B-loom`) y `loom-fetch` para descargar el paquete. Requiere compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` mientras no haya release de hrx-loom con esa revision.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completions en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo estan pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/migtissera-Tess-4.5-27B-loom` | 27B (Q4_K_M) | 40.960 tokens | Loom / `loom-serve` (AMD) | MIT | Borrador; gates sin medir |
| `migtissera/Tess-4.5-27B-GGUF` | 27B (Q4_K_M) | no disponible | llama.cpp y compatibles GGUF | MIT | Checkpoint base publicado |
| llama.cpp sobre el mismo GGUF | 27B (Q4_K_M) | no disponible | llama.cpp | MIT (del modelo) | Referencia de correctitud usada por el paquete |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con `loom-port` `40c6eb6cf9` y no los puede servir `hrx-loom 0.3.0` ni Lemonade; hay que compilar `loom-serve` desde ese commit.
- Rendimiento y correctitud sin medir: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Limite de salida de 4.096 tokens por respuesta: puede truncar generaciones largas.
- Sin entrada de imagen en Loom, aunque el modelo base la soporta.
- Tool calling, thinking y sampling sin determinar: no asumir su funcionamiento en produccion sin validacion.
- Idiomas soportados no documentados.
- Licencia MIT del paquete; el modelo base tambien declara MIT, pero conviene verificar los terminos del checkpoint original antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son inherentes al modelo base y deben evaluarse por caso de uso.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/migtissera-Tess-4.5-27B-loom
- Modelo base (GGUF): https://huggingface.co/migtissera/Tess-4.5-27B-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
