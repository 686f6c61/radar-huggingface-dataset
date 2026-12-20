# 1bit-MONSTER/Qwen2.5-1.5B-Instruct-GGUF

## Resumen

Repositorio espejo del archivo GGUF Q4_K_M de Qwen2.5-1.5B-Instruct, publicado por el usuario 1bit-MONSTER. No se trata de una cuantizacion propia: los bytes originales de Qwen se rehospedan sin modificaciones en la revision `91cad511` del repositorio oficial `Qwen/Qwen2.5-1.5B-Instruct-GGUF`, junto con mediciones de rendimiento realizadas en un equipo AMD Ryzen AI Max+ 395 (Strix Halo, GPU Radeon 8060S) con el motor "1bit engine".

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer denso de 1.777.088.000 parametros de Qwen, ajustado para instrucciones y conversacion, con licencia Apache 2.0. Este repositorio resulta relevante sobre todo por dos motivos: ofrece datos medidos de throughput en hardware consumer de gama alta con memoria unificada (pp512 de 7.178 tok/s y tg128 de 177 tok/s) y advierte explicitamente de que la cuantizacion Q4_K_M queda por debajo del umbral de calidad del autor (89,0 % same top-1, KLD medio 0,0430 frente a FP16).

El repositorio ocupa 1,1 GB y contiene un unico archivo, `qwen2.5-1.5b-instruct-q4_k_m.gguf`. Para uso en produccion con requisitos de calidad, el propio autor recomienda emplear un GGUF Q8_0 o superior del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura Qwen2.5; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 1.777.088.000 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en este repositorio) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer denso de aproximadamente 1,78 mil millones de parametros desarrollado por Qwen (Alibaba) y ajustado para seguir instrucciones. La informacion proporcionada no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO; estos datos deben consultarse en la model card oficial del modelo base.

Este repositorio no aporta cambios de arquitectura ni reentrenamiento: es un espejo byte a byte del Q4_K_M de Qwen. Su valor tecnico anadido son las mediciones de inferencia con llama.cpp sobre Strix Halo: pp512 de 7.178 ± 135 tok/s y tg128 de 177 ± 0,2 tok/s con `-ngl 99` y backend HRX0 (build `5776842df`), frente a los 5.198 tok/s de pp512 y 172 tok/s de tg128 obtenidos anteriormente con el backend Vulkan, ya retirado. Tambien documenta una evaluacion de calidad de la cuantizacion: 89,0 % de coincidencia en top-1 y KLD medio de 0,0430 frente al FP16 de referencia, medido con `llama-perplexity --kl-divergence` sobre 8 ventanas de 512 tokens de wikitext-2 en CPU.

## Capacidades

