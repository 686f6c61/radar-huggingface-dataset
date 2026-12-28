# jashwanth69/Qwen2.5-1.5B-toolcall-sft-lora

## Resumen

Qwen2.5-1.5B-toolcall-sft-lora es un adaptador LoRA publicado por Maddala Jashwanth (usuario `jashwanth69`) sobre el modelo base Qwen/Qwen2.5-1.5B, no sobre la variante instruct. Su objetivo es enseñar al modelo a emitir llamadas a herramientas y funciones en formato ChatML estructurado, usando las etiquetas `tools` y `tool_call` que el autor documenta en la model card.

El entrenamiento se realizó con Unsloth QLoRA y SFT con enmascarado de pérdida únicamente sobre las respuestas, en una única GPU RTX 4060 Laptop con 8 GB de VRAM. El adaptador ocupa 1,0 GB en el repositorio y se distribuye en formato safetensors compatible con PEFT, lo que permite cargarlo sobre el modelo base y fusionarlo con `merge_and_unload()`.

Su relevancia práctica está en que demuestra que un modelo de 1.500 millones de parámetros puede alcanzar un formato válido del 99 % y un acierto de nombre de herramienta del 95,6 % en un conjunto de evaluación de 200 prompts, con solo 8 GB de VRAM de entrenamiento. Es un caso útil para quienes necesitan function calling en entornos con recursos muy limitados, aunque el autor no ha publicado detalles del conjunto de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA; no es MoE |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA suma un numero no disponible de parametros (r=16, alpha=32) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4A16 INT4 implementada con kernels Triton propios (transformer y opcionalmente `lm_head`); el adaptador se evalua en bf16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-1.5B, un transformer decoder-only denso con atención estándar. El adaptador usa rango 16, `lora_alpha=32`, `lora_dropout=0.0` y `bias="none"`, aplicado a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, además de `embed_tokens` entrenable. La pérdida se enmascara para computarse solo sobre las respuestas en formato ChatML de `tool_call`, de modo que el modelo aprende la estructura de la llamada y no la reproducción del prompt.

El entrenamiento se hizo con Unsloth QLoRA SFT en una RTX 4060 Laptop de 8 GB. El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable no está en el entrenamiento sino en la inferencia: el repositorio de GitHub asociado incluye kernels Triton propios (RMSNorm, RoPE, SwiGLU, QKV/Gate-Up fusionados y GEMV W4A16 INT4) y un decoder con CUDA Graph y máscara cero, que reducen el tiempo entre tokens de 16,81 ms a 4,95 ms y multiplican por 3,40 la velocidad de decodificación frente a la línea base en bf16 con SDPA.

## Capacidades

- Generación de texto en inglés con formato conversacional ChatML.
- Llamada a herramientas y funciones estructurada mediante las etiquetas `tools` y `tool_call`.
- Capacidad de abstención: el modelo puede no emitir llamada cuando el prompt no requiere herramienta (abstención del 100 % en el conjunto de evaluación).
- Razonamiento de un solo paso orientado a selección de herramienta y construcción de argumentos; no hay evidencia publicada de razonamiento multi-paso ni de modo de pensamiento.
- Sin capacidades de visión, audio ni multimodalidad.
- Multilingüismo limitado al inglés según la model card; no se reportan evaluaciones en otros idiomas.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el modelo selecciona la función adecuada entre un conjunto declarado en el prompt, con un 95,63 % de acierto de nombre de herramienta en la evaluación del autor, lo que lo hace apto para asistentes de bajo coste.
- Ejecución en portátiles y equipos de gama media: con la cuantización W4A16 del autor el pico de VRAM baja a 1296 MB, de modo que cabe en GPUs consumer de 4 GB o más y permite prototipado local sin servidor.
- Extracción de parámetros estructurados: a partir de una consulta en lenguaje natural genera los argumentos JSON de la función, con un F1 de argumentos del 88,22 % en bf16, útil para pipelines de automatización de formularios o consultas a APIs internas.
- Agentes de un solo paso en flujos de automatización: integrado en un orquestador que recibe la llamada, ejecuta la herramienta y devuelve el resultado, sirve para tareas acotadas como consultas meteorológicas, búsqueda de datos o creación de registros.
- Base para investigación en function calling de bajo presupuesto: el repositorio incluye kernels Triton y benchmarks reproducibles en una RTX 4060 Laptop, lo que facilita experimentar con cuantización y grafos CUDA sin infraestructura de centro de datos.
- Filtrado y clasificación de intenciones previa a la llamada: la tasa de abstención del 100 % en los 17 prompts de abstención permite usar el modelo como primera etapa que decide si merece la pena invocar una herramienta.
- Evaluación comparativa de técnicas de cuantización: las tablas de precisión y latencia del autor (bf16 frente a W4A16 con y sin `lm_head`) sirven como referencia para medir el coste de cuantizar un modelo de 1,5 B en producción.

## Benchmarks y rendimiento

Evaluación sobre 200 prompts reservados (183 de llamada a herramienta y 17 de abstención), según la model card:

