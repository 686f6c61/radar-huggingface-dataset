# Feleir/chamfer-qwen2.5-coder-7b-lora

## Resumen

Feleir/chamfer-qwen2.5-coder-7b-lora es un adaptador LoRA entrenado con QLoRA y ORPO sobre el modelo base mlx-community/Qwen2.5-Coder-7B-Instruct-4bit, desarrollado por el usuario Feleir para el proyecto Chamfer. Su objetivo es especializar un modelo de codigo de 7.000 millones de parametros en tareas de reparacion de codigo: correccion de errores de compilador, migraciones de C a Rust seguro (con la anotacion `#[forbid(unsafe_code)]`) y edicion multi-hunk mediante parches `SEARCH/REPLACE`.

El adaptador se entrena con un dataset propio de 180 pares (chamfer-code-patch-orpo) sin fuga de benchmarks, y se distribuye como LoRA en formato MLX para ejecutarse en Apple Silicon. Segun la model card, el entrenamiento se realizo en un Apple M2 de 16 GB con un pico de 7,62 GB de memoria Metal, lo que lo hace relevante para desarrolladores que quieren un asistente de codigo local y ligero en hardware consumer de Apple.

La propuesta tecnica se apoya en un modo de razonamiento interno de tres lineas (TARGET / CAUSE / CHANGE) que se activa para reparaciones complejas, manteniendo respuestas quirurgicas sin ruido en el primer turno. El checkpoint pre-fusionado en 4 bits ocupa 3,99 GiB y esta publicado por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder-7B-Instruct), adaptador LoRA sobre checkpoint MLX cuantizado en 4 bits |
| Parametros totales | 7.000 millones (modelo base); adaptador LoRA con rank=12 sobre las 10 capas superiores (70 modulos lineales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (checkpoint base MLX 4-bit); el adaptador LoRA se aplica sobre el base cuantizado |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria mlx); checkpoint pre-fusionado 4-bit de 3,99 GiB disponible por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 12 aplicado sobre los 70 modulos lineales de las 10 capas superiores del modelo base Qwen2.5-Coder-7B-Instruct-4bit. El entrenamiento se realizo con QLoRA y ORPO (Odds Ratio Preference Optimization) sin modelo de referencia, con tasa de aprendizaje 3,5e-5, coeficiente lambda de 0,16, 180 pasos y un 25 % de repeticion de anclas (anchor replay) para evitar deriva respecto al modelo base. El pico de memoria Metal fue de 7,62 GB sobre un Apple M2 de 16 GB.

La convergencia se documento con una reduccion de la perdida ORPO de 0,6784 a 0,1382 (-79,6 %), un anchor_kl_nats de 0,00000 y una norma de Frobenius relativa maxima de 0,01166. El dataset de entrenamiento (chamfer-code-patch-orpo) contiene 180 pares de parches de codigo sin fuga de benchmarks. La innovacion principal es el "Self-Architect Blueprinting": el adaptador internaliza planos de causa raiz de tres lineas (TARGET / CAUSE / CHANGE) para reparaciones de compilador y tests unitarios, migraciones de C a Rust seguro y ediciones multi-hunk, manteniendo respuestas directas en el primer turno con parches `SEARCH/REPLACE`.

## Capacidades