- Generacion de texto conversacional en formato instruct, con soporte de dialogos multi-turno.
- Razonamiento basico y respuesta a preguntas, acorde al tamano de 1,5B parametros.
- Generacion de codigo y matematicas elementales (capacidades del modelo base Qwen2.5-1.5B-Instruct; no se detallan en la informacion proporcionada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este repositorio; debe verificarse en la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion en llama.cpp y en el motor 1bit engine mediante el comando `1bit serve -m qwen2.5-1.5b-instruct-q4_k_m.gguf --device hrx`.

## Casos de uso

- Asistente conversacional local en equipos con memoria unificada: con 1,1 GB de pesos Q4_K_M y 177 tok/s de generacion en Strix Halo, el modelo puede servir como chatbot de baja latencia en un portatil o mini-PC sin GPU dedicada.
- Clasificacion y extraccion de informacion en pipelines de datos: el modelo cabe en CPU y permite procesar lotes de textos para etiquetado, resumen corto o extraccion de campos, con un throughput de prompt de 7.178 tok/s en el hardware medido.
- Prototipado rapido de aplicaciones de IA generativa: al ser un GGUF de 1,1 GB con licencia Apache 2.0, se puede integrar en pruebas de concepto y demos sin coste de licencia ni infraestructura GPU.
- Generacion de codigo asistida en entornos de desarrollo locales: el modelo base Qwen2.5-1.5B-Instruct esta orientado a instrucciones y puede usarse para autocompletado y explicacion de fragmentos pequenos, aunque su tamano limita tareas complejas.
- Educacion y experimentacion con cuantizacion: el repositorio documenta metricas de degradacion (KLD 0,0430, 89,0 % top-1) que sirven como caso practico para estudiar el impacto de Q4_K_M frente a FP16.
- Evaluacion de rendimiento en hardware AMD Strix Halo: los datos de llama-bench permiten comparar backends (HRX frente a Vulkan) y configuraciones de offload (`-ngl 99`) para planificar despliegues en Ryzen AI Max+ 395.
- Base para fine-tuning ligero o destilacion: al ser un modelo pequeno con licencia permisiva, puede usarse como punto de partida en entornos con recursos limitados (el fine-tuning no se documenta en este repositorio).

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| pp512 (procesamiento de prompt) | 7.178 ± 135 tok/s | Strix Halo, HRX0, `-ngl 99`, build `5776842df` |
| tg128 (generacion) | 177 ± 0,2 tok/s | Strix Halo, HRX0, `-ngl 99`, build `5776842df` |
| pp512 (backend Vulkan, retirado) | 5.198 tok/s | Strix Halo, 2026-09 |
| tg128 (backend Vulkan, retirado) | 172 tok/s | Strix Halo, 2026-09 |
| Same top-1 vs FP16 | 89,0 % | `llama-perplexity --kl-divergence`, 8 x 512 wikitext-2, CPU |
| KLD medio vs FP16 | 0,0430 | Mismo experimento |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las mediciones anteriores son de rendimiento de inferencia y de fidelidad de la cuantizacion, no de capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para el archivo Q4_K_M, mas overhead de contexto y runtime de llama.cpp (no cuantificado en la informacion proporcionada).
- GPU recomendadas: el repositorio documenta ejecucion en AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) mediante el backend HRX del 1bit engine. No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, por el tamano del archivo (1,1 GB) es apto para cualquier GPU con 2 GB o mas de VRAM, aunque no hay mediciones publicadas en tarjetas consumer dedicadas.
- Opciones de despliegue: llama.cpp (build `5776842df` probado), 1bit engine (`1bit serve -m qwen2.5-1.5b-instruct-q4_k_m.gguf --device hrx`) y, por compatibilidad GGUF, otras herramientas del ecosistema (Ollama, vLLM con soporte GGUF, TGI) no verificadas en la informacion proporcionada.
- Latencia y throughput: 177 tok/s de generacion y 7.178 tok/s de prompt en Strix Halo; no hay datos de latencia por token ni de otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen2.5-1.5B-Instruct-GGUF (este repo) | 1,78B | No disponible | pp512 7.178 tok/s, tg128 177 tok/s en Strix Halo; 89,0 % top-1 vs FP16 | Apache 2.0 | GGUF Q4_K_M en HF |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF (original) | 1,78B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache 2.0 | Multiples cuantizaciones GGUF en HF |
| Qwen/Qwen2.5-1.5B-Instruct (pesos originales) | 1,78B | No disponible en la informacion proporcionada | Referencia FP16 para las metricas de cuantizacion | Apache 2.0 | Safetensors en HF |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros fabricantes (Llama, Gemma, Phi) en parametros, contexto y rendimiento verificados.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: el propio repositorio advierte que Q4_K_M mide 89,0 % same top-1 y KLD 0,0430 frente a FP16, por debajo de su barra del 95 %. Para uso con requisitos de calidad recomienda Q8_0 o superior.
- Riesgo de alucinacion: inherente a un modelo de 1,5B parametros; no hay evaluaciones de fidelidad publicadas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo base.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el repositorio hereda la licencia del modelo base.
- Caveat de produccion: este repositorio es un espejo no oficial de bytes de Qwen; para despliegues en produccion conviene fijar la revision `91cad511` del repositorio oficial y verificar el sha256 del archivo (referencia `fc89e330deb3fd8f...`).
- Dependencia de herramienta: las metricas de rendimiento corresponden al 1bit engine y a llama.cpp en Strix Halo; no son extrapolables a otras GPU sin medir.
- Repositorio con muy baja adopcion (780 descargas, 1 like) y sin pipeline declarado; no hay garantia de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-1.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
