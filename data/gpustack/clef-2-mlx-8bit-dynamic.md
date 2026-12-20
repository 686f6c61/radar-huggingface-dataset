# gpustack/Clef-2-MLX-8bit-dynamic

## Resumen

Clef-2-MLX-8bit-dynamic es una cuantizacion de precision mixta en 8 bits del modelo multimodal Cloudflare/clef-2, publicada por gpustack y orientada a Apple Silicon mediante el framework MLX. El modelo base emplea una arquitectura `qwen4_moe` (Mixture of Experts) con torre de vision, y esta version cuantizada mantiene la torre de vision y la cabeza de decision (`joint_head`) en BF16 sin cuantizar, mientras que el backbone se comprime a 8 bits con empaquetado affine (`group_size = 64`, metodo RTN).

La relevancia de esta ficha radica en que se trata de un checkpoint especializado para inferencia de decisiones no autorregresiva (denominada SystemOne en la documentacion), pensado para ejecutarse con el motor Genie de gpustack sobre Macs con chips Apple Silicon. El repositorio ocupa 61,1 GB y contiene aproximadamente 56,89 GiB de pesos distribuidos en 33 shards.

La informacion publicada es limitada: no se detallan parametros totales, longitud de contexto, idiomas soportados ni resultados de benchmarks, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_moe` (Mixture of Experts) con torre de vision y cabeza de decision `JointSchemaHead` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit dinamica de precision mixta, empaquetado affine con `group_size = 64`, metodo RTN; overrides por modulo en `config.json` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 33 shards, ~56,89 GiB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | Cloudflare/clef-2 |
| Tamano del repositorio | 61,1 GB |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 sigue una arquitectura `qwen4_moe`, es decir, un transformer con capas de mezcla de expertos, acompanado de una torre de vision para entrada multimodal (imagen y texto) y de una cabeza de decision especifica (`joint_head.safetensors`, `JointSchemaHead`, con aproximadamente 208,25 MiB de pesos) que da soporte a inferencia de decisiones no autorregresiva.

La cuantizacion aplicada por gpustack es de tipo dinamico y de precision mixta: las proyecciones del backbone se comprimen a 8 bits con empaquetado affine estandar de MLX (`group_size = 64`, metodo RTN) en safetensors alineados a cabecera de 64 bytes, sin claves de relleno virtual. Se preservan en BF16 sin cuantizar los modulos `lm_head`, `embed_tokens`, `in_proj_a`, `in_proj_b`, `shared_expert_gate` e `index_qk_proj` (112 overrides), asi como la torre de vision completa, las normas, los routers MoE (`mlp.gate`), `A_log`, `dt_bias`, `conv1d` y la cabeza de decision `joint_head.safetensors`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- Inferencia de decisiones no autorregresiva mediante el endpoint `POST /v1/systemone`, con esquema de preguntas tipadas (`type: noul` en el ejemplo de la model card).
- Soporte de razonamiento estructurado mediante la cabeza de decision `JointSchemaHead`.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y toma de decisiones estructuradas: el modelo expone una cabeza de decision (`joint_head`) y un endpoint `/v1/systemone` que permite formular preguntas tipadas sobre un estado JSON y obtener respuestas de decision, adecuado para flujos de enrutamiento o validacion de estados en sistemas automatizados.
- Procesamiento de documentos con imagen y texto: al conservar la torre de vision en BF16, el modelo puede recibir capturas, formularios o imagenes junto a texto para tareas de extraccion o verificacion, aunque no se detallan las capacidades exactas de vision.
- Inferencia local en Apple Silicon: el checkpoint esta empaquetado en formato MLX y disenado para ejecutarse con Genie sobre Macs con chips Apple Silicon, lo que permite desplegar un modelo multimodal de gran tamano en hardware de escritorio sin GPU dedicada.
- Servicio de decision en segundo plano: Genie ofrece `genie start`, `genie ps`, `genie logs` y `genie stop`, lo que facilita integrar el modelo como servicio HTTP persistente en un entorno de desarrollo o produccion interno.
- Evaluacion y prototipado de modelos MoE cuantizados: al mantener la torre de vision y la cabeza de decision en BF16 y cuantizar solo el backbone, sirve para comparar el impacto de la cuantizacion 8-bit dinamica frente al modelo base Cloudflare/clef-2.
- Cacheo de prefijos en conversaciones multi-turno: Genie incorpora cacheo de prefijos coherente de 4 pistas, util para escenarios conversacionales con contexto repetido, aunque la longitud de contexto del modelo no esta publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 61,1 GB y los pesos cuantizados suman aproximadamente 56,89 GiB, por lo que se requiere memoria unificada (UMA) del orden de decenas de GB en Apple Silicon.
- GPU recomendadas: no se especifican GPU NVIDIA o AMD; el checkpoint esta orientado a Apple Silicon con Metal / Metal 4 mediante Genie.
- Compatibilidad con GPU de consumo: no disponible; el requisito es un Mac con Apple Silicon y macOS 14.0 o superior (macOS 26.0 recomendado), con Node.js 18+ para instalar Genie.
- Opciones de despliegue: Genie (`genie serve`, `genie start`) como motor recomendado; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gpustack/Clef-2-MLX-8bit-dynamic | no disponible | no disponible | Apache 2.0 | safetensors MLX (8-bit mixto) | Cuantizacion de Cloudflare/clef-2 para Apple Silicon |
| Cloudflare/clef-2 | no disponible | no disponible | Apache 2.0 | no disponible | Modelo base sin cuantizar |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre modelos comparables |

## Limitaciones y advertencias

- La informacion publicada es escasa: no se detallan parametros, contexto, idiomas ni benchmarks, lo que dificulta evaluar su rendimiento frente a alternativas.
- El checkpoint esta disenado especificamente para MLX y Apple Silicon; no es directamente portable a entornos CUDA o a motores de inferencia habituales como vLLM o llama.cpp.
- La cuantizacion a 8 bits del backbone puede introducir degradacion de calidad frente al modelo base Cloudflare/clef-2, aunque la torre de vision y la cabeza de decision se conservan en BF16.
- El pipeline `image-text-to-text` y la cabeza de decision implican un uso especializado; no hay evidencia publicada de su comportamiento en tareas generales de generacion de texto.
- La licencia Apache 2.0 permite uso comercial con atribucion y avisos de licencia, pero conviene revisar las condiciones del modelo base Cloudflare/clef-2.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Clef-2-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Motor Genie: https://github.com/gpustack/genie
