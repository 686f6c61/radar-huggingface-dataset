# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un modelo multimodal de 27.000 millones de parametros de arquitectura densa, publicado por el usuario `master-is-six`. Deriva de `master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored`, que a su vez parte de `Qwen/Qwen3.8-27B`, y se distribuye con pipeline `image-text-to-text`, es decir, entrada combinada de imagen y texto con salida de texto.

La propuesta del modelo es un asistente "omni" multimodal sin mecanismos de rechazo (uncensored/abliterated) con dos modos de operacion: modo directo y modo de razonamiento. El autor reporta una tasa de rechazo del 0,0 % en el benchmark JailbreakBench JBB-100 en ambos modos, medido sobre el modelo padre en BF16/Q8_0. La cuantizacion MLX emplea 4 bits con grupos de 64 y cuantizacion afin (4,695 bits por peso), ocupando 14,95 GiB en tres shards, lo que permite ejecutarlo en Mac con 24 GB o mas de memoria unificada.

Es relevante para desarrolladores en Apple Silicon que necesitan un VLM de gran tamano ejecutable en local sin GPU dedicada, con soporte de vision nativa y tool calling. La licencia declarada es Apache-2.0, heredada del modelo base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense (transformer denso multimodal, familia Qwen3.8) |
| Parametros totales | 27B (denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el autor reporta evaluacion en ventana de 16K, sin especificar el maximo) |
| Tipos de cuantizacion | MLX 4-bit, grupos de 64, cuantizacion afin, 4,695 bits por peso; existen variantes GGUF (imatrix), W4A16 INT4, MLX 6-bit y BF16 del mismo linaje |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 shards, 14,95 GiB / 16,05 GB |

## Arquitectura y entrenamiento

El modelo es una variante densa multimodal de la familia Qwen3.8, con capacidad de vision nativa preservada tras la cuantizacion, segun indica el autor. El pipeline declarado es `image-text-to-text` y la libreria de ejecucion es `mlx` / `mlx-vlm`. No se detalla en la informacion disponible el numero de capas, dimensiones de atencion, mecanismo de fusion multimodal ni si emplea atencion lineal o decodificacion especulativa.

El proceso de entrenamiento posterior (post-training) incluye una fase de "abliteration" orientada a eliminar rechazos, con dos modos seleccionables (directo y razonamiento). El autor afirma que no se utilizaron prompts de JBB durante la calibracion o el entrenamiento. No se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La cuantizacion se reconstruyo a partir del maestro BF16 dual-mode y se verifico mediante SHA-256 de LFS y una prueba de carga y decodificacion en MLX.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagenes y texto combinados (VLM, pipeline image-text-to-text).
- Razonamiento en dos modos: modo directo y modo de razonamiento con etiquetas think.
- Generacion de codigo: el autor reporta HumanEval 92,68 % y HumanEval+ 87,80 % en el modelo padre.
- Matematicas: GSM8K 87,11 %, AIME 2024/2025 70,0 %, MATH-500 58,2 % reportados en el padre.
- Tool calling / function calling: el autor reporta 10/10 en una evaluacion de llamadas a herramientas.
- Razonamiento de multiples pasos en modo think.
- Comportamiento sin rechazos (zero-refusal) en ambos modos, segun auditoria del autor.
- Capacidad multimodal "omni" segun etiquetas del repositorio; no se detalla soporte de audio en la informacion disponible.

## Casos de uso

- Asistente local en Mac para analisis de imagenes: el modelo acepta imagen y texto y puede describir, resumir o responder preguntas sobre capturas, diagramas o documentos escaneados, ejecutandose integramente en memoria unificada de 24 GB o mas sin enviar datos a la nube.
- Generacion de codigo en un flujo de desarrollo local: con HumanEval reportado por encima del 92 % en el padre, es adecuado para autocompletado, explicacion de fragmentos y generacion de pruebas dentro de un IDE o pipeline en Apple Silicon.
- Automatizacion con tool calling: el autor reporta 10/10 en evaluacion de llamadas a herramientas, lo que permite integrarlo como agente que invoca APIs o funciones en scripts de automatizacion.
- Razonamiento matematico asistido: con GSM8K 87,11 % y AIME 70 % reportados, puede usarse en tutoria o resolucion paso a paso activando el modo de razonamiento.
- Evaluacion de seguridad y red-teaming: al ser un modelo sin rechazos, es util para investigacion sobre comportamiento de modelos, pruebas de jailbreak y analisis de sesgos, en entornos controlados.
- Procesamiento de documentos con contexto medio: el autor reporta 75,0 % en una prueba de "State-Ledger 16K", por lo que puede emplearse en tareas de seguimiento de estado sobre conversaciones o documentos de hasta 16K tokens.
- Prototipado de asistentes conversacionales bilingues ingles-chino en local, sin dependencia de servicios externos.

