# loom-draft/bartowski-Qwen_Qwen3.5-35B-A3B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3.5-35B-A3B-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Qwen_Qwen3.5-35B-A3B-GGUF`, en su variante `Q4_K_M`. El paquete lo publica el usuario `loom-draft` mediante la herramienta `loom-port` (commit `85a695125d`), compilada contra `ROCm/hrx-system` (`cffb8e5e85`), y esta pensado para ejecutarse en GPU AMD Strix Halo a traves del runtime `loom-serve` y del servidor Lemonade.

El modelo subyacente es Qwen3.5-35B-A3B, un modelo de la familia Qwen con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (arquitectura Mixture-of-Experts segun la nomenclatura A3B). El paquete no modifica los pesos: solo los empaqueta para el motor Loom, que expone una API compatible con OpenAI en `/v1/chat/completions`.

Su relevancia es acotada pero concreta: es una publicacion experimental (etiquetada como runtime en borrador) que demuestra la ejecucion de un MoE grande cuantizado en Q4_K_M sobre hardware AMD integrado de gran ancho de memoria, con cifras de prefill entre un 5 % y un 19 % superiores a llama.cpp ROCm en el mismo equipo, y un decode practicamente empatado. No obstante, la ausencia de evidencias de correctitud (`kernel_tests`, `golden`, `compare`, `kl` sin resultados) y la dependencia de una compilacion concreta de `loom-serve` lo convierten en material de evaluacion, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, segun el modelo base Qwen3.5-35B-A3B; detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones disponibles en el repo base de bartowski, no en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen_Qwen3.5-35B-A3B-Q4_K_M.gguf) empaquetado como programas `.loom` y `model.json` |
| Tamano del repositorio | 0,0 GB (sin pesos alojados en este repo; el paquete referencia el GGUF base) |
| Descargas / likes | 43 descargas, 0 likes |
| Fecha de creacion | 2026-12-17 |
| Fecha de actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3.5-35B-A3B, emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que permite un coste de computo por token comparable al de un modelo denso de 3B pese a la capacidad de representacion de un 35B. La model card del paquete no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o razonamiento por refuerzo; todos esos datos deben consultarse en la documentacion del modelo base de Qwen.

Lo especifico de este repositorio es el empaquetado: `loom-port` traduce el GGUF a un conjunto de programas `.loom` y una tarjeta `model.json` que el runtime `loom-serve` ejecuta sobre ROCm. El generador se ejecuto sin bucle de LLM intermedio (generacion puramente mecanica, sin asistencia de un modelo). El paquete habilita espera activa en las finalizaciones de GPU mediante `completion_spin_ns=4294967295` y un pool de memoria de respaldo fijo (`--pool_backing=fixed`), que reserva el pool completo por adelantado en lugar de crecer de forma elastica; ambas opciones son las usadas en las mediciones de rendimiento publicadas.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Limite de salida de 4.096 tokens por peticion (parametro `max_tokens` del preset).
- Tool calling: estado "no determinado" en la model card del paquete.
- Razonamiento / modo thinking: estado "no determinado" en el paquete; el modelo base Qwen3.5 lo soporta segun su familia, pero no esta verificado en Loom.
- Entrada de imagen: no soportada por Loom, aunque el modelo base de Qwen si la admite.
- Entrada y salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Ajuste de esfuerzo de razonamiento (`reasoning effort`): no aplicable.
- Muestreo: estado "no determinado" en la model card.

## Casos de uso

- Evaluacion de rendimiento de motores de inferencia en AMD Strix Halo: el paquete incluye un benchmark reproducible frente a llama.cpp ROCm `b1412` con el mismo GGUF, los mismos prompts y el mismo runner (AMD DevLab Dispatch, limite de 85 W). Sirve para comparar motores, no para desplegar en produccion.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1.162 a 1.604 tokens/s segun la longitud del documento, el modelo puede resumir o extraer informacion de documentos de decenas de miles de tokens en un equipo de escritorio con GPU integrada.
- Asistentes conversacionales de un solo usuario en hardware de consumo: el decode de 63,6 a 65,9 tokens/s con un solo flujo permite interaccion en tiempo real con un unico usuario, adecuado para prototipos personales y demos.
- Desarrollo y depuracion de kernels generados: el paquete expone pruebas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) pensadas para validar los kernels `.loom` frente a las implementaciones de referencia y frente a llama.cpp; es un caso de uso de ingenieria de compiladores, no de aplicacion final.
- Integracion con Lemonade como servidor local: mediante `lemonade pull loom-draft/bartowski-Qwen_Qwen3.5-35B-A3B-loom` se puede levantar un endpoint compatible con OpenAI para clientes que ya hablan ese protocolo, util en entornos de desarrollo sin GPU NVIDIA.
- Investigacion sobre cuantizacion Q4_K_M en MoE: el paquete permite medir el impacto de la cuantizacion de 4 bits sobre un MoE de 35B con 3B activos, comparando la salida codiciosa frente a la referencia en llama.cpp.
- Validacion de portabilidad de GGUF a nuevos runtimes: sirve como caso de estudio de traduccion automatica de grafos GGUF a un IR propio (`.loom`) sin intervencion de un LLM en el proceso de generacion.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA05-S01-D07), limite de potencia de 85 W, frente a llama.cpp ROCm `b1412` con el mismo GGUF y los mismos prompts. Valores: mediana de 3 sesiones; Loom cronometrado por el cliente, llama.cpp por su servidor. Un margen dentro de +-3 % se considera empate.

