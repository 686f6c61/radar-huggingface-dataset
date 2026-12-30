# BuboAI/granite4-1b-lora-en-tools-v3

## Resumen

`BuboAI/granite4-1b-lora-en-tools-v3` es un adaptador LoRA de precisión FP16 del modelo base `ibm-granite/granite-4.0-1b` de IBM, desarrollado por BuboAI. No es un modelo completo, sino un adaptador de rango 32 (`r=32`, `scale=1.0000`, `use_rslora=False`) pensado para inyectar capacidades específicas de llamada a herramientas en formato JSON-Schema de OpenAI, integración con Home Assistant (protocolo `hyb5`), citas RAG mediante marcadores `# KNOWLEDGE`, brevedad en modo voz y fluidez en inglés nativo.

El adaptador se distribuye en dos variantes de empaquetado: `adapters.safetensors` + `adapter_config.json` para `mlx-swift-lm`, y un `lora_pack` de CoreML para la Neural Engine (ANE) de Apple Silicon. También incluye una subcarpeta `lora_adapter/` compatible con PEFT de Hugging Face. El autor lo marca como `FINAL COMPLETE`, con una mejor pérdida de evaluación de 0.5444 en el paso 150 y 5/5 pruebas superadas en la evaluación posterior al entrenamiento.

