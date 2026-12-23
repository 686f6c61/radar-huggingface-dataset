# loom-draft/bartowski-Qwen_Qwen3.5-9B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3.5-9B-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado de nuevo. Empaqueta el checkpoint GGUF `Qwen_Qwen3.5-9B-Q4_K_M.gguf` de bartowski (derivado de Qwen3.5-9B) como programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` sin intervencion de un LLM en el proceso. El objetivo es servir el modelo en GPUs AMD, en concreto los aceleradores Strix Halo, con un runtime propio de ROCm/hrx-system.

La relevancia de este repositorio es acotada pero tecnica: documenta una alternativa de inferencia a llama.cpp en hardware AMD con mediciones reproducibles (decode y prefill a distintos tamanos de contexto) y expone el estado de madurez del runtime. Se trata de un borrador publicado como `draft runtime`, con 122 descargas y cero likes en el momento de la consulta, y con gates de correccion aun sin evidencia.

El modelo subyacente es un transformer de aproximadamente 9.000 millones de parametros, cuantizado en Q4_K_M, con una ventana de contexto de 40.960 tokens por peticion y una concurrencia de 1 peticion simultanea en el preset incluido. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | ~9B (segun el nombre del checkpoint base); cifra exacta no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom); contexto de entrenamiento del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones disponibles en el repo base de bartowski, no en este paquete |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen_Qwen3.5-9B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (`max_tokens` del preset) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI: `/v1/chat/completions` en `127.0.0.1:8080` |
| Tamano del repo | 0,0 GB reportados en Hugging Face (inconsistente con un GGUF Q4_K_M de ~5-6 GB; dato no fiable) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es un artefacto de empaquetado. El checkpoint de origen es `bartowski/Qwen_Qwen3.5-9B-GGUF`, una conversion a GGUF de Qwen3.5-9B en cuantizacion Q4_K_M, y el paquete Loom se genera con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: Loom compila programas especificos por modelo (`.loom`) en lugar de interpretar el GGUF en tiempo de ejecucion, y expone opciones de servicio como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El preset no incluye decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que `speculative decoding` figura como no aplicable.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de prompts largos: el preset admite hasta 40.960 tokens por peticion, con prefill medido hasta 32k tokens.
- Salida limitada a 4.096 tokens por respuesta en el preset.
- Tool calling / function calling: no determinado en la model card (`?`).
- Razonamiento / modo thinking: no determinado en la model card (`?`); no se han publicado datos sobre etiquetas think en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada o salida de audio: no aplicable.
- Sampling: no determinado.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Concurrencia: 1 peticion simultanea en el preset publicado.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` o Lemonade en equipos con iGPU Strix Halo, ofreciendo un endpoint compatible con OpenAI en `127.0.0.1:8080` sin depender de CUDA.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1.434,5 tok/s en documentos de 1k tokens (1.229,4 tok/s a 16k y 974,5 tok/s a 32k), es adecuado para resumir o extraer informacion de contratos, informes o expedientes de decenas de miles de tokens en una sola pasada.
- Evaluacion comparativa de runtimes en AMD: el repositorio incluye metodologia y resultados frente a llama.cpp ROCm `b1412`, por lo que sirve como banco de pruebas reproducible para medir el impacto de cambios en hrx-loom o en el backend ROCm.
- Integracion en pipelines de desarrollo con Lemonade: `lemonade pull loom-draft/bartowski-Qwen_Qwen3.5-9B-loom` permite desplegar el modelo como servidor local para tareas de generacion de codigo y asistencia en el editor, siempre que se acepte la concurrencia de 1 peticion.
- Prototipado de agentes de un solo hilo: al no estar determinado el soporte de tool calling, el uso en agentes con llamadas a herramientas requiere validacion previa; es viable para cadenas de razonamiento de un solo paso con contexto largo.
- Escenarios de privacidad de datos: al ejecutarse en local sobre hardware AMD, encaja en entornos donde los datos no pueden salir a una API externa, como analisis de documentacion interna o clasificacion de tickets.
- No es adecuado para cargas con varios usuarios simultaneos: el preset limita la concurrencia a 1 peticion, de modo que el throughput agregado en 4 streams no se midio.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D05), limite de potencia de 85 W, Linux, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismos prompts y mismos argumentos de servidor (`-ngl 99 -cram 0 -c 65536 -np 1`). Medianas de 3 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 37,2 | -1 % |
| Decode tok/s, contexto 2k | 36,7 | +0 % |
| Decode tok/s, contexto 32k | 31,0 | -1 % |
| Prefill tok/s, documento 1k | 1.434,5 | +46 % |
| Prefill tok/s, documento 2k | 1.439,0 | +40 % |
| Prefill tok/s, documento 8k | 1.370,2 | +32 % |
| Prefill tok/s, documento 16k | 1.229,4 | +23 % |
| Prefill tok/s, documento 32k | 974,5 | +6 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Un margen dentro de +-3 % se considera empate segun la metodologia del autor. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; los datos anteriores son exclusivamente de throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de un modelo de ~9B ocupa del orden de 5-6 GB de pesos, mas la cache KV para 40.960 tokens, cuyo tamano exacto no se publica.
- GPU objetivo: AMD Strix Halo (iGPU de AMD), unica plataforma con mediciones en el repositorio. No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU consumer: el paquete esta dirigido a hardware AMD con ROCm; no se declara soporte para GPUs NVIDIA.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port) y Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3.5-9B-loom`). No se menciona soporte de vLLM, TGI, Ollama ni llama.cpp para este paquete concreto, aunque el GGUF original si puede servirse con llama.cpp.
- Latencia y throughput: decode de 31,0 a 37,2 tok/s segun contexto; prefill de 974,5 a 1.439,0 tok/s segun tamano de documento, medidos a 85 W en Strix Halo.
- Aviso de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit de loom-port indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B en Loom (este paquete) | ~9B | 40.960 tokens | Decode 31-37 tok/s; prefill hasta 1.439 tok/s en Strix Halo | MIT | Hugging Face, runtime Loom en borrador |
| Qwen3.5-9B GGUF de bartowski (via llama.cpp ROCm) | ~9B | Configurable (65.536 en la comparativa) | Practicamente identico en decode (-1 % a +0 %); prefill entre 6 % y 46 % inferior | MIT | Hugging Face, ampliamente usado |
| Qwen3.5-9B GGUF de bartowski (via llama.cpp Vulkan) | ~9B | Configurable | Usado como segundo backend de referencia en la comparativa | MIT | Hugging Face |