- Generacion y reparacion de codigo en Rust y Python, con enfasis en errores de compilador y tests unitarios.
- Edicion de codigo mediante parches `SEARCH/REPLACE` multi-hunk.
- Migracion de C a Rust seguro con anotacion `#[forbid(unsafe_code)]`.
- Razonamiento interno de causa raiz en tres lineas (TARGET / CAUSE / CHANGE) antes de aplicar el parche.
- Modo de respuesta quirurgica sin conversacion adicional en el primer turno.
- Compatibilidad con decodificacion especulativa en despliegue con vLLM (chamfer vllm start --speculative) emparejando con Qwen2.5-Coder-0.5B-Instruct-4bit, alcanzando 35,3-40,6 tok/s (2,04x-2,26x de aceleracion).
- Soporte de tool calling, function calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Reparacion automatica de errores de compilacion en Rust: el adaptador genera un plan de causa raiz y un parche `SEARCH/REPLACE` a partir del mensaje de error de rustc, adecuado para integrarse en un bucle de CI que proponga correcciones sobre el codigo fallido.
- Migracion incremental de C a Rust seguro: el modelo transforma funciones C en equivalentes Rust con `#[forbid(unsafe_code)]`, util en proyectos que buscan reducir superficie de memoria insegura sin reescribir modulos completos.
- Correccion de tests unitarios fallidos en Python: dado el traceback y el test, produce un parche quirurgico en el primer turno, lo que reduce latencia en pipelines de integracion continua.
- Asistente de edicion local en Apple Silicon: al ejecutarse en MLX sobre un M2 de 16 GB con 7,62 GB de pico, permite mantener un asistente de codigo privado sin enviar codigo a servicios externos.
- Edicion multi-hunk en revisiones de codigo: el modelo aplica cambios coherentes en varios puntos de un archivo a partir de una descripcion de cambio, util para refactorizaciones acotadas.
- Aceleracion de inferencia con decodificacion especulativa: en despliegues con vLLM y el modelo borrador Qwen2.5-Coder-0.5B-Instruct-4bit se obtienen 35,3-40,6 tok/s, adecuado para entornos interactivos de edicion.
- Generacion de parches para datasets de evaluacion de agentes de codigo: el dataset de 180 pares sin fuga de benchmarks sirve como base para experimentos reproducibles de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento (perdida ORPO de 0,6784 a 0,1382, anchor_kl_nats 0,00000, norma de Frobenius relativa maxima 0,01166) y rendimiento de inferencia con decodificacion especulativa (35,3-40,6 tok/s, 2,04x-2,26x).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,62 GB de pico en Metal durante el entrenamiento sobre un Apple M2 de 16 GB; el checkpoint pre-fusionado 4-bit ocupa 3,99 GiB en disco.
- GPU recomendadas: Apple Silicon (M2 de 16 GB verificado por el autor); no hay datos para GPU NVIDIA o AMD.
- Cabe en GPU consumer: si, en Apple Silicon con al menos 16 GB de memoria unificada; no hay datos para RTX 4090 u otras consumer NVIDIA.
- Opciones de despliegue: libreria MLX; vLLM mediante el CLI de Chamfer (chamfer vllm start --speculative) con modelo borrador Qwen2.5-Coder-0.5B-Instruct-4bit. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 35,3-40,6 tok/s con decodificacion especulativa (2,04x-2,26x de aceleracion) en el entorno del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Feleir/chamfer-qwen2.5-coder-7b-lora | 7B (LoRA sobre base 4-bit) | no disponible | Reparacion de codigo Rust/Python con ORPO | Apache 2.0 | Hugging Face (MLX) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible en esta ficha | Codigo generalista | Apache 2.0 | Hugging Face |
| Feleir/chamfer-qwen2.5-coder-7b-v1 | 7B (pre-fusionado 4-bit) | no disponible | Mismo adaptador fusionado | Apache 2.0 | Hugging Face (3,99 GiB) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas como CodeLlama, DeepSeek-Coder o Qwen2.5-Coder en su version sin adaptar.

## Limitaciones y advertencias

- El adaptador se entrena con solo 180 pares, por lo que su especializacion es estrecha y puede degradar capacidades generales del modelo base fuera de tareas de parcheo.
- No hay benchmarks publicados que verifiquen la calidad de las reparaciones en produccion.
- La longitud de contexto no esta documentada; no se debe asumir la del modelo base sin verificarla.
- Los idiomas soportados no estan documentados; el entrenamiento se centra en Rust y Python.
- El despliegue esta orientado a MLX y Apple Silicon; no hay soporte documentado para CUDA, llama.cpp u otros runtimes.
- Riesgo de alucinacion en parches `SEARCH/REPLACE` cuando el contexto del archivo es insuficiente o el error de compilador es ambiguo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-7B-Instruct tiene su propia licencia que debe revisarse por separado.
- El checkpoint distribuido es un adaptador LoRA, no un modelo autonomo; requiere cargar el base mlx-community/Qwen2.5-Coder-7B-Instruct-4bit o usar el checkpoint pre-fusionado v1.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Feleir/chamfer-qwen2.5-coder-7b-lora
- Checkpoint pre-fusionado 4-bit: https://huggingface.co/Feleir/chamfer-qwen2.5-coder-7b-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/Feleir/chamfer-code-patch-orpo
- Repositorio del proyecto Chamfer: https://github.com/feleir/chamfer
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-Coder-7B-Instruct-4bit
