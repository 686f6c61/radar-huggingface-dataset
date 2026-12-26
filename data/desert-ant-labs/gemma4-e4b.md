# desert-ant-labs/gemma4-e4b

## Resumen

Gemma 4 E4B es el modelo compacto de la familia Gemma 4 de Google DeepMind, con unos 4B de parametros efectivos y disenado para ejecucion local en dispositivos con 8 GB o mas de memoria. Este repositorio, publicado por Desert Ant Labs, no contiene los pesos originales sino su conversion al formato `.antk` del Desert Ant SDK, dirigida a inferencia on-device en iOS, macOS, tvOS, visionOS, Android, Linux y Windows con aceleracion Metal, CUDA o Vulkan.

El modelo resuelve el caso de uso de chat diario, redaccion y resumen en local, sin depender de la nube, con dos ediciones cuantizadas (Silver, sub-4-bit mixta, y Standard 4-bit NL4) y dos cabezas de decodificacion especulativa (Assistant MTP de Google y EAGLE-3). El SDK reporta 113 tokens/s en un Mac mini M6 y 539 tokens/s en una RTX 5090.

Es relevante ahora porque empaqueta un modelo de Google bajo licencia Apache-2.0 en un runtime multiplataforma con cuantizacion agresiva y decodificacion especulativa integrada, lo que reduce la barrera para desplegar LLMs en movil y escritorio sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun modelo base google/gemma-4-E4B-it); no se detalla si es denso o MoE en la informacion disponible |
| Parametros totales | No disponible (la model card indica "4B-effective", sin desglose de parametros totales) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Silver (sub-4-bit: NL4 en capas 0-23 y 41, NL3 en capas FFN 24-40, atencion 4-bit, KV en 4-bit); Standard NL4 (4-bit no lineal en capas del transformer, embeddings PLE a 8-bit); cabezas draft EAGLE-3 4-bit NL4 y Assistant MTP |
| Idiomas soportados | Ingles y multilingue (segun etiquetas de la model card); lista de idiomas no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propietario del Desert Ant SDK) |

## Arquitectura y entrenamiento

El modelo es una conversion del checkpoint oficial `google/gemma-4-E4B-it` de Google DeepMind, no un entrenamiento de Desert Ant Labs. La model card indica que se trata de un modelo de 4B de parametros efectivos orientado a chat local, con equiparacion a la familia Gemma 4; no se detalla el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La etiqueta `speculative-decoding` y la presencia de dos cabezas draft confirman el soporte de decodificacion especulativa como optimizacion de inferencia, con drafting activo por defecto en el SDK.

La innovacion tecnica principal del paquete es la cuantizacion no lineal mixta del SDK: la edicion Silver combina bloques NL4 y NL3 en funcion del rol de cada capa (capas propietarias de KV a 4-bit, capas FFN internas a 3-bit, atencion a 4-bit) y mantiene embeddings a 8-bit, lo que reduce el peso a 5,59 GB. La edicion Standard NL4 pesa 5,75 GB. El repositorio incluye ademas el tokenizador upstream (32,2 MB) y dos cabezas draft de 51 MB y 90,2 MB.

## Capacidades

- Generacion de texto, conversacion multi-turno, redaccion y resumen.
- Modo de razonamiento ("thinking mode") segun se documenta en la guia del SDK.
- Decodificacion especulativa con dos cabezas draft opcionales (Assistant MTP y EAGLE-3) para acelerar la generacion.
- Capacidad multilingue segun etiquetas, aunque la lista exacta de idiomas no se detalla.
- Integracion via CLI, Swift y Kotlin, con streaming de tokens.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Chat local en escritorio: el modelo esta pensado para conversacion diaria con 4B de parametros efectivos y 5,6-5,8 GB de peso, lo que permite ejecutar el modelo completamente en un MacBook o en un PC de escritorio sin conexion.
- Aplicaciones iOS y macOS con Swift: el SDK expone `LLM.load(.gemma4E4B)` y streaming de tokens, adecuado para asistentes integrados en apps de Apple con aceleracion Metal.
- Aplicaciones Android con Kotlin: integracion mediante `ai.desertant:llm` y BOM 7.1.1 para asistentes en dispositivo.
- Redaccion y resumen en movil: con 8 GB de RAM, el modelo puede mantenerse en memoria y generar resumenes con velocidades de 40,9 tokens/s en Mac mini M1 y 113 tokens/s en Mac mini M6.
- Benchmark de runtime: el CLI ofrece `da bench gemma-4-e4b --share` para medir throughput en distintas plataformas antes de elegir despliegue.
- Inferencia en GPU de gama alta: en una RTX 5090 alcanza 539 tokens/s con drafting, lo que permite usarlo como modelo pequeno de baja latencia para tareas de clasificacion, extraccion o generacion corta en pipelines locales.
- Evaluacion de cuantizacion: el repositorio permite comparar Silver (3/4-bit mixta) frente a Standard NL4 en precisión y velocidad en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica medidas de velocidad de decodificacion (tokens/s, 256 tokens generados tras cuatro prompts, greedy, media de medianas sobre 5 ejecuciones):

