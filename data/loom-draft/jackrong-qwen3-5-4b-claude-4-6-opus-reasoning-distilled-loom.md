# loom-draft/Jackrong-Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-loom

## Resumen

`loom-draft/Jackrong-Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-loom` es un paquete de despliegue para el runtime AMD Loom (`.loom` y un `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3.5-4B.Q4_K_M.gguf` del modelo base `Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-GGUF`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (solo el generador, sin LLM en el bucle) contra ROCm/hrx-system.

El modelo subyacente es un Qwen3.5 de 4.000 millones de parametros, destilado con trazas de razonamiento de Claude 4.6 Opus, en cuantizacion Q4_K_M. El paquete no es un modelo nuevo: es una distribucion de inferencia orientada a GPUs AMD Strix Halo (APU con memoria unificada) que compite con llama.cpp ROCm en velocidad de decodificacion y prefill.

Su relevancia es acotada pero concreta: demuestra como servir un GGUF de 4B en hardware AMD integrado con un runtime alternativo, con un API compatible con OpenAI y mediciones publicadas frente a llama.cpp. Es un borrador de runtime: la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 4B (segun el nombre del modelo base: Qwen3.5-4B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); el GGUF base se ejecuta con `-c 65536` en las pruebas de llama.cpp |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3.5-4B.Q4_K_M.gguf) empaquetado como `.loom` + `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: solo se conoce la familia (Qwen3.5, 4B parametros) y que el checkpoint es una destilacion de razonamiento a partir de trazas de Claude 4.6 Opus, segun el nombre del modelo. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o un proceso de destilacion supervisada concreto.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` (kernels compilados) a partir del GGUF, dirigidos a ROCm/hrx-system y pensados para Strix Halo. El paquete incluye un preset con `max_tokens` de 4.096, un pool de memoria de asignacion fija (`--pool_backing=fixed`) y la opcion `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto en chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento: el nombre del modelo indica destilacion de razonamiento, pero la model card marca el soporte de thinking como "not determined"; no se detalla el uso de etiquetas think.
- Tool calling: marcado como "not determined", sin confirmacion.
- Concurrencia: 1 peticion simultanea.
- Salida maxima: 4.096 tokens por respuesta (preset `max_tokens`).
- Contexto: 40.960 tokens por peticion.
- Vision: el modelo base la soporta, pero Loom no la implementa (marcado como no soportado).
- Audio: no aplica.
- Muestreo: marcado como "not determined".
- Decodificacion especulativa: no aplica.

## Casos de uso

- Asistente local de chat en un equipo con APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint OpenAI en `127.0.0.1:8080`, util para prototipos de aplicaciones que necesitan inferencia local sin GPU dedicada.
- Procesado de documentos largos hasta 40k tokens: el prefill medido en Loom alcanza 2.778 tok/s en documentos de 1k y 1.391 tok/s en documentos de 32k, lo que permite resumir o extraer informacion de contratos y articulos extensos en una sola peticion.
- Evaluacion comparativa de runtimes en hardware AMD: el paquete incluye metodologia y resultados frente a llama.cpp ROCm b1412, por lo que sirve como banco de pruebas reproducible para medir decodificacion y prefill en Strix Halo.
- Generacion de codigo asistida en local: un modelo Qwen3.5 de 4B cuantizado a Q4_K_M cabe en memoria unificada y puede integrarse en editores mediante el API HTTP, siempre que no se requiera tool calling (no confirmado).
- Razonamiento de un solo turno con presupuesto acotado: el preset limita la salida a 4.096 tokens, adecuado para tareas de clasificacion, extraccion estructurada o respuesta a preguntas donde no se necesita una cadena de pensamiento larga.
- Integracion en pipelines de CI para validar el runtime Loom: los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`) estan definidos y sin evidencia todavia, de modo que el paquete sirve como caso de prueba para completar esa bateria antes de pasar a produccion.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W (medido el 2026-12-20, mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 69,7 | +4 % |
| Decode tok/s, contexto 2k | 67,0 | +3 % |
| Decode tok/s, contexto 32k | 50,3 | +2 % |
| Prefill tok/s, documento 1k | 2.778,3 | +67 % |
| Prefill tok/s, documento 2k | 2.810,0 | +58 % |
| Prefill tok/s, documento 8k | 2.459,9 | +37 % |
| Prefill tok/s, documento 16k | 1.998,2 | +18 % |
| Prefill tok/s, documento 32k | 1.390,9 | -5 % |
| 4 streams, decode agregado | No medido | No aplica |
| Decodificacion especulativa, tokens aceptados | No aplica | No aplica |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence".

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (APU con memoria unificada); las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 4B ocupa del orden de 2,5-3 GB, pero la cifra no se publica en la informacion proporcionada.
- GPU recomendadas: Strix Halo es el unico dispositivo validado en la model card; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; el runtime esta construido contra ROCm/hrx-system y no se menciona soporte CUDA.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/...`) y `loom-fetch` para descargar el paquete. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
- Latencia y throughput: 69,7 tok/s de decode en prompt corto y 2.778 tok/s de prefill en 1k, segun la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3.5-4B destilado, Q4_K_M en Loom) | 4B | 40.960 tokens (preset Loom) | 69,7 tok/s decode, 2.778 tok/s prefill en Strix Halo | MIT | Hugging Face, runtime en borrador |
| llama.cpp ROCm b1412 con el mismo GGUF | 4B | 65.536 tokens (`-c 65536`) | Referencia de comparacion: Loom le supera entre +2 % y +67 % segun la fila, y queda -5 % en prefill 32k | MIT (del modelo) | Estable y ampliamente usado |
| Qwen3.5-4B base (sin destilacion de razonamiento) | 4B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correccion: los gates `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", por lo que no hay verificacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con varios usuarios.
- La vision del modelo base no esta soportada en Loom.
- Tool calling, thinking y muestreo figuran como "not determined": no se puede asumir su funcionamiento en produccion.
- Sin decodificacion especulativa (no hay cabeza MTP ni drafter para este modelo).
- El margen frente a llama.cpp en prefill de 32k es negativo (-5 %), y las diferencias de decode (+2 % a +4 %) estan cerca del ruido de medida declarado (+-3 %).
- No hay datos publicados de sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base.
- La licencia MIT del paquete aplica al empaquetado; la del modelo base debe verificarse en su repositorio.
- El repositorio tiene 275 descargas y 0 likes: es un artefacto de borrador con poca validacion comunitaria.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Jackrong-Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-loom
- Modelo base GGUF: https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50570263042
