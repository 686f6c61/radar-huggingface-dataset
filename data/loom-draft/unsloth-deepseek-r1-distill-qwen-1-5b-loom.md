# loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-1.5B-loom

## Resumen

`loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-1.5B-loom` es un paquete de ejecucion para el runtime Loom de AMD/ROCm que empaqueta el checkpoint GGUF `DeepSeek-R1-Distill-Qwen-1.5B-UD-Q4_K_XL.gguf` (procedente de `unsloth/DeepSeek-R1-Distill-Qwen-1.5B-GGUF`) en forma de programas `.loom` y una tarjeta `model.json`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el proceso, a partir de `ROCm/hrx-system` (`cffb8e5e85`).

El modelo subyacente es un distill de DeepSeek-R1 sobre Qwen2.5-1.5B, orientado a razonamiento con etiquetas think, con 1.500 millones de parametros y cuantizacion Q4_K_XL. La relevancia de este paquete concreto no esta en el modelo en si, sino en que ofrece una via de despliegue optimizada para GPU AMD Strix Halo (APU con memoria unificada), con un servidor compatible con la API de OpenAI (`/v1/chat/completions`) y mediciones comparativas frente a llama.cpp ROCm.

Se trata de un artefacto en estado de borrador ("draft runtime"): requiere compilar `loom-serve` desde el commit indicado, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo. Licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (destilado de DeepSeek-R1 sobre Qwen2.5-1.5B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion dinamica de Unsloth); no se indican otras variantes en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas `.loom` + `model.json` |
| Tamano del paquete | no disponible |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible OpenAI (`/v1/chat/completions`) |
| Backend | Loom sobre ROCm (AMD), dispositivo `amdgpu://` |

## Arquitectura y entrenamiento

El checkpoint base es `DeepSeek-R1-Distill-Qwen-1.5B`, un modelo de 1.5B parametros obtenido por destilacion de DeepSeek-R1 sobre la familia Qwen2.5. Es un transformer denso (no MoE) con capacidad de razonamiento explicito mediante etiquetas think, que el modelo emite antes de la respuesta final. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica de este repositorio no esta en el modelo sino en el empaquetado: `loom-port` traduce el GGUF sin modificar a programas `.loom` ejecutables por el runtime Loom de `ROCm/hrx-system`, con kernels generados y un preset de ejecucion (`completion_spin_ns=4294967295` para espera activa de finalizaciones GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado). El paquete no incluye cabecera MTP ni drafter, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto y razonamiento en un solo turno, con modo de pensamiento mediante etiquetas think (el estado de "reasoning / thinking" figura como "not determined" en la model card).
- Capacidad de matematicas y codigo heredada del destilado de DeepSeek-R1 sobre Qwen2.5-1.5B, aunque no se publican evaluaciones en este paquete.
- Servidor HTTP compatible con la API de OpenAI (`/v1/chat/completions`), consumible con `curl` o cualquier cliente OpenAI.
- Contexto de hasta 40.960 tokens por peticion (suficiente para documentos largos de hasta ~32k tokens, segun los benchmarks de prefill).
- Tool calling / function calling: no aplicable segun la model card.
- Agentes y razonamiento multi-paso: no determinado; la concurrencia es de 1 peticion, lo que limita escenarios multi-agente.
- Multilingue: no disponible (no se declaran idiomas).
- Vision y audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter).

## Casos de uso

