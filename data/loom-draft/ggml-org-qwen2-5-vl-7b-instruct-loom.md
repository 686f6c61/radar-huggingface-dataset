# loom-draft/ggml-org-Qwen2.5-VL-7B-Instruct-loom

## Resumen

El repositorio `loom-draft/ggml-org-Qwen2.5-VL-7B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom que empaqueta el checkpoint GGUF cuantizado en Q4_K_M de Qwen2.5-VL-7B-Instruct, un modelo multimodal de vision-lenguaje de 7.000 millones de parametros desarrollado por Alibaba Qwen. El paquete incluye programas `.loom` y una tarjeta `model.json`, generados con la herramienta loom-port a partir del GGUF original de ggml-org, sin modificar los pesos.

Su relevancia es acotada pero practica: permite ejecutar un VLM de 7B en GPUs AMD de gama consumer y en el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) o en Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070), un nicho donde el soporte de llama.cpp con ROCm suele ser irregular. El paquete es un draft runtime: requiere compilar `loom-serve` desde un commit concreto de loom-port y no funciona con la version publicada de hrx-loom 0.3.0 ni con Lemonade.

La licencia es MIT y el pipeline declarado es image-text-to-text. El modelo subyacente es un transformer denso de 7B con ventana de contexto larga, orientado a comprension de imagen, OCR y razonamiento visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-VL, vision-language) |
| Parametros totales | 7B (aproximado, segun nombre del checkpoint) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el benchmark usa prompts de hasta 32k tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-VL-7B-Instruct, un transformer denso multimodal de la familia Qwen2.5-VL de Alibaba. Combina un encoder de vision con un decoder de lenguaje y esta entrenado para tareas de image-text-to-text: descripcion de imagenes, respuesta a preguntas visuales, OCR y razonamiento sobre documentos. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

El paquete Loom no modifica los pesos: toma el GGUF `Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf` de ggml-org y lo traduce a programas `.loom` mediante loom-port (generador sin LLM en el bucle). El runtime Loom, construido sobre ROCm/hrx-system, ofrece dos optimizaciones destacables en la configuracion recomendada: espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elastica.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto.
- Comprension de imagen: descripcion, VQA y analisis de contenido visual.
- OCR y extraccion de texto de documentos e imagenes.
- Razonamiento sobre documentos largos: el benchmark mide prefill con prompts de hasta 32k tokens.
- Soporte de conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Servicio HTTP local con `loom-serve` en el puerto 8080.
- Capacidades de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente con soporte visual: el modelo puede recibir capturas de pantalla o fotos de producto y responder preguntas en conversaciones multi-turno, aprovechando su ventana de contexto larga (el benchmark valida prompts de 32k tokens).
- Digitalizacion de documentos en local: OCR y extraccion de campos de facturas o formularios escaneados sin enviar datos a la nube, ejecutandose en una RX 9070 XT de 16 GB.
- Analisis de imagenes en estaciones de trabajo AMD: inspeccion de capturas, diagramas o graficos en entornos donde no hay GPU NVIDIA disponible, usando el paquete Loom sobre Strix Halo o gfx1201.
- Asistente de accesibilidad: generacion de descripciones de imagenes y lectura de texto en pantalla para usuarios con discapacidad visual, con latencia de decodificacion de ~45-48 tok/s en Strix Halo.
- Prototipado de pipelines VLM en portatiles o mini-PCs con APU Strix Halo: el modelo Q4_K_M cabe en la memoria unificada del Ryzen AI Max+ 395 y permite iterar sin GPU dedicada.
- Evaluacion comparativa de runtimes: el paquete incluye benchmarks frente a llama.cpp ROCm, util para decidir el motor de inferencia en hardware AMD antes de desplegar en produccion.
- Procesamiento por lotes de imagenes con prompts largos: el prefill de 1k tokens alcanza 1326,8 tok/s en Strix Halo, adecuado para tareas de extraccion estructurada sobre documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se incluyen mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm en Strix Halo (gfx1151), a 85 W:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,7 | +3 % |
| Decode tok/s, contexto 2k | 45,5 | +3 % |
| Decode tok/s, contexto 32k | 28,0 | +29 % |
| Prefill tok/s, documento 1k | 1326,8 | -5 % |
| Prefill tok/s, documento 2k | 1114,5 | -20 % |
| Prefill tok/s, documento 8k | 510,4 | -60 % |
| Prefill tok/s, documento 16k | 291,3 | -74 % |
| Prefill tok/s, documento 32k | 156,7 | -83 % |

Metodologia: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismo runner de AMD DevLab Dispatch y mismos prompts; medianas de 3 sesiones; sin drafting en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-20 en un runner X2-LA05-S01-D06. El roofline no se calculo. Los datos para Radeon gfx1201 de 16 GB aparecen truncados en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de 7B ocupa aproximadamente 4-5 GB de pesos; el preset de 16 GB reserva un presupuesto de servicio de 15.000.000.000 bytes (`--memory_bytes=15000000000`) para la clase gfx1201.
- GPU objetivo del paquete: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- Cabe en GPU consumer AMD de 16 GB; no se proporcionan datos para GPU NVIDIA ni para GPUs AMD de menos memoria.
- Opciones de despliegue: `loom-serve` (compilado desde loom-port commit `85a695125d`), `loom-fetch` para descargar el paquete, y Lemonade para el flujo `lemonade pull` (aunque la version publicada de hrx-loom 0.3.0 aun no puede servir estos programas).
- Latencia y throughput: en Strix Halo, 47,7 tok/s de decode en prompt corto, 45,5 tok/s a 2k de contexto y 28,0 tok/s a 32k; prefill de 1326,8 tok/s para 1k tokens y 156,7 tok/s para 32k. No hay datos de las 4 streams ni de decodificacion especulativa (no aplica: el GGUF no tiene cabeza MTP ni hay drafter publicado para este modelo exacto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct (este paquete) | 7B | no disponible (benchmark hasta 32k) | MIT | GGUF via Loom en AMD | Draft runtime, requiere compilar loom-serve |
| ggml-org/Qwen2.5-VL-7B-Instruct-GGUF | 7B | no disponible | MIT | GGUF generico | Mismos pesos; sirve con llama.cpp |
| llama.cpp ROCm (b1412) sobre el mismo GGUF | 7B | 65536 en la config del benchmark | MIT | Amplia | Mejor prefill, peor decode a 32k segun la tabla |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Draft runtime: los programas se generaron con loom-port `85a695125d` y no funcionan con hrx-loom 0.3.0 publicado ni con Lemonade; hay que compilar `loom-serve` desde ese commit con Bazel.
- El rendimiento de prefill es notablemente inferior al de llama.cpp ROCm en prompts largos (-60 % a 8k, -83 % a 32k), por lo que no es adecuado para cargas dominadas por procesamiento de documentos extensos.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en vuelo en la GPU; en sistemas con CPU limitada puede degradar otras tareas.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponible en la informacion proporcionada; al ser un VLM de 7B, conviene validar salidas en tareas sensibles.
- La licencia MIT del paquete cubre el empaquetado; el modelo base Qwen2.5-VL-7B-Instruct se distribuye bajo MIT segun la model card, pero no se detallan restricciones adicionales de uso comercial en la informacion disponible.
- Solo se validan dos clases de hardware AMD (Strix Halo y gfx1201 de 16 GB); el soporte en otras GPUs no esta documentado.
- El repositorio tiene 119 descargas y 0 likes, lo que indica un paquete reciente y poco contrastado en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen2.5-VL-7B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-VL-7B-Instruct-GGUF
- Loom ecosystem website: https://loom-fun.github.io/loom-dev/
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmarks en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50558920650
