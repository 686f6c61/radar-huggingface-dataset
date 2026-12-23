# Feleir/chamfer-qwen3.5-4b-patch-v1

## Resumen

`Feleir/chamfer-qwen3.5-4b-patch-v1` es un modelo de generacion de texto derivado de Qwen3.5-4B, publicado por el usuario Feleir como un ajuste fino orientado a la generacion quirurgica de parches de codigo en formato `SEARCH/REPLACE`. Se distribuye en formato MLX cuantizado a 4 bits (2,21 GB) y esta pensado para ejecutarse en Apple Silicon mediante `mlx-lm` y `vllm-mlx`, como componente local del proyecto Chamfer.

El modelo parte de `mlx-community/Qwen3.5-4B-MLX-4bit` como backbone, al que se le ha eliminado la capacidad de vision, y fusiona el adaptador LoRA `Feleir/chamfer-qwen3.5-4b-patch-lora`, entrenado con ORPO sobre el dataset `Feleir/chamfer-code-patch-orpo` con enfasis en Python y Rust. Su rasgo diferencial es que opera en modo "zero-think": no emite etiquetas think, lo que reduce la latencia del primer turno de parcheo en un 25,6 % segun las mediciones del autor.

Es relevante porque representa un caso de especializacion agresiva de un modelo pequeno (4B) para una tarea concreta de edicion de codigo, con metricas publicadas sobre Aider Polyglot, BigCodeBench-Hard y CRUST-Bench en un Apple M2 de 16 GB, y porque forma parte de una arquitectura hibrida local/nube (Chamfer) que combina el modelo local con un modelo remoto para tareas de mayor dificultad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajuste fino con LoRA fusionado y cuantizacion MLX 4-bit |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el autor indica 4B en el nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX), pesos de 2,21 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`) |
| Modelo base | `mlx-community/Qwen3.5-4B-MLX-4bit` + LoRA `Feleir/chamfer-qwen3.5-4b-patch-lora` |
| Dataset de entrenamiento | `Feleir/chamfer-code-patch-orpo` (ORPO) |
| Modalidad | Solo texto (vision eliminada del backbone) |
| Tamano del repo | 2,4 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Qwen3.5-4B en su variante MLX 4-bit, al que se le ha retirado la torre de vision para obtener un modelo estrictamente de texto. Sobre ese backbone se fusiona el adaptador LoRA `Feleir/chamfer-qwen3.5-4b-patch-lora`, entrenado con ORPO (Odds Ratio Preference Optimization), una variante de alineacion que combina el ajuste supervisado con la preferencia directamente en un solo paso, sobre el dataset `Feleir/chamfer-code-patch-orpo`.

La innovacion principal no es arquitectonica sino de comportamiento: el ajuste elimina las etiquetas think del proceso de generacion en el primer turno, de modo que el modelo produce directamente bloques `SEARCH/REPLACE` sin fase de razonamiento intermedia. Segun el autor, esto reduce el tiempo de pared del turno 0 un 25,6 % (de 883 s a 657 s en el benchmark Aider Polyglot de 6 tareas Python+Rust) a costa de una caida en BigCodeBench-Hard (de 44,0 % a 24,0 %). Los tags indican especializacion en codigo Rust y Python.

## Capacidades

- Generacion de parches de codigo en formato `SEARCH/REPLACE`, orientada a edicion quirurgica de ficheros existentes.
- Modo "zero-think": no emite etiquetas think, priorizando latencia baja en el primer turno.
- Especializacion en Python y Rust, segun los tags y el dataset de entrenamiento.
- Generacion de texto conversacional y de codigo en general (pipeline `text-generation`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor reporta 100 % (5/5) en una prueba de "subagent swarm" autonoma sobre 5 repositorios, aunque no se detallan los mecanismos.
- Capacidades multilingues: no disponible.
- Capacidades de vision: no (eliminada explicitamente del backbone).
- Capacidades de audio: no disponibles.

## Casos de uso

- Edicion automatizada de codigo en el IDE: el modelo genera bloques `SEARCH/REPLACE` directamente sobre ficheros Python y Rust, lo que permite integrarlo en herramientas de edicion asistida tipo Aider o Chamfer sin fase de razonamiento previa y con menor latencia en el primer turno.
- Agente de parcheo local en Apple Silicon: al ocupar 2,21 GB en 4-bit, cabe en un Mac con 16 GB de memoria unificada y puede ejecutarse con `mlx-lm` o `vllm-mlx` sin GPU dedicada, lo que lo hace adecuado para flujos de desarrollo offline.
- Componente local de una arquitectura hibrida local/nube: el autor lo combina con Gemini 3.1 Flash-Lite en Chamfer para resolver localmente los parches sencillos (58 % de BigCodeBench-Hard resueltos en local a coste cero) y delegar los dificiles en la nube.
- Mantenimiento de codigo Rust: el modelo esta entrenado con enfasis en Rust y Python; puede emplearse para tareas de refactorizacion y correccion de avisos de Clippy, aunque con resultados limitados (27 avisos de Clippy en CRUST-Bench, 0 % de tests unitarios).
- Orquestacion de subagentes en pipelines de CI: el autor reporta 100 % (5/5) en una prueba de enjambre de subagentes sobre 5 repositorios, lo que sugiere uso como trabajador de parcheo dentro de un pipeline multi-agente.
- Prototipado rapido de asistentes de codigo en entornos con recursos limitados: al ser un modelo de 4B cuantizado a 4 bits con licencia Apache 2.0, es viable para pruebas internas y despliegues en portatiles Apple sin infraestructura de GPU.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en un Apple M2 de 16 GB:

| Benchmark | Qwen3.5-4B-MLX-4bit (stock) | chamfer-qwen3.5-4b-patch-v1 | chamfer-qwen3.5-4b-reasoner-v1 | reasoner-v1 + Gemini 3.1 Flash-Lite |
|---|---|---|---|---|
| Aider Polyglot (6 tareas Py+Rust) | 0,0 % (883 s) | 16,7 % (657 s, -25,6 % de tiempo) | 0,0 % (898 s) | 83,3 % (5/6, 96,9/100 de calidad, 268 s) |
| BigCodeBench-Hard (25 tareas multi-libreria) | 44,0 % (11/25) | 24,0 % (6/25, 0 etiquetas think) | 40,0 % (10/25) | 48,0 % (12/25; 58 % resueltas en local a coste 0, 0,033 USD total) |
| Offline Dreaming A/B (H1..H3) | +33,3 % | 0,0 % | +33,3 % (0 % a 33,3 % first-shot en 17 s) | No disponible |
| Autonomous Subagent Swarm (5 repos) | 100,0 % (5/5) | 100,0 % (5/5) | 100,0 % (5/5) | No disponible |
| CRUST-Bench (C a Rust seguro) | 0 % tests unitarios (33 avisos Clippy) | 0 % tests unitarios (27 avisos Clippy, CircularBuffer 0) | 0 % tests unitarios (32 avisos Clippy) | No disponible |

Conviene senalar que los benchmarks los publica el propio autor, no hay verificacion independiente y las muestras son pequenas (6 y 25 tareas). El modelo patch-v1 empeora respecto al stock en BigCodeBench-Hard (24,0 % frente a 44,0 %) a cambio de ganar en Aider Polyglot y reducir latencia.

## Requisitos de hardware

- VRAM/memoria estimada: 2,21 GB de pesos en 4-bit; con overhead de ejecucion, el autor lo ejecuta en un Apple M2 de 16 GB de memoria unificada.
- GPU recomendadas: no disponible para GPU dedicadas; el formato MLX esta orientado a Apple Silicon (series M1/M2/M3/M4).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8-16 GB de memoria unificada; no esta pensado para GPUs NVIDIA/AMD en este formato.
- Opciones de despliegue: `mlx-lm` y `vllm-mlx` (segun el autor). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican tokens/s; si se reporta tiempo de pared en Aider Polyglot: 657 s frente a 883 s del stock (-25,6 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aider Polyglot | BigCodeBench-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| chamfer-qwen3.5-4b-patch-v1 | 4B (no verificado) | No disponible | 16,7 % | 24,0 % | Apache 2.0 | HF, formato MLX 4-bit |
| Qwen3.5-4B-MLX-4bit (stock) | 4B | No disponible | 0,0 % | 44,0 % | Apache 2.0 (heredada) | HF, MLX 4-bit |
| chamfer-qwen3.5-4b-reasoner-v1 | 4B (no verificado) | No disponible | 0,0 % | 40,0 % | Apache 2.0 | HF, MLX 4-bit |

La comparativa se limita a las variantes de la misma familia porque no se dispone de datos de benchmarks de otros modelos de 4B en la informacion proporcionada. Frente al stock, patch-v1 sacrifica rendimiento en BigCodeBench-Hard para ganar en Aider Polyglot y latencia; frente a reasoner-v1, patch-v1 es mas rapido pero menos preciso en tareas complejas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay evaluacion de sesgos en la informacion proporcionada.
- Riesgo de alulcinacion: no evaluado; el modelo esta especializado en parcheo y puede producir bloques `SEARCH/REPLACE` sintacticamente validos pero incorrectos.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; el entrenamiento se centra en Python y Rust, por lo que el rendimiento en otros lenguajes es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que conviene verificar.
- Caveats para produccion: los benchmarks son del autor, con muestras pequenas (6 y 25 tareas) y sin verificacion independiente; el modelo pierde 20 puntos en BigCodeBench-Hard respecto al stock; en CRUST-Bench obtiene 0 % de tests unitarios y 27 avisos de Clippy; el formato MLX limita el despliegue a Apple Silicon; el recuento de parametros no esta verificado; el modelo no tiene vision ni capacidades multilingues confirmadas; el repo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Feleir/chamfer-qwen3.5-4b-patch-v1
- LoRA base: https://huggingface.co/Feleir/chamfer-qwen3.5-4b-patch-lora
- Variante reasoner: https://huggingface.co/Feleir/chamfer-qwen3.5-4b-reasoner-v1
- Backbone: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-4bit
- Dataset: https://huggingface.co/datasets/Feleir/chamfer-code-patch-orpo
- Proyecto Chamfer: https://github.com/feleir/chamfer
