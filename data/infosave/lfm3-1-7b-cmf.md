# infosave/LFM3-1.7B-cmf

## Resumen

LFM3-1.7B-cmf es una cuantizacion del modelo LiquidAI/LFM3-1.7B, un modelo de lenguaje de 1.700 millones de parametros desarrollado por Liquid AI para agentes locales, tool calling y salida estructurada. El paquete lo publica el usuario infosave en formato CMF (Cortiq Model Format), un contenedor de un solo fichero disenado para el motor de inferencia `cortiq`, escrito en Rust y sin dependencias de Python ni de frameworks de machine learning.

El modelo base emplea la arquitectura tri-hibrida de Liquid AI: 24 capas compuestas por 13 capas de convolucion corta con compuerta, 6 capas de atencion completa y 5 capas de atencion de ventana deslizante, con una longitud de contexto de 262.144 tokens. El modo de razonamiento (thinking) esta activado por defecto y las etiquetas think forman parte de la plantilla de chat del checkpoint.

Su relevancia radica en que ofrece un modelo de 1.7B con contexto muy largo y capacidades de agente, empaquetado en ficheros de 0,93 GB (4 bits) y 1,76 GB (8 bits) que se ejecutan en GPU de consumo, Apple silicon y CPU mediante Vulkan, DX12, CUDA o Metal, lo que facilita el despliegue en el borde sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-hibrida de Liquid AI: 24 capas (13 de convolucion corta con compuerta, 6 de atencion completa, 5 de atencion de ventana deslizante) |
| Parametros totales | 1,7B (modelo base LFM3-1.7B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (`q8_2f`, 1,76 GB) y 4 bits (`q4tp`, 0,93 GB); normas, taps de convolucion corta y compuertas de atencion por cabeza en 16 bits; embedding y cabeza de salida comparten codec con el fichero |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | CMF (contenedor propio de cortiq); el checkpoint original esta en bf16 para Transformers |

## Arquitectura y entrenamiento

La arquitectura del modelo base es la tri-hibrida de Liquid AI, que combina capas de convolucion corta con compuerta, capas de atencion completa y capas de atencion de ventana deslizante en un total de 24 capas. Esta mezcla permite procesar secuencias de hasta 262.144 tokens reduciendo el coste computacional frente a una pila de atencion completa. El modelo esta orientado a agentes locales, tool calling y salida estructurada, y su modo de razonamiento esta activado por defecto.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion a CMF es exacta en el sentido de que una conversion a f16 del checkpoint coincide con Transformers en float32 posicion a posicion en CPU (perplejidad 13,186 frente a 13,186 y top-1 del 100 %), y las continuaciones greedy de chat son identicas en texto. En el fichero `q8_2f` la perplejidad sobre los primeros 4096 tokens de wikitext-2 es 13,14 (97,7 % de top-1 frente al original) y en `q4tp` es 15,15 (80,4 % de top-1), lo que indica que el modelo es sensible a los pesos de 4 bits.

## Capacidades

- Generacion de texto en 17 idiomas, incluidos espanol, ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Razonamiento con modo thinking activado por defecto; la plantilla de chat emite etiquetas think al inicio de la generacion y `--no-think` las cierra de forma vacia.
- Tool calling y function calling, segun la orientacion declarada del modelo base.
- Salida estructurada y uso en agentes locales.
- Capacidad de seguir instrucciones en formato chat mediante la plantilla integrada en el checkpoint.
- Generacion determinista con decodificacion greedy (`--greedy`).
- No se declaran capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con documentos extensos gracias a su ventana de 262.144 tokens, y el servidor compatible con OpenAI (`cortiq serve`) permite integrarlo en un backend existente sin reescribir la capa de API.
- Agentes locales de escritorio: al ejecutarse en GPU de consumo, Apple silicon y CPU mediante `cortiq`, encaja en asistentes de escritorio que necesitan tool calling y razonamiento sin enviar datos a la nube.
- Generacion de codigo en pipelines: el soporte de tool calling y salida estructurada permite usarlo como paso de generacion o correccion en herramientas de CI/CD, con `--greedy` para resultados reproducibles.
- Resumen y analisis de documentos largos: la ventana de 262.144 tokens permite procesar informes, contratos o expedientes completos en una sola pasada, con el fichero `q8_2f` como opcion casi sin perdida.
- Despliegue en el borde con memoria limitada: el fichero `q4tp` ocupa 0,93 GB y 0,90 GB residentes, adecuado para dispositivos con poca VRAM o para CPU, aceptando la caida de calidad (perplejidad 15,15 frente a 13,14).
- Asistente multilingue: los 17 idiomas declarados permiten atender consultas en espanol, arabe, chino o hindi con el mismo modelo y sin modelos auxiliares de traduccion.
- Automatizacion de extraccion de datos estructurados: la orientacion a salida estructurada permite convertir texto libre en JSON u otros formatos para alimentar bases de datos o APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento disponibles son de inferencia y de calidad de cuantizacion:

| Metrica | q8_2f | q4tp | bf16 original |
|---|---:|---:|---:|
| Tamano del fichero | 1,76 GB | 0,93 GB | 3,46 GB |
| Perplejidad wikitext-2 (4096 tokens) | 13,14 | 15,15 | 13,10 |
| Top-1 frente al original | 97,7 % | 80,4 % | — |
| Decode, NVIDIA A40 (Vulkan) | 166 tok/s | 231 tok/s | — |
| Decode a 1k / 4k, A40 | 135 / 130 tok/s | 184 / 165 tok/s | — |
| Prompt de 1k / 4k, A40 | 749 / 623 tok/s | 695 / 574 tok/s | — |
| Primer token con prompt de 4k, A40 | 7,6 s | 8,0 s | — |
| Decode, Apple M4 (Metal) | 48,5 tok/s | 84 tok/s | — |
| Prompt de 1k, Apple M4 | 388 tok/s | 560 tok/s | — |
| Decode, RTX A5000 (CUDA / Vulkan) | — | 274,3-282,4 / 262,9-267,1 tok/s | — |
| Prompt de 4096 tokens, RTX A5000 (CUDA) | — | 9.294-10.233 tok/s, primer token 0,40-0,44 s | — |

## Requisitos de hardware

- VRAM estimada: 1,73 GB residentes para `q8_2f` y 0,90 GB para `q4tp`; el fichero en disco ocupa 1,76 GB y 0,93 GB respectivamente.
- GPU recomendadas: NVIDIA A40 (48 GB) y RTX A5000 (24 GB) con resultados medidos; cualquier GPU NVIDIA, AMD o Intel compatible con Vulkan o DX12, y NVIDIA tambien con CUDA 12.x.
- Apple silicon: medido en Apple M4 de 10 nucleos GPU mediante Metal, con 48,5 tok/s en `q8_2f` y 84 tok/s en `q4tp`.
- GPU de consumo: cabe holgadamente en cualquier GPU con 2 GB o mas de VRAM, y en CPU.
- Opciones de despliegue: `cortiq` (CLI y servidor compatible con OpenAI en `/v1/chat/completions`, `/v1/completions` y `/v1/models`); requiere cortiq 0.8.49 o posterior, y 0.8.97 para el prompt largo en CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token de 7,6-8,0 s con prompt de 4k en A40 mediante Vulkan, y 0,40-0,44 s en RTX A5000 mediante CUDA; el decode ronda 130-282 tok/s segun fichero y GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-cmf (q8_2f) | 1,7B | 262.144 | lfm1.0 | CMF / cortiq | 1,76 GB, perplejidad 13,14, 97,7 % top-1 |
| LFM3-1.7B-cmf (q4tp) | 1,7B | 262.144 | lfm1.0 | CMF / cortiq | 0,93 GB, perplejidad 15,15, 80,4 % top-1 |
| LiquidAI/LFM3-1.7B (original) | 1,7B | 262.144 | lfm1.0 | bf16 / Transformers | 3,46 GB, perplejidad 13,10 |
| Otras alternativas de 1-2B | no disponible | no disponible | no disponible | no disponible | no se proporcionan datos de modelos comparables |

## Limitaciones y advertencias

- Sensibilidad a la cuantizacion: el modelo de 1,7B pierde calidad con pesos de 4 bits (perplejidad 15,15 y 80,4 % de top-1 frente al original); se recomienda `q8_2f` salvo que la memoria sea la restriccion.
- El modo thinking consume tokens de `--max-tokens` (valor por defecto 256), por lo que respuestas complejas pueden truncarse si no se amplia el limite.
- La licencia lfm1.0 esta etiquetada como `other`; no se detallan en la informacion disponible las condiciones para uso comercial, por lo que deben revisarse en el fichero LICENSE antes de un despliegue en produccion.
- No se han publicado resultados de benchmarks estandar, por lo que no hay evidencia cuantitativa de rendimiento en tareas de razonamiento, codigo o matematicas frente a otros modelos.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni datos de entrenamiento.
- El formato CMF solo es compatible con el motor `cortiq`; no se indica soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad fuera de ese ecosistema.
- El prompt largo en CUDA requiere cortiq 0.8.97 o posterior; en versiones anteriores el procesamiento del prompt de 4096 tokens cae a unos 533 tok/s en Vulkan frente a mas de 9.000 tok/s en CUDA.
- El repositorio tiene 27 descargas y 2 likes, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/LFM3-1.7B-cmf
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
