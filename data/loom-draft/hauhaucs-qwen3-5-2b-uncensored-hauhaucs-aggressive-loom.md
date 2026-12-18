# loom-draft/HauhauCS-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-loom

## Resumen

`loom-draft/HauhauCS-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive` en cuantizacion `Q4_K_M`. No es un modelo nuevo: es una reempaquetadura del GGUF original para el runtime Loom de ROCm/hrx-system, orientada a GPUs AMD Strix Halo.

Su relevancia es de infraestructura, no de modelado: demuestra la compilacion de kernels especificos para una arquitectura concreta (Strix Halo) y publica una comparativa de rendimiento frente a llama.cpp ROCm en el mismo GGUF. El modelo subyacente es un fine-tune de 2B parametros de la familia Qwen3.5, con la uncensoring y el estilo "Aggressive" aplicados por el autor HauhauCS.

El paquete incluye un runtime en estado de borrador: los programas se generaron contra una revision concreta de ROCm/hrx-system y requieren compilar `loom-serve` desde el mismo commit de `loom-port`, ya que la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | ~2B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de la familia Qwen3.5 con aproximadamente 2.000 millones de parametros, distribuido como checkpoint GGUF en cuantizacion `Q4_K_M`. Sobre ese checkpoint, el autor HauhauCS aplico un fine-tune orientado a eliminar rechazos y con un estilo de respuesta marcado como "Aggressive"; no se dispone de datos sobre el dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

El elemento tecnico diferenciador de este repositorio no es el modelo, sino el empaquetado Loom: `loom-port` compila kernels especificos para el GGUF y el dispositivo destino (AMD Strix Halo) y genera un preset con parametros de ejecucion fijos, como `completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El preset limita la concurrencia a una peticion y el maximo de tokens de salida a 4.096. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa queda fuera de juego.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida impuesto por el preset.
- Concurrencia de 1 peticion simultanea.
- Tool calling / function calling: estado no determinado en la documentacion del paquete.
- Modo de razonamiento o thinking: estado no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo original upstream si la admite.
- Entrada y salida de audio: estado no determinado.
- Capacidades multilingues: no disponibles en la informacion del paquete.
- Muestreo: parametros no determinados en la documentacion.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta optimizado para este dispositivo concreto, con un preset de memoria fijo y espera activa de finalizaciones; es el escenario natural para el que se construyo.
- Evaluacion comparativa de runtimes: sirve para medir Loom frente a llama.cpp ROCm sobre el mismo GGUF y las mismas prompts, como hace el propio benchmark publicado.
- Prototipado de asistentes conversacionales ligeros: con 2B parametros en Q4_K_M y 40.960 tokens de contexto, es viable en un equipo de escritorio con iGPU grande para tareas de chat de un solo hilo.
- Procesamiento de documentos largos de hasta 32k tokens: el prefill medido a 32k es de 4.145,8 tok/s, lo que permite digerir documentos extensos antes de generar la respuesta.
- Integracion en pipelines de generacion de texto con API OpenAI-like: el endpoint `/v1/chat/completions` permite sustituir un cliente OpenAI por este servidor local sin cambiar el codigo de aplicacion.
- Experimentacion con modelos sin censura: el checkpoint base esta orientado a respuestas sin rechazos, util para investigacion sobre comportamiento de modelos y evaluacion de sesgos, siempre con las cautelas de licencia y calidad descritas mas abajo.
- Banco de pruebas de kernels: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`) que permiten validar los kernels generados contra implementaciones de referencia.

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411`, con el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia. Valores medianos de 6 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 140,0 | +8 % |
| Decode, contexto de 2k | 133,9 | +8 % |
| Decode, contexto de 32k | 106,7 | +5 % |
| Prefill, documento de 1k | 6.649,0 | +51 % |
| Prefill, documento de 2k | 6.337,5 | +54 % |
| Prefill, documento de 8k | 6.390,9 | +58 % |
| Prefill, documento de 16k | 5.275,1 | +37 % |
| Prefill, documento de 32k | 4.145,8 | +20 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`) figuran sin evidencia en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 2B parametros ocupa del orden de 1,5-2 GB de pesos, mas el pool de contexto configurado (40.960 tokens) y el pool de memoria fijo que reserva el preset.
- GPU objetivo: AMD Strix Halo (runners AMD DevLab Dispatch, limite de 85 W). Es el unico dispositivo para el que se han publicado mediciones.
- GPU NVIDIA: no disponible; el paquete esta construido contra ROCm/hrx-system.
- Cabe en GPU consumer: si, en iGPUs AMD Strix Halo; no hay datos para GPUs NVIDIA consumer.
- Opciones de despliegue: `loom-serve` (con `hrx-loom[hf]==0.3.0` y `loom-fetch`, o compilando `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel), Lemonade (`lemonade pull`, aunque la version publicada todavia no puede servir este paquete), y llama.cpp ROCm como referencia comparativa.
- Latencia y throughput: decode de 106,7 a 140,0 tok/s segun contexto; prefill de 4.145,8 a 6.649,0 tok/s segun tamano del documento, medidos en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive (GGUF Q4_K_M) | ~2B | no disponible | MIT | GGUF, llama.cpp | Checkpoint base sin reempaquetar; sirve en cualquier runtime GGUF |
| Este paquete Loom | ~2B | 40.960 tokens (preset) | MIT | `.loom` + `model.json`, `loom-serve` | Solo AMD Strix Halo, runtime en borrador, +5-58 % sobre llama.cpp ROCm |
| Qwen3.5-2B (base oficial) | ~2B | no disponible | no disponible | safetensors / GGUF | Modelo original sin fine-tune de uncensoring; calidad de referencia |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra ROCm/hrx-system `4804a0259e` con backports de `loom-port`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden` y `compare` figuran como "no evidence"; no hay validacion publicada de que las salidas coincidan con llama.cpp.
- Fine-tune "uncensored" y "Aggressive": el checkpoint base elimina rechazos de forma deliberada, lo que aumenta el riesgo de contenido inapropiado, sesgos y alucinaciones sin filtro. No es apto para produccion orientada al publico sin moderacion adicional.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por el preset; el benchmark de 4 streams no se midio.
- Sin soporte de imagen en Loom, pese a que el modelo upstream si la admite.
- Tool calling, razonamiento, audio y muestreo sin determinar en la documentacion.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Licencia MIT declarada en el paquete, pero conviene verificar la licencia del checkpoint base y de la familia Qwen3.5 antes de uso comercial.
- Mediciones realizadas en runners DevLab que varian entre sesiones; el margen frente a llama.cpp se calcula contra el mejor backend disponible (ROCm o Vulkan) y el ruido del mismo runner es de +-3 %.
- Roofline no calculado; no hay techo teorico publicado para interpretar los tok/s.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-loom
- Checkpoint base: https://huggingface.co/HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch run 50097372101): https://github.com/loom-fun/loom-port/actions/runs/50097372101
