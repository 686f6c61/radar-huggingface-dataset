# desert-ant-labs/qwen35-4b

## Resumen

Qwen3.5-4B, en la conversion publicada por desert-ant-labs, es un modelo multimodal de 4.000 millones de parametros derivado de Qwen/Qwen3.5-4B (Alibaba Cloud) y empaquetado en el formato `.antk` para el SDK Desert Ant. Su proposito es la inferencia local en dispositivos con 6 GB o mas de memoria, abarcando desde telefonos (iOS y Android) y equipos Apple con Metal hasta GPU NVIDIA con CUDA, GPU con Vulkan y CPU. Resuelve el problema de ejecutar un modelo conversacional con vision y modo de razonamiento en hardware de consumo, sin depender de la nube.

El modelo base combina atencion completa con capas DeltaNet, dispone de cabezas nativas de prediccion multi-token (MTP) para decodificacion especulativa e incorpora un codificador de vision Q8 embebido en el propio fichero de pesos. La distribucion ofrece dos ediciones cuantizadas: Silver (sub-4-bit, mezcla NL3/NL4, 2,66 GB) y Standard (NL4, 2,81 GB).

Es relevante ahora porque el repositorio, creado el 15 de diciembre de 2026 y actualizado el 23 de diciembre de 2026, lleva 2.882 descargas y publica mediciones de decodificacion propias (871 tokens/s en una RTX 5090, 129 tokens/s en un Mac mini M6) comparadas con llama.cpp y MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: atencion completa y capas DeltaNet, con cabezas nativas de prediccion multi-token (MTP); codificador de vision Q8 embebido |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Silver (mezcla NL3/NL4 sub-4-bit: 4-bit en capas 0-3 y 28-31, 4-bit en `down_proj` de las 32 capas, 3-bit en `gate`/`up` de capas 4-27, 4-bit en DeltaNet y atencion completa) y Standard NL4 (4-bit no lineal en todas las capas); codificador de vision Q8 en ambas |
| Idiomas soportados | Ingles y multilingue (etiquetas de la model card; lista completa no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propio del SDK Desert Ant); `tokenizer.json` en el repositorio |

Tamano del repositorio en Hugging Face: 14,8 GB. Ficheros principales:

| Fichero | Edicion | Tamano | SHA-256 |
|---|---|---:|---|
| `ant/qwen35-4b-silver.antk` | Silver sub-4-bit con MTP nativo y vision Q8 | 2,66 GB | `51f17be44e4caa90bac726d44f345cababb68e18c78d0253b954b2852c2aa571` |
| `ant/qwen35-4b-nl4.antk` | Standard NL4 con vision Q8 | 2,81 GB | `3616efe13f325b7ae02ef931900c723606826b0f6ced7ba16f460bdea49e8df9` |
| `tokenizer.json` | Tokenizer upstream | 12,8 MB | `5f9e4d4901a92b997e463c1f46055088b6cca5ca61a6522d1b9f64c4bb81cb42` |

Ambas ediciones estan fijadas a la version v0.2.3.

## Arquitectura y entrenamiento

Segun la model card, el modelo base Qwen3.5-4B es un modelo hibrido de 4B con atencion completa y DeltaNet, mas cabezas nativas de prediccion multi-token (MTP) que habilitan decodificacion especulativa. La conversion de Desert Ant conserva el MTP dentro del fichero de pesos Silver y embebe el codificador de vision cuantizado a Q8, que anade 361 MB a cada fichero y se carga de forma perezosa tras la primera imagen en Metal y Vulkan.

No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni las fases de ajuste (RLHF, DPO o similares). Tampoco se detallan hiperparametros de la cuantizacion no lineal NL3/NL4 mas alla del reparto por capas descrito. Desert Ant Labs no ha entrenado el modelo: solo publica los pesos convertidos y el soporte de ejecucion del SDK (Swift para Apple, Kotlin para Android, CLI multiplataforma).

## Capacidades

