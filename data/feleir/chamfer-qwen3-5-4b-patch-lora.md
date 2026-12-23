# Feleir/chamfer-qwen3.5-4b-patch-lora

## Resumen

`Feleir/chamfer-qwen3.5-4b-patch-lora` es un adaptador LoRA en formato MLX publicado por el usuario Feleir sobre el modelo base `mlx-community/Qwen3.5-4B-MLX-4bit`. Su propósito declarado es especializar al modelo en la generación de parches de código en formato `SEARCH/REPLACE` (el formato empleado por herramientas como Aider) para el proyecto Chamfer, un agente de código open source del mismo autor.

El adaptador se entrenó con QLoRA y ORPO sin modelo de referencia, con rango 16, aplicado a las 12 capas superiores durante 180 pasos, partiendo de una pérdida de 0,2321 hasta 0,1444 (reducción del 37,8 %). El objetivo declarado es eliminar el texto superfluo y las etiquetas think en la primera respuesta (Turn-0), de modo que el modelo emita directamente el bloque de parche, con un ahorro declarado del 25,6 % en tiempo de pared de esa primera respuesta.

El adaptador ocupa 37,7 MB y está pensado para ejecutarse en Apple Silicon (el autor cita un Apple M2 con 16 GB de memoria unificada y un pico de 5,57 GB de RAM Metal durante el entrenamiento). La licencia es Apache 2.0. No hay datos publicados sobre el pipeline, los idiomas soportados ni el tamaño del repositorio (0,0 GB según la metadata de Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA + ORPO) sobre Qwen3.5-4B en formato MLX; la arquitectura interna del modelo base no se detalla en la información proporcionada |
| Parametros totales | No disponible (el adaptador pesa 37,7 MB; el modelo base es de 4B según su nombre) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base está en 4 bits (MLX); el adaptador se distribuye en formato MLX sin cuantización adicional especificada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA); existe un checkpoint fusionado en 4 bits de 2,21 GB (`Feleir/chamfer-qwen3.5-4b-patch-v1`) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA (cuantización 4 bits del modelo base más adaptadores de bajo rango) y ORPO (Odds Ratio Preference Optimization) sin modelo de referencia, con rango 16 aplicado a las 12 capas superiores del transformer subyacente. El entrenamiento consta de 180 pasos, con una pérdida que baja de 0,2321 a 0,1444 (−37,8 %), `anchor_kl_nats = 0.0` y una norma de Frobenius relativa máxima de 0,02281, lo que indica que los pesos del adaptador se mantienen próximos al modelo base. El pico de memoria Metal durante el entrenamiento fue de 5,57 GB en un Apple M2 de 16 GB.

La especialización es deliberadamente estrecha: el adaptador optimiza la generación de parches `<<<<<<< SEARCH ... >>>>>>> REPLACE` en la primera respuesta, sin etiquetas think ni texto conversacional, y se apoya en el dataset `Feleir/chamfer-code-patch-orpo`. El autor recomienda emparejarlo con el adaptador hermano `chamfer-qwen3.5-4b-reasoner-lora` (que preserva las etiquetas think) o con un modelo razonador mayor cuando se necesita razonamiento multi-turno. No se detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo otras fases de alineamiento.

## Capacidades

