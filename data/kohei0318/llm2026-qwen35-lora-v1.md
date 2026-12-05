# Kohei0318/llm2026-qwen35-lora-v1

## Resumen

Kohei0318/llm2026-qwen35-lora-v1 es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B-Base, publicado por el usuario Kohei0318 en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text (entrada de imagen y texto, salida de texto) construido sobre la arquitectura Qwen3.5 de 0,8 mil millones de parametros, que combina capas de atencion lineal (Gated DeltaNet) con atencion clasica con compuerta (Gated Attention) en un esquema hibrido de 24 capas. El repositorio contiene los pesos fusionados en formato safetensors con un total de 873.438.784 parametros y un tamano de 1,8 GB.

El modelo hereda las capacidades del Qwen3.5-0.8B original: ventana de contexto nativa de 262.144 tokens, soporte para 201 idiomas y dialectos, y un entrenamiento de fusion temprana multimodal que integra tokens de vision y texto en el mismo espacio de representacion. El ajuste LoRA aplicado por Kohei0318 no viene documentado con detalle en la model card, que reproduce integramente la documentacion del modelo base de Qwen sin anadir informacion sobre el dataset, el proposito o los hiperparametros del fine-tuning.

La relevancia de esta ficha radica en que ejemplifica el ecosistema de adaptaciones comunitarias sobre modelos fundacionales pequenos y multimodales: un modelo de 0,8B con contexto de 256K y licencia Apache 2.0 resulta atractivo para prototipado y despliegue en hardware modesto, aunque la ausencia de documentacion especifica del LoRA limita su evaluacion rigurosa. Con solo 7 descargas y 0 likes en el momento de la consulta, se trata de una publicacion reciente (17 de noviembre de 2026) y de escasa traccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con encoder de vision: Gated DeltaNet (atencion lineal) + Gated Attention, layout 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 873.438.784 (segun safetensors); 0,8B nominales |
| Parametros activos | no disponible (no se especifica que sea MoE en la configuracion de 0,8B; la model card menciona MoE disperso como rasgo de la familia, sin detallar para esta variante) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | 201 idiomas y dialectos (heredado del modelo base Qwen3.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Otros datos tecnicos del modelo base: dimension oculta 1024, embedding de tokens 248.320 (con padding), 24 capas, FFN con dimension intermedia 3584, Gated DeltaNet con 16 cabezas lineales para V y 16 para QK con dimension de cabeza 128, Gated Attention con 8 cabezas Q y 2 KV con dimension de cabeza 256 y RoPE de 64 dimensiones, salida LM atada al embedding, y entrenamiento con MTP (multi-token prediction) multi-paso.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido con encoder de vision. El bloque se repite seis veces con la estructura 3 × (Gated DeltaNet → FFN) seguida de 1 × (Gated Attention → FFN), lo que da 24 capas en total. La Gated DeltaNet es un mecanismo de atencion lineal con estado recurrente que reduce el coste computacional en secuencias largas, mientras que la Gated Attention clasica con 8 cabezas Q y 2 KV aporta capacidad de recuperacion exacta. El modelo incorpora un encoder de vision y fue entrenado con fusion temprana sobre tokens multimodales, alcanzando paridad con Qwen3 y superando a los Qwen3-VL en razonamiento, codigo, agentes y comprension visual segun la model card.

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento, con RL escalado en entornos multi-agente y una infraestructura asincrona de RL. El ajuste LoRA concreto de Kohei0318 no documenta numero de tokens, composicion del dataset, ni si hubo RLHF o DPO adicional; la model card del repositorio es una copia de la del modelo base Qwen3.5-0.8B sin seccion especifica del fine-tuning. La innovacion destacable es la combinacion de atencion lineal con atencion completa en un mismo bloque, junto con MTP multi-paso, que permite decodificacion especulativa y mayor throughput.

## Capacidades

- Generacion de texto y razonamiento en modo no-thinking (la model card reporta resultados en modo Non-Thinking Mode; el modo thinking no se detalla para esta variante).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con encoder de vision integrado.
- Razonamiento, codigo, agentes y comprension visual, segun los benchmarks del modelo base.
- Soporte multilingue amplio: 201 idiomas y dialectos.
- Capacidad de tool calling y function calling heredada del modelo base (la model card menciona agentes y entornos multi-agente en el entrenamiento RL).
- Razonamiento multi-paso y uso en scaffolds de agentes.
- Contexto largo de hasta 262.144 tokens para documentos extensos o conversaciones prolongadas.
- Entrenamiento con multi-token prediction (MTP), que habilita decodificacion especulativa.

## Casos de uso

- Prototipado de asistentes multimodales: el modelo acepta imagen y texto y cabe en 1,8 GB de pesos, por lo que sirve para validar rapidamente flujos de pregunta-respuesta sobre capturas, diagramas o documentos escaneados antes de invertir en modelos mayores.
- Fine-tuning especifico de tarea: al ser un modelo de 0,8B con licencia Apache 2.0, es adecuado como punto de partida para adaptaciones LoRA sobre dominios concretos (soporte, legal, salud) con coste de entrenamiento bajo.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada, sin trocear el contexto.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad multilingue (201 idiomas) para desplegar un bot de primera linea en mercados diversos.
- Analisis de imagenes en pipelines de investigacion: clasificacion o descripcion de imagenes combinada con texto en experimentos academicos donde el coste de inferencia es critico.
- Despliegue en el borde o en hardware de consumo: con 0,8B de parametros y cuantizacion a 4 bits (si se generan pesos GGUF, no publicados en el repo), podria ejecutarse en GPUs de gama media o incluso en CPU para tareas de baja latencia.
- Generacion de codigo asistida en entornos con restricciones de recursos: el modelo base reporta capacidades de codigo y agentes, y su tamano permite integrarlo en herramientas de desarrollo locales.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3.5-0.8B en modo Non-Thinking, segun la model card (no se han publicado benchmarks especificos del ajuste LoRA):

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado resultados de benchmarks del ajuste LoRA concreto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 1,8 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion 4 bits (si se generan pesos GGUF), en torno a 0,5-0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: transformers (formato nativo del repo), vLLM, SGLang y KTransformers segun la model card del base; llama.cpp u Ollama requeririan conversion a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Kohei0318/llm2026-qwen35-lora-v1 | 0,8B | 262.144 | Apache 2.0 | Si (image-text-to-text) | Hugging Face, 7 descargas |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | 262.144 | Apache 2.0 | Si | Hugging Face (modelo base) |
| Qwen3-1.7B | 1,7B | no disponible en la informacion | Apache 2.0 | No | Hugging Face |
| Qwen3.5-2B | 2B | no disponible en la informacion | Apache 2.0 | Si | Hugging Face |

El ajuste LoRA no aporta diferencias de arquitectura ni de contexto respecto al base; la comparativa relevante es frente a Qwen3.5-0.8B-Base (identico salvo pesos ajustados) y frente a variantes de mayor tamano de la misma familia, que obtienen mejores resultados en MMLU-Pro (55,3 para 2B frente a 29,7 para 0,8B) a costa de mayor coste de inferencia.

## Limitaciones y advertencias

- La model card del repositorio no documenta el dataset, el objetivo ni los hiperparametros del ajuste LoRA; no es posible evaluar que comportamiento especifico se ha modificado respecto al base.
- Riesgo de alucinacion inherente a modelos de 0,8B: los resultados en MMLU-Pro (29,7) y C-Eval (46,4) indican capacidad limitada de razonamiento factual frente a modelos mayores.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo base puede heredar sesgos de sus datos de entrenamiento multilingues.
- Limitaciones de contexto: aunque la ventana nativa es de 262.144 tokens, el rendimiento efectivo en contextos muy largos no esta medido para esta variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no especifica condiciones adicionales del fine-tuning; conviene verificar la licencia del modelo base Qwen3.5-0.8B.
- Caveat para produccion: con 7 descargas y 0 likes, el modelo carece de validacion comunitaria; no se recomienda para produccion sin evaluacion propia.
- El pipeline image-text-to-text requiere gestionar entradas de imagen; no se documenta el preprocesado ni el formato esperado en el repo.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/Kohei0318/llm2026-qwen35-lora-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
