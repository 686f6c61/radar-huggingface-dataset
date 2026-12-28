# jun-axi-2024/xiaoyi-searchjev-27b-A4

## Resumen

xiaoyi-searchjev-27b-A4 es un modelo de decisión de texto de checkpoint único publicado por el usuario jun-axi-2024 el 28 de diciembre de 2026. No es un modelo entrenado desde cero: es un merge de pesos entre el checkpoint previo jun-axi-2024/xiaoyi-searchjev-27b-v1 y Fastino GLiDE-27B, con proporciones de GLiDE del 75 % en las capas 0-23, del 50 % en las capas 24-47 y del 75 % en las capas 48-63, promediado en FP32 y almacenado en BF16.

El modelo cuenta con 27.356.728.560 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 54,7 GB. Su rasgo arquitectónico más distintivo es el uso de atención bidireccional completa con dos pasadas sobre las mismas capas 24-47, lo que resulta en 88 visitas de capa sin necesidad de un segundo modelo ni de inferencia espejo. Está pensado para evaluación de decisiones de texto de opción múltiple (el denominado Decision Index) y no para generación abierta.

Su relevancia radica en que demuestra una técnica de reutilización de capas dentro de un único checkpoint para tareas de decisión, con una evaluación pública documentada sobre 140.178 peticiones puntuables y código de inferencia empaquetado (QevEngine) para ejecución en GPU única.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con atención bidireccional completa y dos pasadas sobre las capas 24-47 (88 visitas de capa); familia qwen3_5 según tags del Hub |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explícita; el script de evaluación usa max_request_tokens=262144 y max_branch_tokens=131072 |
| Tipos de cuantizacion | No disponible (pesos almacenados en BF16; lectura en FP32) |
| Idiomas soportados | No disponibles |
| Licencia | Fastino Community License (license: other); código de inferencia con licencia separada |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un merge de dos checkpoints: jun-axi-2024/xiaoyi-searchjev-27b-v1 y fastino/GLiDE-27B. Las fracciones de GLiDE aplicadas son del 75 % en las capas 0-23, del 50 % en las capas 24-47 y del 75 % en las capas 48-63. Los embeddings de entrada siguen al primer grupo de capas y la normalización final junto con las 255 filas de decisión alineadas siguen al último grupo. El promedio se realizó en FP32 y el resultado se almacenó en BF16. Las demás filas de salida y los pesos visuales permanecen sin cambios respecto al checkpoint previo; la visión no fue evaluada.

