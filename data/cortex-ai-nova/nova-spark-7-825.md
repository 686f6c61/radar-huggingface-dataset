# cortex-ai-nova/NOVA-Spark-7-825

## Resumen

NOVA-Spark-7-825 (103) es un checkpoint experimental de la familia NOVA-Spark-7 desarrollado por Cortex AI, una iniciativa independiente centrada en modelos de lenguaje y herramientas de IA. El modelo se presenta como un adaptador LoRA (PEFT) montado sobre `google/gemma-4-E4B-it` y sobre el checkpoint previo `cortex-ai-nova/NOVA-Spark-7-0102-early`, y se enmarca como la cuarta etapa de una línea de desarrollo que ha ido acumulando capacidades: conocimiento sobre animales, programación, matemáticas y lógica, y —en esta iteración— agentes, desarrollo web, ruso y conversación general.

El modelo está orientado a tareas agénticas: tool calling estructurado, argumentos de función, respuestas de herramientas y patrones de interacción con API, además de flujos de terminal, ingeniería de software, debugging y desarrollo frontend con HTML, CSS, JavaScript, Next.js y shadcn. Su pipeline declarado es `any-to-any` y la arquitectura base es Gemma 4, aunque la model card no detalla tamaños, ventana de contexto ni resultados de evaluación.

Su relevancia es limitada pero clara: se trata de un checkpoint de investigación reproducible con un pipeline de entrenamiento muy ligero (LoRA rango 16, 200 pasos, secuencia máxima 2048, GPU Tesla T4 de Colab), cuyo interés radica en documentar la línea de trabajo de Cortex AI y servir como base para experimentación comunitaria, no como modelo de producción. La licencia Apache 2.0 y el formato safetensors/PEFT facilitan la reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4, adaptador LoRA/PEFT) |
| Parametros totales | no disponible (recuento sin verificar; no inferir de los pesos) |
| Parametros activos | no aplica (no es MoE; MoE no disponible) |
| Longitud de contexto | 2048 tokens (longitud máxima de secuencia configurada en entrenamiento; contexto de inferencia no disponible) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors y adaptador PEFT) |
| Idiomas soportados | ruso e inglés mencionados en la model card; lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), librería `peft`, compatible con `transformers` y PyTorch |

## Arquitectura y entrenamiento

El modelo se basa en `google/gemma-4-E4B-it` y en el checkpoint intermedio `cortex-ai-nova/NOVA-Spark-7-0102-early`. Sobre esa base se aplica un ajuste fino con LoRA de rango 16 mediante Unsloth, con una longitud máxima de secuencia de 2048 tokens, 200 pasos configurados, batch efectivo de 8 y learning rate de 1e-4, entrenado sobre una GPU NVIDIA Tesla T4 de Google Colab. No se especifica el número de tokens totales ni el mix exacto de datos efectivamente procesados en este checkpoint.

La línea de desarrollo documentada tiene cuatro etapas: Polar-Bear-N1 (conocimiento animal), NOVA-Spark-7-0101-Early (programación y tareas técnicas), NOVA-Spark-7-0102-Early (matemáticas y lógica) y NOVA-Spark-7-825 (103) (agentes, web, ruso y chat). La model card advierte explícitamente de que la lista de datasets —que incluye más de 60 fuentes entre trazas de código, matemáticas, tool calling y agentes, como `Salesforce/xlam-function-calling-60k`, `nvidia/Nemotron-Terminal-Corpus`, `SWE-bench/SWE-smith-trajectories`, `open-r1/OpenR1-Math-220k`, `openai/gsm8k`, `HelioAI/Helio-Reasoning-50K-RU` o `Tesslate/Next.js-Dataset`— documenta las fuentes configuradas y heredadas del proyecto, pero no demuestra que todos esos datasets se procesaran o usaran en este checkpoint concreto.

## Capacidades

- Generación de texto y conversación asistente con seguimiento de instrucciones y explicaciones.
- Razonamiento, matemáticas y lógica, heredados de etapas anteriores de la línea NOVA-Spark-7 (con datasets de tipo CoT, GSM8K, NuminaMath y puzzles lógicos).
- Tool calling y function calling con ejemplos estructurados, argumentos de función y respuestas de herramientas.
- Patrones de AI agéntica y flujos orientados a API y multi-paso.
- Tareas de terminal: conocimiento de Linux, investigación de código, debugging y trayectorias de ingeniería de software.
- Desarrollo web frontend: HTML, CSS, JavaScript, Next.js y shadcn.
- Escritura creativa, storytelling y chat general.
- Interacción multilingüe con soporte declarado de ruso; el inglés está presente en la base Gemma 4.
- Conocimiento sobre animales como área heredada del proyecto.
- Capacidad multimodal genérica derivada de la base Gemma 4 (pipeline `any-to-any`); no se detalla qué modalidades concretas expone el adaptador.

## Casos de uso

