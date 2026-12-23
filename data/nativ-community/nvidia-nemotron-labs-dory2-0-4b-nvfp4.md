# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-nvfp4

## Resumen

NVIDIA Nemotron Labs Dory 2.0 4B es un modelo de lenguaje de 4.120 millones de parámetros desarrollado por NVIDIA, distribuido originalmente en BF16 bajo licencia OpenMDW 1.1. Esta ficha corresponde a la conversión a MLX en formato NVFP4 (cuantización de 4 bits con tamaño de grupo 16) publicada por la comunidad nativ-community, pensada para ejecutar generación de texto en inglés sobre Apple Silicon.

El modelo emplea una arquitectura recurrente denominada Gated DeltaProduct, combinada con atención de consultas agrupadas (GQA) y activación squared ReLU. Su rasgo más distintivo es que las mismas 24 capas compartidas pueden ejecutarse entre una y cuatro veces por token, lo que permite ajustar el coste computacional en inferencia (el valor por defecto es cuatro pasadas). NVIDIA especifica una ventana de contexto de hasta 262.144 tokens, aunque las comprobaciones locales de esta conversión solo se realizaron con prompts cortos.

La relevancia de esta versión radica en que permite ejecutar un modelo de 4B con contexto nominalmente muy largo en hardware de consumo de Apple mediante cuantización NVFP4, manteniendo en BF16 las proyecciones críticas del mecanismo recurrente (controlador de bucle, adaptadores, compuertas y normalizaciones). Es una conversión recién publicada, sin descargas ni valoraciones, y sin evaluación de benchmarks ni de precisión en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaProduct (recurrente) con grouped-query attention y squared ReLU; 24 capas compartidas con 1-4 bucles por token |
| Parametros totales | 4,12 mil millones |
| Parametros activos | no disponible (no es MoE; el coste varía según el número de bucles) |
| Longitud de contexto | hasta 262.144 tokens según NVIDIA (no verificado en esta conversión) |
| Tipos de cuantizacion | NVFP4 weight-only, group size 16 (4 bits); controlador de bucle, adaptadores, compuertas, convoluciones, sesgos y normalizaciones en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | OpenMDW 1.1 (modelo original); implementación MLX bajo MIT |
| Formato de pesos | safetensors (MLX), 2,906 GB en ficheros de pesos |

## Arquitectura y entrenamiento

La arquitectura es un transformer recurrente basado en Gated DeltaProduct: 24 capas compartidas que se aplican de una a cuatro veces por token mediante un controlador de bucle. Combina atención de consultas agrupadas con una actualización de estado recurrente (GDP decay y compuertas `a_proj`, `b_proj`, `z_proj`) y activación squared ReLU en las matrices feed-forward. En esta conversión NVFP4, los embeddings, la cabeza de lenguaje, las proyecciones de atención y las matrices feed-forward están cuantizados solo en pesos, mientras que el controlador de bucle, los adaptadores, las compuertas, las convoluciones, los sesgos y las normalizaciones conservan sus valores BF16 originales.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La implementación MLX incluida (`dory2.py`) mantiene estados de atención y recurrentes separados para cada bucle, y no soporta el intercambio de KV del último bucle ni decodificación autoespeculativa. La conversión se realizó directamente desde el checkpoint BF16 de NVIDIA y superó comprobaciones de carga estricta, inferencia con prompt completo y con caché para uno a cuatro bucles, además de prompts cortos de geografía y aritmética en modo greedy.

## Capacidades