- Generacion de texto conversacional multi-turno (sesiones con `session()` en Swift).
- Razonamiento con modo de pensamiento (*thinking mode*), documentado en la guia del SDK.
- Ayuda a la programacion y generacion de codigo.
- Matematicas y preguntas de razonamiento.
- Vision: entrada conjunta de texto e imagen mediante `LLMImage`, con el codificador Q8 embebido.
- Decodificacion especulativa mediante las cabezas MTP nativas de Qwen3.5.
- Ejecucion multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux y Windows.
- Aceleracion por backend: Metal, CUDA, Vulkan y CPU; seleccion explicita de backend.
- Capacidad multilingue (el modelo declara ingles y multilingue; el alcance exacto no esta disponible).
- Soporte de *tool calling* / *function calling*: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional local en iOS y Android: el modelo se integra mediante el SDK Swift o Kotlin y ofrece respuestas en streaming con 2,66 GB de pesos en memoria, encajando en dispositivos con 6 GB o mas de RAM.
- Preguntas sobre imagenes en aplicaciones moviles: la entrada de imagen por `LLMImage` y el codificador Q8 embebido permiten descripcion de imagenes, accesibilidad o lectura de capturas sin conexion externa.
- Asistencia de codigo en portatiles Apple: con 189 tokens/s en un MacBook Pro M4 Max (36 GB) y 179 tokens/s en un Mac mini M5 Pro (24 GB), el modelo juega el papel de ayuda de codigo interactiva en local.
- Procesamiento por lotes y servidores Linux con GPU NVIDIA: la edicion CUDA alcanza 871 tokens/s en una RTX 5090 frente a 594 tokens/s de llama.cpp, adecuado para turnos de clasificacion, extraccion de JSON o resumen con baja latencia.
- Orquestacion de tareas con formato estructurado: la model card incluye JSON entre los prompts de medida, lo que indica que la generacion de salida estructurada es un uso previsto.
- Prototipado y pruebas en CPU o GPU integradas: sobre AMD Radeon 780M con Vulkan se miden 60,5 tokens/s (41,1 con llama.cpp), util para entornos sin acelerador dedicado.
- Aplicaciones de vision y television: soporte de tvOS y visionOS permite incorporar respuestas con contexto visual en pantallas de gran formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos medidos son de velocidad de decodificacion, generados con 256 tokens tras cuatro prompts (codigo, matematicas, JSON y prosa; 48-58 tokens cada uno), decodificacion voraz, sin token de parada; cada cifra es la media de las medianas de los cuatro prompts en 5 ejecuciones alternas (3 para MLX en Mac mini M6 y llama.cpp en Vulkan, 9 para llama.cpp en RTX 5090). SDK Desert Ant 7.1.0, edicion Silver v0.2.3.

| Dispositivo | Desert Ant (tokens/s) | llama.cpp (tokens/s) | MLX (tokens/s) |
|---|---:|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 871 | 594 | no disponible |
| Mac Studio M3 Ultra (96 GB) | 275 | no disponible | no disponible |
| MacBook Pro M4 Max (36 GB) | 189 | no disponible | no disponible |
| Mac mini M5 Pro (24 GB) | 179 | no disponible | no disponible |
| MacBook Pro M1 Max (32 GB) | 142 | no disponible | no disponible |
| Mac mini M6 (32 GB) | 129 | 72,3 | 55,6 |
| AMD Radeon 780M (30 GB, Vulkan) | 60,5 | 41,1 | no disponible |
| Mac mini M1 (16 GB) | 43,6 | no disponible | no disponible |

## Requisitos de hardware

