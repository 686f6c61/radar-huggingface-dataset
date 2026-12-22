# dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-oQ8e es una cuantizacion de 8 bits en formato oMLX `oQ8e` (imatrix-calibrated enhanced mixed precision) del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, desarrollado por NVIDIA. Se trata de un modelo hibrido Mamba-2 + MoE + Attention de 30.000 millones de parametros totales con 3.000 millones activos (denominacion A3B), 52 capas y una ventana de contexto de hasta 1.048.576 tokens. Esta post-entrenado especificamente para coding agentico, uso de terminal y flujos de ciberseguridad.

La relevancia de esta variante concreta reside en que permite ejecutar el modelo en Apple Silicon (Mac con 48, 64 o 128 GB de memoria unificada) con un peso en disco de 31,27 GiB y un consumo de RAM activa de 31,26 GB (pico de 31,44 GB). El autor reporta 120,0 tok/s de decodificacion en un Mac Studio M5 Max de 128 GB y una carga en frio de 2,36 s. Al tratarse de una cuantizacion de terceros (autor `dsif2012`), el credito de los pesos base corresponde a NVIDIA y la licencia aplicable es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + MoE + Attention (`nemotron_h`), 52 capas, 6 capas de atencion con 2 KV heads |
| Parametros totales | 30B (segun denominacion del modelo base 30B-A3B) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | oMLX `oQ8e` (imatrix-calibrated enhanced 8-bit mixed precision); el autor publica tambien oQ6e, oQ4e, MLX-8bit y MLX-4bit |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (libreria `omlx`, tambien compatible con `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido `nemotron_h` que combina capas Mamba-2 (SSM) con capas de mezcla de expertos (MoE) y un numero reducido de capas de atencion (6 capas, 2 KV heads). Esta combinacion reduce drasticamente el footprint del KV-cache, lo que hace viable el contexto de 1M tokens incluso en memoria unificada de Apple Silicon. La relacion 30B totales / 3B activos implica que solo una fraccion de los parametros se computa por token, lo que explica las velocidades reportadas.

El modelo ha recibido post-entrenamiento orientado a coding agentico, uso de terminal y ciberseguridad, segun la model card. No se proporcionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni detalles de RLHF/DPO. La cuantizacion `oQ8e` aplica precision mixta calibrada con imatrix, lo que preserva mayor precision en capas sensibles respecto a una cuantizacion 8-bit uniforme.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo de pensamiento activable mediante etiquetas think (`enable_thinking=True`).
- Coding agentico y uso de terminal, segun el post-entrenamiento del modelo base.
- Flujos de ciberseguridad (tag y descripcion del modelo base).
- Tool calling en formato `qwen3_coder`.
- Razonamiento aritmetico basico verificado por el autor (prueba `37 * 43 + 19 = 1610` superada).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion local en Mac: el modelo se ejecuta via `mlx-lm` u oMLX en un Mac de 48-128 GB, con 120 tok/s de decodificacion y tool calling `qwen3_coder`, lo que permite integrarlo en editores y agentes de codigo sin depender de la nube.
- Analisis de repositorios extensos: el contexto de 1.048.576 tokens permite cargar arboles de codigo completos o documentacion extensa en una sola pasada, algo inviable con modelos de contexto estandar.
- Automatizacion de terminal y DevOps: el post-entrenamiento en uso de terminal lo hace adecuado para agentes que ejecutan comandos, interpretan salida y encadenan pasos multi-turno.
- Tareas de ciberseguridad asistida: revision de configuraciones, analisis de logs y generacion de reglas de deteccion, aprovechando el entrenamiento especifico del modelo base.
- Razonamiento paso a paso con modo thinking: activando `enable_thinking=True` se obtienen cadenas de razonamiento explicitas utiles para matematicas y depuracion de problemas complejos.
- Despliegue offline en portatiles Apple Silicon: la variante oQ4e (17,59 GiB) cabe en Mac de 24-32 GB y la oQ8e en 48 GB o mas, habilitando inferencia privada sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente metricas de ejecucion en Mac Studio M5 Max (128 GB):

| Metrica | Valor |
|---|---|
| Carga en frio | 2,36 s |
| Velocidad de decodificacion (`mlx_lm.stream_generate`) | 120,0 tok/s |
| Prueba aritmetica (`37 * 43 + 19`) | PASS |
| Tamano en disco | 31,27 GiB |
| RAM activa | 31,26 GB (pico 31,44 GB) |

## Requisitos de hardware

- VRAM/RAM estimada: 31,26 GB activos (pico 31,44 GB) para la variante oQ8e.
- Hardware objetivo declarado: Mac con 48, 64 o 128 GB de memoria unificada.
- Variantes alternativas del mismo autor: oQ6e (24,42 GB, Mac 36/48/64 GB, 128,1 tok/s), oQ4e (17,58 GB, Mac 24/32 GB, 140,1 tok/s), MLX-8bit (31,26 GB, 119,6 tok/s) y MLX-4bit (16,56 GB, 183,6 tok/s).
- No cabe en GPU consumer de 24 GB en la variante oQ8e; la oQ4e o MLX-4bit si son viables en 24 GB.
- Opciones de despliegue: `omlx serve`, `mlx_lm.generate`, `mlx_lm.stream_generate`.
- Latencia y throughput: 120,0 tok/s de decodificacion en M5 Max 128 GB; no se reportan metricas de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-oQ8e | 30B totales / 3B activos | 1.048.576 | oMLX oQ8e (safetensors) | OpenMDW 1.1 | Mac 48-128 GB |
| Nemotron-Labs-Cascade-3-30B-A3B-oQ4e | 30B / 3B | 1.048.576 | oMLX oQ4e | OpenMDW 1.1 | Mac 24-32 GB |
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit | 30B / 3B | 1.048.576 | MLX 8-bit | OpenMDW 1.1 | Mac 48-128 GB |
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B / 3B | 1.048.576 | safetensors | OpenMDW 1.1 | GPU / nodos |

No se dispone de datos de rendimiento comparativo frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de terceros, no oficial de NVIDIA; el autor es `dsif2012` y el credito de los pesos base es de NVIDIA.
- La cuantizacion a 8 bits con precision mixta puede introducir degradacion en tareas sensibles; el autor solo verifica una prueba aritmetica simple.
- No se han publicado benchmarks estandar, por lo que el rendimiento real en coding, matemáticas o agentes no esta cuantificado en la informacion disponible.
- Los idiomas soportados no estan declarados; no se garantiza cobertura multilingue.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; no es una licencia permisiva estandar y puede imponer condiciones especificas.
- El modelo esta orientado a Apple Silicon via MLX/oMLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El contexto de 1M tokens es nominal; el rendimiento efectivo y la calidad en ventanas muy largas no estan verificados en la informacion disponible.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion de variantes: https://huggingface.co/collections/dsif2012/nemotron-labs-cascade-3-30b-a3b-omlx-oq-and-mlx-6b2612be9e589e882f435354
- Variante oQ6e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Variante oQ4e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Variante MLX-8bit: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
