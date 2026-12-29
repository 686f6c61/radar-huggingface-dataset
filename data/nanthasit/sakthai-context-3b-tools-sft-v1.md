# Nanthasit/sakthai-context-3b-tools-sft-v1

## Resumen

SakThai Context 3B Tools SFT v1 es un adaptador LoRA de tipo PEFT publicado por el usuario Nanthasit, entrenado mediante ajuste fino supervisado (SFT) sobre el modelo base Qwen2.5-3B-Instruct. Su objetivo es especializar un modelo de 3.000 millones de parámetros en la selección y el uso de herramientas (function calling y tool use) en escenarios conversacionales y agénticos, con soporte declarado para inglés y tailandés. El repositorio ocupa aproximadamente 0,3 GB, lo que confirma que se distribuye únicamente como adaptador y no como pesos completos.

El modelo resulta relevante dentro de la familia SakThai del autor como una variante intermedia de 3B centrada en la ventana de contexto y en el uso de herramientas, entrenada sobre el conjunto de datos Nanthasit/sakthai-cycle-suite-v1. No obstante, la propia model card incluye una corrección del 25 de diciembre de 2026 en la que el autor reconoce que este modelo no supera a su modelo base en BFCL v3 cuando Qwen2.5-3B-Instruct se evalúa con su plantilla de chat nativa. La licencia es la Qwen Research License, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/PEFT |
| Parametros totales | 3B en el modelo base; tamaño del adaptador no disponible (repo de 0,3 GB) |
| Parametros activos | No es MoE, no aplica |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se publica en bf16; cuantizaciones del modelo fusionado no disponibles) |
| Idiomas soportados | Ingles y tailandes (segun tags y metadatos de la model card) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | Safetensors (adaptador LoRA PEFT sobre Qwen2.5-3B-Instruct) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante SFT sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros de la familia Qwen2.5. El adaptador se publica en bf16 con la librería PEFT y está etiquetado para su uso con vLLM y con despliegues multi-LoRA, lo que permite servirlo junto a otros adaptadores sobre el mismo modelo base.

Los datos de entrenamiento provienen del dataset Nanthasit/sakthai-cycle-suite-v1. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron fases adicionales de RLHF o DPO. Por los tags y la documentación se deduce que el ajuste está orientado a function calling, tool use, razonamiento agéntico y evaluación bilingüe inglés-tailandés.

## Capacidades

- Generación de texto conversacional en inglés y tailandés.
- Selección de herramientas (tool selection) en conversaciones de un solo turno y multiturno.
- Ejecución de llamadas a funciones con argumentos, incluyendo llamadas en paralelo.
- Detección de irrelevancia: el modelo está entrenado para no invocar herramientas cuando la consulta no las requiere.
- Capacidad de razonamiento agéntico de varios pasos (según los tags agentic y tool-use).
- Compatibilidad con despliegue multi-LoRA y vLLM.
- No se han documentado capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Enrutamiento de solicitudes a herramientas en asistentes conversacionales: el modelo selecciona la herramienta adecuada en conversaciones multiturno con una precisión declarada del 92,7% en selección multiturno dentro de SakThai Bench v2.
- Automatización de centros de atención al cliente en tailandés e inglés: gestiona diálogos con detección de irrelevancia (88,7% cuando se ofrecen herramientas y 100% cuando no se ofrecen) para evitar invocaciones innecesarias.
- Orquestación de agentes con llamadas en paralelo: soporta selección paralela con un 78% en bench-v2 y un 84% en la selección paralela de BFCL v3, adecuado para consultas que requieren varias herramientas simultáneas.
- Integración en pipelines de CI/CD o backends con vLLM: el adaptador puede servirse junto a otros adaptadores LoRA, lo que permite reutilizar una única instancia de Qwen2.5-3B-Instruct para varios especialistas.
- Prototipado de asistentes bilingües para mercados del sudeste asiático, aprovechando el soporte declarado de inglés y tailandés en un modelo de 3B parámetros.
- Evaluación interna de sistemas de function calling: el autor publica benchmarks propios (SakThai Bench v2) y externos (BFCL v3) que permiten usar el modelo como referencia frente a otros adaptadores de la misma familia.
- Despliegue en entornos con recursos limitados de investigación: al ser un adaptador sobre un modelo de 3B, el coste de almacenamiento es bajo (0,3 GB) y puede cargarse sobre el modelo base en una sola GPU de gama media.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en SakThai Bench v2 (500 filas, multiset-selection-v2):

| Metrica | Valor |
|---|---|
| Overall Selection | 89,0% |
| Overall Args (Strict) | 36,7% |
| Partial Args | 52,3% |
| Held-Out Tools Selection | 85,4% |
| Multi-Turn Selection | 92,7% |
| Simple Selection | 96,7% |
| Simple Args | 36,0% |
| Parallel Selection | 78,0% |
| Parallel Args | 37,3% |
| Irrelevance (Tools Provided) | 88,7% |
| Irrelevance (No Tools) | 100,0% |