- Memoria: la model card recomienda equipos con 6 GB o mas de memoria; los ficheros pesan 2,66 GB (Silver) y 2,81 GB (Standard), a lo que hay que sumar el coste de KV cache y del codificador de vision (361 MB embebidos en cada fichero, cargados de forma perezosa en Metal y Vulkan).
- GPU recomendadas: NVIDIA RTX 5090 (871 tokens/s medidos); la familia RTX 40/50 con CUDA es el objetivo natural de escritorio.
- Apple Silicon: M1 (16 GB, 43,6 tokens/s), M1 Max, M4 Max (189 tokens/s), M5 Pro, M6 (129 tokens/s) y M3 Ultra (275 tokens/s) ejecutan el modelo por Metal.
- GPU integradas: AMD Radeon 780M con Vulkan funciona a 60,5 tokens/s.
- Moviles: iOS, iPadOS y Android con soporte de Metal o Vulkan respectivamente.
- Cabe en GPU de consumo: si, dentro de la propia gama consumer aunque el modelo tiene 4B parametros, en gran medida por la cuantizacion sub-4-bit.
- Despliegue: SDK Desert Ant (Swift Package Manager 7.1.1 o superior, BOM Kotlin `ai.desertant:bom:7.1.1`), CLI Desert Ant (`da run qwen3.5-4b`, `da bench qwen3.5-4b --share`). Comparativas publicadas con llama.cpp y MLX; no se documenta vLLM, Ollama ni TGI para este formato `.antk`.
- Latencia: no se publica latencia de primer token; los datos de throughput son de decodificacion, con la metodologia descrita en la seccion anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| desert-ant-labs/qwen35-4b (Silver) | 4B, pesos de 2,66 GB | no disponible | 871 tokens/s en RTX 5090; 129 en Mac mini M6 | Apache-2.0 | Hugging Face, SDK Desert Ant |
| Qwen/Qwen3.5-4B (upstream) | 4B | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |
| Ejecucion via llama.cpp de este mismo modelo | 4B | no disponible | 594 tokens/s en RTX 5090; 72,3 en Mac mini M6 | Apache-2.0 (modelo) | Herramienta externa |
| Ejecucion via MLX de este mismo modelo | 4B | no disponible | 55,6 tokens/s en Mac mini M6 | Apache-2.0 (modelo) | Herramienta externa |
| Otros modelos de 4B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado beta: la model card etiqueta la publicacion como Beta y fijada a la version v0.2.3; cambios de API o de numeros de rendimiento entre versiones son posibles.
- No es un modelo entrenado por Desert Ant Labs: cualquier limitacion del Qwen3.5-4B upstream (sesgos, alucinacion, calidad multilingue) se hereda, y no se документируют por separado.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni de tasas de alucinacion para esta cuantizacion; las cuantizaciones sub-4-bit pueden degradar tareas sensibles a precision.
- Cobertura de idiomas no detallada: solo constan las etiquetas `en` y `multilingual`; no hay lista de idiomas ni evaluaciones por idioma.
- Longitud de contexto no disponible: no se puede asumir la ventana del modelo upstream sin verificarla.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la redistribucion del formato `.antk` y su ejecucion dependen del SDK Desert Ant, cuyos terminos no se detallan en la informacion disponible.
- Dependencia de proveedor: el formato `.antk` no es portable a vLLM, TGI ni Ollama segun la documentacion; llama.cpp y MLX aparecen solo como comparativas de velocidad.
- Vision: el codificador Q8 anade 361 MB por fichero y se carga de forma perezosa en Metal y Vulkan; el comportamiento en CPU no se detalla.
- Memoria: los requisitos de 6 GB o mas son orientativos; en dispositivos justos la KV cache y la imagen pueden agotar la memoria disponible.
- El repositorio pesa 14,8 GB frente a ficheros de 2,66 y 2,81 GB, por lo que hay que seleccionar el fichero concreto y no descargar el repositorio completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/qwen35-4b
- Ficheros de la version v0.2.3: https://huggingface.co/desert-ant-labs/qwen35-4b/tree/v0.2.3
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Guia del LLM del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- CLI Desert Ant: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Script de instalacion (macOS y Linux): https://desertant.com/install.sh
- Script de instalacion (Windows): https://desertant.com/install.ps1
- Grafico de velocidad: https://raw.githubusercontent.com/Desert-Ant-Labs/desert-ant-core/main/docs/models/assets/qwen35-4b/speed-sdk-7.1.0.png
- Documentacion de origen de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/qwen35-4b.md