El decoder emplea atención bidireccional completa y realiza dos pasadas sobre las mismas capas 24-47, con coeficientes residuales definidos en architecture.json, sumando 88 visitas de capa en total. No requiere un segundo modelo ni inferencia espejo. El desarrollo previo incluyó señales de profesor procedentes de GLiDE, por lo que los resultados publicados no son estrictamente comparables con modelos entrenados sin destilación. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Evaluación de decisiones de texto: selección de opciones con criterios e instrucciones, como muestra el ejemplo del kit con preguntas tipo "One plus two?" y opciones a/b.
- Razonamiento de opción múltiple mediante las 255 filas de decisión alineadas.
- Atención bidireccional completa sobre la secuencia de entrada, adecuada para tareas de clasificación y scoring más que para generación autorregresiva.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidad visual: los pesos visuales existen pero no fueron evaluados.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Evaluación automatizada de respuestas de opción múltiple: el modelo recibe una pregunta y un conjunto de opciones con criterios y devuelve la selección, tal como se demuestra en verify_engine con el ejemplo de suma.
- Puntuación de candidatos en pipelines de selección: con 140.178 peticiones puntuables documentadas, puede usarse como clasificador de respuestas en conjuntos de evaluación internos.
- Benchmarking de decisiones en investigación: el Decision Index público (73,95 en índice, 79,98 en bruto) permite comparar merges de pesos frente a checkpoints base en tareas de decisión.
- Reutilización de infraestructura existente: al ser un checkpoint único sin inferencia espejo, se despliega con el mismo QevEngine y una sola GPU H200 por shard.
- Experimentación con merges de capas: sirve como referencia reproducible para estudiar el efecto de fracciones de merge variables por rango de capas.
- Procesamiento por lotes de gran volumen: el worker incluido usa lotes de hasta 16, presupuesto de tokens de 16.384, ventana de 192 y margen de 0,15 para recomprobaciones seriales, adecuado para evaluaciones masivas.
- Evaluación con contexto muy largo: los límites de 262.144 tokens por petición y 131.072 por rama permiten procesar entradas extensas en tareas de decisión.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decision Index Public 0.3 | 73,95 |
| Decision Index raw | 79,98 |
| Peticiones puntuables con éxito | 140.178 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible. Los datos proceden del archivo de evaluación enlazado y son puntuaciones públicas únicamente; el desarrollo previo usó señales de profesor de GLiDE.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 27,36 mil millones de parámetros en BF16, el peso completo ronda los 54,7 GB, por lo que se necesita al menos una GPU de 80 GB para cargar el checkpoint sin cuantizar.
- GPU recomendadas: la evaluación pública se ejecutó con ocho GPU H200, cada una cargando el modelo completo y procesando un shard independiente.
- GPU de consumo: no cabe en GPU de consumo de 24 GB en BF16; no se documentan opciones de cuantización.
- Opciones de despliegue: QevEngine empaquetado en el snapshot, con torch 2.7.1+cu128, transformers 5.17.0 y fla 0.5.2; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; los tiempos se reportan como promedios por petición dentro de ventanas de lote.
- Configuración de inferencia: BF16 con lectura en FP32, fork_mode=auto, fork_token_budget=32000, max_branch_tokens=131072 y max_request_tokens=262144.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaoyi-searchjev-27b-A4 | 27,36 mil millones | Hasta 262.144 tokens por petición | Decision Index 73,95; raw 79,98 | Fastino Community License | Hub, configurado para H200 |
| xiaoyi-searchjev-27b-v1 | No disponible | No disponible | No disponible | No disponible | Hub (checkpoint previo) |
| fastino/GLiDE-27B | No disponible | No disponible | No disponible | No disponible | Hub (modelo base) |

No se dispone de datos de benchmarks ni de especificaciones completas de los checkpoints base como para establecer una comparación cuantitativa más allá de la relación de merge documentada.

## Limitaciones y advertencias

- Es un modelo de decisión de texto, no un modelo conversacional ni de generación abierta; el uso fuera de tareas de selección o scoring no está documentado.
- La visión no fue evaluada, aunque los pesos visuales estén presentes en el checkpoint.
- El desarrollo previo incluyó señales de profesor de GLiDE, lo que introduce un sesgo metodológico en los resultados publicados.
- La licencia Fastino Community License impone condiciones para uso comercial y producción; es obligatorio revisar LICENSE, NOTICE y CREDITS.
- El código de inferencia tiene una licencia separada (LICENSE-code) distinta de la del modelo.
- No se documentan idiomas soportados, sesgos conocidos ni riesgo de alucinación; al ser un modelo de decisión basado en opciones, el riesgo principal es de clasificación errónea, no de invención de contenido.
- La arquitectura requiere atención bidireccional y el QevEngine empaquetado; no es compatible con motores de inferencia estándar sin adaptación.
- El repositorio ocupa 54,7 GB y la evaluación pública exigió GPU H200, lo que limita su uso a infraestructura de gama alta.
- Los límites de contexto (262.144 tokens por petición) están documentados solo a través del script de evaluación, no como especificación oficial del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jun-axi-2024/xiaoyi-searchjev-27b-A4
- Checkpoint previo: https://huggingface.co/jun-axi-2024/xiaoyi-searchjev-27b-v1/tree/17bada4d5d6a5c98f0e347c24506d60290367756
- Modelo base GLiDE-27B: https://huggingface.co/fastino/GLiDE-27B/tree/061c7d4312670f98261c007f5fd24851a64124dc
- Archivo de evaluación: https://huggingface.co/datasets/jun-axi-2024/xiaoyi-searchjev-27b-A4-JDI-results
- Kit Decision Index: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
