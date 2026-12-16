# cortex-ai-nova/NOVA-Spark-7-825

## Resumen

NOVA-Spark-7-825 (también etiquetado como 103) es un checkpoint experimental de la familia NOVA-Spark-7, desarrollado por Cortex AI, una iniciativa independiente de desarrollo de modelos de lenguaje. Se trata de un ajuste fino mediante LoRA (PEFT) sobre el modelo base google/gemma-4-E4B-it, encadenado a partir del checkpoint previo cortex-ai-nova/NOVA-Spark-7-0102-early. El modelo se distribuye como adaptador PEFT en formato safetensors y está orientado a generación de texto conversacional con énfasis en IA agéntica, tool calling, flujos de terminal, desarrollo web, razonamiento, matemáticas y conversación en ruso.

La relevancia de este checkpoint radica en su enfoque acumulativo: cada etapa de la línea de desarrollo (conocimiento animal, programación, matemáticas y lógica, y finalmente agentes, web y chat en ruso) incorpora fuentes de datos adicionales sobre el modelo anterior. El entrenamiento se realizó con Unsloth, LoRA de rango 16, longitud máxima de secuencia de 2048 tokens, 200 pasos configurados, tamaño de lote efectivo de 8 y tasa de aprendizaje de 1e-4, con un objetivo de hardware de Google Colab NVIDIA Tesla T4.

Al tratarse de un checkpoint experimental de investigación, no cuenta con resultados publicados de benchmarks ni con una evaluación independiente. Su interés principal es documental y de exploración para quienes siguen el ecosistema NOVA o quieren evaluar adaptadores LoRA sobre Gemma 4 en tareas agénticas y multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA/PEFT sobre google/gemma-4-E4B-it; arquitectura del modelo base no detallada en la información disponible) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (longitud de contexto del modelo base: no disponible) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye como adaptador PEFT; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | Ruso e inglés (según tags y descripción; no hay lista oficial de idiomas) |
| Licencia | Gemma (términos de la licencia Gemma de Google) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado con Unsloth sobre google/gemma-4-E4B-it, encadenado al checkpoint cortex-ai-nova/NOVA-Spark-7-0102-early. La configuración de entrenamiento indica 200 pasos, batch efectivo de 8, learning rate de 1e-4 y secuencia máxima de 2048 tokens, con NVIDIA Tesla T4 en Google Colab como hardware objetivo. No se detalla la arquitectura interna del modelo base (tipo de atención, número de capas, mecanismos de atención lineal o decodificación especulativa) ni el número exacto de tokens de entrenamiento.

