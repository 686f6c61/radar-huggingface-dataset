# loom-draft/LiquidAI-LFM2.5-VL-1.6B-loom

## Resumen

`loom-draft/LiquidAI-LFM2.5-VL-1.6B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `LiquidAI/LFM2.5-VL-1.6B-GGUF`, concretamente la cuantizacion `LFM2.5-VL-1.6B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y no es un modelo nuevo: es una compilacion de los kernels y el grafo de ejecucion del modelo de LiquidAI para el runtime Loom sobre GPUs AMD (ROCm/hrx-system), orientado a Strix Halo.

El modelo subyacente es un modelo de vision-lenguaje de 1,6 mil millones de parametros de LiquidAI. La aportacion del paquete es de infraestructura: permite servir el GGUF con `loom-serve` y con Lemonade exponiendo una API compatible con OpenAI (`/v1/chat/completions`), con una ventana de contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida.

Su relevancia ahora es acotada y experimental: el propio autor lo marca como runtime en borrador (generado con `loom-port` commit `85a695125d`), y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin recompilar `loom-serve`. Ademas, en esta compilacion la entrada de imagen no esta soportada, por lo que se pierde la capacidad multimodal del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI LFM2.5-VL-1.6B; el paquete solo documenta el grafo Loom) |
| Parametros totales | 1,6 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`LFM2.5-VL-1.6B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Backend | Loom sobre ROCm/hrx-system, dispositivo AMD (Strix Halo) |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas del modelo LiquidAI. Lo unico documentado es el empaquetado: `loom-port` (commit `85a695125d`, generador sin LLM en el bucle) traduce el GGUF original a programas `.loom` ejecutables por `loom-serve`, construido contra ROCm/hrx-system `cffb8e5e85` con backports del propio `loom-port`.

El checkpoint GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible en ninguna de las dos implementaciones comparadas. El paquete tampoco aplica modo de razonamiento ni esfuerzo de razonamiento (marcados como no aplicables).

## Capacidades

- Generacion de texto multimodal en el modelo original; en esta compilacion Loom la entrada de imagen no esta soportada.
- API HTTP compatible con OpenAI (`/v1/chat/completions`) con `model`, `messages` y respuesta en formato chat.
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia limitada a una peticion simultanea.
- Tool calling / function calling: no determinado en la model card.
- Muestreo (sampling): no determinado.
- Razonamiento / thinking: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Audio: no aplicable.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio local de chat en GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, util para integrar un asistente de texto en un equipo con GPU integrada AMD sin depender de CUDA.
- Procesamiento de documentos largos de texto: con 40.960 tokens de contexto y un prefill medido de hasta 10.236 tok/s en documentos de 8k, es adecuado para resumir, extraer datos o responder preguntas sobre contratos, informes o logs extensos.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir Loom frente a llama.cpp ROCm sobre el mismo GGUF, con las cifras publicadas de decode y prefill.
- Prototipado de pipelines RAG: el limite de 4.096 tokens de salida y el contexto de 40k permiten generar respuestas largas a partir de fragmentos recuperados, siempre que no se necesite paralelismo.
- Integracion en aplicaciones con SDK de OpenAI: al respetar el esquema `/v1/chat/completions`, se puede apuntar un cliente existente a `http://127.0.0.1:8080` sin cambiar el codigo de la aplicacion.
- Experimentacion con el ecosistema Loom: el paquete incluye instrucciones para recompilar `loom-serve` desde el commit del generador, lo que lo hace util para desarrolladores que quieran probar el runtime en borrador antes de su release.
- Analisis de texto en entornos con restricciones de licencia: la licencia MIT del paquete y del modelo base facilita su uso y redistribucion en proyectos comerciales.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Valores medianos de 6 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 224,9 | -5 % |
| Decode, contexto de 2k | 218,5 | -1 % |
| Decode, contexto de 32k | 126,2 | -20 % |
| Prefill, documento de 1k | 9.756,5 | +26 % |
| Prefill, documento de 2k | 9.450,1 | +20 % |
| Prefill, documento de 8k | 10.236,1 | +43 % |
| Prefill, documento de 16k | 7.470,5 | +25 % |
| Prefill, documento de 32k | 3.238,9 | -33 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia relevante: Loom se sirve con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. No se calculo el techo roofline. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso Q4_K_M de un modelo de 1,6B ocupa del orden de 1 GB, aunque la model card no publica cifra de memoria.
- GPU objetivo documentada: AMD Strix Halo (APU con memoria unificada), en runners AMD DevLab Dispatch a 85 W.
- Backend: ROCm/hrx-system; no se menciona soporte CUDA ni Vulkan en esta compilacion.
- Cabe en GPU de consumo: si, en GPUs AMD con ROCm; no hay datos para NVIDIA.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de `loom-port`) y Lemonade (`lemonade pull loom-draft/LiquidAI-LFM2.5-VL-1.6B-loom`). No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Rendimiento: 224,9 tok/s de decode en prompt corto, 218,5 tok/s a 2k de contexto y 126,2 tok/s a 32k; prefill entre 3.238,9 y 10.236,1 tok/s segun longitud del documento.
- Estado de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como sin evidencia, por lo que no hay validacion publicada frente a la referencia de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/LiquidAI-LFM2.5-VL-1.6B-loom` | 1,6B | 40.960 | Loom (`.loom` + `model.json`) | MIT | Runtime en borrador, solo AMD ROCm, sin imagen |
| `LiquidAI/LFM2.5-VL-1.6B-GGUF` | 1,6B | no disponible | GGUF | MIT (segun el paquete) | Modelo base; soporta entrada de imagen |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 1,6B | 65.536 configurados en el benchmark | GGUF | MIT | Referencia de rendimiento: gana en decode a 32k y prefill a 32k |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `85a695125d`; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos sin recompilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay garantia publicada de que la salida coincida con la matematica exacta del modelo.
- Entrada de imagen no soportada en Loom, aunque el modelo original es de vision-lenguaje.
- Concurrencia de una sola peticion: no apto para cargas con multiples usuarios simultaneos.
- Limite de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Rendimiento inferior a llama.cpp en decode con contexto largo (-20 % a 32k) y en prefill de 32k (-33 %).
- Tool calling y muestreo sin determinar; razonamiento y decodificacion especulativa no aplicables.
- Idiomas soportados no disponibles; riesgo de alucinacion no evaluado en la informacion proporcionada.
- Dependencia de hardware: solo documentado para AMD Strix Halo con ROCm; no hay datos de funcionamiento en otras GPUs.
- Licencia MIT: sin restricciones conocidas para uso comercial, pero el modelo base y el runtime deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-VL-1.6B-loom
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50576632834
- `info.json` con throughput bruto y fuentes de medicion: incluido en el repositorio del paquete
