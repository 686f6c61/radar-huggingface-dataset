# desert-ant-labs/qwen35-9b

## Resumen

Qwen3.5-9B es un modelo de lenguaje multimodal de 9.000 millones de parametros desarrollado por el equipo Qwen de Alibaba Cloud, distribuido como pesos abiertos bajo licencia Apache-2.0. Esta ficha corresponde a la conversion publicada por Desert Ant Labs (repositorio `desert-ant-labs/qwen35-9b`), que empaqueta los pesos originales en el formato `.antk` propietario del Desert Ant SDK para su ejecucion local en iOS, macOS, tvOS, visionOS, Android, Linux y Windows.

El objetivo de esta conversion es el despliegue en dispositivo (on-device): el SDK ofrece backends para Apple Silicon con Metal, NVIDIA con CUDA, otras GPU mediante Vulkan y CPU, ademas de decodificacion especulativa basada en la cabeza nativa de prediccion multi-token (MTP) de Qwen3.5. El modelo acepta texto e imagenes y esta orientado a escritura, generacion de codigo, razonamiento estructurado y preguntas sobre imagenes en equipos con 8 GB de memoria o mas (12 GB en Android).

Su relevancia actual reside en que reduce el peso de un modelo de 9B a 5,38 GB (edicion Silver, cuantizacion mixta por debajo de 4 bits) o 5,68 GB (edicion Standard NL4 a 4 bits), manteniendo el codificador de vision Q8 y la cabeza MTP embebidos en el archivo de pesos, con velocidades medidas de 581 tokens/s en una RTX 5090 y 73,3 tokens/s en un Mac mini M6. El estado del modelo se declara como Beta (version de pesos v0.2.3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas DeltaNet y atencion completa; 32 capas; cabeza nativa de prediccion multi-token (MTP) |
| Parametros totales | 9B (segun denominacion del modelo; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Silver: mixta sub-4-bit (3 y 4 bits; capas de borde 0-3 y 28-31 a 4 bits, proyecciones down a 4 bits en las 32 capas, gate/up interiores a 3 bits en capas 4-27, DeltaNet y atencion completa a 4 bits); Standard NL4: cuantizacion no lineal de 4 bits en todas las capas; codificador de vision Q8 embebido (494 MB) |
| Idiomas soportados | Ingles y multilingue (sin listado cerrado de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (Desert Ant SDK) + `tokenizer.json` |

Otros datos de interes: tamano del repositorio 25,9 GB; pesos Silver 5,38 GB (SHA-256 `685e071cf449facb70b206a4db4f1776ee20c2d3244a1f377f81d726cd7e8c06`); pesos NL4 5,68 GB (SHA-256 `9aba819043cd6fbba20174c973a5913acaef4116427bfc3a2acd7f74100ed683`); tokenizer 12,8 MB. Requiere el SDK `ai.desertant:bom:7.1.1` o superior (Swift/Kotlin) o el Desert Ant CLI.

## Arquitectura y entrenamiento

Qwen3.5-9B es un modelo multimodal de la familia Qwen3.5 con 32 capas que combina DeltaNet y atencion completa, y que incorpora de forma nativa una cabeza de prediccion multi-token (MTP) empleada para decodificacion especulativa. La conversion de Desert Ant Labs preserva esa cabeza MTP y añade un codificador de vision cuantizado a Q8 (494 MB) dentro del propio archivo `.antk`; en Metal y Vulkan el codificador se carga de forma perezosa la primera vez que se procesa una imagen.

La cuantizacion aplicada difiere entre ediciones. La edicion Silver usa un esquema mixto NL3/NL4: capas de borde (0-3 y 28-31) y proyecciones `down_proj` de las 32 capas a 4 bits, proyecciones `gate_proj`/`up_proj` de las capas interiores (4-27) a 3 bits y los bloques DeltaNet y de atencion completa a 4 bits. La edicion Standard (NL4) aplica cuantizacion no lineal de 4 bits en todas las capas.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del corpus, ni sobre si el modelo original empleo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detalla la naturaleza del esquema NL3/NL4 ni si existe calibracion especifica por capa.

## Capacidades

- Generacion de texto conversacional y de proposito general, orientada a escritura.
- Generacion y asistencia de codigo.
- Razonamiento estructurado y modo de pensamiento (thinking mode) explicito, segun la guia del SDK.
- Entrada multimodal de texto e imagen (pipeline `image-text-to-text`), con preguntas y respuestas sobre imagenes.
- Sesiones multiturno mediante `session()` en Swift y streaming de tokens en Swift y Kotlin.
- Decodificacion especulativa soportada por la cabeza MTP nativa incluida en los pesos.
- Ejecucion local multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux y Windows, con backends Metal, CUDA, Vulkan y CPU.
- Multilingue segun las etiquetas del autor, aunque el listado de idiomas no esta especificado.
- Soporte de tool calling / function calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Edicion de texto local en portatil: con 5,38 GB de pesos y 8 GB de RAM, Qwen3.5-9B permite redactar y reescribir documentos sin salida a la nube, usando el streaming del SDK para mostrar la respuesta progresivamente.
- Asistencia de programacion en el IDE: el modelo complementa codigo y responde preguntas tecnicas en local; su generacion de 73,3 tokens/s en un Mac mini M6 es suficiente para autocompletado y chat interactivo, y de 581 tokens/s en RTX 5090 para trabajos por lotes.
- Descripcion y analisis de imagenes en aplicaciones moviles: el codificador de vision Q8 embebido permite responder "que se muestra en esta imagen" desde una app Android de 12 GB de RAM o en iOS/macOS, sin componente de vision adicional.
- Generacion de JSON y salida estructurada: el benchmark propio del SDK mide prompts de JSON, codigo, matematicas y prosa, lo que indica uso previsto como generador de payloads estructurados en pipelines locales.
- Razonamiento en dos fases con decodificacion especulativa: activando el modo de pensamiento y aprovechando la cabeza MTP, se reducen los costes de decodificacion en tareas de matematicas y logica sobre hardware de consumo.
- Automatizacion en el borde (edge) para dispositivos sin GPU discreta: en un AMD Radeon 780M con Vulkan el modelo genera 36,9 tokens/s, lo que permite clasificacion, resumen y extraccion de datos en entornos sin CUDA.
- Integracion en apps Swift y Kotlin: el SDK expone `LLM.load(.qwen35_9B)` y `LLMDescriptor.qwen35_9B`, de modo que la misma logica puede servir en iOS, macOS y Android para resumen y chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos publicados son de velocidad de decodificacion con el Desert Ant SDK 7.1.0:

| Dispositivo | Desert Ant | llama.cpp | MLX |
|---|---:|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 581 | 441 | no disponible |
| Mac Studio M3 Ultra (96 GB) | 176 | no disponible | no disponible |
| MacBook Pro M4 Max (36 GB) | 117 | no disponible | no disponible |
| Mac mini M5 Pro (24 GB) | 100 | no disponible | no disponible |
| MacBook Pro M1 Max (32 GB) | 86,1 | no disponible | no disponible |
| Mac mini M6 (32 GB) | 73,3 | 45,4 | 31,3 |
| AMD Radeon 780M (30 GB, Vulkan) | 36,9 | 28,8 | no disponible |
| Mac mini M1 (16 GB) | 24,9 | no disponible | no disponible |

Unidades: tokens/s en decodificacion. Metodologia declarada: generacion de 256 tokens tras cuatro prompts (codigo, matematicas, JSON y prosa, de 48 a 58 tokens cada uno), decodificacion codiciosa y sin token de parada; cada cifra es la media de las medianas de los cuatro prompts en 5 ejecuciones alternas (3 en MLX sobre Mac mini M6 y en llama.cpp sobre Vulkan; 9 en llama.cpp sobre RTX 5090). La edicion medida por Desert Ant es Silver (v0.2.3, 5,38 GB).

## Requisitos de hardware

- Memoria necesaria: los pesos ocupan 5,38 GB (Silver) o 5,68 GB (NL4); el autor recomienda equipos con 8 GB de memoria o mas en portatiles y sobremesa, y 12 GB en Android.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB, CUDA) con 581 tokens/s; Apple Silicon de gama alta como M3 Ultra (176 tokens/s), M4 Max (117 tokens/s) o M5 Pro (100 tokens/s).
- GPU de consumo: funciona en Mac mini M6 (73,3 tokens/s), M1 Max (86,1 tokens/s), Mac mini M1 (24,9 tokens/s) y en GPU integrada AMD Radeon 780M mediante Vulkan (36,9 tokens/s); no hay datos para RTX 4090 ni otros modelos NVIDIA de consumo.
- Opciones de despliegue: Desert Ant SDK (Swift para Apple, Kotlin para Android), Desert Ant CLI (`da run qwen3.5-9b`, `da bench qwen3.5-9b --share`) y ejecucion en CPU. Los pesos `.antk` no son directamente utilizables en vLLM, llama.cpp, Ollama o TGI; la comparativa de velocidad con llama.cpp y MLX corresponde a las versiones de esos motores de los pesos originales.
- Latencia y throughput: throughput de decodificacion segun la tabla anterior; la latencia por token no se publica, aunque a 73,3 tokens/s ronda 13,6 ms por token en el Mac mini M6. En RTX 5090 (581 tokens/s) se situa en torno a 1,7 ms por token.
- Carga de vision: el codificador Q8 añade 494 MB y se carga de forma perezosa en Metal y Vulkan en la primera imagen procesada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen3.5-9B (conversion Desert Ant Labs) | 9B | no disponible | `.antk` | Apache-2.0 | 581 tokens/s en RTX 5090; 73,3 en Mac mini M6 |
| Qwen/Qwen3.5-9B (upstream) | 9B | no disponible | no disponible | Apache-2.0 | no disponible en la informacion proporcionada |
| llama.cpp sobre Qwen3.5-9B | 9B | no disponible | no disponible | Apache-2.0 | 441 tokens/s en RTX 5090; 45,4 en Mac mini M6; 28,8 en Radeon 780M |
| MLX sobre Qwen3.5-9B | 9B | no disponible | no disponible | Apache-2.0 | 31,3 tokens/s en Mac mini M6 |

La comparativa con otros modelos de 9B multimodales (por ejemplo, familias Llama, Gemma o Phi) no puede elaborarse con datos verificables de la informacion proporcionada: no se especifican parametros, longitudes de contexto ni resultados de calidad de esos modelos en este contexto. Los datos disponibles solo permiten comparar motores de inferencia sobre el mismo modelo base.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K ni similares) para esta conversion; no hay evidencia publicada sobre la degradacion introducida por la cuantizacion mixta NL3/NL4 frente al modelo original.
- El modelo puede alucinar contenido, en especial en tareas factuales y en descripciones de imagenes; no se documenta calibracion ni tecnicas de mitigacion.
- El listado de idiomas no esta cerrado: las etiquetas indican `en` y `multilingual`, sin garantia especifica para castellano.
- La longitud de contexto no esta publicada, lo que impide dimensionar aplicaciones que dependan de ventanas largas.
- La conversion depende de un SDK propietario (Desert Ant, version minima 7.1.1) y de un formato de pesos `.antk`; la portabilidad a otros motores no esta soportada por el autor.
- El estado declarado es Beta (pesos v0.2.3); se recomienda fijar la version y verificar el SHA-256 antes de usar en produccion.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar las condiciones del upstream `Qwen/Qwen3.5-9B` y las del Desert Ant SDK antes de distribuir productos.
- Los datos de velocidad del autor fueron medidos con su SDK 7.1.0; las cifras de terceros (llama.cpp, MLX) se obtuvieron con configuraciones y modelos distintos y las comparativas no son de igualdad de condiciones (ediciones, backend y numero de ejecuciones difieren).
- La cuantizacion de 3 bits en proyecciones `gate_proj`/`up_proj` de las capas 4-27 puede afectar de forma no documentada a tareas sensibles a precision, como matematicas o generacion de codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/qwen35-9b
- Pesos version v0.2.3: https://huggingface.co/desert-ant-labs/qwen35-9b/tree/v0.2.3
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Desert Ant Core (SDK Swift/Kotlin): https://github.com/Desert-Ant-Labs/desert-ant-core
- Guia del SDK para LLM: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Desert Ant CLI: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Instalador macOS/Linux: https://desertant.com/install.sh
- Instalador Windows: https://desertant.com/install.ps1
- Documentacion fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core (ruta `docs/models/qwen35-9b.md`)
- Grafica de velocidad publicada: https://raw.githubusercontent.com/Desert-Ant-Labs/desert-ant-core/main/docs/models/assets/qwen35-9b/speed-sdk-7.1.0.png
