# loom-fun/bartowski-Ornith-1.5-9B-loom

## Resumen

Ornith-1.5-9B es un modelo multimodal de tipo image-text-to-text desarrollado por Ornith AI, distribuido originalmente en formato GGUF por bartowski y empaquetado en este repositorio por loom-fun para el ecosistema Loom, un runtime de inferencia optimizado para GPUs AMD. El paquete contiene el checkpoint Q4_K_M sin modificar junto con programas `.loom` y un fichero `model.json`, lo que permite desplegarlo directamente sobre hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201).

El modelo cuenta con 8.953.803.264 parámetros (aproximadamente 9B) y combina procesamiento de texto e imagen. Su relevancia actual radica en que demuestra un rendimiento notablemente superior a llama.cpp en el mismo hardware: según las mediciones del autor, alcanza 61,0 tok/s en decodificación de prompt corto (+57 % frente a llama.cpp) y 1.617,6 tok/s en prefill de 1k tokens (+67 %), con una tasa de aceptación de decodificación especulativa del 71 %.

Este repositorio no es un modelo nuevo ni un fine-tune, sino un artefacto de despliegue: empaqueta el GGUF de bartowski con la configuración óptima para el runtime Loom. La licencia MIT facilita su uso comercial, aunque las capacidades exactas del modelo base no están documentadas en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; transformer presumiblemente, sin confirmar) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; las pruebas de rendimiento usan contextos de hasta 32k tokens |
| Tipos de cuantización | Q4_K_M (GGUF); el repo incluye únicamente esta cuantización |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como programa `.loom` + `model.json` |
| Tamaño del repositorio | 7,6 GB |
| Modalidad | image-text-to-text (visión + texto) |
| Modelo base | bartowski/Ornith-1.5-9B-GGUF |
| Decodificación especulativa | DFlash (modelo draft: Ornith-1.5-9B-DFlash-Q4_K_M.gguf) |
| Hardware objetivo | AMD Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Ornith-1.5-9B en la documentación proporcionada. El pipeline declarado es image-text-to-text, lo que confirma que el modelo procesa entradas multimodales de imagen y texto, pero no se detalla si emplea un encoder visual separado, qué tipo de atención utiliza ni la composición del dataset de entrenamiento. Tampoco se documentan fases de RLHF, DPO u otras técnicas de alineación.

La innovación técnica destacable de este paquete no reside en el modelo, sino en el runtime Loom: emplea decodificación especulativa con un modelo draft DFlash (profundidad 3 en Loom frente a 8 en llama.cpp) que logra una tasa de aceptación del 71 % de tokens propuestos. Además, el despliegue usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija de memoria), ajustes que según el autor son responsables de las ganancias de rendimiento medidas frente a llama.cpp ROCm y Vulkan.

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imágenes (pipeline image-text-to-text): descripción, respuesta a preguntas visuales y tareas combinadas imagen-texto.
- Modo de razonamiento opcional: la plantilla de chat admite `enable_thinking` (etiquetas think), desactivable por petición.
- Decodificación especulativa integrada mediante el modelo draft DFlash, con 71 % de aceptación de tokens.
- Servicio concurrente: soporta múltiples streams (probado con 4 peticiones paralelas, 142,4 tok/s agregados).
- Contexto largo en la práctica: las pruebas cubren prompts de hasta 32k tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la documentación.

## Casos de uso

- Inferencia local en estaciones de trabajo AMD: el paquete está optimizado para Strix Halo y R9700, por lo que encaja en equipos con estas GPUs donde se quiera servir un modelo de 9B multimodal sin depender de CUDA ni de servicios en la nube.
- Asistente visual sobre documentos: con prompts de hasta 32k tokens y prefill de ~1.600 tok/s, permite procesar capturas, diagramas o páginas escaneadas y responder preguntas sobre ellos en pocos segundos.
- Chat de atención al cliente con imágenes: la API compatible con OpenAI y el contexto multi-turno permiten gestionar conversaciones donde el usuario adjunta capturas de pantalla o fotos de producto.
- Servicio concurrente de bajo coste: los 142,4 tok/s agregados con 4 streams lo hacen viable para pequeños equipos internos que compartan una única GPU.
- Prototipado de agentes con razonamiento: el modo `enable_thinking` activable por petición permite alternar respuestas rápidas y respuestas razonadas según la tarea.
- Evaluación comparativa de runtimes: sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm/Vulkan con el mismo GGUF y los mismos prompts.
- Generación de descripciones de imágenes en lotes: el alto throughput de prefill (1.473,9 tok/s a 32k) favorece el procesamiento por lotes de documentos largos con contenido visual.

