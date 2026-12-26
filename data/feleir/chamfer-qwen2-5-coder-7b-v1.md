# Feleir/chamfer-qwen2.5-coder-7b-v1

## Resumen

`Feleir/chamfer-qwen2.5-coder-7b-v1` es un ajuste fino (post-entrenamiento) del modelo `mlx-community/Qwen2.5-Coder-7B-Instruct-4bit`, publicado por el usuario Feleir el 23 de diciembre de 2026. Se trata de un especialista en generacion de codigo y parches orientado a Apple Silicon, empaquetado en formato MLX de 4 bits y entrenado con QLoRA + ORPO (reference-free) sobre el dataset propio `Feleir/chamfer-code-patch-orpo`. Su proposito es servir como backend de inferencia local y 100 % offline para la herramienta `Chamfer` (v0.7.0), con enfasis en generacion de modulos Rust y Python.

La relevancia practica del modelo radica en su perfil de rendimiento: segun la model card, alcanza entre 35,32 y 40,57 tok/s en un Apple M2 de 16 GB de RAM unificada cuando se combina con decodificacion especulativa mediante un drafter de 0,5B, frente a los 17,35 tok/s del modelo base sin optimizar. El modelo ocupa aproximadamente 3,99 GiB en pesos de 4 bits, lo que permite ejecutarlo en portatiles con memoria unificada de 16 GB sin GPU dedicada.