- Razonamiento local en APU AMD Strix Halo: el paquete esta optimizado para equipos con memoria unificada AMD; permite ejecutar un modelo de razonamiento de 1.5B en local con 165,8 tok/s de decodificacion en prompt corto, adecuado para asistentes personales sin GPU dedicada.
- Procesado de documentos largos en local: con 40.960 tokens de contexto y 325,5 tok/s de prefill a 32k, sirve para resumir o extraer informacion de contratos, informes o articulos de hasta ~32k tokens en una sola pasada.
- Prototipado de pipelines con API OpenAI: al exponer `/v1/chat/completions`, se puede sustituir un endpoint en la nube por uno local sin cambiar el codigo cliente, util para pruebas de integracion y desarrollo offline.
- Generacion de codigo asistida en entornos sin conexion: el modelo hereda capacidades de codigo de Qwen2.5 y R1; con 4.096 tokens de salida maxima permite completar funciones o explicar fragmentos en un IDE local.
- Educacion y tutoria con razonamiento visible: el modo think permite mostrar el razonamiento intermedio en explicaciones de matematicas o logica, util en herramientas educativas que quieran auditar el proceso.
- Benchmarking y validacion de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm y sirve como caso de prueba reproducible para evaluar el rendimiento de Loom en Strix Halo antes de adoptarlo en produccion.
- Evaluacion de cuantizacion Q4_K_XL: permite comparar calidad y velocidad de la cuantizacion dinamica de Unsloth frente a otras variantes del mismo modelo en hardware AMD.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D03, limite de 85 W, Linux) frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 165,8 | +4 % |
| Decode tok/s, contexto 2k | 157,0 | +5 % |
| Decode tok/s, contexto 32k | 73,5 | -20 % |
| Prefill tok/s, documento 1k | 4.069,4 | -29 % |
| Prefill tok/s, documento 2k | 3.085,6 | -47 % |
| Prefill tok/s, documento 8k | 1.207,8 | -75 % |
| Prefill tok/s, documento 16k | 636,8 | -83 % |
| Prefill tok/s, documento 32k | 325,5 | -89 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 6 sesiones por fila; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin ajuste fino en ninguno de los dos motores; sin drafting en ambos. Medicion del 2026-12-20. La roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 1.5B en Q4_K_XL ocupa aproximadamente 1 GB de pesos, mas overhead del pool fijo de Loom.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unico dispositivo con mediciones publicadas; el runtime usa el backend ROCm (`amdgpu://`).
- GPU NVIDIA: no disponible; el paquete esta orientado a Loom/ROCm y no se documenta soporte CUDA.
- Cabe en GPU consumer: si, en equipos con Strix Halo; no se documenta compatibilidad con RTX 4090 u otras GPU consumer.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port), `loom-fetch` para descargar el paquete, y Lemonade (aunque la model card advierte que Lemonade todavia no puede servirlo con hrx-loom 0.3.0).
- Latencia y throughput: 165,8 tok/s de decode en prompt corto y 73,5 tok/s a 32k de contexto; prefill de 4.069,4 tok/s a 1k y 325,5 tok/s a 32k, medidos a 85 W en Strix Halo.
- Concurrencia: 1 peticion simultanea, lo que limita el throughput agregado en cargas multi-cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-1.5B-loom` | 1.5B | 40.960 | `.loom` / Loom (ROCm) | MIT | HF, 57 descargas, borrador |
| `unsloth/DeepSeek-R1-Distill-Qwen-1.5B-GGUF` | 1.5B | no disponible en la informacion | GGUF / llama.cpp, Ollama, etc. | MIT | HF, modelo base |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` | 1.5B | no disponible en la informacion | safetensors / transformers, vLLM | MIT | HF, modelo original |

El paquete Loom se diferencia de las otras dos variantes por su runtime especifico para AMD Strix Halo y su servidor compatible con OpenAI; en contrapartida, es un borrador con requisitos de compilacion manual y sin evaluaciones de calidad publicadas. Las variantes GGUF y safetensors ofrecen mayor portabilidad (llama.cpp, Ollama, vLLM, transformers) y son la opcion recomendada cuando no se dispone de hardware AMD Strix Halo.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con `loom-port 85a695125d` y requieren compilar `loom-serve` desde ese commit; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada frente a la referencia de llama.cpp.
- Rendimiento inferior en prefill: entre un 29 % y un 89 % por debajo de llama.cpp ROCm en documentos de 1k a 32k tokens, y un 20 % por debajo en decode a 32k de contexto.
- Concurrencia limitada a 1 peticion, lo que impide servir varios usuarios simultaneos sin encolar.
- Sin tool calling, sin vision, sin audio y sin decodificacion especulativa.
- Modo de razonamiento y muestreo figuran como "not determined"; no hay garantia documentada del comportamiento de las etiquetas think.
- Modelo de 1.5B: alta propension a alucinaciones en tareas de conocimiento factual y razonamiento complejo en comparacion con modelos de mayor tamano; requiere validacion humana en produccion.
- Idiomas soportados no declarados; no se garantiza calidad multilingue.
- Licencia MIT: permite uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que deben revisarse por separado.
- Mediciones realizadas en runners de DevLab que varian entre sesiones; los margenes dentro de +-3 % se consideran empate.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-1.5B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50656574075
