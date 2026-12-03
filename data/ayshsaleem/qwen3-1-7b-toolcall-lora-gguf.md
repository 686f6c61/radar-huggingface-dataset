# AyshSaleem/qwen3-1.7b-toolcall-lora-gguf

## Resumen

AyshSaleem/qwen3-1.7b-toolcall-lora-gguf es un ajuste fino mediante LoRA del modelo Qwen3-1.7B de Alibaba, especializado en la emisión de llamadas a herramientas (tool calling / function calling) en formato estructurado. Lo desarrolla Ayesha Saleem en el contexto del Qwen Local Hackathon 2026 y se distribuye como un único archivo GGUF cuantizado en Q4_K_M (1,11 GB), pensado para inferencia local en LM Studio, llama.cpp u Ollama sin necesidad de GPU dedicada.

El problema que aborda es concreto: el Qwen3-1.7B base tiene una tasa de parseo de llamadas a herramientas de solo el 44,75 % sobre prompts estilo xLAM, lo que lo hace poco fiable en pipelines de agentes. Tras el ajuste fino con 4.000 filas del dataset Salesforce/xLAM-function-calling-60k, la tasa de parseo sube al 99,88 % y la precisión de nombre de herramienta al 97,12 %, aunque la precisión de llamada completa se queda en el 78,62 %.

Se trata de un modelo pequeño (1.720.574.976 parámetros), con licencia Apache-2.0 heredada de Qwen3, y su interés práctico reside en que demuestra que un ajuste LoRA de bajo coste (83 minutos en una Tesla T4 de Kaggle) puede convertir un modelo de 1,7B en un emisor de tool calls razonablemente fiable para entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento y en la demo) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el adaptador LoRA se entrenó en 4 bits con Unsloth |
| Idiomas soportados | no disponible (no se documenta; hereda el multilingüismo de Qwen3 sin verificar) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Qwen3-1.7B.Q4_K_M.gguf, 1,11 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, cargado como checkpoint de 4 bits con Unsloth. Sobre él se aplica un adaptador LoRA de rango 16 y alpha 32, entrenado durante 3 épocas con tasa de aprendizaje 2e-4 y longitud de secuencia máxima de 4.096 tokens. El entrenamiento se ejecutó en una GPU Tesla T4 de Kaggle y duró aproximadamente 83 minutos.

Los datos proceden de las primeras 4.000 filas de entrenamiento del dataset Salesforce/xlam-function-calling-60k tras un filtrado que conservó 54.819 de los 60.000 registros originales. No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre pares pregunta-herramienta-llamada. El modelo se entrenó con un system prompt específico que instruye al modelo a emitir una o varias llamadas en bloques con etiquetas tool_call, y esa misma instrucción debe reproducirse en inferencia para obtener el comportamiento esperado.

## Capacidades

- Emisión de llamadas a herramientas en formato estructurado dentro de bloques con etiquetas tool_call, incluyendo nombre de herramienta y argumentos.
- Soporte de múltiples llamadas a herramientas en una sola respuesta cuando la consulta lo requiere.
- Generación de texto conversacional heredada del Qwen3 base (no es el foco del ajuste).
- Razonamiento y código básicos heredados del modelo base, aunque no evaluados en esta ficha.
- Capacidad multilingüe potencial por herencia de Qwen3, sin verificación documentada.
- No se documenta soporte de visión, audio, modo thinking explícito ni agentes multi-paso más allá de la emisión de tool calls.

## Casos de uso