No obstante, el propio autor reporta que el ajuste no mejora la tasa de acierto en `BigCodeBench-Hard` (36,0 % Pass@1, identico al stock) y solo mejora parcialmente en `CRUST-Bench` (2/4 frente a 1/4 de modulos con tests unitarios superados). Es, por tanto, un modelo cuya propuesta de valor es el rendimiento de inferencia y la integracion con Chamfer, no una ganancia medida en capacidad de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (familia Qwen2.5-Coder) cuantizado a 4 bits en formato MLX |
| Parametros totales | 7,6B segun la model card (recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (formato MLX); no se documentan otras variantes |
| Idiomas soportados | No disponible (la model card no lista idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx` como libreria) |

Tamanos adicionales: el repositorio ocupa 4,3 GB; la model card indica 3,99 GiB para los pesos de 4 bits y 4,72 GB de RAM Metal en ejecucion con decodificacion especulativa.

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen2.5-Coder-7B-Instruct-4bit`, un Qwen2.5-Coder-7B-Instruct ya cuantizado a 4 bits para MLX. Sobre esa base se aplico un post-entrenamiento con QLoRA + ORPO sin modelo de referencia (*reference-free*), con un unico paso de optimizacion que combina el ajuste supervisado (SFT) y la optimizacion de preferencias (ORPO). El dataset de entrenamiento es `Feleir/chamfer-code-patch-orpo`, fichero `chamfer_coder7b_architect_orpo_v3.jsonl`, orientado a parches de codigo con enfoque arquitectonico.

Segun la model card, el entrenamiento se ejecuto durante 180 pasos con un pico de 7,62 GB de RAM, y la perdida de ORPO bajo de 0,6784 a 0,1382 (-79,6 %), con un anclaje KL de 0,00000 nats. El autor destaca que no hay sobrecoste de LoRA fusionado (0 ms) porque los adaptadores se integran en los pesos. La innovacion practica documentada no esta en la arquitectura del transformer, sino en el pipeline de decodificacion: decodificacion especulativa con un drafter de 0,5B que convierte operaciones GEMV en GEMM sin perdida de calidad, mas una cache de prefijos con LCP en O(1).

## Capacidades

- Generacion de codigo y parches de codigo, con especial enfasis en Rust y Python segun las etiquetas del modelo y el dataset de entrenamiento.
- Generacion de proyectos multi-fichero: la model card reporta la generacion de 4 modulos TypeScript en 42,9 s sin truncamiento a mitad de fichero.
- Razonamiento orientado a trazas de arquitectura de software (*self-architect coding specialist* segun el autor).
- Soporte de decodificacion especulativa coordinada con Chamfer (`--speculative`).
- Modo offline completo, sin llamadas a API externas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y comportamiento agentico: no documentados en la model card.

## Casos de uso

- Asistente de programacion local en Mac: el modelo se ejecuta con MLX sobre memoria unificada y permite autocompletado y generacion de funciones sin conexion a internet, gracias a los 3,99 GiB de pesos en 4 bits.
- Generacion de codigo Rust seguro: `CRUST-Bench` evalua repositorios C migrados a Rust seguro, y el modelo reporta un 100 % de salida sin `unsafe` y 2 de 4 modulos con tests unitarios superados; encaja en tareas de migracion asistida de C a Rust con revision humana.
- Resolucion de tareas de programacion con multiples librerias: `BigCodeBench-Hard` mide 25 tareas que combinan varias librerias; util para generar scripts de integracion o automatizacion que requieran APIs diversas.
- Maquetacion de aplicaciones web pequenas de varios ficheros: el caso documentado de 4 modulos TypeScript generados en 42,9 s lo hace apto para prototipado rapido desde linea de comandos.
- Backend de servidor local de inferencia: el modelo se expone mediante `chamfer vllm start`, lo que permite consumirlo desde una API local compatible con el flujo `vllm/<modelo>` en entornos sin GPU dedicada.
- Evaluacion comparativa de tecnicas de post-entrenamiento: el dataset y el checkpoint sirven como reproducibilidad de QLoRA + ORPO sobre un modelo de codigo de 7B, util para investigadores que quieran medir el efecto del ORPO en la perdida de preferencias.

## Benchmarks y rendimiento

| Metrica / Benchmark | Base `Qwen2.5-Coder-7B-Instruct-4bit` | `Feleir/chamfer-qwen2.5-coder-7b-v1` + `--speculative` (drafter 0,5B) |
|---|---|---|
| Perdida de entrenamiento ORPO (180 pasos, pico 7,62 GB RAM) | — | 0,6784 → 0,1382 (-79,6 %), KL anclaje 0,00000 nats |
| Throughput de decodificacion (Apple M2 16 GB, Metal) | 17,35 tok/s (B=1, GEMV) | 35,32 – 40,57 tok/s (2,04× – 2,26×, GEMM sin perdida, 4,72 GB Metal RAM) |
| `BigCodeBench-Hard` (25 tareas multi-libreria) | 36,0 % (9/25) Pass@1 | 36,0 % (9/25) Pass@1; 8/9 compatibles con Ruff; 1,84 CC medio; 48,0 % (12/25) union local con `14B-mixed34` |
| `CRUST-Bench` (4 repos C → 100 % Rust seguro) | 25,0 % compilacion; 1/4 `libbeaufort` con tests unitarios | 25,0 % compilacion (`CircularBuffer`); 2/4 (50 %, ×2) `libbeaufort` con tests; 100 % `0 unsafe` |
| Webapp de tienda multi-fichero (Track 4) | — | 4 modulos TypeScript en 42,9 s, 0 truncamientos |

No se han publicado resultados de benchmarks en la informacion disponible para otras metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM equivalente (memoria unificada): ~3,99 GiB para los pesos de 4 bits; ~4,72 GB de RAM Metal en ejecucion con decodificacion especulativa; pico de 7,62 GB durante el entrenamiento ORPO.
- GPU recomendadas: Apple Silicon (M2 de 16 GB validado en la model card). Para NVIDIA no hay datos documentados porque el formato es MLX.
- GPU de consumo: cabe en cualquier Mac con 8 GB o mas de memoria unificada (3,99 GiB de pesos), aunque el autor usó una configuracion de 16 GB.
- Despliegue: libreria `mlx` y servidor de la herramienta `Chamfer` (`chamfer vllm start chamfer-qwen2.5-coder-7b-v1 --speculative`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 35,32 – 40,57 tok/s en M2 de 16 GB con drafter especulativo; 17,35 tok/s como referencia del modelo base sin especulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Feleir/chamfer-qwen2.5-coder-7b-v1` | 7,6B (4 bits) | No disponible | 36,0 % BigCodeBench-Hard Pass@1; 40,57 tok/s max en M2 con `--speculative` | Apache-2.0 | Hugging Face, 69 descargas, 0 likes |
| `mlx-community/Qwen2.5-Coder-7B-Instruct-4bit` (base) | 7,6B (4 bits) | No disponible | 36,0 % BigCodeBench-Hard Pass@1; 17,35 tok/s en M2 (B=1) | Apache-2.0 | Hugging Face (repositorio `mlx-community`) |
| `14B-mixed34` (referenciado en la union de 48,0 % de BigCodeBench-Hard) | No disponible | No disponible | Contribuye el 48,0 % en union con el modelo 7B sobre BigCodeBench-Hard | No disponible | No disponible en la informacion proporcionada |

La comparativa refuerza que la mejora del checkpoint sobre el modelo base es de throughput y de calidad en `CRUST-Bench`, no en `BigCodeBench-Hard`.

## Limitaciones y advertencias

- Sesgos: no hay analisis de sesgos publicado; al derivar de Qwen2.5-Coder-7B hereda los sesgos del corpus original sin evaluacion especifica.
- Alucinacion: riesgo no cuantificado; `BigCodeBench-Hard` con 36,0 % Pass@1 implica que cerca de dos tercios de las soluciones no pasan las pruebas, por lo que requiere revision.
- Limitaciones de contexto e idioma: no se documenta ni la longitud de contexto real ni los idiomas soportados en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser un derivado de Qwen2.5-Coder conviene revisar los terminos del modelo base original.
- Entorno: el repositorio esta cuantizado a 4 bits en formato MLX, por lo que no es directamente utilizable en stacks NVIDIA (vLLM, TGI) sin conversion previa.
- Madurez: el modelo tiene 69 descargas y 0 likes, y el recuento de parametros figura como no verificado; el autor reporta entrenamiento de 180 pasos, lo que sugiere un ajuste limitado en alcance.
- El rendimiento de 40,57 tok/s depende de la decodificacion especulativa con el drafter de 0,5B; sin ella, el throughput cae al nivel del modelo base (17,35 tok/s).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Feleir/chamfer-qwen2.5-coder-7b-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/Feleir/chamfer-code-patch-orpo
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-Coder-7B-Instruct-4bit
- Repositorio de la herramienta Chamfer: https://github.com/feleir/chamfer
