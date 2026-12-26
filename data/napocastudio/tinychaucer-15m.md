# napocastudio/tinychaucer-15m

## Resumen
TinyChaucer-15M es un modelo de lenguaje minúsculo (12,6 millones de parámetros reales) entrenado desde cero por napocastudio para generar texto en inglés medio (etiqueta de idioma `enm`). El objetivo es pedagógico: sirve como modelo de enseñanza que muestra todo el ciclo de preentrenamiento (limpieza de corpus, tokenizador BPE propio, empaquetado de secuencias, arquitectura estilo Llama y planificador Warmup-Stable-Decay) a una escala replicable en minutos. El autor lo entrenó en 87 segundos sobre una GPU L4 de Google Colab.

Usa arquitectura tipo Llama con RoPE, RMSNorm, SwiGLU y atención con consulta agrupada (6 cabezas de consulta y 2 de clave/valor), 6 capas, tamaño oculto 384 y contexto de 512 tokens, con embeddings de entrada y salida atados. El tokenizador es un BPE byte-level de 8.192 tokens entrenado sobre el propio corpus, lo que permite que letras como `þ` y grafías como *knyght* o *thurgh* tengan tokens propios. Se entrenó sobre 2,35 millones de tokens procedentes de 11 volúmenes de dominio público de Project Gutenberg.

Es relevante ahora porque el 23 de diciembre de 2026 se publicó junto con un tutorial para principiantes y un curso interactivo en el navegador, y está disponible en formato GGUF para Ollama (16 bits: 25 MB; q8_0: 14 MB). No es un modelo conversacional: es un modelo base que continúa texto en inglés medio y no sigue instrucciones ni conoce hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (RoPE, RMSNorm, SwiGLU, GQA 6/2) |
| Parametros totales | 12.587.904 (metadatos del Hub; la guia lo llama "15M") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF F16 y Q8_0; safetensors en precision original |
| Idiomas soportados | Ingles medio (`enm`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso de 6 capas con tamaño oculto 384, cabezas de atención en configuración GQA (6 de consulta y 2 de clave/valor) y embeddings de entrada y salida compartidos. El contexto máximo es de 512 tokens, adecuado para el corpus y el objetivo didáctico. El tokenizador es un BPE byte-level de 8.192 tokens entrenado sobre el propio corpus, de modo que `þ` y palabras como *knyght* o *thurgh* quedan como tokens individuales, mientras que el carácter `ȝ` se almacena como sus dos bytes UTF-8.

El entrenamiento usó 2,35 millones de tokens (unos 7,9 millones de caracteres tras limpieza) de 11 volúmenes de Project Gutenberg: Canterbury Tales, Morte Darthur (tomos 1 y 2), Sir Gawain, The Forme of Cury, Piers Plowman (dos volúmenes), tres volúmenes de Chaucer y Confessio Amantis de Gower. La limpieza eliminó cabeceras y licencias de Gutenberg, números de línea, marcadores de nota a pie y notas de variantes textuales de las ediciones de Skeat y Macaulay. No se eliminaron las introducciones ni los glosarios en inglés moderno, y Morte Darthur está en ortografía moderna, por lo que el modelo mezcla algo de inglés moderno con inglés medio. Los bloques de 512 tokens se barajaron y se dividieron 95/5 en entrenamiento y validación (las de validación provienen de los mismos libros). El planificador Warmup-Stable-Decay (WSD) se usó durante el entrenamiento; la fase final de decaimiento del LR (último 15 % de pasos) redujo la pérdida de validación de 4,04 a 3,84. El entrenamiento completo corrió en una GPU L4 de Google Colab durante 87 segundos. No consta el número exacto de pasos, la composición precisa por tipo de texto ni el uso de RLHF o DPO.

## Capacidades
- Continuación de texto en inglés medio: a partir de un inicio de verso, discurso o receta, prosigue la generación en ese idioma.
- Aprende la forma de textos concretos: por ejemplo, la estructura de las recetas de *The Forme of Cury*, con encabezados y grafías características.
- Modelo base sin instrucciones: no admite modos de chat ni etiquetas think, no sigue instrucciones ni responde preguntas.
- Sin tool calling ni function calling; sin capacidades de agente ni razonamiento multi-paso.
- Sin visión, audio ni otras modalidades.
- Multilingüismo limitado al inglés medio, con contaminación parcial de inglés moderno por las introducciones y glosarios incluidos en el corpus.
- Capacidad especial de valor didáctico: diseñado para inspeccionar tokenizador, empaquetado de secuencias y efecto del planificador WSD a pequeña escala.

## Casos de uso
- Enseñanza del ciclo completo de preentrenamiento de LLM: el modelo y su tutorial permiten reproducir limpieza de corpus, BPE propio, empaquetado de secuencias y WSD en una GPU L4 en menos de dos minutos, con la pérdida de validación como métrica de seguimiento.
- Exploración de tokenizadores de bajo recurso: el BPE byte-level de 8.192 tokens entrenado sobre el propio corpus sirve para comparar cómo se fragmentan grafías medievales (`þ`, `ȝ`, *knyght*) frente a tokenizadores modernos.
- Demostración de planificadores de LR: la caída de pérdida de validación de 4,04 a 3,84 en el 15 % final de pasos se puede replicar y comparar frente a un planificador coseno o constante.
- Generación decorativa de texto arcaico: para prototipos de juegos, interfaces o ejercicios de escritura creativa que necesiten fragmentos en inglés medio plausibles sin coste de inferencia.
- Ejecución local en dispositivos muy limitados: con GGUF Q8_0 (14 MB) o F16 (25 MB), se puede ejecutar en un portátil, una Raspberry Pi o incluso en el navegador vía el curso interactivo.
- Evaluación de infraestructura de inferencia: modelo suficientemente pequeño para comprobar flujos de descarga, carga y serving con transformers, vLLM, TGI, llama.cpp u Ollama sin consumir VRAM ni presupuesto.
- Ejercicio de análisis de errores: el mezclado de inglés moderno y medieval (por Malory y los glosarios) permite estudiar el impacto de la limpieza de corpus en la calidad del modelo.

## Benchmarks y rendimiento
La única métrica publicada es la pérdida de validación y su perplexidad, evaluada sobre el 5 % de bloques retenidos:

| Metrica | Valor |
|---|---|
| Perdida de validacion final | 3,839 |
| Perplexidad de validacion | 46,5 |
| Perdida antes del decaimiento final (ultimo 15 % de pasos) | 4,04 |
| Perdida tras el decaimiento final | 3,84 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks comparativos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: menos de 100 MB en F16 (12,6 M de parámetros), alrededor de 50 MB en Q8_0. El repo completo ocupa 0,1 GB.
- GPU recomendadas: ninguna en particular; se entrenó en una GPU L4 de Google Colab. Puede ejecutarse en cualquier GPU consumer o incluso en CPU.
- Cabe en cualquier GPU consumer, incluidos portátiles sin GPU dedicada; también en teléfonos, Raspberry Pi y navegador.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), GGUF con llama.cpp, Ollama (`ollama run napocastudio/tinychaucer` o `ollama run hf.co/napocastudio/tinychaucer-15m:F16`), TGI (compatible con endpoints) y vLLM por su arquitectura tipo Llama.
- Latencia y throughput: no se han publicado mediciones de inferencia en la informacion disponible. El tiempo de entrenamiento de 87 segundos en una L4 indica un coste computacional muy bajo, pero no equivale a métricas de decodificación.

