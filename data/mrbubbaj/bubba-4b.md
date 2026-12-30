# MrBubbaJ/Bubba-4B

## Resumen

Bubba 4B es la pieza principal de BubbaAI, un asistente de IA local para un único PC con Windows. No es un modelo entrenado desde cero: el autor, MrBubbaJ, redistribuye pesos GGUF de terceros sin modificar y les aplica nombres propios, prompts y configuración de servicios. En concreto, Bubba 4B corresponde al modelo upstream Qwen3.5-4B, publicado por Alibaba Cloud bajo licencia Apache-2.0.

El repositorio MrBubbaJ/Bubba-4B aloja tres ficheros: el modelo principal en Q4_K_M (`Qwen3.5-4B-Q4_K_M.gguf`, 3.032.091.584 bytes), una cabeza MTP en Q4_0 (436.417.984 bytes) y un proyector de imagen mmproj en Q8_0 (366.894.560 bytes). Los metadatos del Hub informan de 4.205.751.296 parámetros de pesos y un tamaño total de repo de 3,8 GB.

La relevancia del proyecto es acotada: documenta cómo montar un stack local completo (modelo principal, drafters para decodificación especulativa, sidecar de código, embeddings y reranker para memoria) usando únicamente ficheros GGUF de origen publicados, ejecutables con llama.cpp y llama-swap en Windows 10. El autor declara explícitamente que no existen resultados de benchmarks de calidad para los modelos Bubba.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B; el proyecto no la altera) |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | no disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | Hasta 256k evaluados en velocidad con llama.cpp; no se documenta la longitud máxima oficial |
| Tipos de cuantizacion | Q4_K_M (modelo principal), Q4_0 (cabeza MTP), Q8_0 (proyector de imagen) |
| Idiomas soportados | no disponible en la ficha; corresponde a los idiomas de Qwen3.5-4B, no declarados aquí |
| Licencia | Apache-2.0 (Copyright 2026 Alibaba Cloud), según MODEL-LICENCES.md |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B, de Alibaba Cloud. El proyecto BubbaAI no ha modificado los pesos, la arquitectura, el tokenizador ni ningún fichero GGUF: los ficheros se usan tal como los publica el autor original. No se publican en esta ficha datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF, DPO u otro ajuste posterior, porque el autor no los proporciona para Bubba y no se han consultado las fichas de los modelos base.

Lo que sí documenta el proyecto es el montaje de inferencia: el modelo principal se combina con una cabeza MTP (multi-token prediction) que permite acelerar la generación, y con un proyector de imagen (`mmproj`) para capacidades multimodales. Además, el stack prevé dos modelos drafter (Qwen3.5-0.8B y Qwen3.5-2B), un sidecar de código (Ornith-1.5-9B, licencia MIT), y dos modelos de memoria (Qwen3-Embedding-0.6B y Qwen3-Reranker-0.6B en Q8_0). La suma total de los ocho ficheros es de 12.707.151.680 bytes.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` y el README describen el uso principal en el chat de la interfaz local.
- Razonamiento y programación: no verificados por el proyecto; corresponden al modelo base Qwen3.5-4B.
- Capacidades multimodales: el repositorio incluye un proyector de imagen Q8_0 que habilita entrada de imágenes en llama.cpp, aunque no se especifican tareas concretas ni resultados.
- Decodificación especulativa: la cabeza MTP integrada y los drafters opcionales permiten acelerar la generación; con MTP la velocidad a 256k sube de 19,95 a 24,22 tokens/s en el equipo de pruebas.
- Memoria y recuperación de contexto: el stack añade un modelo de embeddings (0.6B) y un reranker (0.6B) para búsqueda semántica local.
- Sidecar de código: disponible en otro repositorio del mismo proyecto (Bubba 9B, basado en Ornith-1.5-9B).
- Tool calling y agentes: no documentado en la información disponible.
- Idiomas: no documentados; no se indica qué idiomas soporta ni si el proyecto ha verificado el castellano.

## Casos de uso

- Asistente local sin conexión: el modelo se ejecuta con llama.cpp sobre un PC Windows y se sirve en `http://127.0.0.1:8089`, apto para entornos sin salida a internet donde no se puede usar API.
- Chat conversacional de larga duración: la ventana evaluada llega a 256k tokens, lo que permite mantener historiales extensos; la velocidad a 256k es de 19,95 tokens/s en una RTX 3060, suficiente para un uso interactivo moderado.
- Búsqueda sobre documentos propios: combinado con Bubba Embed 0.6B y Bubba Rerank 0.6B se puede construir un pipeline RAG completamente local (indexación, recuperación y reranking offline).
- Descripción y análisis de imágenes: el proyector mmproj en Q8_0 permite introducir imágenes en el flujo de chat, útil para clasificar capturas o extraer texto de Figuras.
- Aplicación de escritorio integrada en un flujo de trabajo Windows: el proyecto incluye scripts `Start-Bubba.cmd` y `download-bubba.cmd` y un servicio llama-swap en `http://127.0.0.1:8080`, lo que facilita empaquetar el asistente en un equipo de oficina.
- Prototipado rápido con decodificación especulativa: con el drafter 0.8B o el MTP se reduce el tiempo por token en contextos largos, útil para experimentar con técnicas de aceleración en un entorno local.
- Evaluación académica de cuantizaciones GGUF: el repositorio separa claramente Q4_K_M, Q4_0 y Q8_0, lo que facilita comparar el impacto de la cuantización.

