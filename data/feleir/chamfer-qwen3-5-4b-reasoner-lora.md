# Feleir/chamfer-qwen3.5-4b-reasoner-lora

## Resumen

`Feleir/chamfer-qwen3.5-4b-reasoner-lora` es un adaptador LoRA de 37,7 MB entrenado sobre el modelo base `mlx-community/Qwen3.5-4B-MLX-4bit` para la herramienta Chamfer v0.6.0, un harness de generacion de codigo en Rust con sandbox de kernel y bajo consumo de tokens. Lo desarrolla el usuario Feleir y esta especializado en tareas de reparacion de codigo (Rust y Python), migracion de C a Rust seguro y composicion de reglas, con un modo dual que preserva etiquetas think en las respuestas de razonamiento.

El adaptador se entreno con QLoRA + ORPO (rank 16, top 12 capas, learning rate 4e-5, lambda 0.18, 180 pasos con 25% de anchor replay) sobre 180 pares del dataset `Feleir/chamfer-code-patch-orpo`, sin fuga de benchmarks. El entrenamiento se realizo en un Apple M2 con 16 GB de memoria unificada, con un pico de 6,00 GB de RAM Metal y sin swap.

Su relevancia radica en que demuestra un flujo completo de ajuste fino local en Apple Silicon para un modelo de 4B cuantizado a 4 bits, con metricas de convergencia verificadas (perdida ORPO de 0,5414 a 0,1320, anchor KL de 0,00000 nats) y una mejora medible en BigCodeBench-Hard (de 44,0% del modelo base a 40,0% en el adaptador con think, frente al 24,0% de la variante sin think) y en Aider Polyglot (16,7% en la variante sin think frente a 0,0% del base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (base `mlx-community/Qwen3.5-4B-MLX-4bit`) |
| Parametros totales | 4B en el modelo base; adaptador LoRA de 37,7 MB |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (MLX); checkpoint fusionado en 4 bits de 2,21 GB |
| Idiomas soportados | No disponible (el entrenamiento se centra en codigo Rust y Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador LoRA para MLX; checkpoint fusionado en MLX 4 bits |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-4B en su variante MLX cuantizada a 4 bits. El metodo de ajuste es QLoRA combinado con ORPO (Odds Ratio Preference Optimization), sin modelo de referencia, con rango 16, aplicado a las 12 capas superiores y escala 2,0. Se entrenaron 180 pasos con un learning rate de 4e-5, lambda de 0,18 y un 25% de anchor replay para evitar olvido catastrofico. El entrenamiento se ejecuto con el trainer Metal SIMD `GatedDeltaNet` de Chamfer (`presets/chamfer_mlx_tuner.py`).

Una innovacion tecnica destacable es la invariante de enmascaramiento de pensamiento hibrido: en las filas de parche rapido (70 pares) se pasa `enable_thinking=False` durante la tokenizacion del prompt para que las etiquetas think permanezcan estrictamente dentro del prompt enmascarado (`loss_mask = 0`), mientras que en 110 pares se entrenan trazas concisas de razonamiento con etiquetas think en tareas de reparacion de compilador y unittest, migracion de C a Rust seguro y composicion de multiples reglas. Las metricas de convergencia reportadas son una perdida ORPO que baja de 0,5414 a 0,1320 (-75,6%), un anchor KL de 0,00000 nats (sin olvido catastrofico) y una norma de Frobenius relativa maxima de 0,02311.

## Capacidades

- Generacion y reparacion de codigo en Rust y Python, con enfasis en parches de codigo y correccion de errores de compilador.
- Razonamiento con etiquetas think preservadas en el modo "reasoner", con trazas concisas de causa raiz.
- Modo dual: el adaptador hermano `chamfer-qwen3.5-4b-patch-lora` ofrece respuestas sin etiquetas think para un Turn-0 rapido.
- Migracion de C a Rust seguro (evaluado en CRUST-Bench).
- Composicion de multiples reglas y trayectorias de reparacion multi-paso.
- Integracion con el harness Chamfer para generacion de codigo con sandbox de kernel y bajo consumo de tokens.
- Soporte de subagentes autonomos en enjambre (evaluado en 5 repositorios con 100% de exito).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Reparacion automatizada de codigo Rust en produccion: el adaptador puede generar parches que corrigen errores de compilador y avisos de Clippy, integrándose en pipelines de CI/CD que ejecutan Chamfer para validar los cambios en sandbox antes de fusionarlos.
- Migracion de codigo C a Rust seguro: el modelo se entreno especificamente en trayectorias de migracion C a Safe Rust, por lo que es adecuado para proyectos que quieran portar modulos C heredados a Rust con verificacion de seguridad.
- Asistente de codigo en local para desarrolladores en Apple Silicon: al ser un adaptador LoRA de 37,7 MB sobre un base 4-bit, se puede fusionar en unos 3,5 segundos y ejecutar en un M2 de 16 GB sin swap, lo que permite un asistente de codigo privado y sin coste de API.
- Generacion de parches con razonamiento explicito: en tareas donde se necesita una traza de causa raiz antes del parche (depuracion de fallos de compilador o de tests unitarios), el modo con etiquetas think preservadas produce trazas concisas que facilitan la revision humana.
- Composicion de reglas de codigo en herramientas de analisis estatico: el modelo puede combinar varias reglas de lint o de seguridad en un solo parche, util en pipelines de revision automatica.
- Enjambre de subagentes autonomos: el adaptador mantiene un 100% de exito en la evaluacion de enjambre sobre 5 repositorios, por lo que sirve como componente de agentes que dividen tareas de codigo entre subagentes.
- Evaluacion y experimentacion de tecnicas ORPO en local: el dataset verificado de 180 pares sin fuga de benchmarks y las metricas de convergencia lo convierten en una referencia reproducible para investigar ajuste fino con preferencias en modelos pequenos.

## Benchmarks y rendimiento

| Benchmark (Apple M2, 16 GB) | Qwen3.5-4B-MLX-4bit base | chamfer-qwen3.5-4b-patch-v1 (sin think) | chamfer-qwen3.5-4b-reasoner-v1 (con think) | reasoner-v1 + Gemini 3.1 Flash-Lite (hibrido) |
|---|---|---|---|---|
| Aider Polyglot (6 Py+Rust) | 0,0% (883 s) | 16,7% (657 s, -25,6% mas rapido) | 0,0% (898 s) | 83,3% (5/6, 96,9/100 calidad, 268 s) |
| BigCodeBench-Hard (25 multi-lib) | 44,0% (11/25) | 24,0% (6/25, 0 think) | 40,0% (10/25, +16 pts vs patch-v1) | 48,0% (12/25; 58% resuelto local a $0, $0,033 total) |
| Offline Dreaming A/B (H1..H3) | +33,3% | 0,0% | +33,3% (0% a 33,3% first-shot en 17 s) | No disponible |
| Autonomous Subagent Swarm (5 repos) | 100,0% (5/5) | 100,0% (5/5) | 100,0% (5/5) | No disponible |
| CRUST-Bench (C a Safe Rust) | 0% UT (33 avisos Clippy) | 0% UT (27 avisos Clippy, CircularBuffer 0) | 0% UT (32 avisos Clippy) | No disponible |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el entrenamiento uso 6,00 GB de pico de RAM Metal en un M2 de 16 GB; el checkpoint fusionado en 4 bits ocupa 2,21 GB, por lo que la inferencia cabe holgadamente en 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M2 con 16 GB fue el entorno de entrenamiento y evaluacion); no se reportan pruebas en GPU NVIDIA.
- Cabe en GPU de consumo: si, en Apple Silicon con al menos 8 GB de memoria unificada; no hay datos para RTX 4090 u otras GPU de consumo NVIDIA.
- Opciones de despliegue: Chamfer v0.6.0 en Apple Silicon (`chamfer --model vllm/Feleir/chamfer-qwen3.5-4b-reasoner-v1` o fusionando el adaptador con `chamfer dream fuse-adapter`); el formato LoRA MLX es especifico de MLX, no se reporta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se reportan tasas de tokens por segundo; si se reportan tiempos de fusion del adaptador (~3,5 s) y tiempos de ejecucion de benchmarks (por ejemplo, 657 s en Aider Polyglot para la variante sin think).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Feleir/chamfer-qwen3.5-4b-reasoner-lora | 4B base + LoRA 37,7 MB | No disponible | Apache 2.0 | Reparacion de codigo Rust/Python con think | Hugging Face |
| Feleir/chamfer-qwen3.5-4b-patch-lora | 4B base + LoRA | No disponible | Apache 2.0 | Turn-0 rapido sin think | Hugging Face |
| mlx-community/Qwen3.5-4B-MLX-4bit | 4B | No disponible | No disponible | Modelo base generalista | Hugging Face |
| Feleir/chamfer-qwen3.5-4b-reasoner-v1 | 4B fusionado 4-bit (2,21 GB) | No disponible | Apache 2.0 | Checkpoint fusionado text-only | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se reportan evaluaciones especificas de alucinacion; el modelo es un adaptador de codigo y su uso en produccion deberia validarse con tests.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y los idiomas soportados no se especifican; el entrenamiento se centra en Rust y Python.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `Qwen3.5-4B-MLX-4bit` tiene su propia licencia que debe verificarse por separado.
- Caveats para produccion: el adaptador es especifico de MLX y de Apple Silicon; no se reporta compatibilidad con stacks de inferencia estandar en GPU NVIDIA. El rendimiento en CRUST-Bench es 0% de tests unitarios con 27-33 avisos de Clippy, lo que indica que la migracion C a Rust seguro aun no produce codigo listo para produccion sin revision. En BigCodeBench-Hard, el adaptador con think (40,0%) queda por debajo del modelo base (44,0%), aunque supera a la variante sin think (24,0%). El checkpoint fusionado elimina la torre de vision, por lo que no soporta tareas multimodales.

## Enlaces

- Adaptador LoRA: https://huggingface.co/Feleir/chamfer-qwen3.5-4b-reasoner-lora
- Checkpoint fusionado: https://huggingface.co/Feleir/chamfer-qwen3.5-4b-reasoner-v1
- Adaptador hermano sin think: https://huggingface.co/Feleir/chamfer-qwen3.5-4b-patch-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Feleir/chamfer-code-patch-orpo
- Repositorio Chamfer: https://github.com/feleir/chamfer
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-4bit