No se dispone de datos para comparar con otros modelos de tamano similar (por ejemplo, familias Llama o Mistral de 7-9B) en esta informacion; la unica comparativa publicada es frente a llama.cpp con el mismo checkpoint.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 publicado y Lemonade no los sirven todavia.
- Gates de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantia publicada de equivalencia numerica con la implementacion de referencia de llama.cpp.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens en el preset; no apto para cargas multiusuario sin cambios de configuracion.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado, de modo que no se puede acelerar el decode por esa via.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tenga.
- Tool calling y modo de razonamiento sin determinar; no asumir su funcionamiento en produccion sin pruebas.
- Idiomas soportados no declarados en el repositorio; la cobertura multilingue del modelo base no se documenta aqui.
- Cuantizacion Q4_K_M: perdida de precision esperable frente a pesos en BF16/FP16, con posible impacto en tareas de razonamiento y codigo.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de calidad publicadas para este paquete.
- Sesgos conocidos: no disponibles.
- El tamano de repo reportado (0,0 GB) es inconsistente con el contenido esperado de un GGUF Q4_K_M de ~9B; conviene verificar los ficheros antes de descargar.
- Licencia MIT en el paquete; las condiciones del checkpoint base de Qwen3.5-9B deben consultarse por separado antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.5-9B-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/Qwen_Qwen3.5-9B-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50539985286
