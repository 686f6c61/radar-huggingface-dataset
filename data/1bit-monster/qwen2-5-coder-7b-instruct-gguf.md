# 1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF

## Resumen

Repositorio GGUF de Qwen2.5-Coder-7B-Instruct, el modelo de lenguaje especializado en codigo de Alibaba Qwen, en su variante cuantizada Q4_K_M. El autor del repositorio, 1bit-MONSTER, no realiza la cuantizacion: re-aloja los bytes originales de Qwen/Qwen2.5-Coder-7B-Instruct-GGUF en la revision `13fb94bf` sin conversiones ni modificaciones, y anade mediciones de rendimiento propias para su motor de inferencia (1bit engine) sobre hardware AMD Strix Halo.

El modelo base es un transformer decoder-only de 7.615.616.512 parametros (aproximadamente 7,6 mil millones), orientado a generacion de codigo, razonamiento tecnico y conversacion multi-turno. La relevancia de esta ficha concreta es doble: por un lado, ofrece un artefacto GGUF listo para ejecutarse en CPU o GPU con llama.cpp y motores compatibles; por otro, documenta de forma transparente una medicion de calidad de la cuantizacion (94,6 % de coincidencia top-1 y KLD media de 0,0127 frente al FP16 de referencia), por debajo del umbral del 95 % que el propio autor considera aceptable para una cuantizacion publicitada.

El repositorio ocupa 4,7 GB y contiene un unico archivo GGUF, `qwen2.5-coder-7b-instruct-q4_k_m.gguf`. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Qwen2.5-Coder; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 7.615.616.512 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en el repositorio) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de la familia Qwen2.5-Coder de Alibaba Qwen. La model card del repositorio no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde al modelo base y no se incluye aqui. Lo que si se documenta es el proceso de cuantizacion: el archivo Q4_K_M es el GGUF producido por Qwen y re-alojado sin cambios por 1bit-MONSTER.

