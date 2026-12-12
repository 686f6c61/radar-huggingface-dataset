# meridianal/FinAI

## Resumen
FinAI (Meridian.AI) es un modelo de lenguaje especializado en finanzas desarrollado por meridianal, un proyecto de investigación centrado en aprendizaje continuo. Se construye sobre Qwen3-0.6B-Base, un transformer causal de 596 millones de parámetros (440M entrenados, con embeddings atados congelados), y se reentrena cada hora sobre un mix curado de datos financieros, matemáticos y de instrucciones generales. La innovación principal no es el tamaño, sino el ciclo de entrenamiento: utiliza Elastic Weight Consolidation (EWC) para mitigar el olvido catastrófico entre sesiones sucesivas, ejecutándose de forma desatendida en runners de CPU gratuitos de GitHub Actions.

El modelo resuelve un problema concreto de ingeniería: cómo mantener actualizado un LLM de dominio sin reentrenar desde cero ni degradar el conocimiento previo. Con una ventana de contexto de 32.768 tokens (aunque entrenado a 768), está pensado para tareas de NLP financiero como análisis de sentimiento, extracción de entidades, respuesta a preguntas sobre documentos regulatorios o clasificación ESG.

Es relevante ahora porque demuestra un patrón de despliegue de bajo coste (CPU, CI/CD, NPUs Snapdragon X) para modelos de dominio, y porque la versión 1.1.0 (diciembre de 2026) migró de Qwen2.5-0.5B a Qwen3-0.6B-Base reiniciando el entrenamiento. Su licencia MIT y su compatibilidad con `transformers` estándar lo hacen accesible para experimentación, aunque su escala lo limita a tareas acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, 28 capas, hidden 1.024, GQA 16/8) |
| Parametros totales | 596M (440M entrenados; embeddings atados congelados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrenado a 768) |
| Tipos de cuantizacion | no disponible (pesos en float32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (subcarpeta `checkpoint`) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only estándar de la familia Qwen3, con 28 capas, dimensión oculta de 1.024 y atención con grouped-query attention (16 cabezas de consulta, 8 de clave/valor). No requiere `trust_remote_code=True` y funciona con `transformers>=5.0`. El objetivo de entrenamiento es causal LM con la pérdida calculada únicamente sobre las respuestas (los prompts están enmascarados), usando la plantilla `### Instruction: / ### Response:`.

El entrenamiento es continuo: cada hora, un pipeline en GitHub Actions (CPU) hace streaming de un mix ponderado de datos. Desde la v1.2.0, la composición es 57% `Josephgflowers/Finance-Instruct-500k` (instrucciones financieras, QA, NER, sentimiento), 26% `HuggingFaceTB/smoltalk2` (smol-magpie-ultra, instrucciones generales y matemáticas) y 17% de datasets de FinanceMTEB (FOMC, FinSent, financial_phrasebank, FiQA_ABSA, SemEval-2017, ESG, FLS). La innovación técnica es el uso de EWC con Fisher diagonal (top-8% de parámetros, λ=200) para limitar el olvido entre sesiones. El dtype de entrenamiento es float32.

## Capacidades
- Generación de texto causal en inglés con especialización financiera.
- Respuesta a preguntas sobre conceptos financieros (por ejemplo, diferencia entre yield to maturity y cupón).
- Análisis de sentimiento financiero y clasificación de textos (entrenado con financial_phrasebank, FinSent, FiQA_ABSA).
- Extracción de entidades nombradas (NER) en contexto financiero.
- Clasificación ESG y procesamiento de comunicados de la FOMC.
- Razonamiento matemático básico e instrucciones generales (26% del mix de smoltalk2).
- Aprendizaje continuo: el checkpoint se actualiza cada hora sin reentrenar desde cero.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso
- Análisis de sentimiento de noticias financieras: el modelo puede clasificar titulares y comunicados (FOMC, prensa económica) gracias a su entrenamiento específico con financial_phrasebank y FinSent, integrándose en pipelines de ingesta de noticias.
- Extracción de entidades en informes: usar la plantilla de instrucción para identificar empresas, tickers, importes y fechas en documentos financieros, aprovechando el entrenamiento en NER del dataset Finance-Instruct-500k.
- Respuesta a preguntas sobre productos financieros: un asistente interno que explique conceptos como duración de bonos o ratios contables, con la ventaja de actualizarse horariamente vía CI.
- Clasificación ESG de memorias corporativas: el modelo se ha entrenado con el dataset ESG de FinanceMTEB y puede etiquetar fragmentos según criterios ambientales, sociales y de gobernanza.
- Prototipado de bajo coste en CPU: al ejecutarse en runners de GitHub Actions y en NPUs Snapdragon X, sirve para experimentar con fine-tuning continuo sin GPUs dedicadas.
- Investigación en olvido catastrófico: el checkpoint y el pipeline EWC (λ=200, Fisher top-8%) son un banco de pruebas reproducible para estudiar aprendizaje continuo en dominios especializados.
- Filtrado y enrutamiento de documentos regulatorios: con 32.768 tokens de contexto, puede procesar comunicados largos de la FOMC y resumir o clasificar secciones relevantes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 596M parámetros en float32, aproximadamente 2,4 GB de pesos; en float16 o bfloat16, unos 1,2 GB; en cuantización de 8 bits, alrededor de 0,6 GB, y en 4 bits, unos 0,3 GB (estimaciones teóricas a partir del número de parámetros; el autor no publica cifras).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente en float16; para float32 se recomiendan 6 GB o más (RTX 3060, A100, H100).
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs modernas, e incluso en CPU.
- Opciones de despliegue: `transformers` (versión >=5.0, sin `trust_remote_code`), y por ser un checkpoint Qwen3 estándar es compatible con vLLM, llama.cpp, Ollama y TGI, aunque el autor solo documenta `transformers` y ejecución en NPUs Snapdragon X.
- Latencia y throughput: no disponibles. El autor documenta entrenamiento en CPU (GitHub Actions) e inferencia local en NPU, pero no publica métricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinAI (meridianal) | 596M | 32.768 (entrenado a 768) | Finanzas + aprendizaje continuo (EWC) | MIT | Hugging Face |
| Qwen3-0.6B-Base | 596M | 32.768 | Generalista | Apache 2.0 (según el modelo base) | Hugging Face |
| FinGPT (variantes) | variable (desde ~1B) | variable | Finanzas | variable (MIT en algunas variantes) | Hugging Face / GitHub |
| FinBERT | ~110M | 512 | Sentimiento financiero (encoder) | Apache 2.0 | Hugging Face |

La comparación con FinGPT y FinBERT es orientativa: FinAI se distingue por el ciclo de reentrenamiento horario con EWC y por su licencia MIT, pero su escala (596M) es menor que la de muchos modelos financieros de 7B o más. Los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias
- Solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Riesgo de alucinación: el autor advierte explícitamente de posibles errores factuales; el modelo es experimental y de investigación.
- No constituye asesoramiento financiero: el autor prohíbe usar las salidas para decisiones financieras reales o ejecución de operaciones.
- Contexto de entrenamiento limitado a 768 tokens, aunque la ventana arquitectónica sea de 32.768; el rendimiento en contextos largos no está validado.
- Sesgos: al entrenarse con datasets financieros y de instrucciones generales, puede heredar sesgos de esas fuentes; no se documentan evaluaciones de sesgo.
- Escala reducida (596M): capacidad de razonamiento y conocimiento limitados frente a modelos de 7B o más.
- El tamaño del repositorio (2.210,2 GB) sugiere un historial de commits muy voluminoso con checkpoints antiguos de Qwen2.5; conviene descargar solo la subcarpeta `checkpoint`.
- El aprendizaje continuo horario implica que el modelo cambia con el tiempo; los resultados no son reproducibles entre fechas sin fijar una revisión concreta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/meridianal/FinAI
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio y documentación: https://github.com/MeridianAlgo/FinAI
- Guía de ejecución en NPU: https://github.com/MeridianAlgo/FinAI/blob/main/docs/npu.md
- Documentación del pipeline de entrenamiento: https://github.com/MeridianAlgo/FinAI/blob/main/docs/training_pipeline.md
- Dataset Finance-Instruct-500k: https://huggingface.co/datasets/Josephgflowers/Finance-Instruct-500k
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Datasets FinanceMTEB (FOMC, FinSent, financial_phrasebank, FiQA_ABSA, ESG): https://huggingface.co/FinanceMTEB