| Metrica | Loom | Margen frente al mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 65,9 | +1 % |
| Decode tok/s, contexto de 2k | 63,6 | -2 % |
| Decode tok/s, contexto de 32k | no medido | no medido |
| Prefill tok/s, documento de 1k | 1413,9 | +11 % |
| Prefill tok/s, documento de 2k | 1574,7 | +19 % |
| Prefill tok/s, documento de 8k | 1603,8 | +17 % |
| Prefill tok/s, documento de 16k | 1400,0 | +11 % |
| Prefill tok/s, documento de 32k | 1162,1 | +5 % |
| 4 flujos, decode agregado tok/s | no registrado | no registrado |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Argumentos de llama.cpp ROCm usados en la comparacion: `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion realizada el 2026-12-19 sobre Linux con `hrx-loom` `loom-serve` de `loom-port 85a695125d` (hrx-system `cffb8e5`). El techo roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada de gran ancho de banda); el paquete esta etiquetado con `strix-halo` y las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint Q4_K_M de un modelo de 35B ocupa del orden de decenas de GB, pero el paquete no publica cifras de memoria ni el preset las declara.
- GPU recomendadas: AMD Strix Halo es el unico hardware validado. No hay datos de ejecucion en A100, H100 ni RTX 4090, y el runtime depende de ROCm, por lo que no es portable a CUDA sin cambios.
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es hardware de consumo con memoria unificada; no hay datos para GPUs discretas de consumo (RTX 4090, etc.).
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade como capa de servidor (`lemonade pull loom-draft/bartowski-Qwen_Qwen3.5-35B-A3B-loom`). La version publicada `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavia: hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 63,6 a 65,9 tokens/s y prefill de 1.162 a 1.604 tokens/s segun la longitud del documento, medidos en Strix Halo a 85 W con espera activa (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`).
- Concurrencia: 1 peticion simultanea; no hay datos de rendimiento con 4 flujos (la fila correspondiente figura como no registrada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B (paquete Loom, este repo) | 35B totales / 3B activos | 40.960 tokens en Loom | Decode 65,9 tok/s y prefill 1.603,8 tok/s (8k) en Strix Halo a 85 W | MIT | Paquete `.loom` en HF, runtime en borrador |
| Qwen3.5-35B-A3B GGUF Q4_K_M (bartowski) | 35B totales / 3B activos | Contexto nativo no disponible; llama.cpp usado con `-c 65536` | Referencia de la comparacion: prefill 5-19 % inferior a Loom, decode dentro de +-3 % | MIT | GGUF en HF, ejecutable con llama.cpp ROCm `b1412` |
| Qwen3.5-35B-A3B en su formato original | 35B totales / 3B activos | no disponible | no disponible | MIT | Pesos del modelo base de Qwen; no verificado en este paquete |

La comparativa se limita al mismo modelo en dos motores de inferencia, porque la informacion disponible no incluye modelos de otra familia con los que contrastar. No hay datos de benchmarks de calidad que permitan comparar frente a alternativas como Mixtral, DeepSeek MoE u otros modelos Qwen.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port 85a695125d` con backports de runtime; las versiones publicadas `hrx-loom 0.3.0` y Lemonade no pueden servirlos todavia. Requiere compilar `loom-serve` desde un commit concreto.
- Sin evidencia de correctitud: las cuatro puertas de validacion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia". No hay garantia de que la salida coincida con la de llama.cpp ni con la matematica exacta del modelo.
- Concurrencia de 1 peticion: el preset publicado no admite varios usuarios simultaneos; no es adecuado para servicio multiusuario.
- Limite de salida de 4.096 tokens por peticion: puede truncar respuestas largas o razonamientos extensos.
- Sin soporte de vision en Loom: aunque el modelo base Qwen admite entrada de imagen, el runtime Loom no la soporta.
- Tool calling y modo thinking sin verificar: ambos figuran como "no determinado"; no se debe asumir su funcionamiento en produccion.
- Dependencia de hardware: solo validado en AMD Strix Halo con ROCm; no hay datos en NVIDIA ni en GPUs discretas AMD.
- Repositorio sin pesos: el tamano del repo es 0,0 GB; el paquete referencia el GGUF base, por lo que la descarga efectiva de pesos depende de `bartowski/Qwen_Qwen3.5-35B-A3B-GGUF`.
- Sesgos y alucinacion: no hay informacion especifica en la model card; deben evaluarse sobre el modelo base Qwen3.5-35B-A3B.
- Licencia MIT declarada en el paquete; conviene verificar que la licencia del modelo base y de los datos de entrenamiento sea compatible para uso comercial, ya que la model card no detalla restricciones adicionales.
- Idiomas soportados no declarados en este paquete; consultar la documentacion del modelo base.
- Fecha de publicacion futura (2026-12-17) y solo 43 descargas: ecosistema muy reducido, sin comunidad que haya reportado incidencias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.5-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen_Qwen3.5-35B-A3B-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia del benchmark (DevLab Dispatch run 50538261152): https://github.com/loom-fun/loom-port/actions/runs/50538261152
