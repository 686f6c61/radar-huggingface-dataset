# loom-draft/turintech-Qwen3.5-4B-Artemis-loom

## Resumen

`loom-draft/turintech-Qwen3.5-4B-Artemis-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `turintech/Qwen3.5-4B-Artemis-GGUF`, en su variante `Q4_K_M`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es un port del modelo base Qwen3.5-4B-Artemis (4.000 millones de parámetros, familia Qwen3.5 de Alibaba) al runtime Loom de ROCm/hrx-system, orientado a GPUs AMD Strix Halo (APUs con memoria unificada).

El interés del paquete es de infraestructura más que de modelado: permite servir el GGUF original mediante `loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`), y el autor publica mediciones comparativas frente a llama.cpp ROCm en el mismo hardware, con mejoras de hasta el +52 % en prefill y del +4 % en decode en prompts cortos. La licencia es MIT y el repositorio ocupa 0,0 GB, lo que indica que el paquete es ligero y descarga el GGUF por separado.

Se trata de un borrador de runtime: los programas se generaron con un commit concreto de `loom-port` y requieren compilar `loom-serve` desde ese mismo commit, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4B (4.000 millones, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF base se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3.5-4B-Artemis-Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base. Por el nombre y la familia, se trata de un transformer de 4.000 millones de parametros de la serie Qwen3.5, pero no se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo original.

La aportacion tecnica del repositorio es el port a Loom: `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF sin modificar, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. El paquete se sirve con `loom-serve` usando espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional a traves de una API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset Loom.
- Salida maxima de 4.096 tokens (`max_tokens` del preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.

## Casos de uso

- Servicio local de chat en APUs AMD Strix Halo: el paquete esta pensado para ejecutarse en memoria unificada de Strix Halo con `loom-serve` o Lemonade, ofreciendo un endpoint compatible con OpenAI para aplicaciones de escritorio o prototipos.
- Evaluacion de rendimiento de runtimes: util como banco de pruebas para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, gracias a las mediciones publicadas de decode y prefill.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 2.516 tok/s en documentos de 8k, es adecuado para resumir o consultar documentos extensos en un equipo de sobremesa con GPU AMD.
- Asistentes de codigo en local: un modelo de 4B cuantizado a Q4_K_M cabe en memoria unificada y puede servir autocompletado o explicacion de codigo en entornos sin GPU NVIDIA.
- Pipelines de CI/CD con API compatible: al exponer `/v1/chat/completions`, puede integrarse como sustituto local de un endpoint en pruebas automatizadas de prompts o regresiones de calidad.
- Prototipado de agentes con una sola peticion concurrente: adecuado para desarrollo y depuracion de flujos de un solo hilo antes de escalar a un servidor con mayor concurrencia.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y las mismas prompts (mediana de 3 sesiones):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 70,7 | +4 % |
| Decode, contexto 2k | 67,5 | +4 % |
| Decode, contexto 32k | 50,8 | +3 % |
| Prefill, documento 1k | 2.670,0 | +52 % |
| Prefill, documento 2k | 2.708,4 | +45 % |
| Prefill, documento 8k | 2.516,4 | +34 % |
| Prefill, documento 16k | 1.956,9 | +13 % |
| Prefill, documento 32k | 1.367,5 | -9 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM/memoria: el GGUF Q4_K_M de un modelo de 4B ocupa aproximadamente 2,5-3 GB; en Strix Halo se usa memoria unificada, y el preset Loom reserva un pool fijo.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU de consumo: no hay datos para NVIDIA ni para GPUs AMD discretas; el runtime es ROCm/hrx-system y el paquete esta orientado a Strix Halo.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `85a695125d` de `loom-port`), Lemonade (`lemonade pull`) y `loom-fetch` para descargar el paquete.
- Latencia y throughput: 70,7 tok/s en decode con prompt corto y hasta 2.708 tok/s en prefill de 2k segun las mediciones del autor; con contexto de 32k el decode baja a 50,8 tok/s.
- Concurrencia: 1 peticion simultanea en el preset; la fila de 4 streams no tiene valor medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turintech-Qwen3.5-4B-Artemis-loom (este) | 4B | 40.960 tokens en preset Loom | 70,7 tok/s decode; 2.708 tok/s prefill en Strix Halo | MIT | Paquete Loom en HF; requiere runtime draft |
| turintech/Qwen3.5-4B-Artemis-GGUF | 4B | Hasta 65.536 en llama.cpp (`-c 65536`) | Referencia de la comparativa (llama.cpp ROCm) | MIT (segun el paquete derivado) | GGUF publico en HF |
| Qwen3.5-4B (modelo base de la familia) | 4B | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con un commit concreto de `loom-port` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea en el preset, lo que descarta cargas de servidor multi-cliente.
- Contexto efectivo de 40.960 tokens en Loom, inferior a los 65.536 configurados en la comparativa con llama.cpp.
- Entrada de imagen no soportada por Loom aunque el modelo upstream si la soporta.
- Tool calling y modo thinking no determinados; no deben asumirse en produccion.
- Decodificacion especulativa no disponible (sin cabeza MTP ni drafter).
- Idiomas soportados no disponibles; no hay evaluacion multilingue publicada.
- Rendimiento medido unicamente en Strix Halo a 85 W; no hay datos para otras GPU.
- Riesgo de alucinacion y sesgos del modelo base: no evaluados en la informacion disponible.
- Licencia MIT favorable a uso comercial, pero el estado de borrador del runtime y la ausencia de pruebas de correccion desaconsejan su uso en produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/turintech-Qwen3.5-4B-Artemis-loom
- Modelo base GGUF: https://huggingface.co/turintech/Qwen3.5-4B-Artemis-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50655087527
