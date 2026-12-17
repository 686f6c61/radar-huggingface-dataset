# loom-draft/bartowski-MiMo-V2.6-Distill-Qwen-9B-loom

## Resumen

`loom-draft/bartowski-MiMo-V2.6-Distill-Qwen-9B-loom` es un paquete de ejecucion (formato `.loom`) generado por la herramienta `loom-port` para el runtime Loom de AMD, orientado a acelerar por GPU el checkpoint GGUF `bartowski/MiMo-V2.6-Distill-Qwen-9B-GGUF` (`MiMo-V2.6-Distill-Qwen-9B-Q4_K_M.gguf`). No es un modelo entrenado desde cero ni un fine-tune: es una reempaquetacion del GGUF base en programas `.loom` y una tarjeta `model.json`, sin intervencion de un LLM en el bucle de generacion.

El modelo subyacente es MiMo-V2.6-Distill-Qwen-9B, una destilacion de 9.000 millones de parametros de la familia MiMo de Xiaomi sobre una base Qwen, cuantizada en Q4_K_M. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion, un maximo de 4.096 tokens de salida y concurrencia de una sola peticion.

Su relevancia es de nicho: sirve para ejecutar el modelo en GPUs AMD via ROCm/hrx-system (objetivo declarado: Strix Halo, gfx1151) sin pasar por llama.cpp. Es un runtime en estado de borrador (draft) y el propio autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, destilacion de Qwen; no confirmado en la informacion) |
| Parametros totales | 9B (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `weights.loom` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Version de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `c78994a957`, contra ROCm/hrx-system `4804a0259e` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo MiMo-V2.6-Distill-Qwen-9B: no se detallan capas, atencion, tipo de destilacion ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico confirmado es que el checkpoint de origen es un GGUF de 9B cuantizado en Q4_K_M y que el paquete Loom se genera a partir de el sin modificarlo ("unmodified GGUF checkpoint").

La innovacion tecnica relevante esta en el runtime, no en el modelo: `loom-port` compila el GGUF a programas `.loom` especificos para el backend AMD/ROCm, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete incluye `llm_config.json`, `tokenizer.json`, `model.json` con hashes sha256 verificados por `loom-fetch`, e `info.json` con mediciones y evidencias de gates.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: estado "no determinado" en la informacion del paquete.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene, segun la tarjeta).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, etc.): estado "no determinado".
- Concurrencia: 1 peticion concurrente.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Inferencia local en GPU AMD Strix Halo: ejecutar el modelo de 9B en un Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve` o Lemonade, aprovechando el backend ROCm/hrx-system en lugar de llama.cpp. Adecuado para entornos donde el hardware AMD es la unica GPU disponible.
- Chat interactivo con contexto largo: la ventana de 40.960 tokens permite mantener conversaciones multi-turno extensas o procesar documentos de decenas de miles de tokens en una sola peticion, con salida limitada a 4.096 tokens.
- Prototipado de aplicaciones con API OpenAI: el endpoint `/v1/chat/completions` permite sustituir un cliente OpenAI por `http://127.0.0.1:8080` sin cambiar el codigo de la aplicacion, util para pruebas de integracion en local.
- Evaluacion de la cadena de herramientas Loom: el paquete sirve como caso de prueba para desarrolladores que quieran validar `loom-port`, `loom-fetch` y `loom-serve` con un modelo de 9B real, incluyendo los gates de correctitud (kernel_tests, golden, compare, kl, consistency, sampling, logits).
- Procesamiento de documentos en un unico paso: con 40.960 tokens de contexto, tareas de resumen, extraccion o clasificacion sobre documentos largos caben en una peticion, siempre que la salida no supere 4.096 tokens.
- Desarrollo y depuracion de kernels ROCm: los gates `kernel_tests` y `kl` comparan la implementacion generada contra llama.cpp y contra la matematica exacta en f32, lo que convierte al paquete en un banco de pruebas para validar kernels de atencion y muestreo en AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de correctitud aparecen como "not yet re-measured". Tampoco hay datos de MMLU, HumanEval, GSM8K ni similares para el modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un checkpoint de 9B en Q4_K_M ocupa aproximadamente 5-6 GB de pesos, a lo que hay que sumar el pool de memoria del runtime (reservado de forma fija con `--pool_backing=fixed`) y la cache KV para hasta 40.960 tokens.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend `amdgpu://` via ROCm/hrx-system.
- Otras GPU: no se documentan; el paquete esta generado especificamente para el runtime Loom sobre AMD.
- Cabe en GPU de consumo: si, en principio, en GPUs con al menos 8-12 GB de memoria unificada o dedicada, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/bartowski-MiMo-V2.6-Distill-Qwen-9B-loom`). llama.cpp, vLLM, Ollama y TGI no son compatibles con el formato `.loom`; para ellos habria que usar el GGUF original de bartowski.
- Latencia y throughput: no disponibles (sin mediciones registradas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/bartowski-MiMo-V2.6-Distill-Qwen-9B-loom` | 9B | 40.960 tokens | `.loom` (Loom/AMD) | MIT | Paquete de runtime, draft, sin mediciones |
| `bartowski/MiMo-V2.6-Distill-Qwen-9B-GGUF` | 9B | no disponible | GGUF | MIT (segun este paquete) | Checkpoint de origen, compatible con llama.cpp |
| Otros modelos de 9B en GGUF (p. ej. familia Qwen 2.5 7B/14B) | 7-14B | variable | GGUF | variable | No disponible en la informacion proporcionada |

La comparativa se limita al checkpoint de origen, que es el mismo modelo en otro formato. No hay datos de rendimiento ni de modelos alternativos en la informacion disponible para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Sin evidencia de correctitud: todos los gates (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, sampling, logits, decision) aparecen como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento en Strix Halo: no se puede confirmar latencia ni throughput.
- Capacidades sin determinar: tool calling, modo thinking y muestreo figuran como "not determined"; no se debe asumir que funcionen en produccion.
- Sin soporte de imagen: aunque el modelo upstream tiene vision, Loom no la soporta en este paquete.
- Concurrencia limitada a una peticion: no apto para servir cargas concurrentes sin escalado horizontal.
- Salida maxima de 4.096 tokens: insuficiente para tareas que requieran respuestas muy largas.
- Idiomas no documentados: no hay lista de idiomas soportados en la informacion.
- Licencia MIT: permite uso comercial, pero el paquete hereda las condiciones del checkpoint de origen; conviene verificar la licencia del modelo base MiMo-V2.6-Distill-Qwen-9B en su repositorio original.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo destilado de 9B, cabe esperar el comportamiento tipico de su clase, pero no hay datos.
- Dependencia de hardware AMD: el paquete esta compilado para el backend `amdgpu://` de ROCm/hrx-system; no es portable a NVIDIA ni a CPU sin regenerar el paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-MiMo-V2.6-Distill-Qwen-9B-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