Resultados declarados por el autor en BFCL v3 Non-Live AST + Irrelevance (1.240 filas):

| Metrica | Valor |
|---|---|
| Non-Live AST Selection (Macro 4) | 89,8% |
| Non-Live AST Exact (Macro 4) | 68,8% |
| Overall Selection (Micro 5) | 85,4% |
| Overall AST (Micro 5) | 69,5% |
| Simple Selection | 99,0% |
| Simple AST | 84,5% |
| Multiple Selection | 98,0% |
| Multiple AST | 84,5% |
| Parallel Selection | 84,0% |
| Parallel AST | 56,0% |
| Parallel Multiple Selection | 78,0% |
| Parallel Multiple AST | 50,0% |
| Irrelevance | 59,6% |

El autor incluye una corrección importante del 25 de diciembre de 2026: este modelo no supera a su modelo base en BFCL v3. Con la plantilla de chat nativa de Qwen, Qwen2.5-3B-Instruct obtiene un 84,1% de AST, frente al 68,8% de este adaptador. Los resultados del modelo base que aparecían originalmente en la tarjeta se midieron con el prompt de SakThai, que penaliza alrededor de 16 puntos a Qwen sin ajustar.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen2.5-3B-Instruct requiere aproximadamente 6 GB en bf16 solo para los pesos; con el adaptador LoRA añadido y el contexto, se recomienda al menos 8-12 GB en bf16. En cuantización de 4 bits el modelo base puede ejecutarse en torno a 2-3 GB, aunque no se detallan cuantizaciones oficiales para este adaptador.
- GPU recomendadas: cualquier GPU con 16 GB o más (RTX 4090, A10, L4) para bf16; A100 o H100 para despliegues de mayor concurrencia con vLLM.
- Compatibilidad con GPU de consumo: sí, cabe en GPUs de consumo como RTX 4080/4090 en bf16 y en GPUs con 8 GB si se cuantiza el modelo base.
- Opciones de despliegue: vLLM (mencionado en los tags), PEFT con Transformers, y despliegues multi-LoRA sobre una instancia del modelo base. No se mencionan llama.cpp ni Ollama para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v1 (este) | 3B | Adaptador LoRA | 68,8% | 89,0% | Qwen Research (no comercial) | Publico en HF |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5% | 86,0% | Qwen Research (no comercial) | Publico en HF, con GGUF |
| sakthai-context-3b-tools-sft-v6 | 3B | Adaptador LoRA | 77,3% | 89,4% | Qwen Research (no comercial) | Publico en HF |
| sakthai-context-3b-merged-v3 | 3B | Pesos completos | 74,3% | 88,6% | Qwen Research (no comercial) | Publico en HF, con GGUF |
| Qwen2.5-3B-Instruct (modelo base) | 3B | Pesos completos | 84,1% (con plantilla nativa) | No disponible | Qwen Research (no comercial) | Publico en HF |

Dentro de la familia SakThai, este adaptador obtiene la mejor puntuación en bench-v2 selection (89,0%), pero queda por detrás de 3b-merged-v8.1 (86,5%) y de 3b-tools-sft-v6 (77,3%) en BFCL v3 AST. Frente al modelo base evaluado con su plantilla nativa (84,1% de AST), este adaptador obtiene 68,8%.

## Limitaciones y advertencias

- Licencia Qwen Research License: uso estrictamente no comercial. Cualquier despliegue en producción con fines comerciales requiere revisar los términos de la licencia de Qwen2.5-3B-Instruct.
- El autor ha corregido explícitamente la tarjeta: este modelo no supera a su modelo base en BFCL v3 cuando se evalúa correctamente con la plantilla nativa de Qwen (68,8% frente a 84,1%).
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (verified: false) en el model-index.
- Precisión de argumentos baja: 36,7% estricta y 52,3% parcial en bench-v2, y 59,6% en irrelevancia BFCL v3. El modelo selecciona bien las herramientas pero genera argumentos imprecisos con frecuencia.
- El modelo es un adaptador LoRA: requiere cargar Qwen2.5-3B-Instruct como base y aplicar el adaptador, lo que añade complejidad de despliegue frente a un modelo fusionado.
- Longitud de contexto no documentada en la información disponible; no se debe asumir la ventana de Qwen2.5 sin verificarla.
- El soporte bilingüe se limita a inglés y tailandés declarados; el rendimiento en castellano no está documentado.
- No se han publicado datos sobre sesgos, tasas de alucinación ni robustez en producción.
- La model card original contenía errores de licencia (indicaba Apache 2.0) que fueron corregidos; conviene verificar la licencia vigente antes de cualquier uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de calibración BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo destacado de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
