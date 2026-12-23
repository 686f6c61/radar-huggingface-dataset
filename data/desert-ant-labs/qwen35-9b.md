# desert-ant-labs/qwen35-9b

## Resumen

Qwen3.5-9B es un modelo multimodal de 9.000 millones de parametros desarrollado por el equipo Qwen de Alibaba Cloud, empaquetado y cuantizado por Desert Ant Labs para su SDK de inferencia local. El modelo acepta texto e imagenes como entrada y esta disenado para tareas de escritura, generacion de codigo, razonamiento estructurado y preguntas sobre imagenes en dispositivos de consumo.

Esta ficha cubre la distribucion de Desert Ant Labs, que convierte los pesos originales de Qwen/Qwen3.5-9B al formato propietario `.antk`. El repositorio ofrece dos ediciones cuantizadas (Silver, sub-4-bit mixta, y Standard NL4 de 4 bits) que incluyen la cabeza de prediccion multi-token (MTP) nativa de Qwen3.5 y un codificador de vision Q8 embebido. El interes actual reside en que permite ejecutar un modelo multimodal de 9B en portatiles con 8 GB de memoria, telefonos Android con 12 GB, GPUs NVIDIA con CUDA, GPUs con Vulkan y CPU, con velocidades declaradas de hasta 581 tokens/s en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), con capas DeltaNet y atencion completa; cabeza MTP nativa |
| Parametros totales | 9B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Silver: mixta 3-bit/4-bit (capas 0-3 y 28-31 en 4-bit, down projections en 4-bit, gate/up interiores 4-27 en 3-bit, DeltaNet y atencion completa en 4-bit); Standard NL4: 4-bit no lineal en todas las capas; codificador de vision Q8 embebido |
| Idiomas soportados | Ingles y multilingue (segun tags; no se detalla lista) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propietario del Desert Ant SDK); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B de Alibaba Cloud, un transformer multimodal con capas DeltaNet y capas de atencion completa, mas una cabeza de prediccion multi-token (MTP) nativa. Desert Ant Labs no entrena el modelo: convierte los pesos al formato `.antk` y los cuantiza. La edicion Silver aplica una cuantizacion mixta NL3/NL4 (3 y 4 bits) con capas de borde y proyecciones `down_proj` en 4 bits y proyecciones `gate`/`up` interiores en 3 bits; la edicion Standard NL4 usa 4 bits no lineales en todas las capas. Ambas incrustan un codificador de vision Q8 (494 MB adicionales por archivo, cargado de forma perezosa en Metal y Vulkan). La MTP nativa habilita decodificacion especulativa, que explica parte de las velocidades reportadas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Generacion de codigo y razonamiento estructurado (JSON, matematicas).
- Comprension de imagenes: entrada image-text-to-text con codificador de vision Q8 embebido.
- Modo de razonamiento explicito (thinking mode) segun la documentacion del SDK.
- Decodificacion especulativa mediante la cabeza MTP nativa.
- Streaming de tokens en Swift y Kotlin.
- Soporte multilingue (ingles y otros idiomas segun tags).
- No se menciona soporte explicito de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Asistente de escritura local en portatiles: con 8 GB de memoria y la edicion Silver (5,38 GB), el modelo puede generar y revisar texto sin conexion en macOS, Windows o Linux.
- Generacion de codigo en el editor: la entrada de texto y la velocidad de 73-117 tokens/s en Apple silicon permiten autocompletado y explicacion de codigo en local sin enviar datos a la nube.
- Preguntas sobre imagenes en movil: en Android con 12 GB, el codificador de vision Q8 embebido permite describir capturas, documentos o fotos directamente en el dispositivo.
- Procesamiento de documentos con razonamiento estructurado: salida en JSON y matematicas para extraer datos de formularios o facturas escaneadas (imagen + texto).
- Prototipado de agentes conversacionales en iOS/macOS: el SDK Swift con sesiones multi-turno y streaming facilita integrar el modelo en apps nativas.
- Inferencia en servidor con GPU: en una RTX 5090 alcanza 581 tokens/s, adecuado para servir peticiones concurrentes de bajo coste con vLLM-like throughput mediante el SDK.
- Evaluacion comparativa en hardware heterogeneo: soporte CUDA, Vulkan, Metal y CPU permite desplegar el mismo modelo en parques mixtos (AMD Radeon 780M a 36,9 tokens/s).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se reportan datos de velocidad de decodificacion (tokens/s, Desert Ant SDK 7.1.0, 256 tokens por prompt, greedy):

