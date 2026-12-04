# CallMitraAI/Mitra-0.6B-Base

## Resumen

Mitra-0.6B-Base es un modelo de lenguaje causal preentrenado desde cero por CallMitra AI, con 574.685.184 parámetros totales (unos 0,57 mil millones). Está diseñado para inglés y diez lenguas de la India (hindi, bengalí, maratí, telugu, tamil, guyaratí, canarés, malabar, oriya y panyabí), con una ventana de contexto de hasta 32.768 tokens. Se distribuye como pesos abiertos bajo licencia Apache-2.0 y es compatible con la clase `Qwen3ForCausalLM` de transformers, aunque sus pesos se inicializaron de forma aleatoria y se entrenaron desde cero.

El modelo resuelve el problema de disponer de una base lingüística multilingüe para lenguas indias con un coste computacional reducido: 0,44 mil millones de parámetros no de embeddings y embeddings atados de 0,13 mil millones. Su vocabulario personalizado de 131.072 tokens, con BPE a nivel de byte ajustado para escrituras índicas, busca una tokenización eficiente en esos idiomas, algo que los tokenizadores centrados en inglés suelen penalizar.

Es relevante ahora porque cubre un hueco poco frecuente: un modelo base pequeño, entrenado desde cero y con contexto largo (32K), pensado como punto de partida para ajuste fino y para el modelo de chat/instruct derivado (Mitra-0.6B). No obstante, sus resultados en benchmarks son propios de un modelo de escala reducida y de un presupuesto de entrenamiento de aproximadamente 32.500 millones de tokens, por lo que debe evaluarse como base, no como asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, compatible con `Qwen3ForCausalLM`; GQA, QK-Norm, SwiGLU |
| Parametros totales | 574.685.184 (~0,57B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (`rope_theta=1.000.000`) |
| Tipos de cuantizacion | No disponible en la model card del modelo base; existen GGUF del modelo de chat (Mitra-0.6B-GGUF) |
| Idiomas soportados | en, hi, bn, mr, te, ta, gu, kn, ml, or, pa |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); repo de 1,1 GB |

Datos adicionales: tamaño oculto 1.024, anchura FFN 3.072, 28 capas, 16 cabezas de consulta y 8 cabezas KV con `head_dim=128`, vocabulario de 131.072 tokens, parámetros no de embeddings 440.467.456 y embeddings atados 134.217.728.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso con atención de consultas agrupadas (GQA de 16 cabezas de consulta y 8 de clave/valor), normalización QK y FFN con SwiGLU. Usa embeddings atados y un tokenizador BPE a nivel de byte personalizado, ajustado para escrituras índicas e inglés, con 131.072 entradas. La ventana de contexto se extiende hasta 32.768 tokens mediante `rope_theta=1.000.000`.

El entrenamiento se realizó desde inicialización aleatoria con un total de aproximadamente 32.500 millones de tokens, en tres fases: preentrenamiento, annealing de calidad y extensión de contexto largo a 32K. La model card cita como recursos upstream, entre otros, Qwen3-30B-A3B y Qwen3.6-35B-A3B (Apache-2.0), Sangraha, BPCC y Aksharantar de AI4Bharat, FineWeb-2, FineWeb-Edu, FinePDFs, FineMath y SmolLM-Corpus, dclm-baseline-1.0, OpenWebMath, InfiWebMath, starcoderdata, Wikipedia y conjuntos de instrucciones como aya_dataset, smoltalk2, OpenMathReasoning, HelpSteer3, Nemotron-Post-Training-Dataset-v1, Nemotron-Personas-India, OASST-T y Dolly-T. No se detalla en la información disponible la composición exacta por porcentajes ni si se aplicaron fases de RLHF o DPO en este modelo base.

## Capacidades

