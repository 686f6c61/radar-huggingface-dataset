# loom-fun-staging/openbmb-MiniCPM-V-4.7-1B-F16-loom

## Resumen

MiniCPM-V-4.7-1B es un modelo multimodal de tipo imagen-texto desarrollado originalmente por OpenBMB (Tsinghua University) y empaquetado en este repositorio por loom-fun-staging como distribución para GPUs AMD. Se trata de un modelo de 1B parámetros que procesa tanto imágenes como texto, pensado para tareas de comprensión visual y conversación multimodal en entornos con recursos limitados.

Este paquete concreto no es un modelo nuevo, sino una conversión del checkpoint GGUF oficial (MiniCPM-V-4_7-1B-F16.gguf) al formato propietario de Loom, un runtime de inferencia optimizado para hardware AMD (Ryzen AI Max+ 395 "Strix Halo" y Radeon AI PRO R9700). Incluye decodificación especulativa mediante un modelo borrador DSpark y está diseñado para su uso con el servidor loom-serve y el gestor Lemonade.

La relevancia de esta ficha radica en que documenta una alternativa de despliegue para hardware AMD integrado, con métricas de rendimiento comparadas frente a llama.cpp en configuraciones ROCm y Vulkan, lo que resulta útil para desarrolladores que buscan ejecutar modelos multimodales pequeños en GPUs AMD de consumo o estaciones de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal imagen-texto; el paquete es un contenedor Loom sobre GGUF) |
| Parametros totales | 1B (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65536 tokens en ROCm; 36864 tokens en Vulkan (según argumentos de llama.cpp) |
| Tipos de cuantizacion | F16 (único formato empaquetado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Por el nombre y el pipeline (`image-text-to-text`) se trata de un modelo multimodal que combina un codificador visual con un modelo de lenguaje, pero no se especifican detalles sobre el tipo de transformer, el número de capas, la dimensión de los embeddings ni la composición del dataset de entrenamiento.

El paquete Loom añade una capa de optimización para inferencia en GPUs AMD: emplea decodificación especulativa con un modelo borrador DSpark (`dspark-MiniCPM-V-4_7-1B-F16.gguf`), con una profundidad de borrador de 2 en Loom y de 15 en llama.cpp. La tasa de aceptación de tokens redactados medida es del 68 %. También se documenta el uso de espera activa para completaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`). No se dispone de información sobre el proceso de entrenamiento, RLHF, DPO ni datos de preentrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno.
- Comprensión de imágenes y respuesta a preguntas visuales (pipeline image-text-to-text).
- Procesamiento de documentos largos gracias a una ventana de contexto de hasta 65536 tokens en ROCm.
- Decodificación especulativa integrada para acelerar la generación (modelo borrador DSpark).
- Soporte de servidor compatible con la API de chat completions de OpenAI (`/v1/chat/completions`).
- Ejecución en hardware AMD específico: Ryzen AI Max+ 395 (gfx1151) y Radeon AI PRO R9700 (gfx1201).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en local para estaciones de trabajo AMD: el modelo puede procesar imágenes y responder preguntas sobre ellas ejecutándose íntegramente en una GPU Radeon AI PRO R9700 o en un Ryzen AI Max+ 395, sin depender de servicios en la nube.
- Procesamiento de documentos escaneados: con 65536 tokens de contexto en ROCm, puede ingerir documentos largos con imágenes intercaladas y extraer información estructurada.
- Automatización de atención al cliente con soporte visual: permite gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotos, gracias a la API compatible con OpenAI.
- Prototipado rápido de aplicaciones multimodales: el comando `lemonade pull` y el servidor loom-serve facilitan el despliegue en minutos sobre hardware AMD.
- Evaluación de rendimiento en hardware AMD: útil como banco de pruebas para comparar Loom frente a llama.cpp ROCm y Vulkan en tareas de decode y prefill.
- Generación de descripciones de imágenes en pipelines por lotes: con un throughput de prefill de hasta 15156 tok/s en documentos de 8k, es adecuado para procesar lotes de imágenes y texto asociado.
- Inferencia multi-stream: con 4 streams agregados de 476.6 tok/s, puede atender varias peticiones concurrentes en un solo dispositivo.

## Benchmarks y rendimiento

Los datos disponibles corresponden a métricas de rendimiento de inferencia (no a benchmarks de calidad como MMLU o HumanEval), medidas en Strix Halo (gfx1151) comparando Loom frente a llama.cpp:

| Métrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 171.3 | +237 % | 63 % |
| Decode tok/s, contexto 2k | 193.8 | +229 % | 62 % |
| Decode tok/s, contexto 32k | 109.4 | +324 % | 91 % |
| Prefill tok/s, documento 1k | 11975.7 | +57 % | 28 % |
| Prefill tok/s, documento 2k | 14069.7 | +62 % | 34 % |
| Prefill tok/s, documento 8k | 15156.1 | +69 % | 41 % |
| Prefill tok/s, documento 16k | 12958.0 | +70 % | 41 % |
| Prefill tok/s, documento 32k | 10289.9 | +70 % | 42 % |
| 4 streams, decode agregado tok/s | 476.6 | +84 % | 79 % |
| Decodificación especulativa, tokens aceptados | 68 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un modelo de 1B en F16, el peso de los parámetros ronda los 2 GB, más overhead del runtime y del modelo borrador.
- GPUs soportadas explícitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- No se documenta compatibilidad con GPUs NVIDIA ni con GPUs AMD de consumo distintas de las listadas.
- Despliegue: mediante `loom-serve` (paquete `hrx-loom[hf]==0.3.0`) o mediante Lemonade (`lemonade pull`).
- Contexto máximo: 65536 tokens en ROCm, 36864 tokens en Vulkan (según configuración de llama.cpp de referencia).
- Throughput medido en Strix Halo: 171.3 tok/s en decode corto, 193.8 tok/s a 2k de contexto, 109.4 tok/s a 32k, y 476.6 tok/s agregados con 4 streams.
- Prefill medido: entre 10289.9 y 15156.1 tok/s según longitud del documento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B (este paquete Loom) | 1B | 65536 (ROCm) / 36864 (Vulkan) | MIT | AMD Strix Halo, Radeon R9700 | Empaquetado Loom con decodificación especulativa DSpark |
| MiniCPM-V-4.7-1B-gguf (OpenBMB) | 1B | no disponible | MIT | GGUF genérico | Checkpoint base sin empaquetado Loom |
| llama.cpp (ROCm/Vulkan) sobre el mismo GGUF | 1B | 65536 (ROCm) / 36864 (Vulkan) | MIT | Multiplataforma | Referencia de rendimiento; Loom reporta entre +57 % y +324 % de margen |

No se dispone de información sobre otros modelos multimodales de 1B comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y el tamaño reportado es de 0.0 GB, lo que sugiere que el paquete podría no estar completamente subido o ser de acceso muy reciente.
- El nombre del autor (`loom-fun-staging`) indica un entorno de staging, no necesariamente un canal de producción estable.
- Compatibilidad limitada a hardware AMD concreto (Strix Halo y Radeon R9700); no se documenta soporte para otras GPUs.
- El contexto máximo difiere entre backends (65536 en ROCm frente a 36864 en Vulkan), lo que puede afectar a la portabilidad.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de calidad del modelo base.
- El rendimiento reportado se midió con espera activa de GPU, lo que incrementa el uso de CPU; en entornos con CPU limitada el throughput podría ser menor.
- La licencia MIT del paquete no exime de verificar la licencia del modelo base y de los componentes DSpark incluidos.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, etc.) que permitan evaluar la precisión del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun-staging/openbmb-MiniCPM-V-4.7-1B-F16-loom
- Modelo base GGUF: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-gguf
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (gestor de modelos): https://lemonade-server.ai/docs/guide/install/
- Run de referencia Loom (DevLab): https://github.com/loom-fun/loom-skills/actions/runs/47354322534
- Run de referencia llama.cpp (DevLab): https://github.com/loom-fun/loom-skills/actions/runs/47339332205/job/145062889428
