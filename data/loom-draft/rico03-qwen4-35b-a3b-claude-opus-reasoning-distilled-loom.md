# loom-draft/rico03-Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-loom

## Resumen

Paquete Loom (programas `.loom` y ficha `model.json`) para el checkpoint GGUF `Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-Q4_K_M.gguf`, publicado por el usuario `loom-draft`. No es un modelo entrenado desde cero: es un artefacto de despliegue generado con la herramienta `loom-port` (commit `85a695125d`) a partir del GGUF de `rico03`, empaquetado para el runtime Loom de AMD sobre GPUs Strix Halo (ROCm/hrx-system). El modelo subyacente, segun su nombre, corresponde a una familia Qwen4 de 35.000 millones de parametros totales con 3.000 millones activos (arquitectura MoE) y un ajuste fino destilado de razonamiento estilo Claude Opus; estos datos provienen unicamente de la nomenclatura del checkpoint y no estan verificados en la informacion disponible.

Su relevancia es de infraestructura mas que de modelado: demuestra el formato `.loom` y el servidor `loom-serve` con API compatible con OpenAI (`/v1/chat/completions`), ofreciendo en Strix Halo a 85 W una decodificacion de 60,2 tok/s en prompt corto y 58,6 tok/s con 32k de contexto, un 11-18 % por encima de llama.cpp ROCm en decodificacion, aunque un 84-85 % por debajo en prefill (171-175 tok/s frente al mejor llama.cpp). Es un runtime en estado de borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia sin compilar `loom-serve` desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre `35B-A3B`; no confirmada en la informacion disponible) |
| Parametros totales | 35.000 millones (segun nomenclatura del checkpoint) |
| Parametros activos | 3.000 millones (segun nomenclatura del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras variantes en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica los pesos: distribuye el GGUF `Q4_K_M` sin cambios y anade programas `.loom` generados automaticamente por `loom-port` (sin LLM en el bucle) contra ROCm/hrx-system `cffb8e5e85` con backports de runtime. La arquitectura del modelo subyacente es, por la nomenclatura `Qwen4-35B-A3B`, un transformer con mezcla de expertos de 35B totales y 3B activos, sometido a un ajuste fino de destilacion de razonamiento a partir de trazas de Claude Opus segun el nombre del checkpoint. No hay en la informacion disponible datos de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

La innovacion tecnica del artefacto es el propio runtime Loom: ejecucion con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria de respaldo fijo (`--pool_backing=fixed`), que es la configuracion con la que se midieron los rendimientos declarados. El paquete no incluye cabecera MTP ni drafter, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style `/v1/chat/completions`.
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / thinking mode: no determinado (el nombre del checkpoint sugiere ajuste de razonamiento, sin confirmar).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta segun la model card.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en GPU Strix Halo: el modelo cabe en un equipo de escritorio con memoria unificada y sirve chat via `/v1/chat/completions` con 40.960 tokens de contexto, util para prototipos sin GPU de datacenter.
- Procesamiento de documentos largos de hasta 32k tokens: el benchmark muestra decodificacion estable (58,6 tok/s a 32k), aunque el prefill es lento (171,3 tok/s), por lo que conviene para cargas de pocas peticiones y documentos medianos.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye metodologia y resultados reproducibles (DevLab Dispatch, runner X2-LA03-S03-D03), sirviendo como referencia para medir el runtime en hardware AMD.
- Integracion en Lemonade o clientes compatibles con OpenAI: cualquier cliente que hable el protocolo de chat completions puede apuntar a `http://127.0.0.1:8080` sin cambios de codigo.
- Desarrollo de pipelines de razonamiento destilado: el ajuste fino orientado a razonamiento del checkpoint permite experimentar con tareas de analisis paso a paso, siempre que se valide la calidad, ya que no hay benchmarks publicados.
- Uso en investigacion sobre runtimes alternativos en ROCm: el paquete documenta comandos de compilacion (`bazel build`), flags de servidor y comparativas, adecuado para equipos que estudien el rendimiento de motores de inferencia en APUs AMD.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribucion interna, con la cautela de que el modelo base puede tener condiciones propias no detalladas aqui.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `b1413` en AMD Strix Halo a 85 W (mediana de 3 sesiones; margen dentro de +-3 % considerado empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 60,2 | +11 % |
| Decode tok/s, contexto 2k | 59,1 | +11 % |
| Decode tok/s, contexto 32k | 58,6 | +18 % |
| Prefill tok/s, documento 1k | 175,5 | -84 % |
| Prefill tok/s, documento 2k | 174,7 | -84 % |
| Prefill tok/s, documento 8k | 173,6 | -85 % |
| Prefill tok/s, documento 16k | 172,2 | -85 % |
| Prefill tok/s, documento 32k | 171,3 | -85 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correctitud del paquete (`kernel_tests`, `golden`, `compare`) figuran sin evidencia.

## Requisitos de hardware

- VRAM/memoria: no disponible de forma explicita; un GGUF Q4_K_M de 35B totales ronda los 20-22 GB de pesos, mas overhead de contexto, lo que encaja en la memoria unificada de Strix Halo.
- GPU objetivo: AMD Strix Halo (DevLab Dispatch runner X2-LA03-S03-D03, Linux, limite de 85 W). No hay datos para NVIDIA u otras GPUs.
- GPU consumer: no hay evidencia de ejecucion en RTX 4090 u otras; el paquete esta generado para el backend `amdgpu://` de Loom.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde loom-port `85a695125d`), Lemonade (`lemonade pull loom-draft/...`), con la advertencia de que las versiones publicadas no sirven aun estos programas.
- Throughput: 60,2 tok/s de decode en prompt corto y 171-175 tok/s de prefill segun documento; latencia no reportada de forma separada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B Q4_K_M en Loom) | 35B totales / 3B activos | 40.960 tokens | MIT | Hugging Face (99 descargas) |
| rico03/Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-GGUF | 35B totales / 3B activos | no disponible | no disponible | Hugging Face (modelo base) |
| llama.cpp ROCm `b1413` sirviendo el mismo GGUF | 35B totales / 3B activos | 65.536 tokens configurados (`-c 65536`) | MIT (herramienta) | GitHub |

La comparativa de rendimiento entre Loom y llama.cpp esta en la seccion de benchmarks. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: `hrx-loom` 0.3.0 y Lemonade publicados no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Solo 1 peticion concurrente; no apto para cargas con paralelismo alto sin cambios.
- Prefill entre un 84 % y un 85 % mas lento que llama.cpp, lo que penaliza el procesamiento de documentos largos.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden` y `compare` no tienen resultados; la salida no esta verificada token a token frente a llama.cpp.
- Tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "no determinado".
- Entrada de imagen no soportada por Loom aunque el modelo original la tenga.
- Sin benchmarks de calidad publicados: riesgo de alucinacion y sesgos no cuantificado.
- Idiomas soportados no disponibles.
- Licencia MIT del paquete, pero las condiciones del modelo base y del ajuste destilado no se detallan; verificar antes de uso comercial.
- Hardware validado unicamente en AMD Strix Halo; comportamiento en otras GPUs desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/rico03-Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-loom
- Modelo base: https://huggingface.co/rico03/Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50637177608
