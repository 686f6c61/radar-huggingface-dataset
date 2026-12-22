# ExemplumLab/granite-4.1-3b-planning-lora-v1

## Resumen

Granite 4.1 3B Planning LoRA es un adaptador LoRA de ámbito de tarea publicado por ExemplumLab sobre el modelo base `ibm-granite/granite-4.1-3b` de IBM. No es un modelo completo, sino un conjunto de pesos PEFT (`adapter_model.safetensors`, `adapter_config.json`, plantilla de chat y tokenizador) que debe cargarse sobre el modelo base fijado en la model card. El adaptador se entrenó mediante SFT con LoRA (`sft_lora`) y está orientado específicamente a tareas de planificación.

La relevancia de esta publicación es acotada pero útil para desarrolladores que ya trabajan con Granite 4.1 3B: permite añadir capacidades de planificación sin desplegar un modelo adicional, manteniendo la licencia Apache 2.0 y un huella de memoria reducida (el repo ocupa 0,1 GB). El autor reporta mediciones concretas en vLLM 0.10.2 en bf16 con contexto de 4096 tokens sobre una RTX 4500 Ada, con un footprint de adaptador de 8,17 GiB sin contar KV cache.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Granite 4.1 3B) + adaptador LoRA PEFT |
| Parametros totales | 3,0 B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (medido en la evaluacion del autor); contexto nativo del base no disponible |
| Tipos de cuantizacion | bf16 (unico reportado); no se incluyen GGUF ni MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); sin pesos fusionados |
| Metodo de entrenamiento | SFT + LoRA (`sft_lora`) |
| Modelo base | `ibm-granite/granite-4.1-3b` |
| Version | v1 |

## Arquitectura y entrenamiento

El adaptador se construye sobre `ibm-granite/granite-4.1-3b`, un transformer de 3.000 millones de parametros. La adaptacion se realizo mediante SFT con LoRA, un metodo de ajuste eficiente en parametros que congela los pesos del modelo base e inserta matrices de bajo rango entrenables. El resultado es un conjunto de pesos PEFT que se carga con `PeftModel.from_pretrained` sobre el modelo base fijado.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectonicas propias del adaptador: al ser un LoRA, la arquitectura subyacente es la del modelo base. El autor incluye un pack de evaluacion (`planning`, version `2027-01`) con 26 aciertos sobre 30 casos en estado "verified", y metricas de entrenamiento en `eval/training-metrics.json`.

## Capacidades

- Planificacion de tareas: capacidad principal y unica documentada explicitamente como objetivo del adaptador.
- Generacion de texto y razonamiento: heredadas del modelo base Granite 4.1 3B.
- Soporte de tool calling y function calling: no documentado en la model card; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; la planificacion es un componente habitual en pipelines de agentes, pero no se afirma su soporte.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think), vision o audio: no documentado en la informacion disponible.

## Casos de uso

- Planificacion de tareas en pipelines de agentes: el adaptador puede generar descomposiciones de objetivos en subtareas antes de invocar herramientas, aprovechando su entrenamiento especifico en planificacion sobre el modelo base.
- Orquestacion de flujos de trabajo en automatizacion: util para decidir el orden de llamadas a APIs o servicios en un sistema de ejecucion multi-paso, con el modelo base gestionando el lenguaje natural.
- Asistentes de gestion de proyectos: generacion de planes de trabajo, hitos y dependencias a partir de descripciones en lenguaje natural, usando el contexto de 4096 tokens medido.
- Enrutamiento de peticiones en sistemas de atencion al cliente: el adaptador puede producir un plan de accion estructurado antes de derivar la conversacion a un agente especializado.
- Generacion de planes de prueba o checklists tecnicos: para pipelines de CI/CD o revisiones de codigo donde se requiere un plan previo a la ejecucion.
- Prototipado rapido de agentes en GPU consumer: al ser un adaptador de 0,1 GB sobre un base de 3B, permite experimentar con planificacion en hardware de gama media (el autor reporta 8,17 GiB sin KV cache en RTX 4500 Ada).

## Benchmarks y rendimiento

El autor publica un unico resultado de evaluacion, correspondiente a un pack de desarrollo interno y no a benchmarks publicos estandar:

| Pack | Version | Aprobados | Total | Estado |
|---|---|---:|---:|---|
| `planning` | `2027-01` | 26 | 30 | verified |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El propio autor advierte que las puntuaciones de tarea son mediciones deterministas de un pack de desarrollo y no deben interpretarse como afirmaciones de capacidad general.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,17 GiB no-KV en vLLM 0.10.2 bf16 con contexto de 4096 tokens (pesos 6,44 GiB, activacion pico 0,93 GiB, no-torch 0,02 GiB, CUDA graph 0,78 GiB). El autor recomienda 10 GB para margen de KV cache.
- GPU recomendadas: el autor midio sobre RTX 4500 Ada. Por el tamano del base (3B en bf16), caben tambien en RTX 4090, A100 y H100 con holgura.
- GPU consumer: si, cabe en GPUs consumer con al menos 10 GB de VRAM en bf16; en cuantizaciones inferiores del base (no incluidas en este release) el requisito seria menor.
- Opciones de despliegue: vLLM (medido por el autor), PEFT + Transformers para carga directa. No se incluyen GGUF ni MLX, por lo que llama.cpp y Ollama no son aplicables sin fusionar y convertir el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos publicados para este adaptador. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ExemplumLab/granite-4.1-3b-planning-lora-v1 | 3,0 B (base) + LoRA | 4096 (medido) | Apache 2.0 | safetensors (adaptador) | Adaptador de planificacion; requiere base |
| ibm-granite/granite-4.1-3b | 3,0 B | no disponible | Apache 2.0 | safetensors | Modelo base sin adaptacion de planificacion |
| Otros adaptadores LoRA de planificacion | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas comparables en la informacion disponible |

## Limitaciones y advertencias

- Es un release solo de adaptador: no incluye pesos fusionados, GGUF ni MLX, por lo que requiere el modelo base `ibm-granite/granite-4.1-3b` y herramientas compatibles con PEFT.
- Los resultados de evaluacion (26/30 en el pack `planning`) son mediciones deterministas de un pack de desarrollo interno, no benchmarks publicos ni garantia de capacidad general.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma en la informacion disponible.
- El contexto medido es de 4096 tokens; no se especifica el contexto nativo maximo del base ni el comportamiento mas alla de esa longitud.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador debe usarse junto con el modelo base y su licencia identificada.
- El autor recomienda verificar la integridad del release con `sha256sum -c SHA256SUMS` antes de su uso.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-planning-lora-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
