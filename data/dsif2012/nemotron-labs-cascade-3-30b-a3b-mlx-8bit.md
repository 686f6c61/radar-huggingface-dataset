# dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX, `mlx-lm` con cuantizacion afin y `group_size=64`) del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B. El modelo base es una arquitectura hibrida `nemotron_h` que combina Mamba-2, capas de atencion y mezcla de expertos (MoE), con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo 30B-A3B).

El modelo base ha sido entrenado en post-entrenamiento para flujos de trabajo de programacion agentica, uso de terminal y ciberseguridad, e incluye un modo de razonamiento con etiquetas think y soporte de tool calling en formato `qwen3_coder`. La variante MLX-8bit ocupa 31,27 GiB en disco con un pico de 31,38 GB de RAM activa, y esta pensada para ejecutarse en Mac con 48, 64 o 128 GB de memoria unificada.

Su relevancia practica radica en que permite ejecutar un modelo de 30B con contexto de hasta 1.048.576 tokens en hardware de consumo Apple Silicon, con una velocidad medida de 119,6 tokens por segundo en un Mac Studio M5 Max (128 GB). Esta ficha documenta exclusivamente la variante cuantizada; los datos de arquitectura y entrenamiento provienen de la informacion publicada por el autor de la cuantizacion sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida `nemotron_h`: Mamba-2 + MoE + atencion (52 capas; 6 capas de atencion, 2 KV heads) |
| Parametros totales | 30B (segun nomenclatura 30B-A3B del modelo base) |
| Parametros activos | 3B (segun nomenclatura 30B-A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | MLX 8-bit afin (`mlx-lm`, group_size=64); variantes hermanas en oQ8e, oQ6e, oQ4e y MLX-4bit |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement version 1.1 (campo `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | MLX safetensors (libreria `mlx`); tamano del repo 33,6 GB; 31,27 GiB en disco |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `nemotron_h`, una combinacion hibrida de capas Mamba-2 (modelos de espacio de estados), capas de mezcla de expertos y un numero reducido de capas de atencion (6 de 52 capas, con 2 KV heads). Esta configuracion reduce drasticamente la huella del cache KV, lo que explica que se pueda sostener una ventana de 1.048.576 tokens sin un consumo de memoria desproporcionado. El componente MoE mantiene 30.000 millones de parametros totales pero activa alrededor de 3.000 millones por token, lo que reduce el coste computacional por token en inferencia.

El post-entrenamiento del modelo base, segun la informacion disponible, esta orientado a programacion agentica, uso de terminal y ciberseguridad. No se han publicado en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni el detalle de las fases de alineamiento (RLHF/DPO). La cuantizacion MLX-8bit aplica cuantizacion afin estandar de `mlx-lm` con `group_size=64` sobre los pesos del modelo base, sin cambios en la arquitectura.

## Capacidades

- Generacion de texto conversacional y de proposito general (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento extendido mediante modo de pensamiento con etiquetas think (`enable_thinking=True`).
- Programacion agentica y uso de terminal (tags `agentic-coding`).
- Soporte de tool calling en formato `qwen3_coder`.
- Flujos de ciberseguridad segun el post-entrenamiento declarado del modelo base.
- Razonamiento aritmetico verificado en la model card (prueba `37 * 43 + 19 = 1610` superada).
- Contexto largo de hasta 1.048.576 tokens, adecuado para repositorios y documentos extensos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de programacion agentica en local: el modelo puede ejecutar bucles multi-paso con tool calling en formato `qwen3_coder`, integrarse en un flujo de edicion de codigo y terminal, y aprovechar el modo de razonamiento con etiquetas think para tareas de depuracion complejas, todo sin salir de un Mac con 48 GB o mas de memoria unificada.
- Analisis de repositorios completos: gracias a la ventana de 1.048.576 tokens y a las 6 capas de atencion con 2 KV heads, es viable cargar arboles de codigo extensos y hacer preguntas sobre ellos con un cache KV reducido.
- Automatizacion de tareas de ciberseguridad: el post-entrenamiento declarado del modelo base cubre flujos de seguridad; se puede usar para triaje de alertas, analisis de logs y generacion de scripts de reconocimiento en entornos controlados.
- Agente de operaciones de terminal: con soporte de tool calling y razonamiento multi-paso, el modelo puede orquestar comandos de shell y validar resultados intermedios en pipelines de automatizacion.
- Prototipado de agentes en Apple Silicon: la variante MLX-8bit permite desarrollar y depurar agentes localmente en un Mac Studio o MacBook Pro de gama alta antes de desplegar en infraestructura con GPU, manteniendo coherencia de comportamiento con el modelo base.
- Generacion de codigo asistida en IDE con LM Studio o `mlx-lm`: al ser un formato MLX estandar, se integra directamente en LM Studio MLX, `mlx-lm` y `vllm-mlx` para autocompletado y refactorizacion en local.
- Evaluacion de modelos de razonamiento: el modo think permite comparar trazas de razonamiento en tareas matematicas y logicas sin coste de API, usando la velocidad medida de 119,6 tok/s en M5 Max.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de ejecucion de la cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano en disco | 31,27 GiB |
| RAM activa | 31,26 GB |
| Pico de RAM | 31,38 GB |
| Carga en frio (Mac Studio M5 Max, 128 GB) | 2,33 s |
| Velocidad de decodificacion (`mlx_lm.stream_generate`) | 119,6 tok/s |
| Prueba aritmetica (`37 * 43 + 19 = 1610`) | PASS |

Comparativa de variantes de la misma familia (datos del autor):

| Variante | Tamano en disco | RAM activa | Decodificacion en M5 Max | Mac objetivo |
|---|---:|---:|---:|---|
| oQ8e | 31,27 GiB | 31,26 GB | 120,0 tok/s | 48 / 64 / 128 GB |
| oQ6e | 24,43 GiB | 24,42 GB | 128,1 tok/s | 36 / 48 / 64 GB |
| oQ4e | 17,59 GiB | 17,58 GB | 140,1 tok/s | 24 / 32 GB |
| MLX-8bit (este repo) | 31,27 GiB | 31,26 GB | 119,6 tok/s | 48 / 64 / 128 GB |
| MLX-4bit | 16,57 GiB | 16,56 GB | 183,6 tok/s | 24 / 32 GB |

## Requisitos de hardware

- RAM activa estimada para MLX-8bit: 31,26 GB, con pico de 31,38 GB; se recomienda un Mac con 48 GB de memoria unificada como minimo.
- Mac objetivo declarados: 48, 64 y 128 GB (Mac Studio M5 Max verificado).
- No cabe en GPUs de consumo con 24 GB o menos en esta cuantizacion; para esos equipos existen las variantes MLX-4bit (16,57 GiB) y oQ4e (17,59 GiB).
- Opciones de despliegue: `mlx-lm`, LM Studio MLX, `vllm-mlx` y oMLX. No esta pensado para vLLM estandar ni llama.cpp, al ser un formato MLX.
- Latencia y throughput: carga en frio de 2,33 s y 119,6 tok/s de decodificacion medidos en Mac Studio M5 Max (128 GB).
- No se dispone de datos de VRAM para GPUs NVIDIA (A100, H100, RTX 4090) en la informacion proporcionada; para esos entornos habria que usar el modelo base en formato safetensors estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / objetivo | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit | 30B totales, 3B activos | 1.048.576 | MLX 8-bit, Apple Silicon | OpenMDW 1.1 | Hugging Face (este repo) |
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B totales, 3B activos | 1.048.576 | Safetensors, GPU | OpenMDW 1.1 | Hugging Face (nvidia) |
| Nemotron-Labs-Cascade-3-30B-A3B-oQ4e | 30B totales, 3B activos | 1.048.576 | oMLX oQ4e, Apple Silicon | OpenMDW 1.1 | Hugging Face (dsif2012) |
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit | 30B totales, 3B activos | 1.048.576 | MLX 4-bit, Apple Silicon | OpenMDW 1.1 | Hugging Face (dsif2012) |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo frente a modelos de otras familias (por ejemplo, otros MoE de 30B), por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- La cuantizacion en 8 bits introduce perdida de precision frente al modelo base; no se han publicado evaluaciones de degradacion en benchmarks para esta variante.
- No hay datos publicados sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del ingles.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, requiere validacion en produccion.
- La licencia OpenMDW 1.1 es una licencia propia con condiciones especificas; es necesario revisar el texto completo antes de uso comercial.
- El modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no es directamente desplegable en vLLM estandar, TGI ni llama.cpp.
- Requiere al menos 48 GB de memoria unificada en la variante 8-bit; en equipos de 24 o 32 GB hay que usar las variantes de 4 bits.
- El contexto maximo de 1.048.576 tokens es el del modelo base; no se ha verificado en la model card de esta cuantizacion el comportamiento real a esa longitud.
- La model card indica que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo base esta orientado a ciberseguridad y uso de terminal; conviene restringir sus permisos de ejecucion en entornos de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion completa de variantes MLX y oMLX: https://huggingface.co/collections/dsif2012/nemotron-labs-cascade-3-30b-a3b-omlx-oq-and-mlx-6b2612be9e589e882f435354
- Variante oQ8e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Variante oQ6e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Variante oQ4e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Variante MLX-4bit: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
