# Feleir/chamfer-qwen2.5-coder-14b-mixed34

## Resumen

`Feleir/chamfer-qwen2.5-coder-14b-mixed34` es un checkpoint cuantizado en formato MLX del modelo `Qwen/Qwen2.5-Coder-14B-Instruct` (14,7B parametros), publicado por el usuario Feleir bajo licencia Apache-2.0. Su proposito es permitir que un transformer de codigo de 14,7B se ejecute en Macs con Apple Silicon de 16 GB de memoria unificada, algo inviable con los pesos en precision completa. El checkpoint ocupa 6,413 GiB en disco (6,9 GB de repositorio) y se ha generado con la herramienta `chamfer vllm quantize-mixed` aplicando una receta de cuantizacion mixta denominada `mixed_3_4`.

La tecnica clave es una cuantizacion sensible a la importancia por capas: los bloques fronterizos, `mlp.down_proj`, `self_attn.v_proj`, `self_attn.o_proj` y los embeddings/cabeza se mantienen a 4 o 6 bits, mientras que las matrices `up_proj`, `gate_proj`, `q_proj` y `k_proj` se comprimen a 3 bits, todo con `group_size=64`. El autor reporta que el modelo, junto con un drafter especulativo de 0,5B, ocupa 7,242 GB de Metal RAM y alcanza 20,32-23,43 tok/s en decodificacion especulativa sobre un Apple M2 de 16 GB.

Es relevante ahora porque demuestra que una cuantizacion mixta bien disenada permite ejecutar modelos de codigo de ~14B en hardware de consumo Apple sin OOM, y porque el autor publica la receta para reproducirla en cualquier modelo de 14B/16B/32B en unos 18 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base `Qwen/Qwen2.5-Coder-14B-Instruct`) |
| Parametros totales | 14,7B (aprox.) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el autor reporta ejecucion sin OOM hasta 11.292 tokens en pruebas propias |
| Tipos de cuantizacion | Mixta `mixed_3_4`: 3-bit (`group_size=64`) en `up_proj`/`gate_proj`/`q_proj`/`k_proj`; 4-bit/6-bit (`group_size=64`) en bloques fronterizos, `mlp.down_proj`, `self_attn.v_proj`/`o_proj` y embeddings/head |
| Idiomas soportados | no disponible (orientado a codigo; el base Qwen2.5-Coder es multilingue en lenguaje natural pero no se detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (`mlx` / `safetensors`) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base `Qwen/Qwen2.5-Coder-14B-Instruct`: un transformer decoder-only de la familia Qwen2 con 14,7B parametros, afinado para generacion de codigo. No se ha reentrenado: la unica transformacion es la cuantizacion mixta `mixed_3_4`, aplicada con `chamfer vllm quantize-mixed` en 18,12 segundos con un pico de 8,35 GB de RAM durante la conversion en streaming.

La innovacion tecnica es la asignacion diferencial de bits por matriz segun sensibilidad: se preservan a mayor precision las proyecciones de atencion de salida/valor, la `down_proj` del MLP y las capas de embedding y cabeza, que son las mas sensibles a la cuantizacion, mientras que las proyecciones de expansion (`up_proj`, `gate_proj`) y las de consulta/clave se llevan a 3 bits. Ademas, el autor combina el modelo con un drafter especulativo de 0,5B mediante decodificacion especulativa `GEMV -> GEMM`, lo que multiplica el throughput de decodificacion en Metal. No se dispone de detalles sobre el dataset de entrenamiento del modelo base, el uso de RLHF/DPO ni el numero de tokens vistos, ya que no se incluyen en la informacion proporcionada.

## Capacidades

- Generacion de codigo en multiples lenguajes (el autor evalua Python, Rust y C -> Rust).
- Razonamiento multi-paso para tareas de programacion y refactorizacion.
- Generacion de codigo seguro en Rust (el benchmark `CRUST-Bench` reporta 0 `unsafe` y 7 avisos de Clippy en 4 repositorios).
- Resolucion de tareas de programacion competitiva y algoritmica (`Aider Polyglot`, `BigCodeBench-Hard`).
- Ejecucion en Apple Silicon via MLX con decodificacion especulativa integrada en Chamfer.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el base Qwen2.5-Coder-Instruct lo soporta, pero no se detalla en esta ficha).
- Capacidades multilingues en lenguaje natural: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no mencionado en la informacion proporcionada.

## Casos de uso

- **Asistente de codigo local en Mac de 16 GB**: ejecutar un modelo de 14,7B en un Apple M2 con 16 GB de memoria unificada usando MLX y decodificacion especulativa, sin depender de la nube y con coste cero por token.
- **Generacion de codigo en pipelines de refactorizacion**: el modelo puede integrarse en scripts de migracion (por ejemplo, C a Rust seguro) gracias a su comportamiento en `CRUST-Bench` con 0 `unsafe` y bajo numero de avisos de Clippy.
- **Autocompletado y generacion de funciones en editores**: con 20,32-23,43 tok/s en decodificacion especulativa sobre Apple M2, es viable para asistencia interactiva con latencia aceptable en local.
- **Resolucion de tareas de programacion multi-libreria**: `BigCodeBench-Hard` muestra 36,0% Pass@1 en 25 tareas que requieren combinar varias bibliotecas, util para generacion de codigo de integracion.
- **Prototipado offline en entornos sin conectividad**: el autor reporta ejecucion 100% offline con coste 0,00 USD, adecuado para entornos aislados o con requisitos de privacidad.
- **Experimentacion con cuantizacion mixta**: la receta `mixed_3_4` es reproducible en cualquier modelo de 14B/16B/32B en unos 18 segundos, por lo que sirve como caso de estudio para investigadores que quieran aplicar la misma tecnica a otros modelos.
- **Desarrollo de agentes de codigo en local**: el checkpoint se ejecuta con el runtime Chamfer (`chamfer vllm start ... --speculative`), pensado para flujos de agente con contexto de hasta 11,3k tokens sin OOM.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre Apple M2 de 16 GB con Chamfer v0.7.0:

