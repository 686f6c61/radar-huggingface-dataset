# 1bit-MONSTER/SmolLM2-135M-Instruct-GGUF

## Resumen

Repositorio GGUF de SmolLM2-135M-Instruct, un modelo de lenguaje conversacional de 135 millones de parámetros desarrollado originalmente por Hugging Face (HuggingFaceTB). Este repositorio, mantenido por 1bit-MONSTER, no cuantiza ni convierte pesos: re-aloja sin cambios el fichero Q4_K_M generado por unsloth en la revisión `9e6855bc4be717fca1ef21360a1db4b29d5c559a`, y añade mediciones de rendimiento propias para su motor de inferencia (1bit engine) sobre hardware Strix Halo.

SmolLM2-135M-Instruct es el miembro más pequeño de la familia SmolLM2, pensado para ejecución en dispositivos con recursos muy limitados (edge, móvil, CPU, GPU integrada) y para servir como modelo base de experimentación en cuantización y destilación. Su relevancia radica en que cabe en menos de 100 MB en disco y puede ejecutarse a velocidades de cientos de tokens por segundo en hardware de consumo, lo que lo hace útil para prototipado rápido, tareas de clasificación ligera y pipelines donde la latencia y el coste importan más que la calidad absoluta.

El autor advierte explícitamente en la model card que la calidad de este fichero Q4_K_M está por debajo de su umbral interno: mide 85,7 % de coincidencia top-1 (KLD medio 0,0522) frente a la referencia F16, cuando su criterio para una cuantización publicitada es del 95 %. Recomienda usar Q8_0 o superior si se necesita calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2) |
| Parametros totales | 134.515.008 (~135 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en este repo) |
| Idiomas soportados | no disponibles (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 0.1 GB |
| Modelo base | HuggingFaceTB/SmolLM2-135M-Instruct |
| Cuantizacion de origen | unsloth/SmolLM2-135M-Instruct-GGUF @ 9e6855bc |
| Fichero incluido | SmolLM2-135M-Instruct-Q4_K_M.gguf |

## Arquitectura y entrenamiento

SmolLM2-135M-Instruct es un transformer decoder-only de la familia SmolLM2 de Hugging Face, ajustado para instrucciones. Este repositorio no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO o innovaciones como decodificación especulativa); esos detalles corresponden a la model card original de HuggingFaceTB/SmolLM2-135M-Instruct y no están incluidos en la información proporcionada.

La contribución técnica de este repositorio es únicamente de medición y distribución: re-aloja los bytes de la cuantización Q4_K_M de unsloth sin modificarlos y publica métricas de calidad (85,7 % de coincidencia top-1 y KLD medio 0,0522 frente a F16, medido con `llama-perplexity --kl-divergence` sobre 8 × 512 tokens de wikitext-2 en CPU) y de rendimiento en su motor (pp512: 28.097 ± 385 tok/s; tg128: 452 ± 0,9 tok/s en AMD Ryzen AI Max+ 395 / Radeon 8060S con `--device HRX0 -ngl 99`).

## Capacidades

