# deeno13/Swift-Qwen4-35B-A3B-Hermes-LoRA-Merged

## Resumen

Swift-Qwen4-35B-A3B-Hermes-LoRA-Merged es un ajuste fino (fine-tune) del modelo MoE `ukisai/Swift-Qwen4-35B-A3B`, que a su vez deriva de `Qwen/Qwen4-35B-A3B` de la familia Qwen. Lo publica el usuario de Hugging Face deeno13 y consiste en un LoRA entrenado únicamente sobre las capas de atención y fusionado en BF16 (factor 1.0×) sobre 40 tensores, con 34 shards en safetensors. El objetivo es mejorar el comportamiento del modelo en flujos de trabajo con agentes (Hermes Agent), tool calling, planificación estructurada y un estilo de respuesta conciso, en inglés y malayo.

La relevancia del modelo radica en que es un MoE de 35B de parámetros totales con una ventana de contexto de 262 144 tokens (dato citado en la model card para la evaluación local), lo que permite razonamiento multi-paso y gestión de contexto extenso en tareas de agente. El autor reporta una tasa de acierto del 100 % (30/30) en una suite de evaluación de 30 tareas de Hermes Agent, frente al 90 % (27/30) del modelo base, y demuestra que se puede ejecutar en una GPU de consumo de 12 GB (RTX 4070 SUPER) mediante el runtime Basalt-Ada.