- Generación de texto por continuación: es un modelo base preentrenado, pensado para completar secuencias, no para seguir instrucciones de forma nativa.
- Cobertura multilingüe para inglés y diez lenguas indias: hindi, bengalí, maratí, telugu, tamil, guyaratí, canarés, malabar, oriya y panyabí.
- Contexto largo de hasta 32.768 tokens, con extensión específica de contexto entrenada.
- Tokenización eficiente para escrituras índicas gracias al vocabulario personalizado de 131.072 tokens.
- Punto de partida para ajuste fino supervisado, continuación de dominio y adaptación a tareas concretas.
- No incluye de forma nativa modo de razonamiento con etiquetas think, tool calling ni function calling; esas capacidades corresponden al modelo de chat derivado Mitra-0.6B según la model card.
- No se documentan capacidades de visión, audio ni agentes multi-paso en este modelo base.

## Casos de uso

- Ajuste fino para asistentes en lenguas indias: al partir de un modelo base con vocabulario ajustado a escrituras índicas y 32K de contexto, sirve para entrenar tareas de resumen o extracción sobre documentos en hindi, tamil o bengalí con menos tokens consumidos por palabra.
- Continuación de texto en dominios locales: generación de borradores de noticias, descripciones de producto o contenido editorial en inglés e idiomas indios, usando el modelo como base de continuación y validando la salida con revisión humana.
- Investigación en tokenización multilingüe: su BPE de 131.072 tokens permite estudiar la eficiencia de tokenización entre escrituras latinas y brahmicas, comparando fertilidad y coste por token.
- Base para modelos de chat pequeños: es el punto de partida declarado del modelo Mitra-0.6B, por lo que resulta adecuado para reproducir o extender pipelines de ajuste instructivo y de alineación.
- Experimentación académica con recursos limitados: con 0,57B de parámetros y pesos en safetensors de 1,1 GB, se puede entrenar y evaluar en una sola GPU consumer, lo que facilita la investigación reproducible en lenguas de bajos recursos.
- Evaluación de contexto largo en lenguas indias: la ventana de 32K y la prueba de recuperación de aguja permiten estudiar la degradación de la recuperación de información en documentos largos multilingües.
- Generación aumentada por recuperación (RAG) en fase de prototipo: combinado con un índice documental, se puede usar para probar la calidad de respuestas extractivas en varios idiomas antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados el 30 de noviembre de 2026 con intervalos de confianza bootstrap del 95 % (±h), 5-shot salvo indicación, y mejor resultado entre Cloze y Letter MCF:

| Benchmark | Resultado (± IC 95 %) | Muestras (n) |
|---|---|---|
| Belebele Indic (media de 10 idiomas) | 30,5 ±0,9 % | 9.000 |
| Belebele en | 37,9 ±3,3 % | 900 |
| ARC Indic (Okapi), media de 8 idiomas | 25,9 ±0,9 % | 9.224 |
| HellaSwag Indic (Okapi, 0-shot), media de 8 idiomas | 30,5 ±0,3 % | 71.672 |
| Global PIQA Indic (0-shot), media de 10 idiomas | 24,4 ±2,6 % | 1.030 |
| Global PIQA en (0-shot) | 29,1 ±8,7 % | 103 |
| XStoryCloze (hi, te) | 57,0 ±1,8 % | 3.022 |
| XStoryCloze (en) | 62,1 ±2,4 % | 1.511 |
| MMLU | 30,3 ±0,8 % | 14.042 |
| ARC-Easy | 62,4 ±2,0 % | 2.376 |
| ARC-Challenge | 30,6 ±2,6 % | 1.172 |
| HellaSwag | 40,7 ±1,0 % | 10.042 |
| PIQA | 65,2 ±2,2 % | 1.838 |
| WinoGrande | 53,0 ±2,8 % | 1.267 |
| Recuperación de aguja fija, 4k / 8k / 16k / 32k | 56,0 % / 52,0 % / 58,0 % / 46,0 % (±14 %) | 50 por longitud |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,2 GB para los pesos, más memoria para caché KV y activaciones; en la práctica, entre 2 y 4 GB según longitud de contexto y lote.
- En cuantización de 8 bits: alrededor de 0,6 GB de pesos; en 4 bits: alrededor de 0,3 GB, aunque la model card del modelo base no publica cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contexto corto, como RTX 3060, RTX 4060 o superiores; A100 y H100 no son necesarias para inferencia, aunque pueden usarse para mayor throughput.
- Cabe holgadamente en GPU consumer: RTX 3060/4060/4070/4080/4090, e incluso en iGPU o CPU con cuantización de 4 bits mediante llama.cpp.
- Opciones de despliegue: transformers (>=4.51.0) con `AutoModelForCausalLM`, text-generation-inference (la model card incluye la etiqueta `text-generation-inference`), vLLM y llama.cpp/Ollama si se convierten los pesos a GGUF (existen GGUF del modelo de chat, no del base).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Mitra-0.6B-Base | 0,57B | 32.768 | en + 10 índicos | Apache-2.0 | Entrenado desde cero, base para Mitra-0.6B |
| Qwen3-0.6B | 0,6B (aproximado) | No disponible en esta ficha | Multilingüe amplio | Apache-2.0 | Arquitectura compatible; referencia upstream citada por el autor |
| SmolLM2-360M | 0,36B | No disponible en esta ficha | Principalmente inglés | Apache-2.0 | Corpus SmolLM citado como fuente upstream |
| Gemma 3 270M | 0,27B | No disponible en esta ficha | Multilingüe | Términos de Gemma | Alternativa pequeña, no comparable directamente por licencia |

