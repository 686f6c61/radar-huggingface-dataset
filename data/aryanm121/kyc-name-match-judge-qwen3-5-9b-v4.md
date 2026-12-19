# AryanM121/kyc-name-match-judge-qwen3.5-9b-v4

## Resumen

El modelo `AryanM121/kyc-name-match-judge-qwen3.5-9b-v4` es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario AryanM121 y orientado a una tarea muy concreta: juzgar si dos nombres de un proceso de KYC (Know Your Customer) coinciden o presentan discrepancias. Está entrenado con la herramienta AutoScientist de Adaption sobre el conjunto de datos `AryanM121/indian-kyc-name-pairs-v4`, con 10.886 filas de entrenamiento (`train_v4`), y forma parte de una familia de adaptadores junto a una variante de 4B.

El problema que resuelve es la normalización y comparación de nombres en procesos de verificación de identidad en India, donde las variaciones de transliteración, orden de nombres y abreviaturas son frecuentes. Al tratarse de un adaptador LoRA, el repositorio ocupa solo 0,1 GB y requiere cargar el modelo base Qwen3.5-9B para su uso.

La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes, el entrenamiento reportado fue de una sola iteración con una tasa de victoria de 0,524 (inferior a la variante de 4B, que alcanzó 0,656 en tres iteraciones), y los resultados en T4 en cuantización 4-bit NF4 estaban pendientes de publicación en el momento de crear la ficha. Debe considerarse un experimento temprano más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-9B tiene 9B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona resultados pendientes en 4-bit NF4) |
| Idiomas soportados | No disponible (el dataset de entrenamiento es de nombres indios) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parámetros. El adaptador se carga mediante la librería PEFT y la model card indica que debe instanciarse con `AutoModelForImageTextToText`. El repositorio pesa 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo base completo.

El entrenamiento se realizó con AutoScientist de Adaption sobre el dataset `AryanM121/indian-kyc-name-pairs-v4` (10.886 filas en `train_v4`), el mismo conjunto usado para la variante de 4B. La model card reporta una ejecución con identificador `8e858177-b563-44e9-80e1-08d13e5ac9be`, 1 iteración y una tasa de victoria (win rate) de 0,524. No se detallan hiperparámetros del LoRA (rango, alpha, módulos objetivo), composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional.

## Capacidades

- Clasificación y juicio de coincidencia de nombres en contexto KYC: el adaptador está especializado en decidir si dos nombres corresponden a la misma persona o presentan discrepancia.
- Procesamiento de nombres indios con variaciones de transliteración y orden, según el dataset de entrenamiento.
- Integración con el modelo base Qwen3.5-9B, del que hereda las capacidades generales de generación de texto y razonamiento, aunque el adaptador está ajustado para la tarea específica de emparejamiento de nombres.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el dataset de entrenamiento es específico de India.
- Capacidades de visión o audio: no disponible (la carga sugerida con `AutoModelForImageTextToText` sugiere compatibilidad con la clase multimodal del modelo base, pero no se confirma en la model card).

## Casos de uso

- Verificación de identidad en onboarding bancario: el adaptador puede evaluar pares de nombres extraídos de documentos oficiales (Aadhaar, PAN) frente a los datos declarados por el cliente, señalando coincidencias o discrepancias para revisión manual.
- Detección de fraude en solicitudes de crédito: comparar el nombre del solicitante con listas de sanciones o registros previos, usando el juicio del adaptador como primera capa de filtrado.
- Normalización de bases de datos de clientes: emparejar registros duplicados con nombres escritos de forma distinta (transliteraciones, abreviaturas) antes de consolidar entidades.
- Automatización de revisiones de KYC en back office: reducir el volumen de casos que llegan a revisión humana clasificando automáticamente los pares de nombres como coincidentes o no coincidentes.
- Auditoría de cumplimiento normativo: generar justificaciones textuales del juicio de coincidencia para documentar decisiones en procesos regulatorios.
- Integración en pipelines de AML (anti-lavado de dinero): combinar el juicio del adaptador con reglas de negocio para priorizar alertas según el grado de discrepancia entre nombres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una tasa de victoria de 0,524 tras 1 iteración de entrenamiento con AutoScientist, frente a 0,656 de la variante de 4B tras 3 iteraciones. Los resultados en GPU T4 con cuantización 4-bit NF4 estaban pendientes de añadirse en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al cargar el modelo base Qwen3.5-9B en precisión completa se requerirían aproximadamente 18-20 GB, y en 4-bit NF4 alrededor de 5-6 GB, pero estos valores son estimaciones generales y no datos publicados para este adaptador.
- GPU recomendadas: no disponible. La model card menciona resultados pendientes en T4 (16 GB), lo que sugiere que el autor apunta a hardware de gama media.
- Cabe en GPU de consumo: no confirmado; una RTX 4090 (24 GB) podría cargar el modelo base en precisión completa, y GPUs con 8-12 GB en cuantización 4-bit, pero no hay datos verificados.
- Opciones de despliegue: PEFT con `AutoModelForImageTextToText` (según la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AryanM121/kyc-name-match-judge-qwen3.5-9b-v4 | Adaptador LoRA sobre 9B | No disponible | Win rate 0,524 (1 iteración) | apache-2.0 | Hugging Face (0 descargas) |
| AryanM121/kyc-name-match-judge-qwen3.5-4b-v4 | Adaptador LoRA sobre 4B | No disponible | Win rate 0,656 (3 iteraciones) | No disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (juicio de coincidencia de nombres para KYC en India) en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado: la tasa de victoria de 0,524 tras una sola iteración es baja y queda por debajo de la variante de 4B (0,656), lo que sugiere un entrenamiento insuficiente o inestable.
- Sesgos conocidos: no disponibles explícitamente, pero el entrenamiento se limita a nombres indios del dataset `indian-kyc-name-pairs-v4`, por lo que el adaptador puede degradarse con nombres de otras regiones o culturas.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un adaptador sobre un modelo generativo, existe riesgo de justificaciones inventadas en el juicio de coincidencia.
- Limitaciones de contexto e idioma: no se especifican; el dataset es específico de India y no hay datos sobre otros idiomas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-9B, que no se detalla en la información proporcionada.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes, los resultados en T4 estaban pendientes de publicación y no se han documentado hiperparámetros del LoRA ni evaluación exhaustiva; no se recomienda su uso en producción sin una validación propia.
- Dependencia del modelo base: el adaptador no es autónomo; requiere cargar Qwen3.5-9B, lo que implica los requisitos de hardware y licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-9b-v4
- Variante de 4B: https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/AryanM121/indian-kyc-name-pairs-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
