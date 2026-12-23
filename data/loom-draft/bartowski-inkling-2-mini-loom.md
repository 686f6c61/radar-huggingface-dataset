# loom-draft/bartowski-Inkling-2-Mini-loom

## Resumen

Inkling-2-Mini (Q4_K_M) for AMD Loom es un paquete de inferencia en formato Loom (`.loom` + `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Inkling-2-Mini-GGUF` (`Inkling-2-Mini-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` mediante la herramienta `loom-port` (generador puro, sin LLM en el bucle), orientado al runtime ROCm/hrx-system y a GPUs AMD Strix Halo (gfx1151). No es un modelo nuevo: es un artefacto de despliegue que traduce un GGUF existente a programas Loom ejecutables por `loom-serve` o Lemonade.

El modelo subyacente es Inkling-2-Mini, un modelo multimodal (la model card indica que el modelo original soporta entrada de imagen, aunque Loom no la implementa). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por petición, 4.096 tokens máximos de salida y concurrencia de 1 petición.

Su relevancia es acotada: se trata de un borrador de runtime (`loom-port` commit `85a695125d`, contra `hrx-system` `cffb8e5e85`) que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir, y cuyas mediciones de rendimiento y gates de corrección en Strix Halo aún no se han re-medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; artefacto Loom generado desde GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`) generado desde `Inkling-2-Mini-Q4_K_M.gguf`; incluye `tokenizer.json`, `llm_config.json`, `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), AMD Ryzen AI Max+ 395 |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura del modelo base Inkling-2-Mini en la informacion proporcionada: no se detallan tipo de transformer, numero de capas, dimensiones, datos de entrenamiento, numero de tokens ni si hubo RLHF/DPO. La model card del paquete Loom solo describe el proceso de generacion del artefacto: `loom-port` compila el GGUF a programas `.loom` y un fichero `weights.loom`, con el tokenizador y la configuracion (`llm_config.json`) extraidos del checkpoint.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: generacion de kernels Loom para el backend ROCm/hrx-system, con opciones de despliegue como `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete incluye un conjunto de gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) frente a llama.cpp, pero todos aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto y chat multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos (los gates de referencia se definen sobre documentos de 1k-32k tokens).
- Entrada de imagen: no soportada por Loom, aunque el modelo original la soporta segun la model card.
- Tool calling / function calling: estado "not determined" (no determinado).
- Razonamiento / thinking: no aplicable en este paquete; `reasoning effort` no determinado.
- Decodificacion especulativa: no aplicable.
- Entrada/salida de audio: no aplicable.
- Sampling (temperature, top_k, seed, min_p, penalizaciones): no determinado; existe un gate `sampling` definido pero sin medicion registrada.
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Despliegue local en equipos con AMD Ryzen AI Max+ 395 (Strix Halo): el paquete esta pensado para ejecutarse en gfx1151 con `loom-serve` o Lemonade, aprovechando la memoria unificada del APU para cargar el GGUF Q4_K_M sin GPU discreta.
- Evaluacion de runtime Loom frente a llama.cpp: los gates `golden`, `compare` y `kl` permiten comparar token a token y distribuciones de siguiente palabra contra la referencia de llama.cpp sobre el mismo GGUF, util para validar kernels generados.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion se pueden resumir o consultar documentos de hasta ~32k tokens, el rango en el que se definen las pruebas de correccion.
- Chat de asistencia en entornos sin conexion: la API compatible con OpenAI permite sustituir un endpoint remoto por uno local en aplicaciones existentes cambiando la URL base.
- Prototipado de integraciones con Lemonade: `lemonade pull loom-draft/bartowski-Inkling-2-Mini-loom` permite incorporar el modelo a un flujo Lemonade, siempre que la version de hrx-loom incluya el commit requerido.
- Banco de pruebas de inferencia multimodal en Loom: el gate `vision` esta definido para comparar la entrada de imagen contra llama.cpp, aunque el soporte de imagen no esta implementado en Loom; sirve como referencia para trabajo futuro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados en Strix Halo (gfx1151) "not yet re-measured" y que todos los gates de correccion aparecen sin medicion registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el checkpoint es Q4_K_M, pero no se indica el tamano en parametros ni el peso del fichero; el repo ocupa 0.0 GB porque solo contiene los programas Loom, no los pesos).
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma referenciada en la model card.
- Cabe en GPU de consumo: si, en Strix Halo (APU con memoria unificada); no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull`), o compilacion manual de `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput estimados: no disponibles.
- Nota de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/bartowski-Inkling-2-Mini-loom | no disponible | 40.960 tokens | Loom (desde GGUF Q4_K_M) | MIT | Borrador de runtime para Strix Halo; gates sin medir |
| bartowski/Inkling-2-Mini-GGUF | no disponible | no disponible | GGUF | MIT (heredada) | Checkpoint de origen, ejecutable en llama.cpp |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para comparar |

La unica alternativa directamente comparable es el GGUF de origen `bartowski/Inkling-2-Mini-GGUF`, que sirve de referencia de correccion para los gates de Loom. No hay datos de parametros, contexto ni rendimiento de ese checkpoint en la informacion proporcionada.

## Limitaciones y advertencias

- Es un borrador de runtime: los programas se generaron con `loom-port` `85a695125d` contra `hrx-system` `cffb8e5e85`; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos.
- Todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) estan sin re-medir en Strix Halo; no hay evidencia registrada de correccion.
- Rendimiento frente a llama.cpp sin medir en esta plataforma.
- Tool calling, sampling y reasoning effort figuran como "not determined"; no se debe asumir su funcionamiento en produccion.
- La entrada de imagen no esta soportada por Loom aunque el modelo original si la soporta.
- Concurrencia limitada a 1 peticion; no apto para cargas con paralelismo.
- Maximo de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Solo se referencia hardware AMD Strix Halo (gfx1151); no hay soporte documentado para otras GPU.
- El repo no contiene los pesos (0.0 GB): `loom-fetch` los descarga del checkpoint `bartowski/Inkling-2-Mini-GGUF` en el commit `ad66863`.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero sujeta a la licencia del modelo base (MIT segun los tags).
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Inkling-2-Mini-loom
- Modelo base (GGUF): https://huggingface.co/bartowski/Inkling-2-Mini-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