- Generación de parches de código en formato `SEARCH/REPLACE` para Python y Rust, orientada a herramientas de edición asistida como Aider.
- Respuesta directa en Turn-0 sin etiquetas think ni texto conversacional, lo que reduce la latencia de la primera interacción.
- Edición de código multi-lenguaje: el autor reporta evaluación en Aider Polyglot (6 tareas de Python y Rust) y BigCodeBench-Hard (25 tareas con múltiples librerías).
- Integración en flujos de agentes: el autor reporta un 100 % (5/5) en una prueba de enjambre de subagentes autónomos sobre 5 repositorios.
- Traducción de C a Rust seguro evaluada en CRUST-Bench, aunque sin tests unitarios superados y con 27 avisos de Clippy.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Edición asistida de código con Aider: el adaptador emite bloques `SEARCH/REPLACE` válidos en la primera respuesta, lo que permite que Aider aplique parches sin pasos intermedios de razonamiento y reduce el tiempo de pared de la interacción (el autor reporta un 25,6 % menos en Turn-0).
- Integración en el agente Chamfer: el adaptador forma parte del ecosistema Chamfer (repositorio GitHub del autor) y está pensado para ejecutarse en local sobre Apple Silicon, lo que permite un flujo de edición de código sin depender de APIs externas.
- Refactorización de código Python y Rust en entornos de desarrollo local: con un modelo base de 4B en 4 bits y un adaptador de 37,7 MB, el conjunto cabe en un portátil con 16 GB de memoria unificada, adecuado para tareas de parcheo puntual en repositorios medianos.
- Generación de parches en pipelines de CI/CD: el formato `SEARCH/REPLACE` es determinista y fácil de validar programáticamente, lo que permite aplicar los parches generados y comprobar su corrección con tests antes de fusionar.
- Evaluación comparativa de estrategias de adaptación (ORPO sin referencia, LoRA de bajo rango) en modelos pequeños: el autor publica métricas de pérdida, norma de Frobenius y uso de memoria que sirven como referencia para reproducir el entrenamiento.
- Prototipado de agentes de código multi-paso en local: el autor reporta un 100 % en una prueba de enjambre de subagentes sobre 5 repositorios, lo que sugiere que el adaptador puede usarse como componente de un orquestador de agentes.
- Traducción asistida de C a Rust seguro: el adaptador se ha evaluado en CRUST-Bench, aunque los resultados (0 % de tests unitarios superados) indican que es un caso de uso experimental, no de producción.

## Benchmarks y rendimiento

El autor publica una tabla de resultados empíricos medidos en un Apple M2 de 16 GB. Se reproduce a continuación con los datos disponibles:

| Benchmark (Apple M2, 16 GB) | Qwen3.5-4B-MLX-4bit base | `chamfer-qwen3.5-4b-patch-v1` (Zero-Think) | `chamfer-qwen3.5-4b-reasoner-v1` (etiquetas think preservadas) | `reasoner-v1 → Gemini 3.1 Flash-Lite` (híbrido Chamfer) |
|---|---|---|---|---|
| Aider Polyglot (6 tareas Py+Rust) | 0,0 % (883 s) | 16,7 % (657 s, −25,6 % más rápido) | 0,0 % (898 s) | 83,3 % (5/6, 96,9/100 de calidad, 268 s) |
| BigCodeBench-Hard (25 tareas multi-librería) | 44,0 % (11/25) | 24,0 % (6/25, 0 etiquetas think) | 40,0 % (10/25, +16 puntos frente a patch-v1) | 48,0 % (12/25: 58 % resueltas en local a coste 0, 0,033 USD en total) |
| Offline Dreaming A/B (H1..H3) | +33,3 % | 0,0 % | +33,3 % (0 % → 33,3 % en primer intento en 17 s) | — |
| Autonomous Subagent Swarm (5 repos) | 100,0 % (5/5) | 100,0 % (5/5) | 100,0 % (5/5) | — |
| CRUST-Bench (C → Rust seguro) | 0 % tests unitarios (33 avisos Clippy) | 0 % tests unitarios (27 avisos Clippy, `CircularBuffer` 0) | 0 % tests unitarios (32 avisos Clippy) | — |