| Dispositivo | Desert Ant | llama.cpp | MLX |
|---|---:|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 539 | 626 | no disponible |
| Mac Studio M3 Ultra (96 GB) | 221 | no disponible | no disponible |
| Mac mini M5 Pro (24 GB) | 154 | no disponible | no disponible |
| MacBook Pro M4 Max (36 GB) | 138 | no disponible | no disponible |
| Mac mini M6 (32 GB) | 113 | 108 | 50,0 |
| AMD Radeon 780M (30 GB, Vulkan) | 63,7 | 61,7 | no disponible |
| Mac mini M1 (16 GB) | 40,9 | no disponible | no disponible |

Sin drafting, Desert Ant decodifica a 360 tokens/s en RTX 5090 (frente a 271 de llama.cpp Q4_K_M y 282 de UD-Q3_K_XL), 56,7 tokens/s en Mac mini M6 (frente a 48,3 de llama.cpp UD-Q3_K_XL y 50,0 de MLX) y 27,7 tokens/s en Radeon 780M (frente a 24,7 de llama.cpp).

## Requisitos de hardware

- VRAM/RAM estimada en inferencia: ~5,6 GB para Silver y ~5,8 GB para Standard, mas memoria para el contexto y la cabeza draft (51-90 MB). La model card recomienda 8 GB o mas de memoria total.
- GPU compatibles: NVIDIA con CUDA, GPUs con Vulkan, Apple Silicon con Metal (M1 a M6, Ultra y Pro).
- Cabe en GPU de consumo: si, en cualquier Apple Silicon desde el M1 (16 GB) y en GPUs de escritorio con 8-16 GB de memoria; no hay datos de GPUs como la RTX 4090 en la informacion disponible.
- Despliegue: Desert Ant SDK (Swift/Kotlin/CLI), con comparativas frente a llama.cpp y MLX; no se documenta soporte de vLLM, TGI ni Ollama en este repositorio.
- Latencia/throughput: 40,9 tokens/s en Mac mini M1, 113 en Mac mini M6, 539 en RTX 5090 con drafting y 360 sin drafting.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| desert-ant-labs/gemma4-e4b | 4B efectivos | No disponible | 539 tokens/s (RTX 5090) | Apache-2.0 | `.antk` |
| google/gemma-4-E4B-it (original) | 4B efectivos | No disponible | No disponible | Apache-2.0 | safetensors (formato upstream) |
| Otros modelos de ~4B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos publicados de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no fue entrenado por Desert Ant Labs; el repositorio solo contiene pesos convertidos, por lo que las limitaciones subyacentes de Gemma 4 E4B se heredan del modelo base.
- Riesgo de alucinacion esperable en un modelo de 4B, sin benchmarks publicados que lo cuantifiquen.
- La longitud de contexto no esta documentada en la informacion disponible.
- La lista completa de idiomas no esta disponible; solo se confirma ingles y "multilingue".
- La emision de tokens con drafting depende del SDK y de las cabezas draft especificas; sin ellas el rendimiento cae a 360 tokens/s en RTX 5090.
- Los pesos estan en formato `.antk`, por lo que solo son utilizables con el Desert Ant SDK; para usarlos con otros runtimes hay que partir del modelo base original.
- Estado del modelo: Beta segun la model card.
- No se documentan capacidades de tool calling ni de agentes, por lo que no deberian asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/gemma4-e4b
- Weights v0.2.2: https://huggingface.co/desert-ant-labs/gemma4-e4b/tree/v0.2.2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- SDK core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Guia LLM del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- CLI: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Instalador: https://desertant.com/install.sh
- Grafica de velocidad: https://raw.githubusercontent.com/Desert-Ant-Labs/desert-ant-core/main/docs/models/assets/gemma4-e4b/speed-sdk-7.1.0.png