## Comparativa con modelos similares
No se dispone de modelos comparables publicados con las mismas características (mismo tamaño, mismo idioma y entrenamiento from-scratch) en la informacion disponible. Por tamaño, los modelos tipo GPT-2 pequeño (124 M) o TinyStories están un orden de magnitud por encima en parámetros; las alternativas de corpus histórico en inglés medio suelen ser tokenizadores o modelos basados en BERT, no modelos generativos de 12,6 M. Por tanto, la comparación cuantitativa queda como "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyChaucer-15M | 12,6 M | 512 | Apache 2.0 | Hugging Face, Ollama, GGUF |
| Alternativas de tamano comparable | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es un modelo base, no un asistente: no sigue instrucciones, no mantiene conversaciones y no responde preguntas.
- No conoce hechos ni tiene memoria: la salida es una continuación estadística del texto, con alucinaciones frecuentes en cuanto a contenido histórico o factual.
- Corpus pequeño (2,35 M de tokens) y dominio estrecho (literatura y recetas medievales): fuera de ese dominio la calidad cae drásticamente y aparecen repeticiones y derivas.
- Mezcla de inglés moderno e inglés medio por la ortografía moderna de Morte Darthur y por las introducciones y glosarios de las ediciones incluidas en el corpus.
- Contexto de solo 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sesgo hacia el registro literario y religioso de las obras incluidas (Chaucer, Langland, Gower, Malory), con escasa representación de otros géneros.
- Sin datos sobre sesgos demográficos evaluados; la ausencia de métricas de seguridad es relevante si se usa en producción.
- Licencia Apache 2.0: permite uso comercial, pero el corpus de Project Gutenberg impone sus propias condiciones de uso y atribución sobre las obras originales.
- Los bloques de validación provienen de los mismos libros que el entrenamiento, por lo que la pérdida de validación de 3,839 sobreestima la generalización a texto nuevo.
- No se recomienda en producción para tareas reales de generación en inglés medio: es una herramienta formativa.

## Enlaces
- Hugging Face: https://huggingface.co/napocastudio/tinychaucer-15m
- Tutorial para principiantes (en el repositorio): tutorial/README.md
- Curso interactivo "How a language model works": https://learn.napoca.studio/hf/tinychaucer-15m
- Project Gutenberg, Canterbury Tales: https://www.gutenberg.org/ebooks/22120
- Project Gutenberg, Morte Darthur 1: https://www.gutenberg.org/ebooks/1251
- Project Gutenberg, Morte Darthur 2: https://www.gutenberg.org/ebooks/1252
- Project Gutenberg, Sir Gawain: https://www.gutenberg.org/ebooks/14568
- Project Gutenberg, The Forme of Cury: https://www.gutenberg.org/ebooks/8102
- Project Gutenberg, Piers Plowman 1: https://www.gutenberg.org/ebooks/43660
- Project Gutenberg, Piers Plowman 2: https://www.gutenberg.org/ebooks/43661
- Project Gutenberg, Chaucer vol. 1: https://www.gutenberg.org/ebooks/43089
- Project Gutenberg, Chaucer vol. 2: https://www.gutenberg.org/ebooks/44833
- Project Gutenberg, Chaucer vol. 3: https://www.gutenberg.org/ebooks/45027
- Project Gutenberg, Confessio Amantis: https://www.gutenberg.org/ebooks/266
- Ollama: `ollama run napocastudio/tinychaucer`