La innovacion tecnica destacable de este repositorio no esta en el modelo sino en la verificacion de calidad de la cuantizacion. El autor mide la divergencia KL y la coincidencia top-1 del Q4_K_M frente al FP16 de referencia de Qwen (revision `13fb94bf`, sha256 de referencia `688cb5d19a53f918…`), usando 8 ventanas de 512 tokens sobre wikitext-2 en CPU con `llama-perplexity --kl-divergence` (fork `345dbad3c`). El resultado es 94,6 % de coincidencia top-1 y KLD media de 0,0127, lo que el autor califica explicitamente como por debajo de su umbral de calidad del 95 % y recomienda usar Q8_0 o superior cuando la calidad sea prioritaria.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`, `endpoints_compatible`).
- Generacion y asistencia de codigo, dado que el modelo base es Qwen2.5-Coder-7B-Instruct.
- Razonamiento tecnico y matematicas: capacidades propias del modelo base, no verificadas de forma independiente en esta ficha.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para este repositorio concreto.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado de codigo en editor local: el archivo Q4_K_M ocupa aproximadamente 4,7 GB y puede servirse con llama.cpp en un portatil con GPU integrada, ofreciendo sugerencias de codigo sin depender de la nube. Es adecuado por su tamano contenido y por estar especializado en codigo.
- Asistente de revision de codigo en CI: integrado mediante llama.cpp o un servidor compatible con la API de OpenAI, el modelo puede generar comentarios sobre diffs y detectar patrones problematicos en pipelines de integracion continua, siempre que la latencia del hardware lo permita.
- Generacion de tests unitarios: a partir de una funcion y su firma, el modelo puede proponer casos de prueba; su naturaleza instruct permite guiar el formato de salida con prompts estructurados.
- Explicacion de codigo heredado: el modelo puede resumir funciones y modulos en lenguaje natural, util en tareas de documentacion y onboarding de equipos.
- Prototipado de scripts y consultas SQL: para tareas de transformacion de datos o consultas analiticas, el modelo puede generar borradores que el desarrollador revisa antes de ejecutar.
- Despliegue en entornos con GPU AMD Strix Halo: el repositorio incluye mediciones especificas para el motor 1bit sobre Ryzen AI Max+ 395 (Radeon 8060S), con 2.084 tok/s de prompt processing y 47 tok/s de generacion, lo que lo hace adecuado para prototipos locales en ese hardware.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como referencia documentada de la perdida de calidad de Q4_K_M frente a FP16, util para equipos que deciden que cuantizacion desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio si incluye mediciones de rendimiento de inferencia y de fidelidad de la cuantizacion:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs FP16 | 94,6 % | 8 x 512 tokens wikitext-2, CPU, 2026-12-16 |
| KLD media vs FP16 | 0,0127 | Mismo experimento |
| Prompt processing (pp512) | 2.084 ± 15 tok/s | Strix Halo, HRX, llama.cpp build `5776842df`, `-ngl 99` |
| Generacion (tg128) | 47 ± 0,2 tok/s | Mismo entorno |
| Prompt processing (Vulkan, historico) | 1.224 tok/s | Septiembre 2026, backend Vulkan ya eliminado |
| Generacion (Vulkan, historico) | 41,7 tok/s | Mismo entorno historico |

## Requisitos de hardware

- VRAM estimada: alrededor de 4,7 GB para el archivo Q4_K_M en disco; en memoria, aproximadamente 5-6 GB considerando el contexto y buffers de llama.cpp.
- GPU recomendadas: el repositorio documenta ejecucion en AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) mediante el motor 1bit con backend HRX. No se documentan mediciones en NVIDIA A100, H100 ni RTX 4090.
- GPU de consumo: por tamano, el archivo cabe en GPUs consumer con 8 GB o mas de VRAM (por ejemplo RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070, RTX 4090), aunque no hay mediciones publicadas en la informacion disponible para esas tarjetas.
- Opciones de despliegue: llama.cpp (ruta documentada por el autor), motor 1bit (`1bit serve -m qwen2.5-coder-7b-instruct-q4_k_m.gguf --device hrx`), y cualquier runtime compatible con GGUF. vLLM, Ollama y TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput: en Strix Halo con el backend HRX, 2.084 tok/s de prompt processing y 47 tok/s de generacion (medicion de una sola ventana en una maquina compartida, `llama-bench -p 512 -n 128 -r 3`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repositorio (Q4_K_M re-alojado) | 7,6 B | No disponible | Apache 2.0 | GGUF Q4_K_M | 94,6 % top-1 vs FP16; mediciones en Strix Halo |
| Qwen/Qwen2.5-Coder-7B-Instruct-GGUF (original) | 7,6 B | No disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Fuente de los bytes; incluye FP16 de referencia |
| Qwen/Qwen2.5-Coder-7B-Instruct (pesos completos) | 7,6 B | No disponible | Apache 2.0 | Safetensors | Modelo base sin cuantizar |

No se dispone de datos de benchmarks comparativos con otros modelos de codigo de tamano similar (por ejemplo, CodeLlama-7B o DeepSeek-Coder-6.7B) en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 94,6 % de coincidencia top-1 frente al 95 % que 1bit-MONSTER considera minimo para una cuantizacion publicitada. Para tareas sensibles a la precision, el propio autor recomienda Q8_0 o superior.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo o explicaciones plausibles pero incorrectas; no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan en la model card de este repositorio; deben consultarse en la ficha del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; se hereda del modelo base.
- Caveat de produccion: las mediciones de rendimiento se tomaron en una unica ventana sobre una maquina compartida y con un backend especifico (HRX); no deben extrapolarse sin validacion propia.
- El repositorio no incluye otras cuantizaciones (Q8_0, Q5_K_M, etc.); solo contiene el archivo Q4_K_M.
- El backend Vulkan mencionado en mediciones historicas fue eliminado del motor 1bit, por lo que esas cifras no son reproducibles con la version actual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Perfil del autor: https://huggingface.co/1bit-MONSTER