| Dispositivo | Desert Ant | llama.cpp | MLX |
|---|---:|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 581 | 441 | - |
| Mac Studio M3 Ultra (96 GB) | 176 | - | - |
| MacBook Pro M4 Max (36 GB) | 117 | - | - |
| Mac mini M5 Pro (24 GB) | 100 | - | - |
| MacBook Pro M1 Max (32 GB) | 86,1 | - | - |
| Mac mini M6 (32 GB) | 73,3 | 45,4 | 31,3 |
| AMD Radeon 780M (30 GB, Vulkan) | 36,9 | 28,8 | - |
| Mac mini M1 (16 GB) | 24,9 | - | - |

## Requisitos de hardware

- VRAM/memoria estimada: 5,38 GB (Silver) o 5,68 GB (Standard NL4) para los pesos; el codificador de vision Q8 anade 494 MB cargados de forma perezosa.
- Memoria minima declarada: 8 GB en portatiles y sobremesa; 12 GB en Android.
- GPU recomendadas: NVIDIA RTX 5090 (581 tokens/s), Apple M3 Ultra, M4 Max, M5 Pro, M1 Max; AMD Radeon 780M con Vulkan.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas (RTX 5090, Apple silicon de 16 GB en adelante; Mac mini M1 de 16 GB a 24,9 tokens/s).
- Opciones de despliegue: Desert Ant SDK (Swift, Kotlin, CLI) en iOS, macOS, tvOS, visionOS, Android, Linux y Windows; soporte de backends Metal, CUDA, Vulkan y CPU. No se menciona soporte de vLLM, llama.cpp, Ollama o TGI para el formato `.antk` (llama.cpp y MLX solo aparecen como referencias de velocidad comparativa).
- Latencia y throughput: 581 tokens/s en RTX 5090, 176 en M3 Ultra, 73,3 en Mac mini M6, 24,9 en Mac mini M1.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (Desert Ant) | 9B | No disponible | Si (texto + imagen) | Apache-2.0 | `.antk`, SDK Desert Ant |
| Qwen/Qwen3.5-9B (upstream) | 9B | No disponible | Si | Apache-2.0 | Pesos originales en Hugging Face |
| Alternativas de 9B (p. ej. familia Llama 3.1 8B, Gemma 2 9B) | 8-9B | No disponible en esta ficha | Variable | Variable | No disponible en esta ficha |

No se han proporcionado datos suficientes para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Estado beta: el propio autor marca el modelo como Beta.
- Formato propietario `.antk`: solo ejecutable con el Desert Ant SDK; no es compatible directamente con ecosistemas estandar como transformers, vLLM o llama.cpp.
- Cuantizacion agresiva (3-bit en capas interiores de la edicion Silver): puede degradar la precision frente a los pesos originales en tareas sensibles.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados de calidad en la informacion disponible.
- Longitud de contexto no especificada: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Idiomas: la model card solo lista ingles y "multilingual" sin detalle; el rendimiento en castellano no esta verificado.
- Sin datos sobre sesgos conocidos ni sobre soporte de tool calling/agentes.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base pertenece a Alibaba Cloud; conviene revisar los terminos del repositorio upstream.
- La velocidad reportada corresponde a configuraciones concretas (SDK 7.1.0, edicion Silver, greedy, 256 tokens); el rendimiento real puede variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/qwen35-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pesos v0.2.3: https://huggingface.co/desert-ant-labs/qwen35-9b/tree/v0.2.3
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- CLI: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Guia del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Grafico de velocidad: https://raw.githubusercontent.com/Desert-Ant-Labs/desert-ant-core/main/docs/models/assets/qwen35-9b/speed-sdk-7.1.0.png
