# aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF

## Resumen

Cherry-Qwen4-35B-A3B-GPU-GGUF es una cuantización GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por aidevgen y orientada a inferencia local de máxima velocidad en GPU. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B del identificador. La cuantización se distribuye en formato GGUF con un tamaño de repositorio de 32,8 GB y está pensada para ejecutarse con llama.cpp y con el motor propietario aidevgen engine (versión recomendada v1.2.7).

El interés de esta ficha radica en que aidevgen publica una cuantización con pérdida (lossy) que declara explícitamente un presupuesto de degradación de "1-2 puntos de precisión" respecto al modelo original, lo que la sitúa fuera de un gate de exactitud estricta. El autor la marca como "PROVEN / RECOMMENDED" únicamente para el perfil de máxima velocidad en GPU. La model card está redactada en inglés, el único idioma declarado en los metadatos es inglés, y la licencia es la aidevgen-community-license-1.0, una licencia propia distinta de las habituales Apache 2.0 o MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la nomenclatura del modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B), segun el identificador del modelo base; recuento no verificado |
| Parametros activos | Aproximadamente 3.000 millones (A3B), segun el identificador del modelo base |
| Longitud de contexto | Hasta 1M tokens configurable en el lanzador de aidevgen (opciones 8k, 16k, 32k, 64k, 128k hasta 1m); el valor nativo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | GGUF cuantizado con perdida (lossy-quantization); memoria de chat en 4 bits por defecto en todos los perfiles salvo `exact`, con opcion de 16 bits (`--chat-bits 16` o `-ctk f16 -ctv f16`) |
| Idiomas soportados | Ingles (unico idioma declarado en los metadatos) |
| Licencia | aidevgen-community-license-1.0 (licencia propia, etiquetada como "other") |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste computacional por token cercano al de un modelo denso de 3B pese a almacenar 35B de pesos. Esta ficha no documenta detalles del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), ya que la información proporcionada corresponde únicamente a la cuantización publicada por aidevgen.

La innovación técnica de esta publicación no está en la arquitectura sino en el proceso de cuantización y en el runtime. aidevgen aplica una cuantización con pérdida controlada por un presupuesto de precisión declarado de 1-2 puntos, y acompaña los pesos con un motor propio (aidevgen engine v1.2.7) que gestiona perfiles de calidad/velocidad (`exact`, `exact_fast`, `high`, `balanced`, `fast`, `faster`, `turbo`, `turbo_plus`), selección de backend por tarjeta gráfica (CUDA, Vulkan, ROCm, SYCL, Metal, OpenCL, OpenVINO) y tamaño de contexto configurable. Desde la versión v1.2.5, la memoria de chat se almacena en 4 bits en todos los perfiles excepto `exact`, lo que reduce el consumo de memoria a costa de variaciones en la formulación de las respuestas. El autor advierte que las cifras de rendimiento de la model card se midieron antes de v1.2.5.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline `text-generation` y etiqueta `conversational`.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades específicas en la información disponible).
- Ejecución local en CPU, GPU o modo híbrido (GPU con memoria en RAM) mediante el lanzador de aidevgen.
- Contexto configurable desde 8k hasta 1M tokens, con ajuste automático (`auto`) al máximo que quepa a plena velocidad en el equipo.
- Perfiles de inferencia ajustables que intercambian calidad por velocidad, incluidos perfiles experimentales (`turbo`, `turbo_plus`).
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp / llama-server.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, function calling ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Chat local en estación de trabajo con GPU de consumo: el modelo se ejecuta con `aidevgen --model cherry --where gpu --profile balanced` y sirve un chat web en `http://127.0.0.1:8080`; es adecuado porque el perfil `balanced` es el recomendado por el autor para uso diario con un coste de calidad medido y pequeño.
- Borradores y brainstorming de baja latencia: los perfiles `fast` y `faster` están pensados explícitamente para chat, borradores e ideación, donde la variación en la formulación de las respuestas es aceptable.
- Procesamiento de documentos largos en inglés: con `--context 128k` o superior (hasta 1m) el modelo mantiene conversaciones extensas, a cambio de mayor consumo de memoria; útil para resumen y preguntas sobre contratos o informes en inglés.
- Evaluación comparativa de cuantizaciones: el comando `aidevgen --model cherry --benchmark` mide la velocidad real en el equipo del usuario y genera `aidevgen-benchmark.txt`, lo que permite comparar perfiles y decidir el equilibrio calidad/velocidad antes de desplegar.
- Inferencia en equipos sin GPU dedicada: con `--where cpu` el modelo funciona en cualquier PC, y con `--where hybrid` aprovecha la VRAM disponible aunque los pesos no quepan completos; el autor indica que el tamaño de memoria decide la velocidad, no si el modelo arranca.
- Integración en pipelines con llama.cpp: al ser un GGUF estándar, puede servirse con `llama-server` y fijar precisión de caché con `-ctk f16 -ctv f16` cuando se necesita reproducibilidad de redacción.
- Prototipado de asistentes conversacionales en inglés con requisitos de privacidad: la inferencia es totalmente local, sin llamadas a API externas, lo que encaja en entornos con datos sensibles que no pueden salir de la máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara que la cuantización supera un gate de calidad con un presupuesto de pérdida de "1-2 puntos de precisión" respecto al modelo original, sin especificar qué benchmark ni qué valores absolutos. Tampoco se publican cifras de throughput o latencia; el autor remite a la medición local con `aidevgen --model cherry --benchmark`.