- Agente de tool calling en backend: el modelo puede generar llamadas estructuradas con argumentos y procesar respuestas de herramientas, integrándose en orquestadores de agentes que necesiten un modelo ligero para pasos de decisión de bajo coste.
- Asistente de terminal y Linux: útil para explicar comandos, interpretar salidas, diagnosticar errores y proponer secuencias de depuración en entornos de consola, aprovechando su entrenamiento en trayectorias de terminal y SWE.
- Desarrollo frontend con Next.js y shadcn: generación de componentes React, ajustes de estilos con CSS y esqueletos de aplicaciones web con el stack declarado en la model card.
- Chat de soporte en ruso: conversaciones multi-turno en ruso orientadas a asistencia general y explicaciones, aunque limitadas por la ventana de 2048 tokens.
- Asistencia de debugging en repositorios: análisis de trazas y propuestas de parches guiados por su exposición a datasets de debugging y trayectorias de código.
- Escritura creativa y storytelling: generación de relatos y contenido narrativo en inglés y ruso, con control de tono y estructura.
- Punto de partida para investigación y fine-tuning: al publicarse como adaptador PEFT con licencia Apache 2.0, sirve como base reutilizable para experimentos comunitarios con Unsloth o Transformers.
- Prototipado en entornos de recursos limitados: el entrenamiento se ha realizado en una Tesla T4, lo que indica que el modelo es viable en GPUs de gama media para inferencia y ajuste ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluaciones agénticas o multilingües, por lo que no es posible comparar el rendimiento del checkpoint con modelos de referencia sin una evaluación propia.

## Requisitos de hardware

- VRAM estimada de inferencia: no disponible con exactitud; al montarse sobre `google/gemma-4-E4B-it`, cabría esperar un consumo compatible con GPUs de 16-24 GB en cuantizaciones mixtas, pero el autor no publica cifras y el tamaño del repo (16 GB) corresponde a pesos safetensors del adaptador y artefactos asociados, no a una estimación fiable de VRAM.
- GPU recomendadas: no disponibles en la documentación; el entrenamiento se ha validado en NVIDIA Tesla T4 (16 GB), lo cual sugiere que la inferencia es factible en esa clase de hardware.
- Cabida en GPU de consumo: plausible en RTX 4090 (24 GB) y GPUs equivalentes, no confirmado por el autor.
- Opciones de despliegue: `transformers` y `peft` (librería declarada), con posibilidad de exportación a formatos cuantizados como GGUF para llama.cpp u Ollama, aunque no se publican artefactos listos para esos motores. vLLM y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-Spark-7-825 (103) | no disponible (base Gemma-4-E4B-it) | 2048 (entrenamiento) | sin benchmarks publicados | Apache 2.0 | Hugging Face, PEFT |
| google/gemma-4-E4B-it | no disponible en la ficha | no disponible | no disponible | Gemma Terms | Hugging Face |
| cortex-ai-nova/NOVA-Spark-7-0102-Early | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face |
| cortex-ai-nova/NOVA-Spark-7-950 (versión nueva) | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face |

No hay datos suficientes en la información proporcionada para establecer comparaciones cuantitativas con alternativas de la misma categoría (modelos pequeños de tool calling, agentes o frontend). Se indica "no disponible" en lugar de estimaciones.

## Limitaciones y advertencias

- Checkpoint experimental: el autor lo etiqueta como "experimental" e "investigación", con versión posterior (`NOVA-Spark-7-950`) ya publicada; no debe asumirse como release estable.
- Sin benchmarks: no existe evidencia cuantitativa de calidad, por lo que el riesgo de alucinación, errores en tool calling o código defectuoso no está acotado.
- Ventana de contexto limitada: la longitud de entrenamiento es 2048 tokens, lo que restringe casos de uso con prompts largos, repositorios extensos o conversaciones multi-turno prolongadas.
- Datasets declarados pero no verificados: la model card advierte de que la lista de datasets refleja fuentes configuradas y heredadas, no necesariamente usadas en este checkpoint; los efectos de conocimiento animal, matemáticas o ruso pueden ser desiguales.
- Soporte de idiomas difuso: solo se mencionan ruso e inglés de forma explícita; no hay evaluación multilingüe formal ni lista oficial de idiomas.
- Sesgos no evaluados: no se documentan análisis de sesgo ni de seguridad, lo cual es relevante si se pretende uso externo.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede estar sujeto a sus propios términos de uso, que deben revisarse antes de un despliegue comercial.
- Adaptador PEFT: el uso requiere cargar el modelo base Gemma 4 y el adaptador LoRA; no se distribuyen pesos fusionados, lo que implica pasos adicionales de despliegue y dependencias de versión de `transformers`.
- Recuento de parámetros sin verificar: la ficha de Hugging Face advierte explícitamente de que no se infieran tamaños de pesos ni requisitos de VRAM a partir del recuento publicado.

## Enlaces

- Hugging Face: [cortex-ai-nova/NOVA-Spark-7-825](https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-825)
- Base: [google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
- Checkpoint previo: [cortex-ai-nova/NOVA-Spark-7-0102-early](https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-0102-early)
- Versión nueva mencionada: [cortex-ai-nova/NOVA-Spark-7-950](https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-950)
- Contacto del autor: [Telegram](https://t.me/alexsem_just)
