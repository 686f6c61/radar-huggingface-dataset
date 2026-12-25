# AegonInfer/Qwen3.5-4B-aegon

## Resumen
Qwen3.5-4B-aegon es un paquete precompilado en formato `.aegon` v1 que empaqueta el modelo multimodal Qwen3.5-4B de Qwen para el motor de inferencia on-device Aegon, orientado a Android. Desarrollado por AegonInfer, el repositorio ofrece un archivo cuantizado en Q4 (`Qwen3.5-4B-q4.aegon`, 3,06 GB) junto con un drafter de decodificacion especulativa basado en Multi-Token Prediction (`drafter/config.json` y `drafter/mtp.safetensors`).

El modelo resuelve la ejecucion local de un LLM de 4B parametros con vision integrada en telefonos Android de gama alta, concretamente en el Snapdragon 8 Gen 3 (S24 Ultra), empleando backends Vulkan (Adreno 750), Hexagon v75 NPU y un modo hibrido que combina Vulkan para prefill y Hexagon para decode. Su relevancia radica en que permite ejecutar un modelo multimodal sin SDK propietario del fabricante, con arranque zero-copy via `mmap` y decodificacion especulativa que acelera la generacion en dispositivo.

El modelo base es `Qwen/Qwen3.5-4B`, un decoder hibrido de 32 capas con atencion 3:1 Gated DeltaNet + GQA (hidden size 2560, intermediate size 9216), vision encoder embebido y licencia Apache 2.0. La arquitectura no es un transformer puro, sino un hibrido que combina mecanismos de atencion lineal (DeltaNet) con atencion estandar agrupada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido de 32 capas: 3:1 Gated DeltaNet + GQA, con vision encoder embebido y drafter MTP companion |
| Parametros totales | 4B (segun nombre del modelo base; no se detalla desglose adicional) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 simetrica group-32 SoA (Q4_G32, 4,5 bits/peso) en proyecciones lineales del trunk; RMSNorm en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo zero-copy empaquetado) + `mtp.safetensors` para el drafter |

## Arquitectura y entrenamiento
La arquitectura del modelo base es un decoder hibrido de 32 capas que combina capas Gated DeltaNet (atencion lineal recurrente) con capas de atencion GQA en una proporcion 3:1, con hidden size de 2560 e intermediate size de 9216. Incluye un vision encoder embebido directamente en el archivo `.aegon` (proveniente del `mmproj-F16.gguf` de `unsloth/Qwen3.5-4B-GGUF`), lo que permite entrada image-text-to-text sin descargar un archivo `mmproj` separado. Tambien se incluye un drafter de Multi-Token Prediction (`qwen_mtp`) extraido de las capas MTP del modelo base, usado para decodificacion especulativa.

Los pesos del trunk en este repositorio se empaquetaron desde la copia BF16 sin cuantizar `Qwen3.5-4B-BF16.gguf` de `unsloth/Qwen3.5-4B-GGUF` (revision `e87f176479d0855a907a41277aca2f8ee7a09523`), evitando doble cuantizacion. La cuantizacion Q4 aplica nibbles de 4 bits empaquetados con escalas FP16 alineadas a 128 bytes por cada grupo de 32 elementos (`Q4_G32`, 4,5 bits/peso), optimizada para cargas directas HVX/NEON/Vulkan. Todos los tensores se alinean a 128 bytes para arranque zero-copy via `mmap`, con configuracion y tokenizer embebidos. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento general.
- Entrada multimodal image-text-to-text con vision encoder embebido (pipeline `image-text-to-text`).
- Decodificacion especulativa mediante drafter Multi-Token Prediction (`qwen_mtp`) para acelerar la generacion.
- Ejecucion on-device en Android con backends Vulkan (GPU Adreno), Hexagon NPU y modo hibrido.
- Arranque zero-copy via `mmap` con configuracion y tokenizer embebidos en el archivo `.aegon`.
- Soporte de cuantizacion Q4 group-32 SoA optimizada para cargas HVX/NEON/Vulkan.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso
- Asistentes conversacionales on-device en Android: el modelo se ejecuta localmente en el Snapdragon 8 Gen 3 sin conexion a la nube, con un pico de RSS de 2105 MiB en el backend Hexagon, lo que permite integrarlo en aplicaciones de asistente personal en el telefono.
- Descripcion y analisis de imagenes en dispositivo: gracias al vision encoder embebido (`--image photo.ppm`), se puede usar para describir fotos, leer capturas o analizar documentos escaneados sin enviar datos a servidores externos.
- Generacion acelerada de texto en aplicaciones moviles: el drafter MTP eleva el throughput de decode de 18,6 tok/s (plain) a 28,6 tok/s (prose + drafter) en Vulkan, y hasta 35,4 tok/s en grounded decode, mejorando la experiencia de respuesta percibida.
- Procesamiento de prompts largos en movil: el prefill de 99,1 tok/s en Vulkan (Adreno 750) permite manejar entradas extensas con menor latencia inicial en tareas como resumen o analisis de documentos.
- Modo hibrido con handoff controlado: el backend hibrido combina prefill en Vulkan y decode en Hexagon con un handoff de 26,0 ms, util para equilibrar consumo energetico y rendimiento en aplicaciones que priorizan bateria.
- Inferencia de baja memoria: el backend Hexagon reduce el pico de RSS a 2105 MiB frente a 4339 MiB en Vulkan, adecuado para dispositivos con restricciones de memoria o para ejecucion en segundo plano.
- Prototipado e investigacion de inferencia on-device: la CLI `aegon-cli` permite lanzar consultas y benchmarks rapidos sobre el modelo cuantizado para evaluar despliegues en Android.