Es relevante porque demuestra un flujo de trabajo emergente: adaptadores LoRA ligeros (81,3 MB, 560 tensores en 40 capas) que se pueden intercambiar en tiempo de ejecución sobre un mismo modelo base, permitiendo especializar un modelo pequeño (1B parámetros) para agentes y automatización del hogar sin duplicar el peso completo por cada especialización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador sobre transformer `ibm-granite/granite-4.0-1b`) |
| Parametros totales | No disponible (adaptador: `r=32`, 560 tensores en 40 capas, 81,3 MB en FP16) |
| Parametros activos | No disponible (no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (único formato publicado) |
| Idiomas soportados | Inglés (`en` en tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapters.safetensors`, `lora_adapter/`), CoreML (`lora_pack` para ANE) |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre el modelo base `ibm-granite/granite-4.0-1b` mediante factorización de bajo rango con `r=32`, `scale=1.0000` y sin LoRA escalado por rango (`use_rslora=False`). Se distribuye en FP16 con 560 tensores repartidos en 40 capas. El autor reporta una métrica de salud de rango SVD `HEALTHY_MULTI_SUBSPACE` con `eff_rank=20.73/32`, `top1=22.1%` y `||dW||_F=0.5532`, lo que indica que, si bien el rango efectivo es alto, la distribución de energía entre subespacios no está concentrada en un único componente dominante.

El entrenamiento se realizó sobre `BuboAI/bubo-vlm-sft-v3`, un conjunto de datos de ajuste supervisado orientado a llamadas a herramientas con JSON-Schema de OpenAI, protocolos de Home Assistant (`hyb5`), citas RAG con marcador `# KNOWLEDGE`, y un modo de voz con respuestas breves. La mejor pérdida de evaluación registrada es 0.5444 en el paso 150. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de RLHF o DPO. La evaluación posterior al entrenamiento reporta 5/5 pruebas superadas.

## Capacidades

- Llamada a herramientas y función en formato JSON-Schema de OpenAI: el adaptador está específicamente ajustado para emitir llamadas estructuradas a funciones.
- Integración con Home Assistant mediante el protocolo denominado `hyb5`.
- Citas RAG usando el marcador `# KNOWLEDGE` para inyectar y referenciar conocimiento recuperado.
- Modo voz con respuestas breves (brevity tuning).
- Fluidez en inglés (idioma declarado `en`).
- Despliegue en Apple Silicon vía `mlx-swift-lm` (`LoRAContainer`) y en CoreML ANE vía `BuboCoreMLRunner` (`lora_pack`).
- Compatibilidad con PEFT de Hugging Face mediante la subcarpeta `lora_adapter/`.
- Intercambio en tiempo de ejecución del adaptador sobre el modelo base (runtime-swappable).

## Casos de uso

- Automatización del hogar con Home Assistant: el adaptador `hyb5` permite al modelo traducir peticiones en lenguaje natural a acciones estructuradas sobre entidades de Home Assistant, algo para lo que el modelo base no está ajustado por defecto.
- Agentes de llamada a herramientas en aplicaciones iOS o macOS: desplegando sobre `mlx-swift-lm` con `LoRAContainer`, el adaptador puede cargarse en tiempo de ejecución para emitir llamadas a funciones JSON-Schema sin reentrenar.
- Asistentes de voz en Apple Silicon: el modo de brevedad de voz y el empaquetado CoreML `lora_pack` para ANE permiten hacer inferencia de baja latencia en Neural Engine en escenarios de agente de voz con respuestas concisas.
- Sistemas RAG con trazabilidad de citas: el marcador `# KNOWLEDGE` facilita inserción y detección de citas de documentos recuperados en respuestas generadas.
- Sustitución en caliente de adaptadores especializados: en una app que ya carga `granite-4.0-1b`, se puede intercambiar entre el adaptador de herramientas y otros adaptadores Bubo v3 sin duplicar los 1B de pesos.
- Prototipado de agentes multi-paso en local: al ser un adaptador de 81,3 MB sobre un modelo 1B, el despliegue completo cabe en hardware de consumo Apple Silicon, lo que permite iterar en local sobre pipelines agente-herramienta antes de pasar a producción.
- Evaluación de estrategias LoRA de bajo rango para llamadas a herramientas: los métricas de rango efectivo (`eff_rank=20.73/32`, `top1=22.1%`) sirven como referencia pública para investigar la especialización de modelos pequeños en tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de entrenamiento y evaluaciçon del adaptador: mejor pérdida de evaluación 0.5444 (paso 150), 5/5 sondas superadas en la evaluación posterior y salud de rango SVD (`eff_rank=20.73/32`, `top1=22.1%`, `||dW||_F=0.5532`).

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explícita. El adaptador en FP16 ocupa 81,3 MB; el modelo base `granite-4.0-1b` tiene 1B parámetros, por lo que se necesita además su memoria correspondiente (del orden de 2 GB en FP16 y menos con cuantizaciones de 4-8 bits, estimación no confirmada por la información proporcionada).
- GPU recomendadas: el adaptador está empaquetado para Apple Silicon (MLX y CoreML ANE). No se documentan requisitos para GPU NVIDIA.
- Cabida en GPU de consumo: no disponible; la información se centra en Apple Silicon, no en GPU dedicadas.
- Opciones de despliegue: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (ANE IOSurface) y `peft` de Hugging Face (`lora_adapter/`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BuboAI/granite4-1b-lora-en-tools-v3` | Adaptador sobre base 1B | no disponible | 5/5 sondas post-entrenamiento; eval loss 0.5444 | Apache 2.0 | HF, repo 1,4 GB |
| `ibm-granite/granite-4.0-1b` (base) | 1B | no disponible | no disponible | Apache 2.0 | HF |
| Otros adaptadores LoRA tool-calling de modelos 1B-3B | no disponible | no disponible | no disponible | varía | varía |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este adaptador con alternativas equivalentes de la misma tarea. La comparación se limita al modelo base y a otros adaptadores LoRA de tool calling, sin cifras públicas aportadas en esta información.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: requiere cargar `ibm-granite/granite-4.0-1b` como base.
- Solo se declara inglés (`en`); otros idiomas no están soportados de forma explícita.
- La longitud de contexto no está documentada; el comportamiento con conversaciones muy largas no está verificado más allá de la evaluación interna.
- El ajuste está muy orientado a JSON-Schema de OpenAI, Home Assistant `hyb5` y citas `# KNOWLEDGE`; puede degradar el comportamiento en tareas fuera de ese dominio.
- Riesgo de alucinación inherente a modelos 1B y a la generación de llamadas a funciones: conviene añadir validación de esquema en producción.
- Solo se publica FP16; no se ofrecen cuantizaciones (GGUF, 4-bit, etc.), lo que limita el despliegue fuera de Apple Silicon.
- El empaquetado final (`FINAL COMPLETE`, 5/5 sondas) no sustituye a una evaluación de benchmarks estandarizados que no se ha publicado.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base `granite-4.0-1b` deben verificarse adicionalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuboAI/granite4-1b-lora-en-tools-v3
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Dataset citado en la model card: `BuboAI/bubo-vlm-sft-v3` (no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