- Generación de texto en inglés con modo conversacional (plantilla de chat con `apply_chat_template`).
- Razonamiento en modo "thinking" mediante `enable_thinking=True` (etiquetas think), con límite de tokens ampliable.
- Resolución de preguntas y respuestas y tareas de conocimiento general.
- Generación de código y tareas de programación, según la model card.
- Aritmética básica verificada en comprobaciones locales con prompts cortos.
- Control del coste computacional ajustando `n_recurrent_loops` entre 1 y 4 (menos bucles, menos cómputo).
- Soporte de contexto largo nominal de hasta 262.144 tokens (no evaluado en esta conversión).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se carga con MLX-VLM y una plantilla de chat, permitiendo conversaciones multi-turno en inglés completamente en local sobre Apple Silicon gracias a su tamaño de 4,12B y a los 2,9 GB de pesos NVFP4.
- Razonamiento con presupuesto de cómputo ajustable: activando `enable_thinking=True` y eligiendo entre 1 y 4 bucles por token, se puede priorizar latencia (1 bucle) o calidad de razonamiento (4 bucles) según la tarea.
- Generación de código en estación de trabajo: la model card lo indica para coding; puede integrarse en editores o scripts locales que invoquen MLX-VLM con prompts de instrucción.
- Preguntas y respuestas sobre documentos largos: el contexto nominal de 262.144 tokens permite, en teoría, resumir o consultar documentos extensos, aunque la precisión en contexto largo no está verificada en esta conversión.
- Prototipado e investigación de arquitecturas recurrentes: al exponer el controlador de bucle y permitir variar el número de pasadas, es útil para experimentos sobre el equilibrio entre profundidad efectiva y coste.
- Evaluación de cuantización NVFP4 en Apple Silicon: sirve como banco de pruebas para medir el impacto de la cuantización de 4 bits frente al checkpoint BF16 original en tareas cortas.
- Tareas de aritmética y geografía de respuesta corta: verificadas en modo greedy con prompts breves, adecuadas para pruebas de humo de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la precisión en contexto largo y el rendimiento en benchmarks no fueron evaluados durante la conversión.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 2,9 GB para los pesos NVFP4, más la caché KV y los estados recurrentes; el consumo real no está medido en la información disponible.
- Hardware objetivo: Apple Silicon (la librería es MLX y la model card menciona ejecución en Mac); no se documentan GPU NVIDIA para esta conversión concreta.
- Cabe en GPU de consumo de Apple con memoria unificada de 8 GB o superior, siempre que el sistema operativo y MLX estén actualizados; no hay datos para GPUs NVIDIA en formato NVFP4 con MLX.
- Despliegue: MLX-VLM 0.8.6, MLX 0.33.0 y Transformers 5.27.1 (versiones usadas en las pruebas); requiere `trust_remote_code=True` para importar `dory2.py`.
- Latencia y throughput: no disponibles. La model card señala que reducir `n_recurrent_loops` a 1 ofrece una pasada más rápida, pero sin cifras medidas.
- Nota: MLX-VLM 0.8.6 puede registrar `Model type dory2 not supported` al comprobar un procesador de imagen opcional; el modelo de texto carga igualmente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA Nemotron Labs Dory 2.0 4B (BF16) | 4,12B | 262.144 tokens (según NVIDIA) | safetensors BF16 | OpenMDW 1.1 | Checkpoint original de NVIDIA; referencia de calidad |
| nativ-community Dory 2.0 4B NVFP4 (esta ficha) | 4,12B | 262.144 tokens (no verificado) | safetensors NVFP4 (MLX) | OpenMDW 1.1 + MIT (MLX) | Conversión 4 bits para Apple Silicon; sin benchmarks |
| Alternativas de 4B en MLX | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría en la búsqueda realizada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad ni de benchmarks.
- La precisión en contexto largo (hasta 262.144 tokens) no ha sido evaluada en esta conversión; las pruebas locales usaron prompts cortos.
- La cuantización NVFP4 es weight-only y deja en BF16 las partes críticas del mecanismo recurrente, pero el impacto de la cuantización en calidad frente al BF16 original no está medido.
- Requiere `trust_remote_code=True`, lo que implica ejecutar `dory2.py` incluido en el repositorio; conviene revisar el código antes de habilitarlo.
- No soporta intercambio de KV del último bucle ni decodificación autoespeculativa en esta implementación MLX.
- Al cambiar `n_recurrent_loops` hay que usar una caché nueva; reutilizar la caché con otro número de bucles puede producir resultados incorrectos.
- Licencia OpenMDW 1.1 para el modelo y MIT para la implementación MLX: deben revisarse las condiciones de uso comercial de OpenMDW 1.1 antes de desplegar en producción.
- Repositorio recién creado (0 descargas, 0 likes): sin validación comunitaria ni soporte contrastado.
- El aviso `Model type dory2 not supported` de MLX-VLM 0.8.6 puede aparecer en los logs sin impedir la carga del modelo de texto.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-nvfp4
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Revisión concreta del checkpoint base usada en la conversión: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- Plataforma Nativ: https://runnativ.ai/
- Licencia OpenMDW 1.1: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-nvfp4/blob/main/LICENSE