| Modelo / motor | Formato valido | Esquema valido | Acierto nombre herramienta | F1 de argumentos | Exact Match (herramientas) | Abtencion | EM global |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Qwen/Qwen2.5-1.5B` (base) | 0,0850 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 1,0000 | 0,0850 |
| Este adaptador (bf16) | 0,9900 | 0,9290 | 0,9563 | 0,8822 | 0,7650 | 1,0000 | 0,7850 |
| + fusiones Triton + CUDA Graph con mascara cero (bf16) | 0,9900 | 0,9071 | 0,9508 | 0,8846 | 0,7650 | 1,0000 | 0,7850 |
| + Triton W4A16 (solo transformer) + CUDA Graph | 0,9900 | 0,9016 | 0,9508 | 0,8626 | 0,7432 | 1,0000 | 0,7650 |
| + Triton W4A16 (incluido `lm_head`) + CUDA Graph | 0,9850 | 0,8852 | 0,9399 | 0,8553 | 0,7432 | 1,0000 | 0,7650 |

Rendimiento en RTX 4060 Laptop, batch 1, 64 tokens de salida:

| Configuracion | TTFT (ms) | ITL (ms) | E2E (ms) | Decodificacion (tok/s) | Aceleracion | VRAM pico |
|---|---:|---:|---:|---:|---:|---:|
| bf16 + SDPA sin optimizar (base) | 73,15 | 16,81 | 1132,33 | 59,5 | 1,00x | 3119 MB |
| Fusiones Triton + CUDA Graph con mascara cero (bf16) | 48,27 | 13,31 | 886,56 | 75,2 | 1,26x | 3088 MB |
| Triton W4A16 (solo transformer) + CUDA Graph | 67,29 | 6,33 | 466,09 | 158,0 | 2,66x | 1296 MB |
| Triton W4A16 (incluido `lm_head`) + CUDA Graph | 66,08 | 4,95 | 377,85 | 202,2 | 3,40x | 1392 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM en bf16: 3119 MB de pico medidos en una RTX 4060 Laptop con batch 1, lo que corresponde a algo menos de 4 GB.
- VRAM con W4A16 del autor: 1296 MB (solo transformer) y 1392 MB (incluido `lm_head`).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM funciona en bf16; con la cuantización W4A16 cabe en 2 GB. Los benchmarks del autor se han ejecutado en una RTX 4060 Laptop de 8 GB. La implementación de cuantización usa kernels Triton y CUDA Graph, por lo que requiere CUDA y una GPU NVIDIA compatible; no se documenta soporte para ROCm o Apple Silicon.
- Despliegue: se carga con `transformers` y `peft` y se puede fusionar con `merge_and_unload()`. La model card no documenta recetas de despliegue en vLLM, TGI, llama.cpp u Ollama, y el adaptador no se distribuye en formato GGUF.
- Latencia y throughput: entre 59,5 y 202,2 tokens por segundo según configuración en una RTX 4060 Laptop; TTFT de 48,27 ms en bf16 optimizado y de 66,08 ms con W4A16 incluyendo `lm_head`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-toolcall-sft-lora | 1,5 B (base) + LoRA | No disponible | Function calling por SFT sobre modelo base | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-1.5B (base) | 1,5 B | No disponible | Modelo generalista sin ajuste de herramientas | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | No disponible | Instructivo generalista con soporte nativo de herramientas | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2 B | No disponible | Instructivo generalista con soporte de herramientas | Licencia comunitaria de Meta | Hugging Face |

En la evaluacion del autor, el modelo base sin adaptar obtiene un Exact Match global de 0,0850 y un 0,0000 en esquema y nombre de herramienta, mientras que el adaptador alcanza 0,7850 y 0,9563 respectivamente. Los datos de los modelos alternativos no figuran en la informacion disponible.

## Limitaciones y advertencias

- El adaptador se entrena sobre el modelo base, no sobre la variante instruct, por lo que el comportamiento conversacional general depende por completo del backbone; no debe esperarse calidad de chat genérica comparable a Qwen2.5-1.5B-Instruct.
- Solo ingles: no hay evaluación ni declaracion de soporte para castellano u otros idiomas.
- No se documenta el dataset de entrenamiento, su tamaño ni su composición, por lo que el riesgo de sobreajuste a los tipos de herramientas usados es desconocido.
- El modelo puede emitir nombres de herramienta o argumentos inventados si el prompt describe herramientas ambiguas; el 76,50 % de Exact Match en llamadas completas indica que en torno a una de cada cuatro llamadas no reproduce exactamente la referencia esperada.
- La cuantización W4A16 reduce ligeramente el esquema válido (de 0,9290 a 0,8852) y el Exact Match (de 0,7650 a 0,7432); debe medirse en el dominio de destino antes de usarla en producción.
- Las implementaciones optimizadas dependen de kernels Triton y CUDA Graph específicos del repositorio del autor; sin ellos la velocidad cae a 59,5 tokens por segundo.
- El repo tiene 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente.
- La licencia del adaptador es Apache 2.0, pero conviene confirmar las condiciones del modelo base Qwen2.5 antes de redistribuir pesos fusionados en productos comerciales.
- La longitud de contexto es no disponible en la informacion proporcionada; no debe asumirse que mantiene el contexto nativo de Qwen2.5 sin verificarlo.

## Enlaces

- Hugging Face: https://huggingface.co/jashwanth69/Qwen2.5-1.5B-toolcall-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Repositorio con kernels Triton y benchmarks: https://github.com/jassu-dev/qwen2.5-toolcall-triton
