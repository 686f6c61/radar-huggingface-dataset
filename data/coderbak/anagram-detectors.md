# CoderBak/anagram-detectors

## Resumen

Anagram-detectors es un conjunto de clasificadores de detección de autoría (authorship detection) desarrollado por CoderBak, orientado a determinar si un texto en inglés ha sido generado por IA, escrito por humanos o es una mezcla de ambos. El repositorio, de 4,7 GB, publica dos checkpoints principales con backbones distintos: uno basado en el encoder jhu-clsp/ettin-encoder-400m (release por defecto) y otro basado en Qwen/Qwen3.5-0.8B-Base.

El modelo no es un generador de texto, sino un sistema de scoring que analiza pasajes de prosa en inglés y emite un veredicto a nivel de documento (Human, AI o Mixed) ponderando los caracteres generados por IA al 100 % y los asistidos por IA al 50 %. Incluye un pipeline de preprocesado que renderiza Markdown, elimina bloques duplicados o no soportados y filtra pasajes de al menos 50 palabras.

Su relevancia radica en el contexto de detección de contenido sintético: los checkpoints de noviembre de 2026 se entrenaron con generadores de una amplia lista de proveedores (Anthropic, OpenAI, Google, Meta, DeepSeek, Qwen, xAI, entre otros), lo que lo convierte en una herramienta especializada para auditar texto producido por múltiples familias de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (backbone jhu-clsp/ettin-encoder-400m) o decoder-based (backbone Qwen/Qwen3.5-0.8B-Base), según checkpoint |
| Parametros totales | 400M (checkpoint ettin) / 0,8B (checkpoint qwen3.5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en); el scorer rechaza entradas que no sean inglés |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repo ocupa 4,7 GB; se mencionan checkpoints en ramas) |

## Arquitectura y entrenamiento

El sistema se compone de dos releases principales con backbones diferenciados: el checkpoint por defecto emplea jhu-clsp/ettin-encoder-400m, un encoder de 400 millones de parámetros, mientras que el release alternativo usa Qwen/Qwen3.5-0.8B-Base, un modelo de 0,8 mil millones de parámetros. Ambos actúan como clasificadores de autoría sobre pasajes de texto en inglés.

Los datos de entrenamiento de los releases del 28 de noviembre de 2026 provienen de generadores de una docena de proveedores: Anthropic (claude-haiku-5.5, claude-opus-5.5, claude-sonnet-5.5), DeepSeek (deepseek-v4.1-flash-1017), Google (gemini-2.5-flash, gemini-3.8-flash, gemini-4-argon, gemini-4-carbon, gemini-4-neon), Meta (llama-3.3-70b-instruct, muse-spark-1.3), Moonshot AI (kimi-k2.6, kimi-k3.1-pro), NVIDIA (nemotron-3.5-super-vl), OpenAI (gpt-4.1, gpt-5.6-sol, gpt-6-astra, gpt-6-luna, gpt-6.1-sol, gpt-6.1-terra, gpt-6.2-astra, gpt-6.2-sol, gpt-oss-120b), Qwen (qwen4-max), StepFun (step-5-preview), Thinking Machines (inkling-2-mini), xAI (grok-4.7) y Z.ai (glm-5.3-flash). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

El pipeline de inferencia incluye un filtro de prosa que renderiza Markdown, elimina bloques duplicados y no soportados, y verifica longitud (mínimo 50 palabras por pasaje) y repetición. Los pasajes elegibles se puntúan de forma independiente y el veredicto del documento agrega los caracteres etiquetados, marcando como `na` los caracteres excluidos.

## Capacidades

- Clasificación de autoría de texto en inglés con tres etiquetas de documento: Human, AI y Mixed.
- Scoring a nivel de pasaje con agregación ponderada de caracteres (IA al 100 %, asistencia IA al 50 %).
- Umbrales definidos: cuota de IA ≤ 10 % → Human; ≥ 80 % → AI; intermedio → Mixed.
- Preprocesado integrado de prosa: renderizado de Markdown, detección de bloques duplicados o no soportados, filtrado por longitud mínima (50 palabras) y repetición.
- Soporte de entradas en prosa, Markdown y HTML envuelto en bloques (con `--source-id html`).
- Soporte de texto preextraído por pipeline de corpus (`--source-id corpus_prose`) y de extractores específicos por editorial.
- Salida en JSON con decisión del filtro y razones bajo `preprocessing`.
- Detección de idioma previa a la inferencia: entradas no inglesas se rechazan con veredicto nulo.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento.