## Benchmarks y rendimiento

Rendimiento medido en AMD Strix Halo (gfx1151) frente a la mejor variante de llama.cpp (ROCm b1374 o Vulkan b12211), mismo GGUF y mismos prompts:

| Métrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 61,0 | +57 % | 64 % |
| Decode tok/s, contexto 2k | 55,4 | +44 % | 58 % |
| Decode tok/s, contexto 32k | 40,8 | +49 % | 58 % |
| Prefill tok/s, documento 1k | 1.617,6 | +67 % | 51 % |
| Prefill tok/s, documento 2k | 1.639,1 | +66 % | 52 % |
| Prefill tok/s, documento 8k | 1.674,5 | +68 % | 55 % |
| Prefill tok/s, documento 16k | 1.605,8 | +69 % | 55 % |
| Prefill tok/s, documento 32k | 1.473,9 | +73 % | 54 % |
| 4 streams, decode agregado | 142,4 | +29 % | 84 % |
| Tokens draft aceptados (especulativa) | 71 % | n/a | n/a |

Metodología: mediana de 3 sesiones (2 para 4 streams); llama.cpp medido el 2026-11-13 y Loom el 2026-12-01 en runners DevLab Dispatch del mismo tipo pero jobs distintos; sin barrido de ajustes en ninguno de los dos motores. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 7,6 GB en cuantización Q4_K_M; con overhead de contexto y pool fijo, se recomienda al menos 10-12 GB de VRAM para contextos moderados.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se documenta soporte para GPUs NVIDIA ni Apple Silicon en este paquete.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer AMD; el paquete está diseñado para los dos aceleradores citados.
- Despliegue: `loom-serve` (vía `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-fun/bartowski-Ornith-1.5-9B-loom`). Alternativa: llama.cpp con el GGUF original de bartowski.
- Latencia y throughput: 61,0 tok/s en decodificación de prompt corto y hasta 1.674,5 tok/s en prefill de 8k en Strix Halo; 142,4 tok/s agregados con 4 streams.
- Memoria: requiere `--pool_backing=fixed` para reservar el pool por adelantado; sin este ajuste el comportamiento de memoria es elástico.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de 9B multimodales en la información proporcionada para establecer una comparativa de calidad. La comparación disponible es de motores de inferencia sobre el mismo modelo:

| Motor | Decode corto (tok/s) | Prefill 1k (tok/s) | 4 streams (tok/s) |
|---|---|---|---|
| Loom (este paquete) | 61,0 | 1.617,6 | 142,4 |
| llama.cpp ROCm b1374 | menor (margen -57 %) | menor (margen -67 %) | menor (margen -29 %) |
| llama.cpp Vulkan b12211 | menor (margen -57 %) | menor (margen -67 %) | menor (margen -29 %) |

Los valores absolutos de llama.cpp no se detallan en la model card; solo se publican los márgenes porcentuales. Comparativa con modelos alternativos de la misma categoría: no disponible.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo base ni sobre evaluación de seguridad.
- Riesgo de alucinación inherente a modelos de ~9B; no se documentan evaluaciones de fidelidad.
- Idiomas soportados no confirmados; el rendimiento en castellano no está verificado.
- Contexto máximo no declarado explícitamente; las pruebas llegan a 32k tokens, pero no se garantiza ese límite como ventana oficial.
- El paquete está atado a hardware AMD específico (gfx1151, gfx1201) y a la versión `hrx-loom[hf]==0.3.0`; fuera de ese entorno hay que recurrir al GGUF original.
- Las mediciones comparativas se hicieron en jobs distintos y fechas distintas para Loom y llama.cpp, con runners que difieren entre sesiones; los márgenes pueden no ser reproducibles exactamente.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base Ornith-1.5-9B de forma independiente.
- El repositorio tiene 311 descargas y 0 likes: ecosistema muy reciente y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/bartowski-Ornith-1.5-9B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Ornith-1.5-9B-GGUF
- Modelo draft DFlash: https://huggingface.co/abenzerps/Ornith-1.5-9B-DFlash-GGUF
- Runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Run de medición Loom (2026-12-01): https://github.com/loom-fun/loom-skills/actions/runs/46554672447
- Run de medición llama.cpp (2026-11-13): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300345