- Asistentes locales de escritorio con function calling: integrado en LM Studio u Ollama sobre un portátil sin GPU dedicada (probado en Intel Core i7-1355U con 16 GB de RAM), el modelo puede decidir qué herramienta invocar en aplicaciones de productividad, calendario o búsqueda local.
- Automatización de flujos con APIs internas: dado un catálogo de herramientas definido en el system prompt, el modelo traduce lenguaje natural a llamadas JSON para orquestadores ligeros, con una fiabilidad de nombre de herramienta del 97,12 % sobre prompts xLAM.
- Enrutamiento de consultas en pipelines RAG: el modelo puede clasificar la intención del usuario y emitir la llamada al recuperador o a la herramienta de búsqueda adecuada antes de generar la respuesta final.
- Prototipado rápido de agentes en entornos con recursos limitados: su tamaño de 1,7B y su GGUF de 1,11 GB permiten iterar en máquinas de desarrollo modestas sin coste de API.
- Educación y demos de tool calling: sirve como ejemplo reproducible de ajuste LoRA sobre Qwen3 con resultados medidos, útil para talleres y cursos.
- Preprocesado de comandos en asistentes de voz o chat: al ser rápido en CPU, puede actuar como primera etapa que decide la herramienta antes de invocar un modelo mayor para la respuesta final.
- Evaluación comparativa de esquemas de herramientas: permite experimentar con distintos catálogos de funciones y medir tasas de parseo y precisión antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados medidos sobre 800 prompts xLAM reservados, con decodificación greedy, comparando el modelo base con el ajuste LoRA (no con el GGUF, que no se evaluó por separado):

| Metrica | Base | Fine-tuned |
|---|---|---|
| Tasa de parseo | 44,75 % | 99,88 % |
| Precision de nombre de herramienta | 40,62 % | 97,12 % |
| Precision de llamada completa | 35,50 % | 78,62 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con la cuantización Q4_K_M; cabe holgadamente en GPUs de 4 GB o más.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales; incluso en iGPU y en CPU pura.
- Opciones de despliegue: LM Studio, llama.cpp, Ollama; el adaptador original podría cargarse con vLLM o TGI si se convierte a safetensors, aunque no se documenta.
- Latencia y throughput: no disponibles de forma cuantificada; la model card solo indica que se probó en un Intel Core i7-1355U con 16 GB de RAM sin GPU dedicada y contexto de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AyshSaleem/qwen3-1.7b-toolcall-lora-gguf | 1,7B | 4.096 | Tool calling especializado (LoRA) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3-1.7B (base) | 1,7B | 32.768 (según Qwen3) | Propósito general | Apache-2.0 | HF, múltiples formatos |
| Modelos de tool calling de mayor tamaño (p. ej. variantes de 7B-8B) | 7B-8B | variable | Tool calling | variable | HF |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; solo se documenta la mejora frente al Qwen3-1.7B base en las tres métricas de la tabla de benchmarks.

## Limitaciones y advertencias

- Aproximadamente una de cada cinco llamadas del modelo ajustado sigue teniendo herramienta o argumentos incorrectos (precisión de llamada completa del 78,62 %).
- Los resultados se midieron sobre prompts xLAM de un solo turno y pueden no transferirse a otros esquemas de herramientas ni a uso multi-turno.
- El GGUF no se evaluó por separado; las métricas corresponden al modelo LoRA en 4 bits, no al archivo cuantizado distribuido.
- El modelo depende de un system prompt concreto usado en entrenamiento; desviarse de él puede degradar la tasa de parseo.
- Contexto limitado a 4.096 tokens en entrenamiento y demo, muy inferior al contexto nativo de Qwen3.
- No se documentan sesgos específicos, pero al derivar de Qwen3 hereda los del modelo base; tampoco se documenta el riesgo de alucinación en argumentos de herramientas.
- Licencia Apache-2.0 para el modelo, pero deben revisarse los términos del dataset xLAM antes de reutilizar los datos.
- El repositorio tiene 300 descargas y 0 likes en el momento de la consulta; es un proyecto de hackathon sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/AyshSaleem/qwen3-1.7b-toolcall-lora-gguf
- Código, notebooks y resultados completos: https://github.com/aysh34/qwen3-1.7b-tool-calling-lora-study
- Demo: https://x.com/ayeshasaleem85/status/2126689464986784107
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