Observación: el adaptador `patch-v1` mejora Aider Polyglot (16,7 % frente a 0 % del base) pero empeora BigCodeBench-Hard (24 % frente a 44 % del base), lo que sugiere una especialización estrecha en el formato de parche a costa de otras tareas de código. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- El adaptador LoRA ocupa 37,7 MB; el checkpoint fusionado en 4 bits (`Feleir/chamfer-qwen3.5-4b-patch-v1`) ocupa 2,21 GB.
- Entrenamiento: el autor reporta un pico de 5,57 GB de RAM Metal en un Apple M2 con 16 GB de memoria unificada.
- Inferencia: no se publica una cifra de VRAM de inferencia; por el tamaño del checkpoint fusionado (2,21 GB en 4 bits) se espera que quepa en GPUs de consumo con 8 GB o más, aunque el dato no está confirmado en la información disponible.
- Despliegue: el formato es MLX, por lo que la ejecución nativa es en Apple Silicon mediante la librería `mlx`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta tiempos de pared en Aider Polyglot de 657 s para `patch-v1` frente a 883 s del modelo base (6 tareas), y un tiempo de 17 s en la prueba Offline Dreaming. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Feleir/chamfer-qwen3.5-4b-patch-lora` (este adaptador) | Adaptador LoRA sobre base 4B | No disponible | Aider Polyglot 16,7 %; BigCodeBench-Hard 24 % | Apache 2.0 | Hugging Face, formato MLX |
| `Feleir/chamfer-qwen3.5-4b-reasoner-lora` (adaptador hermano) | Adaptador LoRA sobre base 4B | No disponible | Aider Polyglot 0 %; BigCodeBench-Hard 40 %; Offline Dreaming +33,3 % | Apache 2.0 | Hugging Face, formato MLX |
| `mlx-community/Qwen3.5-4B-MLX-4bit` (modelo base) | 4B | No disponible | Aider Polyglot 0 %; BigCodeBench-Hard 44 % | No disponible en la información proporcionada | Hugging Face, formato MLX |
| `Feleir/chamfer-qwen3.5-4b-patch-v1` (checkpoint fusionado) | 4B en 4 bits | No disponible | Aider Polyglot 16,7 %; BigCodeBench-Hard 24 % | Apache 2.0 | Hugging Face, 2,21 GB |

No se dispone de comparativas con modelos de otros autores (por ejemplo, adaptadores LoRA para Aider sobre bases distintas) en la información proporcionada.

## Limitaciones y advertencias

- Especialización muy estrecha: el adaptador está optimizado para parches `SEARCH/REPLACE` en Turn-0 y pierde rendimiento en tareas generales de código (BigCodeBench-Hard baja del 44 % del base al 24 %).
- Sin etiquetas think: el adaptador suprime el razonamiento explícito, lo que puede degradar tareas que requieren planificación multi-paso; el autor recomienda usar el adaptador hermano `reasoner-lora` para esos casos.
- Resultados en CRUST-Bench: 0 % de tests unitarios superados y 27 avisos de Clippy, lo que indica que la traducción de C a Rust seguro no es fiable en producción.
- Dependencia de MLX: el formato de pesos es MLX, por lo que la ejecución nativa requiere Apple Silicon; no se documentan conversiones a GGUF u otros formatos.
- Sin datos de sesgos, idiomas soportados ni contexto máximo en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base subyacente (`Qwen3.5-4B`) tiene su propia licencia que no se detalla en la información proporcionada y debe verificarse antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y tamaño de repo de 0,0 GB según la metadata, lo que sugiere que los archivos del adaptador pueden no estar subidos o la metadata no está actualizada.
- Riesgo de alucinación en parches: no se documentan mecanismos de verificación; los parches generados deben validarse con tests antes de aplicarse.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Feleir/chamfer-qwen3.5-4b-patch-lora
- Checkpoint fusionado: https://huggingface.co/Feleir/chamfer-qwen3.5-4b-patch-v1
- Adaptador hermano con etiquetas think: https://huggingface.co/Feleir/chamfer-qwen3.5-4b-reasoner-lora
- Modelo reasoner fusionado: https://huggingface.co/Feleir/chamfer-qwen3.5-4b-reasoner-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/Feleir/chamfer-code-patch-orpo
- Repositorio Chamfer: https://github.com/feleir/chamfer
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-4bit
