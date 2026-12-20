# loom-draft/unsloth-medgemma-2-26B-A4B-it-loom

## Resumen

`loom-draft/unsloth-medgemma-2-26B-A4B-it-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `medgemma-2-26B-A4B-it-UD-Q4_K_XL.gguf` de Unsloth, que a su vez deriva de MedGemma 2 (familia Gemma 2 de Google orientada a aplicaciones médicas). No es un modelo nuevo ni un fine-tuning: es un artefacto de portabilidad que traduce los pesos GGUF a programas Loom ejecutables sobre GPUs AMD mediante el stack ROCm/hrx-system.

El interés del paquete es de infraestructura, no de modelado: permite servir un modelo de 26B parámetros totales con arquitectura MoE (A4B, aproximadamente 4B activos) sobre hardware AMD, en concreto Strix Halo (gfx1151), con una API compatible con OpenAI en `/v1/chat/completions`. El repositorio ocupa 0,0 GB y no incluye los pesos originales, que `loom-fetch` descarga desde el repositorio de Unsloth.

Es relevante ahora porque el ecosistema Loom está en fase de borrador: el paquete se generó con `loom-port` en el commit `85a695125d` y requiere compilar `loom-serve` desde ese mismo commit, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en el paquete (modelo base: MedGemma 2, familia Gemma 2; MoE segun el sufijo A4B) |
| Parametros totales | 26B (segun el identificador `26B-A4B`) |
| Parametros activos | aproximadamente 4B (segun el sufijo `A4B`) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como programas Loom (`.loom`, `weights.loom`) |

## Arquitectura y entrenamiento

El paquete no contiene informacion sobre el entrenamiento del modelo subyacente. El identificador indica que se trata de MedGemma 2 26B-A4B-it, un modelo de la familia Gemma 2 con arquitectura Mixture-of-Experts de 26B parametros totales y aproximadamente 4B activos por token, en variante instruct (`-it`). El checkpoint de origen es la cuantizacion dinámica `UD-Q4_K_XL` publicada por Unsloth.

Lo especifico de este repositorio es la capa de portabilidad: `loom-port` (generador, sin LLM en el bucle) traduce el GGUF a programas Loom que se ejecutan sobre ROCm/hrx-system. El paquete declara soporte de API estilo OpenAI, contexto de 40.960 tokens, concurrencia de 1 peticion y un maximo de 4.096 tokens de salida por preset. No hay decodificacion especulativa (marcada como no aplicable) ni razonamiento con esfuerzo configurable (no aplicable).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos clinicos largos.
- Concurrencia limitada a 1 peticion simultanea.
- Maximo de 4.096 tokens de salida por respuesta (preset `max_tokens`).
- Tool calling: estado no determinado en la model card.
- Razonamiento / thinking: estado no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: estado no determinado.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio local de asistencia clinica sobre hardware AMD: el paquete permite levantar un endpoint compatible con OpenAI en una maquina Strix Halo, util para prototipos de triaje o resumen de notas clinicas sin depender de GPUs NVIDIA.
- Procesamiento de historiales medicos largos: con 40.960 tokens de contexto se pueden pasar informes completos o varios episodios de un paciente en una sola peticion, aunque la salida queda limitada a 4.096 tokens.
- Evaluacion de portabilidad de modelos GGUF a Loom: el repositorio sirve como caso de prueba para medir fidelidad numerica frente a llama.cpp mediante las gates `golden`, `compare` y `kl`.
- Integracion en Lemonade: una vez que hrx-loom publique una version que incluya el commit requerido, `lemonade pull` permite desplegar el modelo con un solo comando.
- Investigacion sobre inferencia MoE en GPUs de consumo AMD: el modelo activa aproximadamente 4B de 26B parametros, lo que reduce el ancho de banda necesario respecto a un denso de 26B.
- Benchmarking de kernels generados: las gates `kernel_tests`, `logits`, `sampling` y `decision` permiten comparar la implementacion Loom con la referencia de llama.cpp sobre el mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, un GGUF Q4_K_XL de un modelo de 26B totales ronda los 14-16 GB de pesos, pero el paquete no publica la cifra.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Compatibilidad con GPUs NVIDIA: no disponible; el stack es ROCm/hrx-system.
- Cabe en GPU de consumo: no confirmado; Strix Halo es un APU con memoria unificada, no una GPU discreta.
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade una vez disponible la version de hrx-loom con ese commit.
- Opciones de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-medgemma-2-26B-A4B-it-loom` | 26B totales / ~4B activos | 40.960 tokens (preset Loom) | Loom (`.loom`) | MIT | Borrador, requiere `loom-serve` compilado |
| `unsloth/medgemma-2-26B-A4B-it-GGUF` | 26B totales / ~4B activos | no disponible | GGUF | MIT | Publicado, cuantizacion UD-Q4_K_XL |
| MedGemma 2 26B-A4B-it (upstream) | 26B totales / ~4B activos | no disponible | safetensors (previsible) | MIT | Modelo de referencia con soporte de imagen |

La diferencia entre las tres entradas es el formato de despliegue, no el modelo: el paquete Loom anade una capa de ejecucion sobre ROCm pero pierde la entrada de imagen que si tiene el modelo upstream.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Sin evidencia de correctitud: ninguna de las gates de `loom-benchmark` tiene ejecucion registrada en Strix Halo, por lo que no hay garantia publicada de fidelidad frente a llama.cpp.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Salida limitada a 4.096 tokens por preset, lo que puede truncar respuestas largas.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream la ofrece; esto elimina casos de uso radiologicos o de imagen medica.
- Tool calling, razonamiento y muestreo sin determinar: no se recomienda su uso en pipelines de agentes en produccion hasta que se publiquen resultados de las gates `agent` y `sampling`.
- Licencia MIT declarada en el paquete, pero conviene verificar las condiciones del modelo base de Google antes de uso comercial en ambito sanitario.
- Dominio medico: riesgo de alucinacion con consecuencias clinicas; cualquier salida debe pasar por validacion profesional.
- Idiomas no declarados: no hay confirmacion de soporte de castellano.
- Repositorio de 0,0 GB: los pesos no estan incluidos y deben descargarse con `loom-fetch`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-medgemma-2-26B-A4B-it-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/medgemma-2-26B-A4B-it-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
