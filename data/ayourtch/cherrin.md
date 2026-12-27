# ayourtch/cherrin

## Resumen

`ayourtch/cherrin` es un conjunto de pesos cuantizados publicados bajo licencia Apache 2.0 del modelo base `thinkingmachines/Inkling-2-Mini`, una arquitectura MoE con 26.400 millones de parametros totales, 8 de 128 expertos activos por token y un nucleo "looped" de 3 pasadas (`inkling2_loop`). El autor, `ayourtch`, los genera desde cero a partir de la publicacion BF16 del modelo base usando datos publicos, en un formato propietario denominado `FV51MAC1`, pensado para su motor de inferencia en Rust llamado **cherrin**.

La relevancia practica del repositorio no esta en el modelo en si, sino en el empaquetado: ofrece dos builds cuantizados de 7,092 GB (`cherrin-big`, 2,0 bpw uniformes) y 4,830 GB (`cherrin-a1`, tasa mixta de 1,33 bpw) que caben en GPUs de consumo de 12 GB y en Macs de 16 GB de memoria unificada. El motor incluye cabeza especulativa de borrador (MTP), codificador de vision para la variante multimodal de Inkling-2-Mini y servicio compatible con la API de OpenAI.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, se creo y actualizo el 27 de diciembre de 2026, y la model card no incluye informacion sobre idiomas soportados ni sobre el pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo de 3 pasadas en bucle (`inkling2_loop`), 8 de 128 expertos activos |
| Parametros totales | 26,4 B (segun la model card del modelo base) |
| Parametros activos | No disponible (la model card indica 8 de 128 expertos, sin cifra de parametros activos) |
| Longitud de contexto | 65.536 tokens (configuracion de ejemplo del motor con `--context 65536`); en GPU se reporta una ejecucion con ~18,8K de contexto |
| Tipos de cuantizacion | Formatos propietarios `FV51MAC1`: `cherrin-big` a 2,0 bpw uniformes y `cherrin-a1` a tasa mixta de 1,33 bpw; KV cache cuantizable a 8 bits (`--kv-bits 8`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `cherrin-*.weights` (formato nativo `FV51MAC1`, no safetensors ni GGUF) |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Biblioteca declarada | `trellis` |
| Tamano de los artefactos | `cherrin-big.weights`: 7.091.857.408 B (7,092 GB); `cherrin-a1.weights`: 4.829.752.576 B (4,830 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 26,4 B de parametros totales, 128 expertos de los que se activan 8 por token, y un nucleo que aplica tres pasadas en bucle sobre el bloque principal antes de producir la salida. Esta estructuracion por capas repetidas reduce el numero de capas distintas manteniendo profundidad funcional, a costa de un mayor coste de computo por token frente a un transformer plano de igual numero de parametros.

Sobre el entrenamiento del modelo base no hay datos en la informacion disponible: no se especifican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o etapas de post-entrenamiento. Lo que si documenta la model card es el proceso de cuantizacion: los pesos se derivan integramente de la publicacion BF16 de Inkling-2-Mini usando unicamente datos publicos, en un enfoque que el autor califica de "clean-room". Se preservan la cabeza de borrador especulativo (MTP) y el codificador de vision, lo que permite al motor aplicar decodificacion especulativa y procesar imagenes. La cuantizacion en `cherrin-a1` usa una asignacion de bits en tasa mixta de 1,33 bpw, con presupuesto discreto mas ajustado en las capas que la autora considera menos sensibles, mientras que `cherrin-big` mantiene 2,0 bpw uniformes.

## Capacidades

- Generacion de texto y razonamiento en un solo turno, evaluado en MMLU-Pro y MATH-500.
- Generacion de codigo (HumanEval) y resolucion de problemas matematicos (GSM8K, MATH-500).
- Seguimiento de instrucciones con formato estricto (IFEval).
- Llamada a funciones y herramientas (BFCL), con 80,0 % en `cherrin-big` sobre 30 tareas.
- Servicio compatible con la API de OpenAI a traves de `cherrin serve`, lo que facilita integrarlo en clientes y frameworks existentes.
- Decodificacion especulativa mediante cabeza de borrador/MTP incluida en la descarga.
- Vision: la descarga incluye el codificador de vision de Inkling-2-Mini (el motor lo integra).
- Contexto extenso: configuracion de 65.536 tokens con KV cache de 8 bits.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en portatiles Apple silicon de 16 GB: `cherrin-a1` (4,83 GB) con KV cache de 8 bits y contexto de 65.536 tokens cabe en memoria unificada y ofrece 32,1 tok/s de decodificacion en M4 con el borrador desactivado, suficiente para asistentes de codigo interactivos sin salida a la nube.
- Servicio en GPU de gama de consumo de 12 GB: la model card indica explicitamente que `cherrin-a1` cabe en GPUs de 12 GB, lo que permite desplegar un asistente privado en una estacion de trabajo con una sola tarjeta.
- Automatizacion de atencion al cliente: el formato de chat con plantilla de mensajes y la ventana de 65.536 tokens permiten conversaciones multi-turno con politicas e historial largos, servidas por un endpoint compatible con OpenAI.
- Generacion de codigo asistida con llamada a herramientas: el 93,3 % en HumanEval y el soporte de function calling lo hacen apto para agentes de edicion de repositorio que leen ficheros, ejecutan parches y consultan APIs mediante herramientas.
- Agentes multi-paso con presupuesto limitado: `cherrin-big` obtiene 80,0 % en BFCL sobre 30 tareas, lo que permite orquestar flujos de dos o tres pasos con verificacion cuando no se necesita un modelo mayor.
- Procesamiento de documentos largos en local: con 65.536 tokens de contexto y KV a 8 bits se pueden resumir contratos, informes tecnicos o expedientes completos en una pasada, sin fragmentacion, en un equipo sin GPU dedicada.
- Evaluacion y benchmarking reproducible: el repositorio documenta un arnes de 180 tareas (6 benchmarks x 30) con `temperature=0` y `seed=0`, reutilizable como referencia interna para comprobar regresiones al cambiar de cuantizacion o de motor.
- Despliegue en hardware ARM de escritorio con GPU integrada (DGX Spark GB10): con borrador activo se miden 101-145 tok/s de decodificacion y 477-518 tok/s de lectura de prompt, cifras utiles para aplicaciones por lotes.

## Benchmarks y rendimiento

Los datos provienen del arnes de 180 tareas del autor (6 benchmarks x 30 tareas, decodificacion voraz con `temperature=0`, `seed=0`, `max_tokens=4096`), todos ejecutados a traves del mismo endpoint `cherrin serve`:

| Benchmark (30 tareas cada uno) | `cherrin-big` (7,09 GB) | Neutrino-2 (4,84 GB) | `cherrin-a1` (4,83 GB) |
|---|---:|---:|---:|
| GSM8K | 100,0 % (30/30) | 100,0 % (30/30) | 96,7 % (29/30) |
| HumanEval | 93,3 % (28/30) | 90,0 % (27/30) | 93,3 % (28/30) |
| IFEval | 96,7 % (29/30) | 90,0 % (27/30) | 96,7 % (29/30) |
| MMLU-Pro | 80,0 % (24/30) | 80,0 % (24/30) | 73,3 % (22/30) |
| BFCL | 80,0 % (24/30) | 80,0 % (24/30) | 66,7 % (20/30) |
| MATH-500 | 93,3 % (28/30) | 93,3 % (28/30) | 70,0 % (21/30) |
| Media (180 tareas) | 90,56 % | 88,89 % | 82,78 % |

Fidelidad de logits frente a Inkling-2-Mini en BF16 (`cherrin compare`, 125 pasos por prompt):

| Prompt | KL de `cherrin-a1` | Coincidencia Top-1 |
|---|---:|---:|
| `tests/reference/short.json` (23 tokens) | 0,2477 | 80,8 % |
| `tests/reference/long.json` (1.969 tokens) | 0,1276 | 93,6 % |
| `tests/reference/code.json` (2.937 tokens) | 0,2293 | 80,8 % |

Velocidad medida por el autor:

| Hardware y modo | Modelo | Decodificacion | Lectura de prompt |
|---|---|---:|---:|
| Apple M4 (Metal, `--kv-bits 8`, contexto 65.536, `--draft off`) | `cherrin-a1` (4,83 GB) | 32,1 tok/s | 190,3 tok/s (prompt de 8K) |
| Apple M4 (Metal, `--kv-bits 8`, contexto 65.536, `--draft off`) | Neutrino-2 (4,84 GB) | 23,0 tok/s | ~104 tok/s (prompt de 8K) |
| NVIDIA DGX Spark GB10 (CUDA, `--kv-bits 8`, `--draft on`, ~18,8K de contexto) | `cherrin-a1` (4,83 GB) | 101-145 tok/s | 477-518 tok/s |

## Requisitos de hardware

- Memoria para pesos: 7,09 GB para `cherrin-big` y 4,83 GB para `cherrin-a1`. Con KV cache de 8 bits y contexto de 65.536 tokens hay que anadir la memoria de la cache, cuya cifra exacta no se publica.
- Consumer GPU: `cherrin-a1` esta declarado para GPUs de 12 GB; `cherrin-big` requiere mas de 7 GB solo en pesos, por lo que una tarjeta de 12 GB es el minimo razonable y 16 GB o mas deja margen para cache y contexto largo.
- Apple silicon: `cherrin-a1` cabe con holgura en Macs de 16 GB de memoria unificada, segun la model card; `cherrin-big` necesita un equipo de 16 GB o superior con contexto reducido.
- GPU de centro de datos: no hay datos especificos para A100 ni H100, pero el motor soporta CUDA y se ha medido en un DGX Spark GB10 con resultados de 101-145 tok/s.
- Backends de despliegue: el repositorio usa exclusivamente el motor **cherrin** (Rust) en modo `chat` o `serve` compatible con OpenAI. No se publican pesos en safetensors ni GGUF, por lo que vLLM, llama.cpp, Ollama y TGI no son compatibles en el estado actual.
- Descarga e integridad: `cherrin download` recupera pesos, tokenizador compartido, cabeza especulativa/MTP y codificador de vision, reanuda descargas interrumpidas y verifica sumas SHA-256.

## Comparativa con modelos similares

La unica alternativa con datos en la informacion disponible es Neutrino-2, comparada por el propio autor en el mismo arnes:

| Modelo | Tamano del fichero | Contexto | Media en 180 tareas | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `cherrin-big` | 7,092 GB | 65.536 tokens | 90,56 % | Apache 2.0 | Repositorio `ayourtch/cherrin` |
| `cherrin-a1` | 4,830 GB | 65.536 tokens | 82,78 % | Apache 2.0 | Repositorio `ayourtch/cherrin` |
| Neutrino-2 | 4,84 GB | No disponible | 88,89 % | No disponible | No disponible |
| `thinkingmachines/Inkling-2-Mini` (BF16) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

`cherrin-big` gana a Neutrino-2 en HumanEval (+3,3 puntos) e IFEval (+6,7 puntos) y empata en GSM8K, MATH-500, MMLU-Pro y BFCL, a cambio de 2,25 GB mas de pesos. La diferencia de `cherrin-a1` frente a Neutrino-2 es sobre todo el tamano (12,2 MB menos) y la velocidad (+40 % de decodificacion y +83 % de prefill en M4), con un coste claro en MATH-500 y BFCL.

## Limitaciones y advertencias

- Los benchmarks publicados son de 30 tareas por benchmark y la licencia de los datos de evaluacion no se detalla; son insuficientes para conclusiones estadisticamente firmes.
- `cherrin-a1` pierde enteros frente a `cherrin-big` en MATH-500 (93,3 % frente a 70,0 %) y BFCL (80,0 % frente a 66,7 %), por lo que la cuantizacion a 1,33 bpw no es adecuada para tareas matematicas o agenticas exigentes.
- La coincidencia Top-1 frente al BF16 llega a bajar al 80,8 % en prompts cortos y de codigo, lo que implica divergencias de logits y mayor probabilidad de alucinacion en tareas sensibles al detalle numerico o al identificador exacto.
- Los pesos solo existen en el formato propietario `FV51MAC1` y requieren el motor `cherrin` para ejecutarse; no hay ruta de conversion publicada ni soporte de safetensors o GGUF.
- El repositorio tiene 0 descargas y 0 likes, se creo y actualizo el mismo dia y no declara pipeline ni idiomas: el ecosistema de usuarios y herramientas asociadas esta, a efectos practicos, practicamente inexistente.
- El proceso de cuantizacion es "clean-room" sobre datos publicos, pero no hay informacion sobre validaciones independientes de seguridad, sesgos o toxicidad.
- La licencia Apache 2.0 es permisiva para uso comercial, republicacion y modificacion; el modelo base tambien es Apache 2.0, por lo que no hay restricciones de licencia conocidas, aunque conviene conservar ambos avisos de licencia.
- Las cifras de velocidad proceden de un M4 y un DGX Spark GB10, con `--draft off` en el primer caso y `--draft on` en el segundo: no son comparables entre si ni extrapolables a otras configuraciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ayourtch/cherrin
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor de inferencia cherrin (Rust): https://github.com/ayourtch-llm/cherrin
- Paper, blog y demo: no disponible