## Requisitos de hardware

- Tamaño de descarga: aproximadamente 31 GB según la model card (32,8 GB de repositorio en Hugging Face); el disco debe tener espacio libre para esa descarga.
- VRAM estimada: no disponible de forma explícita; el autor indica que el modelo no necesita caber completo en memoria y que la memoria disponible determina la velocidad, no la viabilidad. Con 35B de parámetros en cuantización con pérdida y memoria de chat en 4 bits, el rango práctico se sitúa en torno a los 20-32 GB de VRAM para ejecución completa en GPU, aunque esta cifra es una estimación y no un dato publicado.
- GPU recomendadas: el motor usa NVIDIA vía CUDA y otras tarjetas con memoria propia vía Vulkan de forma automática. Desde v1.2.7 admite ROCm (AMD), SYCL (Intel), OpenVINO (Intel), OpenCL y Metal (Apple), pero el autor advierte que ninguna de estas rutas se ha probado en un dispositivo real y se listan como "untested card type".
- GPU de consumo: no se confirma compatibilidad con tarjetas concretas como RTX 4090; el modo `hybrid` permite usar la VRAM disponible con respaldo en RAM del sistema.
- Opciones de despliegue: aidevgen engine v1.2.7 (Windows x64 y Linux x64, paquetes `PREVIEW` para Windows ARM, Linux ARM, macOS y Android), llama.cpp y llama-server.
- Latencia y throughput: no disponibles. El autor afirma que las versiones posteriores a v1.2.3 son más rápidas en tarjetas NVIDIA que v1.2.2 en sus pruebas, y que v1.2.4 añadió una aceleración para uso solo con procesador, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cherry-Qwen4-35B-A3B-GPU-GGUF | 35B totales / ~3B activos (MoE) | Configurable hasta 1M en el lanzador | Sin benchmarks publicados; pérdida declarada de 1-2 puntos | aidevgen-community-license-1.0 | Hugging Face, GGUF, 6.918 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos (MoE) | No disponible en la información proporcionada | No disponible | No disponible | Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo base | 35B totales / ~3B activos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo base y a la existencia de otras cuantizaciones del mismo.

## Limitaciones y advertencias

- Cuantización con pérdida: el propio autor admite una degradación de 1-2 puntos de precisión respecto al modelo base; no es adecuada para tareas que exijan exactitud estricta.
- Memoria de chat en 4 bits por defecto en todos los perfiles salvo `exact`, lo que puede alterar la redacción de las respuestas; para evitarlo hay que usar `--chat-bits 16` o `-ctk f16 -ctv f16`.
- Las cifras de rendimiento de la model card se midieron antes de la versión v1.2.5 del motor y pueden no reflejar el comportamiento actual.
- Los backends ROCm, SYCL, Metal, OpenVINO y OpenCL no se han probado en dispositivos reales; con OpenCL el modelo se ejecuta en el procesador porque esa librería no puede calcular uno de sus formatos de pesos en la tarjeta.
- Idioma: solo inglés declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia propia aidevgen-community-license-1.0: hay que revisar el archivo LICENSE antes de cualquier uso comercial, ya que no es una licencia estándar permisiva.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos de lenguaje y no hay benchmarks que lo acoten.
- Sesgos conocidos: no documentados en la información disponible.
- Dependencia del runtime: la experiencia "recomendada" está ligada a aidevgen engine; fuera de ese motor el comportamiento y el rendimiento pueden diferir.
- El recuento de parámetros no está verificado, según el propio aviso de la ficha de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor aidevgen engine (releases): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Guía de uso del motor: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md
- Selección de perfiles: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md#pick-a-profile
- Tipos de tarjeta en v1.2.7: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md#other-card-types-v127
- Sitio del autor: https://aidevgen.org