## Benchmarks y rendimiento

"No se han publicado resultados de benchmarks en la informacion disponible." El autor indica explícitamente que no existe ninguna puntuación de calidad medida para los modelos Bubba y que los números de las fichas de los modelos base son de sus creadores, no de este proyecto. No se han realizado comparativas cara a cara frente a Qwen3.5-4B.

Únicos datos publicados: velocidad de generación en un PC de prueba (Intel i5-6600K, 32 GB RAM, NVIDIA RTX 3060 12 GB, llama.cpp b13435, Q4_K_M, caché KV q8_0, media de tres ejecuciones, 17/12/2026):

| Contexto | Tokens/s |
|---|---|
| 4k | 74,73 |
| 32k | 57,90 |
| 128k | 32,18 |
| 256k (sin MTP) | 19,95 |
| 256k (con MTP) | 24,22 |

Son datos de una sola máquina y no garantizan el rendimiento en otro hardware.

## Requisitos de hardware

- Modelo principal Q4_K_M: unos 3,03 GB de pesos; la VRAM total necesaria depende de la caché KV, que con `q8_0` crece de forma apreciable al acercarse a 128k-256k de contexto.
- Cabeza MTP Q4_0: 436 MB adicionales. Proyector mmproj Q8_0: 367 MB adicionales. El conjunto completo de Bubba-4B (tres ficheros) cabe en GPUs de 8 GB para contextos moderados; para 256k de contexto en una RTX 3060 12 GB está confirmado que funciona en las pruebas del autor.
- Stack completo del proyecto: 12,71 GB en total entre los ocho ficheros; para ejecutar todos los modelos a la vez se requiere entorno de 16 GB de VRAM o más, o reparto CPU/GPU.
- GPU de pruebas: NVIDIA RTX 3060 12 GB. No se han publicado pruebas en A100, H100 ni otras tarjetas.
- Opciones de despliegue: llama.cpp y llama-swap son las únicas documentadas por el proyecto. No hay instrucciones para vLLM, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; datos solo de un equipo concreto.
- Plataforma: solo Windows 10 está probado; los scripts para Linux y macOS existen pero no se han verificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bubba 4B (este) | 4,2B (metadatos Hub) | Hasta 256k evaluados en velocidad | Apache-2.0 (heredada de Qwen3.5-4B) | GGUF en Hugging Face |
| Qwen3.5-4B (modelo base) | ~4B | no disponible aquí | Apache-2.0 | Hugging Face |
| Bubba 0.8B (drafter) | 0,8B | no disponible | Apache-2.0 (base Qwen3.5-0.8B) | GGUF en repo Bubba-Drafters |
| Bubba 9B (sidecar de código) | 9B | no disponible | MIT (base Ornith-1.5-9B) | GGUF en repo Bubba-9B |

La comparación más informativa es contra el modelo base Qwen3.5-4B: los pesos son los mismos ficheros GGUF sin modificar; Bubba solo cambia nombres, prompts y configuración. No hay datos de calidad que distingan uno de otro.

## Limitaciones y advertencias

- Ausencia de evaluación: el autor confirma que no existe ningún benchmark de calidad para Bubba. Cuatro intentos de ejecuciones públicas quedaron incompletos o parciales y ninguno produjo puntuación.
- Sin ajuste real: los pesos, la arquitectura y el tokenizador no se han modificado. Cualquier limitación del modelo base se hereda sin cambios; las mejoras anunciadas son de orquestación (prompts, servicios, ficheros) y no de capacitación.
- Licencias sin cerrar: el proyecto tiene dos confirmaciones pendientes: (1) si las fichas de Qwen3-Embedding-0.6B y Qwen3-Reranker-0.6B requieren avisos de copyright propios distintos del texto Apache-2.0 de Qwen3-0.6B-Base, y (2) si Ornith-1.5-9B (MIT) arrastra avisos de Qwen3.5 y Gemma 4, ya que Ornith-1.0 se desarrolló sobre esos modelos.
- Tope de ingresos: el propietario del proyecto admite que no hay tope de recaudación definido y debe decidirlo antes de publicar; el propio proyecto usa licencia MIT sin tope.
- Solo Windows probado: el arranque y parada en Linux y macOS no se han verificado.
- Idiomas y sesgos: no hay información sobre idiomas soportados, sesgos ni fiabilidad multilingüe.
- Riesgo de alucinación: no evaluado; no hay datos de robustez, calibración ni comportamiento ante instrucciones complejas.
- Rendimiento dependiente del contexto: la velocidad cae de 74,73 a 19,95 tokens/s entre 4k y 256k en la máquina de prueba.
- Sin soporte a vLLM, TGI ni Ollama documentado; el stack es monolítico (llama-swap + interfaz web local).

## Enlaces

- Hugging Face: https://huggingface.co/MrBubbaJ/Bubba-4B
- Repositorio del proyecto: https://github.com/RNGBubba/Bubba-Ultra-Hybrid
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base (drafter 0.8B): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base (drafter 2B): https://huggingface.co/Qwen/Qwen3.5-2B
- Sidecar de código (Base): https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Embeddings: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Reranker: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
