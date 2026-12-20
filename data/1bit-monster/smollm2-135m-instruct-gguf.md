# 1bit-MONSTER/SmolLM2-135M-Instruct-GGUF

## Resumen

Repositorio GGUF de SmolLM2-135M-Instruct, un modelo de lenguaje conversacional de 134,5 millones de parámetros desarrollado originalmente por HuggingFaceTB. Este repositorio, publicado por 1bit-MONSTER, no contiene una cuantización propia: re-aloja sin modificaciones el fichero Q4_K_M generado por unsloth en la revisión `9e6855bc`, orientado a su motor de inferencia "1bit engine" sobre hardware Strix Halo (AMD Ryzen AI Max+ 395).

El interés práctico del repositorio no está en el modelo en sí (un transformer pequeño y bien conocido), sino en que publica métricas de rendimiento medidas y un aviso explícito de calidad: el autor indica que este Q4_K_M queda por debajo de su umbral interno del 95 % de coincidencia top-1 (mide 85,7 % frente al F16 de referencia, con KLD media de 0,0522) y recomienda usar Q8_0 o superior si se busca calidad. Es, por tanto, un artefacto útil para pruebas de despliegue en hardware limitado y para comparar cuantizaciones, no para producción de alta fidelidad.

Con 134,5 M de parámetros y un repo de 0,1 GB, el modelo cabe en cualquier GPU de consumo e incluso en CPU, lo que lo convierte en una opción para prototipado rápido, entornos embebidos y validación de pipelines de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct; detalles de capas y cabezas no disponibles en la informacion proporcionada) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 0,1 GB |
| Modelo base | HuggingFaceTB/SmolLM2-135M-Instruct |
| Cuantizacion de origen | unsloth/SmolLM2-135M-Instruct-GGUF @ 9e6855bc (re-alojada sin cambios) |

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM2-135M-Instruct, un transformer decoder-only de 134,5 M de parámetros afinado para instrucciones por HuggingFaceTB. La model card de este repositorio no documenta la arquitectura interna (número de capas, dimensión de embeddings, cabezas de atención), ni el volumen o composición del dataset de entrenamiento, ni si se emplearon técnicas de RLHF, DPO o SFT. Tampoco describe innovaciones técnicas propias: el repositorio es un espejo de una cuantización de terceros.

Lo único técnicamente distintivo que aporta el autor es la medición de fidelidad de la cuantización: comparación de `Q4_K_M.gguf` frente a `F16.gguf` de unsloth en la misma revisión, con 8 ventanas de 512 tokens sobre wikitext-2, ejecutada en CPU el 2026-12-16 con `llama-perplexity --kl-divergence` (fork `345dbad3c`). Resultado: 85,7 % de coincidencia top-1 y KLD media de 0,0522, por debajo del umbral del 95 % que el autor considera aceptable para una cuantización publicada.

## Capacidades

- Generación de texto conversacional en modo instrucción (etiqueta `conversational` en el Hub).
- Razonamiento básico y respuesta a preguntas simples, limitado por el tamaño de 135 M de parámetros.
- Generación de código y matemáticas: capacidad muy restringida por escala; no hay datos de benchmarks que la cuantifiquen.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamaño del modelo hace improbable un rendimiento útil en tareas agénticas.
- Capacidades multilingües: no disponibles (el Hub no declara idiomas para este repo).
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es exclusivamente de texto.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el repo puede servirse mediante la infraestructura de endpoints de Hugging Face.

## Casos de uso

