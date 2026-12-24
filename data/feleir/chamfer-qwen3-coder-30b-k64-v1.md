# Feleir/chamfer-qwen3-coder-30b-k64-v1

## Resumen
Feleir/chamfer-qwen3-coder-30b-k64-v1 es una compresión MLX para Apple Silicon del modelo Qwen3-Coder-30B-A3B-Instruct, desarrollada por el usuario Feleir. Deriva del checkpoint cuantizado a 8 bits de mlx-community y se ha reducido mediante REAP secuencial por capas (de 128 a 64 expertos por capa), además de aplicar una cuantización mixta sin doble cuantización (bits distintos en routers, backbone, capas de frontera y proyecciones medias) y un ajuste posterior de reinserción de daño (QLoRA+ORPO) en las 6 capas superiores.

La motivación principal es permitir la inferencia completamente local de un modelo MoE de 30.500 millones de parámetros totales (3.300 millones activos) en equipos Mac con 16 GB de memoria, dejando el conjunto de pesos en 7,46 GiB y alcanzando un pico de 8,35 GB de RAM Metal en contexto de 4K. Es relevante porque combina recorte estructurado de expertos, cuantización selectiva y ajuste post-recorte para preservar formato y capacidad de detención (`<|im_end|>`), sin depender de GPU dedicada ni de memoria de intercambio.

El repositorio tiene 8,0 GB y fue creado el 23 de diciembre de 2026. Se distribuye bajo licencia Apache 2.0 y emplea la librería MLX de Apple.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) con 48 capas y 128 expertos por capa antes del recorte a 64 |
| Parametros totales | 30.500 millones (30.5B), según model card; recuento de parámetros no verificado por Hugging Face |
| Parametros activos | 3.300 millones (3.3B) |
| Longitud de contexto | No especificada en la model card; pruebas realizadas hasta 9.169 tokens de entrada y contexto de 4.096 tokens |
| Tipos de cuantizacion | Mixta: routers (`mlp.gate`) en 8 bits; backbone (`embed_tokens`, `lm_head`, `self_attn.*`), capas de frontera 0–3 y 44–47 y todas las `switch_mlp.down_proj` en 4 bits; `gate_proj` y `up_proj` medias en 3 bits con `group_size=64` |
| Idiomas soportados | No disponibles de forma oficial; el ajuste y evaluación usan Rust, Python, TypeScript y C |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en MLX (librería MLX) |

## Arquitectura y entrenamiento
El modelo es una variante MoE de Qwen3-Coder con 48 capas, 128 expertos por capa en el checkpoint original y 30,5B parámetros totales con 3,3B activos. Sobre el checkpoint de 8 bits se aplica REAP secuencial por capas con ponderación por tokens de control: se recortan los expertos de 128 a 64 por capa usando 24.576 tokens públicos de código disjuntos de los benchmarks, provenientes de `bigcode/commitpackft` e `ise-uiuc/Magicoder-OSS-Instruct-75K`, con un factor de ponderación de 8,0× sobre marcadores de control/EOS/diff. Según el autor, se conserva el 88,14 % de la energía ponderada.

La exportación evita doble cuantización y usa una asignación mixta de bits: routers en 8 bits, backbone y capas de frontera en 4 bits, y proyecciones `gate_proj` y `up_proj` de las capas intermedias en 3 bits con `group_size=64`. Después se realiza un ajuste QLoRA+ORPO de 80 pasos sobre las 6 capas superiores (proyecciones `q`/`v`/`o`, rango 8) con 490 ejemplos descontaminados de Rust, Python, TypeScript y C más problemas de Magicoder-OSS. Se informa de una reducción de pérdida de 0,6010 a 0,3146, una regresión de KL en forward-anchor de 0,00000 nats y una norma de Frobenius máxima de 0,00667; los adaptadores se fusionan sin sobrecoste de latencia.

## Capacidades
- Generación de código en Rust, Python, TypeScript y C, con énfasis en reescritura y edición de código.
- Edición estructurada mediante bloques `SEARCH/REPLACE`, acelerada con un GEMM de autómata de sufijos sin VRAM adicional (2,12× de aumento de rendimiento).
- Razonamiento sobre bases de código y tareas de completado con ejecución de pruebas, como demuestran BigCodeBench-Hard y CRUST-Bench.
- Traducción de C a Rust seguro, con comprobaciones de `cargo check` y ausencia de bloques `unsafe`.
- Capacidad de autodetención mediante `im_end` preservada tras el recorte.
- Ejecución local offline en Apple Silicon sin dependencias de red ni disco de intercambio.

## Casos de uso
- Asistente de edición de código local en Mac de 16 GB: el modelo cabe en 8,35 GB de RAM Metal con contexto de 4K y permite aplicar parches `SEARCH/REPLACE` a un ritmo de 50,76 tok/s, adecuado para flujos de trabajo con privacidad estricta.
- Corrección de errores y refactorización de proyectos Rust o Python: la combinación de REAP ponderado por marcadores de control y el ajuste QLoRA+ORPO preserva la sintaxis y los delimitadores necesarios para generar diffs aplicables, como muestra el caso `rust::alphametics` resuelto sin reintentos.
- Migración de C a Rust seguro: la evaluación CRUST-Bench indica un 50 % de compilación con `cargo check` y cero `unsafe`, lo que permite usarlo como generador inicial en pipelines de modernización que luego pasan por revisión humana.
- Completado asistido en entornos aislados: la ventana probada hasta 9.169 tokens de entrada y la ausencia de OOM permiten alimentar ficheros completos o historiales de conversación largos sin salida a SSD.
- Evaluación y prototipado de modelos MoE cuantizados: sirve como referencia reproducible de pipeline REAP más cuantización mixta sobre 8 bits para investigadores que estudian poda estructurada.
- Desarrollo de servidores locales de código: se puede lanzar como servidor MLX local con decodificación especulativa activada por defecto (`--speculative`), integrándolo en editores o scripts mediante API local.
- Generación de soluciones a problemas algorítmicos en entornos con restricciones de coste: con 36 % de Pass@2 en BigCodeBench-Hard y 0 € de coste de inferencia offline, encaja como herramienta de primera pasada en bancos de pruebas internos.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre un Apple M2 de 16 GB:

| Benchmark | Resultado | Notas |
|---|---|---|
| Throughput B=1 | 32,35 tok/s agregado; 25,12 tok/s a 4.096 de contexto | 16 GB Apple M2 |
| Edición `SEARCH/REPLACE` | 50,76 tok/s (2,12×) | GEMM de autómata de sufijos sin VRAM, `--draft-model none` |
| Ciclo de desarrollo de 5 tareas | 80,0 % (4/5) Pass@1 a primer intento | 0 timeouts, 24–36 s por solución |
| Aider Polyglot (N=6, Rust y Python) | 16,7 % (1/6) Pass@1 a primer intento | Resuelto `rust::alphametics` sin reintentos, 3.451 tokens, 0 avisos de Clippy |
| BigCodeBench-Hard (N=25, `--use-exec`) | 36,0 % (9/25) Pass@2; 8/25 Pass@1 | 1.750 s totales, 2,14× más rápido que 14B-mixed34, 4.664 tokens medios por tarea |
| CRUST-Bench (N=4, C a Rust seguro) | 50,0 % (2/4) compilación con `cargo check` | `leftpad` y `bitset` correctos, 1/4 módulo `libbeaufort`, 0/4 `cargo test` completo |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware
- Conjunto de pesos: 7,46 GiB; pico de RAM Metal de 8,35 GB con contexto de 4K y sin OOM hasta 9.169 tokens de entrada.
- Objetivo de diseño: ejecución dentro de Macs Apple Silicon con 16 GB de memoria; evaluación realizada en un Apple M2.
- No hay datos de requisitos para GPU dedicadas (A100, H100, RTX 4090) porque el formato MLX no es directamente compatible con CUDA.
- Opciones de despliegue: librería MLX y el runner Chamfer (`chamfer --model vllm/chamfer-qwen3-coder-30b-k64-v1` y `chamfer vllm start ... --speculative`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 32,35 tok/s a B=1 y 25,12 tok/s a 4.096 tokens de contexto; 50,76 tok/s en ediciones con decodificación especulativa.

## Comparativa con modelos similares
| Modelo | Parámetros totales / activos | Contexto | Cuantización | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Feleir/chamfer-qwen3-coder-30b-k64-v1 | 30,5B / 3,3B | No especificado; probado hasta 9.169 tokens | Mixta 8/4/3 bits, MLX | BigCodeBench-Hard 36,0 % Pass@2; 80 % Pass@1 en 5 tareas | Apache 2.0 | Hugging Face, MLX/Chamfer |
| mlx-community/Qwen3-Coder-30B-A3B-Instruct-8bit (base) | 30,5B / 3,3B | No disponible | 8 bits | No disponible | Apache 2.0 | Hugging Face |
| 14B-mixed34 (citado en la model card) | 14B (activos no disponibles) | No disponible | Mixta 3/4 bits | BigCodeBench-Hard 2,14× más lento que chamfer | No disponible | No disponible |

Los datos del modelo base y de 14B-mixed34 no se detallan en la información proporcionada; la comparación se limita a lo citado en la model card.

## Limitaciones y advertencias
- Recorte de expertos y cuantización agresiva: parte de los expertos y precisión se ha eliminado, por lo que puede degradarse el rendimiento en dominios distintos a código Rust, Python, TypeScript o C.
- El ajuste se realizó sobre 490 ejemplos y solo en las 6 capas superiores; no hay garantías de comportamiento en idiomas naturales fuera del conjunto de entrenamiento.
- Benchmarks con muestras reducidas (N=4 en CRUST-Bench, N=6 en Aider Polyglot): los porcentajes tienen alta varianza.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-Coder y la cuantización mixta pueden introducir sesgos heredados de los datos de entrenamiento; no se documentan análisis de sesgo.
- Riesgo de alucinación en APIs o dependencias inexistentes, habitual en modelos de código; los resultados de compilación no garantizan corrección funcional (`0/4` en `cargo test` de CRUST-Bench).
- Dependencia exclusiva de Apple Silicon y MLX; no hay pesos GGUF ni compatibilidad CUDA documentada.
- No se especifica la longitud máxima de contexto original del modelo base; las pruebas cubiertas llegan a 9.169 tokens de entrada, pero no se garantiza estabilidad por encima.

## Enlaces
- [Hugging Face: Feleir/chamfer-qwen3-coder-30b-k64-v1](https://huggingface.co/Feleir/chamfer-qwen3-coder-30b-k64-v1)
- [Repositorio Chamfer](https://github.com/feleir/chamfer)
- [Modelo base: mlx-community/Qwen3-Coder-30B-A3B-Instruct-8bit](https://huggingface.co/mlx-community/Qwen3-Coder-30B-A3B-Instruct-8bit)
- [Dataset bigcode/commitpackft](https://huggingface.co/datasets/bigcode/commitpackft)
- [Dataset ise-uiuc/Magicoder-OSS-Instruct-75K](https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K)