## Benchmarks y rendimiento
Los resultados publicados corresponden al Samsung Galaxy S24 Ultra (SM-S928U1, Snapdragon 8 Gen 3, Adreno 750 Vulkan 1.3 + Hexagon v75 NPU, `--temp 0`, sin SDK propietarios del fabricante). Nota importante: estos numeros se midieron sobre packs `.aegon` del mismo perfil de cuantizacion construidos desde el GGUF `Q4_K_M` upstream, mientras que los archivos de este repositorio se empaquetaron desde el BF16 sin cuantizar de unsloth para evitar doble cuantizacion.

| Backend | Prefill (tok/s) | Decode plano (tok/s) | Prose + drafter (tok/s) | Grounded decode (tok/s) | Handoff | Pico RSS |
|---|---|---|---|---|---|---|
| Vulkan (Adreno 750) | 99,1 (Q4) | 18,6 | 28,6 | 35,4 | — | 4339 MiB |
| Hexagon v75 | 45,1 | 16,5 | 23,5 | 28,0 | — | 2105 MiB |
| Hibrido | 89,5 | 16,2 | 23,8 | 30,2 | 26,0 ms | 4344 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el archivo Q4 ocupa 3,06 GB en disco; pico de RSS medido de 2105 MiB en Hexagon v75, 4339 MiB en Vulkan y 4344 MiB en modo hibrido.
- GPU recomendadas: Adreno 750 (Snapdragon 8 Gen 3, el backend validado); no hay datos de otras GPU.
- NPU: Hexagon v75 (Snapdragon 8 Gen 3); no hay datos de otras NPU.
- Cabe en consumer GPU: el caso objetivo es movil Android (S24 Ultra); no se reportan pruebas en GPU de escritorio.
- Opciones de despliegue: motor Aegon en Android (Aegon Bench) y `aegon-cli`; backends Vulkan, Hexagon y hibrido. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato `.aegon`.
- Latencia y throughput: prefill hasta 99,1 tok/s (Vulkan) y decode hasta 35,4 tok/s con drafter (Vulkan, grounded decode); handoff hibrido de 26,0 ms.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-aegon (este) | 4B | no disponible | Apache 2.0 | Hugging Face, paquete `.aegon` para Android | Cuantizacion Q4 group-32, vision embebido, drafter MTP |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Apache 2.0 | Hugging Face | Modelo original en BF16/safetensors; sin empaquetado on-device |
| unsloth/Qwen3.5-4B-GGUF | 4B | no disponible | Apache 2.0 | Hugging Face | Copia GGUF (BF16 y Q4_K_M); fuente de los pesos empaquetados |

No se dispone de datos de otros modelos comparables en la misma categoria on-device Android en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se reportan evaluaciones especificas; como modelo generativo de 4B cabe esperar riesgo de alucinacion en tareas factuales, aunque no hay datos publicados.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial; se incluye el texto de licencia copiado literalmente del upstream.
- Caveat importante: los benchmarks del S24 Ultra se midieron sobre packs Q4 construidos desde GGUF `Q4_K_M`, mientras que este repositorio empaqueta desde BF16 sin cuantizar; los numeros pueden no ser identicos.
- El despliegue esta validado unicamente en Snapdragon 8 Gen 3 (S24 Ultra) con Vulkan/Hexagon; no hay datos de compatibilidad con otros chips Android.
- El formato `.aegon` v1 es especifico del motor Aegon; no es portable a otros runners sin conversion.
- La libreria `aegon` y el formato `.aegon` no son estandar; conviene verificar el soporte a largo plazo del formato y del motor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AegonInfer/Qwen3.5-4B-aegon
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos GGUF de unsloth (fuente del empaquetado): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