| Benchmark | Resultado |
|---|---|
| Huella Metal (14,7B + drafter 0,5B co-residentes) | 7,242 GB (0 OOM hasta 11.292 tokens) |
| Throughput de decodificacion especulativa `GEMM` | 20,32 tok/s de media (2,005x frente a 10,13 tok/s `GEMV`); pico 23,43 tok/s (2,09x) |
| `Aider Polyglot` (6 tareas Python+Rust) | 16,7% (1/6) Pass@1 a primer intento; 94,0/100 de calidad en `python::affine-cipher` |
| `BigCodeBench-Hard` (25 tareas multi-libreria) | 36,0% (9/25) Pass@1; 4.989,6 tok/tarea de media (-28,6% frente a 7B); 48,0% (12/25) en union local con 7B-v1 y 52%-60% con 4B |
| `CRUST-Bench` (4 repos C -> Rust seguro) | 100% sin `unsafe`; 7 avisos de Clippy en total (-78,1% frente a 4B) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM / memoria unificada**: 6,413 GiB de pesos en disco; el autor reporta 7,242 GB de huella Metal con el modelo y el drafter de 0,5B co-residentes.
- **GPU recomendadas**: Apple Silicon con al menos 16 GB de memoria unificada (probado en Apple M2 de 16 GB). No se reportan pruebas en NVIDIA.
- **Cabe en GPU de consumo**: si, en Macs Apple Silicon de 16 GB; no se proporcionan datos para GPUs NVIDIA consumer.
- **Opciones de despliegue**: runtime Chamfer (`chamfer vllm start chamfer-qwen2.5-coder-14b-mixed34 --speculative`), libreria MLX. No se mencionan vLLM estandar, llama.cpp, Ollama ni TGI (el formato MLX es especifico de Apple Silicon).
- **Latencia y throughput**: 20,32-23,43 tok/s en decodificacion especulativa sobre M2 de 16 GB; 10,13 tok/s sin especulacion (`GEMV`).
- **Conversion**: la cuantizacion `mixed_3_4` se aplica en 18,12 s con 8,35 GB de pico de RAM en streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Feleir/chamfer-qwen2.5-coder-14b-mixed34` | 14,7B | no disponible (hasta 11,3k tokens sin OOM en pruebas) | 20,32-23,43 tok/s en M2 16 GB; 36,0% BigCodeBench-Hard | Apache-2.0 | MLX, Apple Silicon |
| `Qwen/Qwen2.5-Coder-14B-Instruct` (base) | 14,7B | no disponible en la informacion | no disponible | Apache-2.0 | safetensors, multiplataforma |
| `Qwen2.5-Coder-7B` (referencia del autor) | 7B | no disponible | 17,35 tok/s `B=1` `GEMV`; 0% Aider Polyglot en las 6 tareas citadas | Apache-2.0 | multiplataforma |
| `Qwen2.5-Coder-4B` (referencia del autor) | 4B | no disponible | 0% Aider Polyglot en las 6 tareas citadas; mayor numero de avisos Clippy que el 14B mixto | Apache-2.0 | multiplataforma |

## Limitaciones y advertencias

- **Cuantizacion agresiva a 3 bits**: las matrices `up_proj`, `gate_proj`, `q_proj` y `k_proj` se comprimen a 3 bits, lo que puede degradar la calidad en tareas fuera de las evaluadas; no se han publicado evaluaciones exhaustivas de perdida de calidad frente al modelo base.
- **Formato exclusivo MLX**: los pesos estan en formato MLX safetensors, por lo que no son directamente utilizables en vLLM, llama.cpp, Ollama o TGI; el despliegue esta restringido a Apple Silicon con el runtime Chamfer.
- **Riesgo de alucinacion**: como todo modelo de codigo, puede generar APIs o funciones inexistentes; los benchmarks reportados (16,7% Pass@1 en Aider Polyglot) muestran que la tasa de exito a primer intento es baja en tareas complejas.
- **Idiomas**: no se detalla el soporte multilingue en lenguaje natural; el enfoque es generacion de codigo.
- **Licencia**: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base `Qwen/Qwen2.5-Coder-14B-Instruct`.
- **Dependencia del drafter especulativo**: las cifras de throughput (20,32-23,43 tok/s) se obtienen con el drafter de 0,5B y la decodificacion especulativa de Chamfer; sin ellos el rendimiento cae a 10,13 tok/s.
- **Repositorio con 0 descargas y 0 likes**: el checkpoint es reciente (creado el 2026-12-23) y no cuenta con validacion de la comunidad.
- **Datos incompletos**: no se proporciona longitud de contexto oficial, composicion del dataset de entrenamiento ni detalles de RLHF/DPO.

## Enlaces

- Hugging Face: https://huggingface.co/Feleir/chamfer-qwen2.5-coder-14b-mixed34
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Repositorio de referencia para la receta de cuantizacion: `mlx-community/Qwen2.5-Coder-14B-Instruct-4bit` (mencionado en la model card)
- Herramienta Chamfer (`chamfer vllm quantize-mixed`, `presets/chamfer_mlx_tuner.py`): mencionada en la model card, sin URL directa en la informacion proporcionada