- Generación de texto conversacional (modelo ajustado para instrucciones).
- Razonamiento básico y respuesta a preguntas simples, limitado por su tamaño de 135 M de parámetros.
- Generación de código y matemáticas muy limitada; no es su caso de uso principal.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución en CPU y GPU integrada mediante llama.cpp y el motor 1bit engine (backend HRX).
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Prototipado rápido de pipelines de generación de texto: por su tamaño (0,1 GB de repo) y velocidad (452 tok/s en generación en Strix Halo), permite iterar sobre prompts y plantillas de chat en segundos antes de escalar a modelos mayores.
- Clasificación y etiquetado ligero en edge: el modelo cabe en memoria de dispositivos con pocos recursos y puede ejecutarse en CPU, útil para tareas de categorización de texto o extracción simple donde no se requiere razonamiento profundo.
- Pruebas de cuantización y benchmarking de motores de inferencia: el repositorio incluye métricas reproducibles (KLD, top-1, pp512, tg128) que sirven como referencia para validar cambios en llama.cpp o en el motor 1bit engine.
- Asistente conversacional de baja latencia en local: con 452 tok/s de generación, es adecuado para demos interactivas en portátiles o mini-PC con GPU integrada, siempre que las expectativas de calidad sean moderadas.
- Generación de texto en entornos sin GPU dedicada: al ser GGUF Q4_K_M, se ejecuta en CPU con llama.cpp u Ollama, útil para scripts de automatización y pruebas en CI.
- Componente base para fine-tuning y destilación: al ser un modelo Apache 2.0 de 135 M, sirve como punto de partida para experimentos de ajuste supervisado o destilación de modelos mayores en tareas específicas.
- Evaluación de calidad de cuantizaciones: el aviso del autor (85,7 % de coincidencia top-1 frente al umbral del 95 %) lo convierte en un caso de estudio útil para entender el impacto de Q4_K_M en modelos muy pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio sí publica métricas de calidad de cuantización y de rendimiento de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs F16 | 85,7 % | 8 × 512 wikitext-2, CPU, 2026-12-16 |
| KLD medio vs F16 | 0,0522 | `llama-perplexity --kl-divergence`, fork 345dbad3c |
| Umbral de calidad del autor | 95 % | No alcanzado por este Q4_K_M |
| pp512 (prompt processing) | 28.097 ± 385 tok/s | Ryzen AI Max+ 395 / Radeon 8060S, `--device HRX0 -ngl 99`, `llama-bench -p 512 -n 128 -r 3` |
| tg128 (token generation) | 452 ± 0,9 tok/s | Mismo entorno, 2026-11-27 |
| pp512 (backend Vulkan, retirado) | 30.637 tok/s | 2026-09 |
| tg128 (backend Vulkan, retirado) | 562 tok/s | 2026-09 |

## Requisitos de hardware

- VRAM estimada: menos de 0,2 GB para el fichero Q4_K_M (repo de 0,1 GB); cabe holgadamente en cualquier GPU integrada o dedicada.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. El autor ha medido rendimiento en AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) mediante el backend HRX.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GPUs integradas Intel/AMD) y en CPU.
- Opciones de despliegue: llama.cpp (ruta GGUF), motor 1bit engine (`1bit serve -m SmolLM2-135M-Instruct-Q4_K_M.gguf --device hrx`), y presumiblemente Ollama u otros runners GGUF compatibles (no confirmado en la información proporcionada). vLLM y TGI no están mencionados.
- Latencia y throughput: 28.097 tok/s de procesamiento de prompt y 452 tok/s de generación medidos en Strix Halo con el motor 1bit; en CPU los valores serán sensiblemente inferiores (no disponibles).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/SmolLM2-135M-Instruct-GGUF | 135 M | no disponible | Apache 2.0 | GGUF (Q4_K_M) | Re-host de unsloth; calidad Q4_K_M por debajo del umbral del autor (85,7 % top-1) |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | no disponible | Apache 2.0 | safetensors (original) | Modelo base oficial; referencia F16 para comparar cuantizaciones |
| unsloth/SmolLM2-135M-Instruct-GGUF | 135 M | no disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Origen de los bytes re-alojados; ofrece Q8_0 y superiores recomendados por el autor |
| SmolLM2-360M-Instruct (familia SmolLM2) | 360 M | no disponible | Apache 2.0 | safetensors / GGUF | Alternativa de mayor tamaño de la misma familia, con más capacidad de razonamiento |

## Limitaciones y advertencias

- Calidad de cuantización: el propio autor advierte que este Q4_K_M mide 85,7 % de coincidencia top-1 frente a F16, por debajo de su umbral del 95 %; recomienda Q8_0 o superior para uso con calidad.
- Tamaño muy reducido (135 M): capacidad limitada de razonamiento, matemáticas y código; riesgo alto de alucinación y de respuestas incoherentes en tareas complejas.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo pequeño entrenado con datos web, es esperable que herede sesgos, pero no se documentan.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base; el repositorio no añade restricciones.
- Caveat de producción: el repositorio es un mirror de terceros (1bit-MONSTER) de los bytes de unsloth; para producción conviene verificar la revisión (`9e6855bc4be717fca1ef21360a1db4b29d5c559a`) y el sha256 de referencia, o usar directamente el repositorio de unsloth.
- El rendimiento medido corresponde a un entorno concreto (Strix Halo, motor 1bit); no debe extrapolarse a otras configuraciones sin medir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/SmolLM2-135M-Instruct-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Cuantización de origen (unsloth): https://huggingface.co/unsloth/SmolLM2-135M-Instruct-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familia 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#start-here