## Casos de uso

- Auditoría editorial de manuscritos: el modelo permite clasificar artículos o capítulos en inglés y obtener una cuota de caracteres generados por IA, útil para revistas y editoriales que exigen declarar el uso de IA.
- Moderación de contenido en plataformas: integrado en un pipeline de revisión, puntúa pasajes de prosa y marca documentos con cuota de IA ≥ 80 % para revisión humana, reduciendo la carga manual.
- Detección de ensayos generados por IA en entornos educativos: el scoring por pasajes permite señalar tramos concretos y agregar un veredicto de documento con umbrales explícitos (10 % / 80 %).
- Verificación de atribución en datasets de investigación: al entrenarse con generadores de múltiples proveedores, sirve para etiquetar corpus mixtos y estimar la proporción de texto sintético.
- Análisis forense de contenido web: el soporte de HTML y Markdown con extractores por editorial facilita auditar páginas y feeds que mezclan prosa renderizada con bloques estructurados.
- Control de calidad en pipelines de generación aumentada: permite monitorizar si el texto final de un flujo LLM contiene tramos de asistencia IA por encima del umbral aceptado antes de publicarlo.
- Investigación sobre detección de autoría: los dos backbones (encoder de 400M y base de 0,8B) permiten comparar enfoques de clasificación sobre el mismo conjunto de generadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo ocupa 4,7 GB, lo que sugiere pesos en algún formato no especificado; para un encoder de 400M se esperaría una huella inferior a 2 GB en fp16, y para un modelo de 0,8B en torno a 1,6 GB en fp16, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamaño, ambos backbones caben en GPUs de consumo (RTX 3060, RTX 4090), aunque no hay datos oficiales.
- Cabe en consumer GPU: previsiblemente sí para ambos checkpoints, sin confirmación del autor.
- Opciones de despliegue: el repositorio incluye `inference.py` y `requirements.txt` para ejecución local con Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, los detectores de texto generado por IA suelen publicarse con backbones encoder de 100M-400M o modelos base de menos de 1B; no obstante, no se han facilitado datos de rendimiento ni de licencia de alternativas que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoderBak/anagram-detectors (ettin) | 400M | No disponible | No disponible | No disponible | Hugging Face |
| CoderBak/anagram-detectors (qwen3.5) | 0,8B | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de detección de autoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés: el scorer rechaza entradas en otros idiomas con veredicto nulo, por lo que no es utilizable para contenido en castellano u otras lenguas.
- Requiere pasajes de al menos 50 palabras; textos cortos o fragmentados quedan fuera del scoring.
- Los umbrales (10 % Human, 80 % AI) son heurísticos y pueden producir falsos positivos en textos humanos con estilo muy formal o falsos negativos en texto IA editado.
- La ponderación al 50 % de los caracteres asistidos por IA introduce una decisión de diseño que puede no reflejar la normativa de cada institución.
- Riesgo de alucinación no aplica como en un generador, pero sí de clasificación errónea: no se han publicado métricas de precisión, recall ni tasas de error.
- Sesgos conocidos: no disponibles; al entrenarse con una lista concreta de generadores, el detector puede generalizar peor frente a modelos no incluidos en el conjunto de entrenamiento.
- Licencia no disponible: no se puede confirmar si se permite uso comercial ni bajo qué condiciones; conviene verificar antes de integrarlo en producción.
- Los releases están etiquetados como "research" en los nombres de rama, lo que sugiere que no son versiones estables de producción.
- No se especifican formatos de pesos ni requisitos de cuantización, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CoderBak/anagram-detectors
- Rama por defecto (2026-11-28-400m-ettin_research): https://huggingface.co/CoderBak/anagram-detectors/tree/2026-11-28-400m-ettin_research
- Rama alternativa (2026-11-28-0.8b-qwen3.5_research): https://huggingface.co/CoderBak/anagram-detectors/tree/2026-11-28-0.8b-qwen3.5_research
- Rama anterior (2026-11-14-400m-research): https://huggingface.co/CoderBak/anagram-detectors/tree/2026-11-14-400m-research
- Backbone ettin: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Backbone Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