No se dispone de datos de rendimiento comparativos publicados en la información proporcionada para establecer una comparación cuantitativa fiable con estos modelos.

## Limitaciones y advertencias

- Es un modelo base, no un asistente: no sigue instrucciones de forma fiable ni mantiene diálogos; para chat o tool calling debe usarse el modelo Mitra-0.6B.
- Rendimiento bajo en benchmarks de conocimiento y razonamiento (MMLU 30,3 %, ARC-Challenge 30,6 %), coherente con su escala y con un presupuesto de entrenamiento de unos 32.500 millones de tokens; no es adecuado para tareas que exijan razonamiento complejo sin ajuste fino.
- Recuperación en contexto largo moderada: entre el 46 % y el 58 % en la prueba de aguja fija, con intervalos de confianza amplios (±14 %), lo que indica fiabilidad limitada en 32K.
- Riesgo de alucinación y de generar contenido factualmente incorrecto, especialmente fuera de los dominios cubiertos por sus datos de entrenamiento.
- Cobertura desigual entre idiomas: los resultados en lenguas índicas son inferiores a los de inglés en varias pruebas (por ejemplo, Belebele Indic 30,5 % frente a Belebele en 37,9 %).
- Sesgos potenciales heredados de los corpus upstream (web, Wikipedia, conjuntos de instrucciones y datos sintéticos de personas), no auditados en la información disponible.
- Licencia Apache-2.0 para los pesos y el tokenizador, pero los recursos upstream conservan sus propias licencias y avisos de atribución, incluidas CC-BY-SA-3.0 y términos específicos de código; debe revisarse su cumplimiento en uso comercial.
- No se documentan evaluaciones de seguridad, red teaming ni filtros de contenido; en producción requiere moderación externa.
- Fecha de creación del repositorio en diciembre de 2026 y cero descargas en el momento de la consulta: ecosistema y validación comunitaria aún inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CallMitraAI/Mitra-0.6B-Base
- Modelo de chat/instruct: https://huggingface.co/CallMitraAI/Mitra-0.6B
- Cuantizaciones GGUF del chat: https://huggingface.co/CallMitraAI/Mitra-0.6B-GGUF
- Licencia: https://huggingface.co/CallMitraAI/Mitra-0.6B-Base/blob/main/LICENSE
- Repositorio de Qwen (arquitectura compatible): https://github.com/QwenLM/Qwen3
- AI4Bharat (Sangraha, BPCC, Aksharantar, IndicTrans2): https://github.com/AI4Bharat
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- The Stack / starcoderdata: https://huggingface.co/datasets/bigcode/starcoderdata
