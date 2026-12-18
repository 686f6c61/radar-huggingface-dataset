# loom-draft/HauhauCS-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-loom

## Resumen

Este repositorio no contiene un modelo entrenado por su autor, sino un paquete de ejecucion para Loom (el runtime de ROCm/hrx-system) generado a partir del checkpoint GGUF Q4_K_M de `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive`. El autor, `loom-draft`, publica los programas `.loom` y el `model.json` producidos por la herramienta `loom-port` (commit `c78994a957`) sin intervencion de ningun LLM en el proceso.

El modelo subyacente es un Qwen3.6 de 35B parametros totales con 3B activos (denominacion A3B, arquitectura MoE), en una variante afinada por HauhauCS para retirar los filtros de rechazo ("uncensored") con un estilo "Aggressive". El interes practico del paquete es que permite ejecutar ese GGUF sobre GPUs AMD Strix Halo con el runtime Loom, con mediciones comparativas frente a llama.cpp ROCm.

Es un artefacto experimental y de borrador: el propio autor advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, que las puertas de correctitud (`kernel_tests`, `golden`, `compare`) no tienen evidencia registrada y que la imagen no esta soportada en Loom aunque el modelo original si la admita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de la familia Qwen3.6; detalles de capas y atencion no disponibles |
| Parametros totales | 35B (segun la denominacion del modelo base) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `model.json` para el runtime Loom |

## Arquitectura y entrenamiento

El checkpoint base es un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token, lo que reduce el coste de inferencia a una fraccion de la de un modelo denso de su tamano. Sobre el se aplica un fine-tune de HauhauCS orientado a eliminar comportamientos de rechazo, con un estilo de respuesta etiquetado como "Aggressive". No hay informacion disponible en el repositorio sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF, DPO u otras tecnicas de alineacion.

El paquete en si no modifica los pesos: `loom-port` genera programas `.loom` y una tarjeta `model.json` que describen como ejecutar el GGUF en Loom. No hay cabecera MTP en el GGUF y no existe drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda marcada como no aplicable. El preset fija `max_tokens` en 4096, una concurrencia de 1 peticion y 40.960 tokens de contexto por peticion.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y codigo: capacidades heredadas del Qwen3.6 base, no verificadas en este paquete (las puertas de correctitud no tienen evidencia).
- Tool calling: no determinado en la model card.
- Modo de razonamiento: no determinado; el campo de esfuerzo de razonamiento se marca como no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Audio: no aplicable.
- Multilingue: no disponible.
- Decodificacion especulativa: no aplicable (sin cabecera MTP ni drafter).
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Inferencia local en GPU AMD Strix Halo: el paquete esta pensado para ejecutar el GGUF Q4_K_M en equipos con esa APU mediante `loom-serve` o Lemonade, sin depender de CUDA.
- Evaluacion comparativa de runtimes: los datos publicados (decode y prefill frente a llama.cpp ROCm) permiten usar el paquete como banco de pruebas de rendimiento en hardware AMD.
- Prototipado de asistentes conversacionales sin filtros: la variante "uncensored" encaja en entornos de investigacion donde se necesita estudiar el comportamiento del modelo sin rechazos sistematicos, siempre con revision humana.
- Servicio de chat con API OpenAI-compatible: la exposicion en `/v1/chat/completions` permite conectarlo a clientes existentes con un cambio de endpoint, aunque limitado a una peticion concurrente y 4096 tokens de salida.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion y un prefill medido de 1197,8 tok/s a 32k, es viable resumir o extraer informacion de documentos extensos en una sola pasada.
- Banco de pruebas para desarrollo de kernels: el repositorio sirve como caso de estudio de generacion automatica de kernels con `loom-port`, util para equipos que trabajen en el ecosistema Loom.
- Investigacion sobre desalineacion de seguridad: el fine-tune agresivo sin filtros es un objeto de estudio para medir sesgos y riesgos en modelos abiertos.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 71,7 | +1 % |
| Decode tok/s, contexto 2k | 69,3 | -1 % |
| Decode tok/s, contexto 32k | 51,1 | -12 % |
| Prefill tok/s, documento 1k | 1472,8 | +6 % |
| Prefill tok/s, documento 2k | 1696,0 | +20 % |
| Prefill tok/s, documento 8k | 1729,6 | +18 % |
| Prefill tok/s, documento 16k | 1484,4 | +11 % |
| Prefill tok/s, documento 32k | 1197,8 | +3 % |
| 4 streams, decode agregado | no medido | — |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Medicion del 17-12-2026 en un runner X2-LA03-S01-D01 con Linux, `loom-serve` del commit `c78994a957` y hrx-system `4804a02`; valores medianos de 3 sesiones. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion Q4_K_M y 35B parametros totales, el peso ronda los 20 GB, mas la cache KV para hasta 40.960 tokens, que anade varios GB segun el modelo.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unica plataforma validada en las mediciones publicadas.
- GPU consumer: no hay datos para RTX 4090, A100 o H100; el runtime Loom es de ROCm/hrx-system y no se documenta soporte CUDA.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Opciones de ejecucion: `--device=amdgpu://?completion_spin_ns=4294967295` para espera activa y `--pool_backing=fixed` para reservar el pool de memoria de antemano.
- Latencia y throughput: 71,7 tok/s de decode en prompt corto y hasta 1729,6 tok/s de prefill en documentos de 8k en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (Qwen3.6-35B-A3B Uncensored, Q4_K_M en Loom) | 35B totales / 3B activos | 40.960 tokens (preset) | MIT | Hugging Face, runtime Loom en borrador |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive (GGUF original) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face, ejecutable en llama.cpp |
| Qwen3.6-35B-A3B base (familia Qwen3.6) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con un commit concreto de loom-port y no funcionan con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade; requiere compilacion manual.
- Correctitud no verificada: las puertas `kernel_tests`, `golden` y `compare` figuran sin evidencia, por lo que no hay garantia de que la salida coincida token a token con la referencia de llama.cpp.
- Modelo sin filtros: el fine-tune "uncensored" y "Aggressive" elimina los rechazos, lo que aumenta el riesgo de contenido danino, sesgos y afirmaciones no verificadas; no es apto para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion: no hay evaluaciones publicadas que lo cuantifiquen; en un modelo sin alineacion de rechazo el riesgo es mayor.
- Idiomas: no se documenta que idiomas soporta el paquete.
- Concurrencia limitada a una peticion y salida maxima de 4096 tokens en el preset.
- Sin soporte de imagen en Loom, aunque el modelo base la admita.
- Sin decodificacion especulativa: no hay cabecera MTP ni drafter, lo que limita el throughput en contextos largos.
- Licencia MIT declarada en el paquete y en el modelo base; conviene verificar las condiciones del checkpoint original antes de uso comercial.
- Las mediciones se tomaron en runners distintos entre sesiones y con ruido de +-3 %, por lo que los margenes pequenos son empates.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-loom
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia de las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50103195558
