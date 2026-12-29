# mxxm-t/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen
NemoChonk-Nano-95B-A7B-Preview es un modelo de Mistral (version Mistral 5 Nano, publicada el 17 de diciembre de 2026) de tipo mixture-of-experts (MoE) con vision, disenado para tareas conversacionales e image-text-to-text. El checkpoint original es `mistralai/NemoChonk-Nano-95B-A7B-Preview`; este repositorio de Hugging Face (`mxxm-t/NemoChonk-Nano-95B-A7B-Preview-GGUF`) es una conversion a GGUF realizada por el usuario `mxxm-t`, no oficial de Mistral.

La contribucion principal de esta ficha es la cuantizacion: los pesos del checkpoint original se empaquetan en dos variantes GGUF (MXFP4/BF16 de 55,8 GiB y MXFP4/Q8_0 de 51,4 GiB), cada una con su bloque MTP integrado, y el codificador visual se distribuye aparte como archivo `mmproj` BF16 de 3,14 GiB. El modelo esta pensado para ejecutarse con el runtime `llmx` (CPU, Vulkan y ROCm), con soporte de contexto de hasta 1.048.576 tokens.

Es relevante porque permite ejecutar un modelo MoE de casi 100.000 millones de parametros totales con solo ~7.000 millones activos (el sufijo A7B) en hardware de consumo o de gama profesional de 32 GiB por tarjeta, algo imposible con el checkpoint en BF16 completo. Los pesos se distribuyen con cuatro matrices de expertos MXFP4 y el resto en BF16 o Q8_0, reduciendo el peso a ~51-56 GiB desde los 118,5 GB del repositorio completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con bloque MTP y codificador visual; arquitectura exacta no detallada en la informacion disponible |
| Parametros totales | 98.492.739.727 (~95B) |
| Parametros activos | ~7B (sufijo A7B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4_BF16, MXFP4-Q8_0 (matrices no-expertos en Q8_0); mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Nota: el archivo `NemoChonk-Nano-95B-A7B-Preview-MXFP4_BF16.gguf` ocupa 55,8 GiB; `NemoChonk-Nano-95B-A7B-Preview-MXFP4-Q8_0.gguf` ocupa 51,4 GiB; `mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf` ocupa 3,14 GiB. El repo completo suma 118,5 GB.

## Arquitectura y entrenamiento
El modelo es una arquitectura MoE con 98,49B parametros totales y ~7B activos por token, con un bloque MTP (multi-token prediction) embebido en el archivo GGUF. Segun la model card, el checkpoint original de Mistral usa expertos enrutados (routed experts) cuantizados en MXFP4 desde el propio checkpoint, mientras que el resto de matrices estan en BF16. En los ficheros GGUF publicados, el router, las convoluciones cortas, la proyeccion del indexador y todos los vectores se almacenan en F32, igual que la primera capa del codificador visual. La arquitectura incluye tambien "short convolutions" e "indexer's projection", lo que sugiere un mecanismo de atencion o indexado tipo linear/sparse attention, aunque los detalles exactos no se han publicado en la informacion disponible.

El entrenamiento del modelo base lo realiza Mistral; esta conversion a GGUF no anade entrenamiento. La model card menciona que el checkpoint original incluye un codificador visual (vision encoder) que se distribuye como archivo `mmproj` separado para inferencia multimodal (image-text-to-text). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, composicion del dataset, ni etapas de RLHF/DPO del modelo original.

La version Q8_0 recuantiza 394 matrices a Q8_0, reduciendo 4,4 GiB el peso total y mejorando la velocidad de lectura y generacion segun las mediciones del autor. El bloque MTP tiene el potencial de respaldar decodificacion especulativa, aunque no se detalla en la ficha como configuracion activa.

## Capacidades
- Generacion de texto conversacional multiturno con ventana de hasta 1.048.576 tokens.
- Procesamiento de imagenes (pipeline `image-text-to-text`), mediante el archivo `mmproj` del codificador visual.
- Razonamiento y generacion de codigo, con soporte de etiquetas think (segun la arquitectura del modelo base).
- Capacidad MoE con ~7B parametros activos, optimizando el coste computacional frente a un modelo denso equivalente.
- Soporte de cuantizacion MXFP4 en expertos, con precision BF16 o Q8_0 en el resto de matrices.
- No hay informacion detallada sobre soporte de tool calling, agentes, multi-step reasoning ni capacidades multilingues especificas en la informacion disponible.

## Casos de uso
- Analisis multimodal de documentos: el modelo puede combinar texto e imagenes a traves del `mmproj` para resumir informes, extraer datos de graficos y responder preguntas sobre capturas de pantalla, con la ventana de 1M tokens para documentos extensos.
- Asistente de codigo con contexto largo: el contexto de 1M tokens permite cargar repositorios completos o grandes archivos fuente en una sola pasada, util para refactorizaciones o revisiones de codigo.
- Atencion al cliente conversacional: la ventana de 1M tokens soporta historiales muy largos de conversaciones multi-turno, lo que reduce la perdida de contexto en sesiones de soporte prolongadas.
- Procesamiento de imagenes en servidores con API compatible OpenAI: el `llmx serve` expone un endpoint OpenAI-compatible local (`http://127.0.0.1:8080/v1`), util para integrar el modelo en backends existentes que ya hablan el protocolo OpenAI.
- Inferencia en hardware AMD de 32 GiB: el modelo corre con ROCm/Vulkan en tarjetas como MI50 o Radeon AI PRO R9700, habilitando despliegues en plataformas AMD no soportadas por muchos runtimes de referencia.
- Analisis de documentos cientificos con graficos: combinacion de lectura de imagenes y texto con contexto de 1M tokens para cohortes, articulos y figuras en un unico prompt.
- Prototipado en CPU: `llmx` ejecuta el modelo en CPU (con los pesos como memoria de sistema), util para evaluacion sin GPU en entornos de desarrollo o verificacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye mediciones propias de throughput con `llmx`, que se recogen a continuacion como referencia de rendimiento (no son benchmarks de calidad):

| Configuracion | Prompt | Lectura (tok/s) | Escritura (tok/s) |
|---|---:|---:|---:|
| 4x AMD MI50 32 GB, ROCm, BF16 | 512 | 861 | 40,3 (128 tok) |
| 4x AMD MI50 32 GB, ROCm, BF16 | 1983 | 1025 | 40,4 (256 tok) |
| 2x AMD Radeon AI PRO R9700, ROCm, BF16 | 2048 | 711 | 48,9 (128 tok) |
| 2x AMD Radeon AI PRO R9700, ROCm, Q8_0 | 2048 | 1508 | 68,2 (128 tok) |
| 2x AMD Radeon AI PRO R9700, Vulkan, Q8_0 (tensor-width 2) | 2048 | 883 | 91,9 (128 tok) |
| 2x AMD Radeon AI PRO R9700, ROCm, BF16 | 16000 | 836 | 46,6 (128 tok) |
| 2x AMD Radeon AI PRO R9700, Vulkan, Q8_0 (tensor-width 2) | 16000 | 864 | 84,8 (128 tok) |

## Requisitos de hardware
- Memoria de pesos: 55,8 GiB (MXFP4_BF16) o 51,4 GiB (MXFP4-Q8_0), ya sea en VRAM de GPU o en memoria de sistema para CPU. El `mmproj` BF16 suma 3,14 GiB adicionales si se usa vision.
- Contexto: ~8 KiB por token; 32k tokens ocupan ~0,25 GiB; la ventana completa de 1.048.576 tokens ocupa ~8 GiB. El parametro `--kv-tokens 32k` reduce la reserva a 0,25 GiB.
- GPU recomendadas: cuatro AMD MI50 de 32 GB (ROCm) o dos AMD Radeon AI PRO R9700 de 32 GB (ROCm/Vulkan) segun las mediciones del autor. El soporte en NVIDIA no se documenta en la informacion disponible.
- Cabe en consumer GPU?: las tarjetas consumer de 24 GB no pueden alojar los pesos completos; se requiere agregacion de VRAM (multi-GPU) o descarga a memoria de sistema, con el consiguiente impacto en velocidad. En CPU es viable en equipos con >=64 GiB de RAM.
- Opciones de despliegue: `llmx` (runtime recomendado por el autor, version nightly de 2026-12-29 o posterior al 0.3.0), con `llmx generate`, `llmx chat` y `llmx serve` (API OpenAI-compatible). El soporte de llama.cpp, Ollama, vLLM o TGI no se ha documentado en la informacion disponible.
- Throughput medido: hasta ~91,9 tok/s en generacion con Q8_0 sobre dos Radeon AI PRO R9700 y Vulkan (tensor-width 2), y ~1508-1999 tok/s en lectura de prompt con Q8_0 en ROCm.

## Comparativa con modelos similares
No se dispone de datos de benchmarks de calidad para realizar una comparativa fiable. La unica comparativa disponible es entre las dos variantes de cuantizacion publicadas:

| Variante | Tamano | Ventaja | Inconveniente |
|---|---:|---|---|
| MXFP4_BF16 | 55,8 GiB | Precision original de Mistral | Mayor uso de memoria y, en las mediciones, menor velocidad que Q8_0 |
| MXFP4-Q8_0 | 51,4 GiB | 4,4 GiB menos, mas rapida en las filas comparadas | Matrices no-expertos recuantizadas a Q8_0 |

Frente al checkpoint original `mistralai/NemoChonk-Nano-95B-A7B-Preview` (safetensors, 98,49B parametros totales), el repositorio GGUF ofrece formato compatible con `llmx` y variantes cuantizadas; el checkpoint base requiere un runtime capaz de cargar safetensors y probablemente cuantizar en el momento, dato no disponible en esta ficha.

## Limitaciones y advertencias
- Requiere una version nightly de `llmx` (posterior al 0.3.0); la release estable 0.3.0 no ejecuta este modelo.
- Despliegue restringido a `llmx`: no hay evidencia en la informacion disponible de soporte en llama.cpp, vLLM, Ollama u otros runtimes.
- Hash del checkpoint fuente: la conversion usa el commit `8b1fcd46` de Mistral; el commit posterior `001e8a39` solo cambia el README. Los archivos GGUF de `ggml-org` difieren de los de este repo; el autor argumenta que las matrices Q8_0 son equivalentes, pero conviene verificar checksums (`SHA256SUMS`).
- Volumen de memoria: ~51-56 GiB solo de pesos, mas 3,14 GiB de `mmproj` y hasta 8 GiB de KV a contexto completo; con una sola GPU consumer de 24 GB no es viable.
- Vulkan por defecto rinde menos que ROCm segun las tablas; solo con `--tensor-width 2` iguala o supera a ROCm en Q8_0.
- Los datos de benchmarks de calidad no estan publicados, por lo que no se puede comparar frente a otros MoE del mismo rango.
- La licencia `mistral-5-ecosystem-open-weight-license` contiene condiciones especificas no detalladas en la informacion disponible; conviene revisar el `LICENSE.md` antes de uso comercial.
- Este repositorio no esta avalado por Mistral; el soporte oficial corresponde al checkpoint original.
- El determinismo y la calidad bajo MXFP4 no se han cuantificado publicamente.

## Enlaces
- Repositorio Hugging Face (esta ficha): https://huggingface.co/mxxm-t/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base oficial de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime `llmx`: https://github.com/mxxm-t/llmx
- Release nightly de `llmx`: https://github.com/mxxm-t/llmx/releases/tag/nightly
- Licencia (LICENSE.md en el repo): https://huggingface.co/mxxm-t/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/LICENSE.md