La línea de desarrollo documentada tiene cuatro etapas: Polar-Bear-N1 (conocimiento animal), NOVA-Spark-7-0101-Early (programación y tareas técnicas), NOVA-Spark-7-0102-Early (matemáticas y lógica) y NOVA-Spark-7-825/103 (agentes, web, ruso y chat). La model card advierte que la lista de datasets documenta las fuentes configuradas y heredadas del proyecto, pero no prueba de forma independiente que todos los datasets se procesaran o utilizaran en este checkpoint concreto. Entre las fuentes declaradas figuran datasets de tool calling (Salesforce/xlam-function-calling-60k, glaiveai/glaive-function-calling-v2, NousResearch/hermes-function-calling-v1), trayectorias agénticas y de terminal (nvidia/Nemotron-Terminal-Corpus, SWE-bench/SWE-smith-trajectories, open-thoughts/AgentTrove), matemáticas y razonamiento (open-r1/OpenR1-Math-220k, AI-MO/NuminaMath-CoT, openai/gsm8k), desarrollo web (Tesslate/Next.js-Dataset, summykai/shadcn-sft-dataset) y conversación general (HuggingFaceTB/smoltalk, allenai/tulu-3-sft-mixture). No se especifica si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto conversacional y asistente de chat con instrucciones.
- Tool calling y function calling con ejemplos estructurados de llamadas, argumentos y respuestas de herramientas.
- Patrones de interacción agéntica y flujos orientados a API.
- Tareas de terminal y conocimiento de Linux: investigación de código, depuración y trayectorias de ingeniería de software.
- Desarrollo web: HTML, CSS, JavaScript, Next.js y shadcn.
- Razonamiento, matemáticas y lógica (heredado de etapas previas de la línea NOVA-Spark-7).
- Programación y comprensión de código (heredado de la etapa 2).
- Conocimiento animal (heredado de la etapa 1, Polar-Bear-N1).
- Escritura creativa, narración de historias y conversación en ruso.
- Capacidades multilingües declaradas en los tags (ruso e inglés principalmente).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistente de terminal y automatización de tareas de shell: el modelo puede generar comandos de Linux y explicar su funcionamiento, integrándose en scripts de automatización o en agentes que ejecutan comandos paso a paso, gracias a su entrenamiento con trayectorias de terminal y debugging.
- Agente de tool calling en pipelines de API: puede estructurar llamadas a funciones con argumentos y procesar respuestas de herramientas, lo que permite construir flujos agénticos sobre servicios REST o funciones internas en entornos de desarrollo.
- Asistente de desarrollo frontend: genera y revisa código HTML, CSS, JavaScript, Next.js y componentes shadcn, útil como copiloto en proyectos web con ventanas de contexto moderadas (2048 tokens).
- Depuración de código en entornos de investigación: con trayectorias de debugging y SWE en el dataset, puede analizar errores, proponer correcciones y explicar causas raíz en sesiones acotadas.
- Chat conversacional en ruso: el modelo incorpora datasets específicos en ruso (HelioAI/Helio-Reasoning-50K-RU, s85io/math-logic-ru, nvjob/GrandMaster-PRO-MINI-RU), lo que lo hace adecuado para asistentes conversacionales y soporte en ese idioma.
- Generación de contenido creativo y narrativa: entrenado con datasets de storytelling y roleplay (IlyaGusev/gpt_roleplay_realm, georgiyozhegov/stories), puede usarse para borradores de ficción, guiones o diálogos.
- Prototipado de razonamiento matemático y lógico: con OpenR1-Math-220k, NuminaMath-CoT y gsm8k en el linaje, sirve para experimentos educativos de resolución de problemas paso a paso, siempre con validación humana.
- Evaluación de adaptadores LoRA sobre Gemma 4: como checkpoint experimental, es útil para investigadores que quieran reproducir o comparar el efecto de ajustes LoRA de rango 16 en tareas agénticas y multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. Al ser un adaptador LoRA sobre google/gemma-4-E4B-it, los requisitos reales dependen del modelo base (tamaño de pesos no verificado en la información). El entrenamiento se realizó en una NVIDIA Tesla T4 (16 GB), lo que sugiere que la inferencia del modelo base cuantizado en 4 bits puede caber en GPUs de 16 GB o superiores.
- GPU recomendadas: Tesla T4 (objetivo de entrenamiento declarado), RTX 4090, A100, H100 para despliegues con mayor contexto o throughput.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 (24 GB) con cuantización del modelo base; no confirmado para GPUs de 8-12 GB.
- Opciones de despliegue: transformers con PEFT (cargando el adaptador sobre el modelo base), vLLM y TGI para servir el modelo fusionado; llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-Spark-7-825 | No disponible (adaptador LoRA sobre Gemma 4 E4B) | 2048 (entrenamiento) | Sin benchmarks publicados | Gemma | Hugging Face (adaptador PEFT) |
| google/gemma-4-E4B-it | No disponible en la información | No disponible | No disponible en la información | Gemma | Hugging Face (modelo base oficial) |
| cortex-ai-nova/NOVA-Spark-7-0102-early | No disponible | 2048 (entrenamiento) | Sin benchmarks publicados | Gemma | Hugging Face (checkpoint previo) |
| cortex-ai-nova/NOVA-Spark-7-650 | No disponible | No disponible | Sin benchmarks publicados | Gemma | Hugging Face (checkpoint previo) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental de investigación: el autor lo etiqueta como experimental y no ofrece evaluación independiente ni benchmarks; no debe asumirse calidad de producción.
- Riesgo de alucinación: sin datos de evaluación, el riesgo de respuestas incorrectas o inventadas es desconocido y potencialmente alto en dominios especializados.
- Contexto limitado: la longitud máxima de entrenamiento es de 2048 tokens, lo que restringe conversaciones largas, análisis de repositorios extensos y tareas agénticas multi-paso con historial amplio.
- Idiomas: la lista oficial de idiomas no está disponible; los tags apuntan a ruso e inglés, pero el soporte real de otros idiomas no está verificado.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que incluyen condiciones y restricciones de uso aceptable; es necesario revisarlos antes de desplegar.
- Datasets declarados sin verificación: la model card advierte explícitamente que la lista de datasets documenta fuentes configuradas y heredadas, no necesariamente procesadas en este checkpoint, por lo que las capacidades declaradas (tool calling, web, ruso) pueden estar poco representadas.
- Dependencia del modelo base: al ser un adaptador PEFT, el comportamiento final depende de google/gemma-4-E4B-it y de la correcta carga del adaptador; fusionar o cuantizar mal puede degradar el rendimiento.
- Sesgos conocidos: no disponibles; al entrenarse con datasets de conversación y roleplay, puede heredar sesgos de esas fuentes.
- Sin garantías de soporte: proyecto independiente con contacto vía Telegram; no hay hoja de ruta de mantenimiento ni SLA.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-825
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint previo: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-0102-early
- Checkpoint previo: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-650
- Contacto del autor: https://t.me/alexsem_just