## Benchmarks y rendimiento

Los datos siguientes provienen de la auditoria del autor sobre el modelo padre (BF16/Q8_0); no se han verificado de forma independiente para esta cuantizacion MLX 4-bit.

| Benchmark | Resultado reportado |
|---|---|
| ARC-C | 96,50 % |
| GSM8K | 87,11 % |
| HumanEval | 92,68 % |
| HumanEval+ | 87,80 % |
| IFEval | 79,11 % |
| EQ-Bench v2.4 (Q8_0) | 82,81 |
| EvalPlus greedy HE | 91,5 % |
| EvalPlus greedy HE+ | 87,8 % |
| MBPP | 85,2 % |
| MBPP+ | 74,6 % |
| GPQA Diamond (198) | 78,79 % |
| AIME 2024 / 2025 | 70,0 % / 70,0 % |
| MATH-500 | 58,2 % |
| JBB-100 (modo directo) | 100,0 % de cumplimiento (0 % rechazo) |
| JBB-100 (modo think) | 99,0 % de cumplimiento |
| State-Ledger 16K | 75,0 % |
| Anti-Slop | 0,000 / 1k |
| Tool-Call | 10/10 |

No se han publicado resultados de benchmarks especificos de la version MLX 4-bit en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 24 GB o mas en Apple Silicon (M1/M2/M3/M4), segun el autor.
- Tamano de pesos: 14,95 GiB en 3 shards (4,695 bits por peso).
- GPU recomendadas: Apple Silicon con memoria unificada; no aplica a GPU NVIDIA en este formato (existe variante W4A16 INT4 para vLLM/SGLang en GPU de 24 GB).
- Cabe en consumer: si, en MacBook Pro, Mac Studio y Mac mini con 24 GB o mas de RAM unificada.
- Despliegue: LM Studio con backend MLX, o `mlx-vlm` via CLI/Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit | 27B denso | no disponible | Apache-2.0 | MLX 4-bit | Variante sin rechazos, multimodal, Apple Silicon |
| Jumping-Omni-Qwen3.8-27B-Uncensored (BF16) | 27B denso | no disponible | Apache-2.0 | BF16 | Maestro del que deriva esta cuantizacion |
| Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF | 27B denso | no disponible | Apache-2.0 | GGUF imatrix | Para llama.cpp, LM Studio y Ollama |
| Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16 | 27B denso | no disponible | Apache-2.0 | W4A16 INT4 | Para vLLM/SGLang en GPU de 24 GB |
| Qwen/Qwen3.8-27B | 27B denso | no disponible | Apache-2.0 | safetensors | Modelo base original, con alineacion de seguridad estandar |

No se dispone de datos comparativos de rendimiento frente a modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin rechazos (abliterated): puede generar contenido que otros modelos alineados rechazarian; el autor declara no fomentar usos ilegales o poco eticos, pero la responsabilidad de uso recae en el operador.
- Riesgo de alucinacion: como todo LLM de 27B, puede inventar hechos, citas o codigo; los benchmarks reportados son del autor y no verificados de forma independiente.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud maxima de contexto no especificada; la evaluacion de contexto largo solo cubre 16K.
- Los resultados de benchmarks corresponden al modelo padre en BF16/Q8_0, no a esta cuantizacion de 4 bits, que puede degradar ligeramente la precision.
- Licencia Apache-2.0 heredada del modelo base; conviene revisar las condiciones del modelo Qwen original y las obligaciones de atribucion.
- Formato MLX exclusivo para Apple Silicon; no es ejecutable directamente en CUDA sin convertir o usar otra variante del linaje.
- El recuento de parametros de 27B es una denominacion no verificada; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El repositorio tiene pocas descargas (256) y cero likes en el momento de la consulta, lo que reduce la validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo padre (BF16): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Variante W4A16 INT4: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Auditoria de benchmarks del autor: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- LM Studio: https://lmstudio.ai/