- Pruebas de despliegue en hardware de consumo: el fichero Q4_K_M de 0,1 GB permite validar pipelines de llama.cpp, Ollama o el motor 1bit en equipos sin GPU dedicada, verificando que la cadena de carga, tokenización y generación funciona antes de pasar a modelos mayores.
- Benchmarking de cuantizaciones: el repositorio publica métricas reproducibles (85,7 % top-1, KLD 0,0522 frente a F16) que sirven como caso de estudio para comparar Q4_K_M con Q8_0 o F16 en el mismo modelo base y decidir el compromiso calidad/tamaño.
- Inferencia en CPU y dispositivos embebidos: con 134,5 M de parámetros y cuantización de 4 bits, el modelo puede ejecutarse íntegramente en CPU o en SoCs con memoria unificada, útil para demos offline y prototipos de asistentes locales.
- Evaluación de motores de inferencia alternativos: el autor mide throughput en Strix Halo (pp512 de 28.097 tok/s, tg128 de 452 tok/s con llama.cpp sobre HRX0), lo que permite comparar backends (Vulkan, HRX, CPU) con una carga de trabajo pequeña y estable.
- Generación de texto de bajo coste en pipelines de preprocesado: tareas como clasificación simple, reformateo de texto o generación de borradores donde no se requiere alta fidelidad y prima el coste por token.
- Educación y experimentación con cuantización GGUF: el aviso de calidad del autor y las métricas asociadas convierten el repo en material didáctico sobre cómo medir la degradación introducida por una cuantización K-quant.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio sí publica métricas de fidelidad de cuantización y de rendimiento de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs F16 | 85,7 % | 8 × 512 tokens, wikitext-2, CPU, 2026-12-16 |
| KLD media vs F16 | 0,0522 | Mismo experimento, `llama-perplexity --kl-divergence` |
| Umbral de calidad del autor | 95 % top-1 | El fichero Q4_K_M queda por debajo |
| pp512 (prefill) | 28.097 ± 385 tok/s | Strix Halo, Ryzen AI Max+ 395 / Radeon 8060S, llama.cpp build 5776842df, `--device HRX0 -ngl 99` |
| tg128 (generación) | 452 ± 0,9 tok/s | Mismo entorno, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (Vulkan, retirado) | 30.637 tok/s | Medición anterior de 2026-09 con backend Vulkan |
| tg128 (Vulkan, retirado) | 562 tok/s | Misma medición anterior |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,2 GB con Q4_K_M (repo completo de 0,1 GB); el modelo cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU de consumo sirve; el autor ha medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada, ruta HRX). No hay datos publicados para A100, H100 ni RTX 4090 en este repo.
- Cabe en GPU de consumo: sí, en todas las gamas actuales; también en CPU.
- Opciones de despliegue: llama.cpp (ruta usada por el autor), motor 1bit (`1bit serve -m SmolLM2-135M-Instruct-Q4_K_M.gguf --device hrx`), Ollama y cualquier runtime compatible con GGUF. vLLM y TGI no están documentados para este repo.
- Latencia y throughput: en Strix Halo con llama.cpp y `-ngl 99`, 28.097 tok/s de prefill y 452 tok/s de generación (tg128); con el backend Vulkan retirado se midieron 30.637 y 562 tok/s respectivamente. Medición en una ventana sobre una máquina compartida, por lo que la variabilidad puede ser mayor en producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (SmolLM2-135M-Instruct GGUF Q4_K_M) | 134,5 M | no disponible | GGUF | Apache 2.0 | Re-alojamiento de unsloth; 85,7 % top-1 vs F16 |
| HuggingFaceTB/SmolLM2-135M-Instruct | 134,5 M | no disponible en la informacion proporcionada | safetensors | Apache 2.0 | Modelo base original en precisión completa |
| unsloth/SmolLM2-135M-Instruct-GGUF | 134,5 M | no disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Fuente de la cuantización Q4_K_M; incluye F16 y Q8_0 |
| SmolLM2-360M-Instruct | 360 M (aprox., segun nomenclatura del modelo) | no disponible | safetensors / GGUF | Apache 2.0 | Misma familia, mayor escala; datos de rendimiento no disponibles en esta busqueda |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada, salvo la métrica de fidelidad top-1 del Q4_K_M frente al F16 de unsloth.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del autor: 85,7 % de coincidencia top-1 frente al 95 % que el propio publicador considera aceptable. Para uso con calidad, recomienda Q8_0 o superior del mismo modelo.
- Escala muy reducida: con 134,5 M de parámetros, el modelo tiene capacidad limitada para razonamiento complejo, matemáticas, código y tareas multi-paso; no debe esperarse un rendimiento comparable a modelos de miles de millones de parámetros.
- Riesgo de alucinación: alto en proporción a su tamaño; no hay datos publicados de evaluación de factualidad en este repo.
- Idiomas: no declarados en el Hub; no se puede asumir soporte multilingüe más allá del inglés sin verificación.
- Contexto: la longitud de contexto no está documentada en la información disponible; conviene consultar la model card del modelo base antes de diseñar aplicaciones con ventanas largas.
- Licencia: Apache 2.0, heredada del modelo base, permite uso comercial con atribución y sin restricciones copyleft; el repositorio es un re-alojamiento de bytes de terceros, por lo que la trazabilidad de la cuantización depende de la revisión `9e6855bc` de unsloth.
- Repositorio sin likes ni pipeline declarado: 729 descargas y 0 likes en el momento de la consulta; el campo `pipeline` figura como no disponible, lo que puede afectar a la integración automática con algunas herramientas del Hub.
- Medición de rendimiento en máquina compartida: los valores de throughput del autor se tomaron en una sola ventana sobre un equipo compartido; no constituyen una garantía de rendimiento en producción.
- Soporte de tool calling y agentes no documentado: no se debe asumir su disponibilidad sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/SmolLM2-135M-Instruct-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Cuantización de origen (unsloth): https://huggingface.co/unsloth/SmolLM2-135M-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Colección de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