El modelo tiene pipeline `image-text-to-text`, está liberado bajo licencia Apache 2.0 y se ha entrenado sobre hardware A100 80 GB en Google Colab.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, según tags `qwen4_moe` |
| Parámetros totales | 35B (según el identificador del modelo; recuento no verificado) |
| Parámetros activos | 3B (según el identificador A3B; cifra no verificada en detalle) |
| Longitud de contexto | 262 144 tokens (usado en la evaluación del autor) |
| Tipos de cuantización | BF16 (pesos publicados); en evaluación: `NVFP4` para expertos + `iq4_nl` para PLE + drafter DFlash-2 |
| Idiomas soportados | Inglés y malayo (`en`, `ms`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (34 shards, con `lora_merge_receipt.json`) |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de Qwen4-35B-A3B, con 35B de parámetros totales y aproximadamente 3B activos por token (según el identificador). Sobre el modelo base `ukisai/Swift-Qwen4-35B-A3B` se aplicó un LoRA "attention-only" que afecta a 40 tensores de atención y que posteriormente se fusionó en BF16 a factor 1.0×. El entrenamiento se realizó en una única época en una A100 80 GB de Google Colab (High-RAM), con una duración de 3 169,6 s (unos 52,8 min), una pérdida final de entrenamiento de 0,3771 y una pérdida final de evaluación de 0,6214.

La innovación técnica destacable es el proceso de fusión lossless del LoRA limitado a las capas de atención, lo que preserva los pesos originales de los expertos y del resto de capas del modelo base. La model card incluye un recibo de fusión (`lora_merge_receipt.json`) que documenta el procedimiento. No se detallan en la información disponible la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y malayo, incluyendo planificación estructurada paso a paso.
- Tool calling y orquestación de herramientas con formato compatible con flujos de agentes (Hermes Agent).
- Razonamiento multi-paso y soporte para agentes con gestión de contexto largo (hasta 262 144 tokens reportados).
- Procesamiento de imagen y texto (`image-text-to-text` por tags y pipeline).
- Evaluación con "high reasoning effort" reportada por el autor, con estilo de respuesta conciso.
- Integración con runtimes externos (Basalt-Ada) para cuantización y decodificación especulativa con drafter DFlash-2.

## Casos de uso

- Agentes de planificación diaria y gestión de tareas: el modelo puede generar planes estructurados y priorizar actividades a partir de entradas de contexto extensas, gracias a su ventana de 262 144 tokens y al ajuste específico para flujos de agente.
- Atención al cliente automatizada en inglés y malayo: puede mantener conversaciones multi-turno con contexto largo y usar tool calling para consultar sistemas internos (verificación de pedidos, estado de cuentas) con respuestas concisas.
- Reescritura y tono controlado: el ajuste mejora tareas como reescritura educada de mensajes y redacción de correos; es útil para asistentes de comunicación corporativa o educación lingüística.
- Generación y resumen de notas de reunión: el modelo puede transformar transcripciones largas en resúmenes estructurados y acciones, aprovechando el contexto amplio y la planificación guiada.
- Asistentes con memoria de sesión: el modelo puede actualizar y consultar memorias dentro de una sesión de agente, útil en copilotos de producto o asistentes técnicos que mantienen estado entre turnos.
- Integración de imagen y texto: para modelos de asistencia multimodal en tareas de etiquetado, descripción de capturas o interpretación de documentos con imagen, dado el pipeline `image-text-to-text`.
- Despliegue local en estación de trabajo con GPU de consumo: el autor demuestra ejecución en una RTX 4070 SUPER con cuantización `NVFP4` e `iq4_nl`, lo que abre casos de prototipado y agentes privados en local.

## Benchmarks y rendimiento

El autor reporta una evaluación propia de 30 tareas de Hermes Agent, ejecutada en local en una RTX 4070 SUPER (12 GB) con `effort=high`, `platform=cli` y `ctx=262144`.

| Métrica | Base Swift (`GSQ-RCO IQ3_S`) | Este modelo (`NVFP4` + `iq4_nl`) |
|---|---|---|
| Tasa de acierto | 27/30 (90,0 %) | 30/30 (100,0 %) |
| Fallos | 1 | 0 |
| Regresiones | — | 0 |
| Velocidad mediana de decodificación | 221,2 tok/s | 178,8 tok/s |
| Tiempo mediano por tarea | 5,57 s | 7,02 s |
| Tiempo total de la suite | 256,3 s | 304,3 s |
| Expertos residentes en GPU | ~69 % | 49,7 % (8,4 GiB VRAM, 0 % SSD) |

Tareas mejoradas respecto al base: `d4_day_plan` (0,33 → 1,00), `d3_polite_rewrite` (0,90 → 1,00) y `d1_meeting_notes` (0,90 → 1,00). Las tareas `c3_memory_update`, `f5_live_session` y `d5_malay_message` permanecen en PASS.

No se han publicado en la información disponible resultados de benchmarks estándar independientes (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible con precisión; el repo ocupa 113,7 GB en safetensors, por lo que la inferencia en BF16 completa no cabe en GPU de consumo.
- GPU recomendadas para BF16: A100 80 GB o H100 80 GB para carga completa y contexto largo.
- Cabe en GPU de consumo con cuantización: el autor reporta ejecución en una RTX 4070 SUPER (12 GB VRAM) con `NVFP4` en expertos + `iq4_nl` en PLE y un drafter DFlash-2, con 8,4 GiB de VRAM y 0 % de descarga a SSD.
- Opciones de despliegue: Basalt-Ada (runtime usado por el autor), transformers (librería declarada); no se confirma en la información disponible soporte nativo de vLLM, llama.cpp, Ollama o TGI.
- Rendimiento reportado en RTX 4070 SUPER (12 GB): 178,8 tok/s medianos con este modelo; 221,2 tok/s con el modelo base en configuración `GSQ-RCO IQ3_S`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Hermes-LoRA-Merged | 35B totales / ~3B activos (ID) | 262 144 tokens | 30/30 en suite Hermes Agent | Apache 2.0 | Hugging Face (deeno13) |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales (ID) | no disponible en la info | 27/30 en la misma suite | no disponible | Hugging Face (ukisai) |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos (ID) | no disponible en la info | no disponible | no disponible | Hugging Face (Qwen) |

No se dispone de información suficiente para comparar con otros modelos de la misma categoría fuera de la cadena de derivación.

## Limitaciones y advertencias

- El ajuste LoRA se aplicó únicamente sobre las capas de atención (40 tensores); las mejoras observadas pueden ser específicas de las tareas de Hermes Agent evaluadas por el autor y no generalizarse a otros dominios.
- Los datos de benchmarks son una evaluación propia del autor (30 tareas, no un benchmark público), por lo que están sesgados hacia las tareas seleccionadas.
- Idiomas soportados limitados a inglés y malayo (`en`, `ms`); no hay datos sobre rendimiento en español u otros idiomas.
- La licencia del modelo es Apache 2.0, pero la model card pide respetar además las licencias de `Qwen/Qwen4-35B-A3B` y `ukisai/Swift-Qwen4-35B-A3B`; conviene verificar esos términos antes de uso comercial.
- El recuento de parámetros y el tamaño no están verificados (el propio aviso de HF indica que el alcance del recuento es no verificado); no debe inferirse VRAM a partir del tamaño del repo.
- El despliegue en 12 GB depende de cuantizaciones específicas (`NVFP4`, `iq4_nl`) y de un runtime concreto (Basalt-Ada) y un drafter DFlash-2; la reproducibilidad en otros entornos no está garantizada.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan mitigaciones ni evaluaciones de seguridad en la información disponible.
- No se publican detalles sobre el dataset de entrenamiento, lo que impide evaluar sesgos heredados ni cobertura temática.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deeno13/Swift-Qwen4-35B-A3B-Hermes-LoRA-Merged
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermes Agent (NousResearch): https://github.com/NousResearch/hermes-agent
- Basalt-Ada: https://github.com/basalt-ada
- Recibo de fusión LoRA (incluido en el repo): `lora_merge_receipt.json`
