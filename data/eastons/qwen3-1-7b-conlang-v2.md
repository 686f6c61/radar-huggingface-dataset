# EastonS/qwen3-1.7b-conlang-v2

## Resumen
EastonS/qwen3-1.7b-conlang-v2 es un ajuste fino (fine-tuning) del modelo Qwen3-1.7B, desarrollado por EastonS, especializado en el aprendizaje y la traducción de lenguas construidas (conlangs) o idiomas inventados a partir de una gramática y un glosario proporcionados en el propio prompt. El modelo resuelve una tarea concreta de razonamiento lingüístico y multilinguo estructurado: a partir de reglas gramaticales explícitas y un vocabulario dado, deduce la traducción de una frase, paso a paso.

Con 1.720.574.976 parámetros, está orientado a ejecutarse en GPU de consumo y se ha entrenado con refuerzo por GRPO (Group Relative Policy Optimization) sobre datos propios de puzzles y trazas de razonamiento. Frente a la versión anterior del ajuste, ofrece respuestas aproximadamente 11 veces más cortas con una precisión similar (14,2 % frente a 14,6 % en el benchmark de puzzles), lo que reduce mucho el coste de inferencia. Su relevancia actual radica en ser un modelo pequeño y desplegable en local para investigaciones en lingüística computacional, evaluación de razonamiento simbólico y experimentos de generalización fuera de distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal autoregresivo (base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 8192 tokens en despliegue recomendado (vLLM `--max-model-len 8192`); el contexto nativo del base Qwen3-1.7B no se indica en la información disponible |
| Tipos de cuantizacion | No disponible explícitamente; al estar en safetensors permite cuantización estándar (GGUF/AWQ/GPTQ) con herramientas externas no listadas |
| Idiomas soportados | Inglés (en) en los prompts y salidas; el modelo procesa gramáticas y vocabulario de lenguas inventadas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-1.7B, un transformer causal denso de 1.720.574.976 parámetros. Sobre esa base se ha aplicado un ajuste fino orientado a la tarea de traducción de conlangs, seguido de entrenamiento con refuerzo mediante GRPO (Group Relative Policy Optimization), una variante de RLHF sin modelo crítico separado que optimiza directamente la recompensa de las respuestas generadas.

Los datos de entrenamiento provienen de dos conjuntos propios del autor: `EastonS/conlang-translation-puzzles`, con puzzles de gramática-glosario-frase, y `EastonS/conlang-reasoning-traces`, con trazas de razonamiento paso a paso. El formato de entrenamiento exige que el modelo razone explícitamente antes de emitir la respuesta dentro de etiquetas answer. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada ni si se emplearon otras técnicas como DPO.

## Capacidades
- Traducción de lenguas construidas (conlangs) a inglés a partir de gramática y glosario dados en el prompt.
- Razonamiento explícito paso a paso con etiquetas think antes de la respuesta final (etiquetas think).
- Salida final delimitada con etiquetas answer, conforme al formato de entrenamiento.
- Generación de texto general en inglés heredada del modelo base Qwen3-1.7B.
- Manejo de formatos estructurados de prompt: reglas gramaticales, listas de palabras y ejemplos de frase.
- Capacidad de derivar reglas morfológicas y sintéticas a partir de descripciones (orden de palabras, afijos, marcadores, preguntas, cláusulas relativas en los ejemplos mostrados).
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso ni visión en la información disponible.

## Casos de uso
- Investigación en lingüística computacional: el modelo puede evaluarse como sujeto de pruebas para estudiar generalización simbólica y aprendizaje few-shot de gramáticas inventadas, ya que su tarea está acotada y reproducible con datasets públicos del autor.
- Generación de material didáctico de idiomas: dado un sistema gramatical inventado, se puede usar para traducir frases de práctica y generar soluciones explicadas paso a paso, útil en cursos de lingüística o juegos de construcción de idiomas.
- Evaluación de técnicas de razonamiento con RL: al basarse en GRPO, sirve como referencia experimental para comparar distancia entre respuestas cortas y largas en tareas de deducción, con las métricas de precisión y longitud documentadas por el autor.
- Prototipos de traducción de lenguas muy minoritarias o no estándar: el enfoque (reglas + glosario en el prompt) es aplicable a dominios con gramática formalizada y poco corpus, siempre que se respete el formato de prompt del modelo.
- Benchmarking local en GPU de consumo: con 1,7 mil millones de parámetros, permite reproducir experimentos de razonamiento en equipos modestos para validar pipelines de evaluación antes de escalar a modelos mayores.
- Demostración interactiva y desarrollo de aplicaciones de puzzles lingüísticos: el autor mantiene un Space de demostración; el modelo puede integrarse en una app que presente un idioma inventado y compruebe la traducción del usuario comparando con la salida del modelo.
- Filtrado y anotación de datasets de conlangs: para conjuntos donde haya pares gramática-frase, el modelo puede proponer traducciones cortas (mediana de 406 tokens en el benchmark) que sirvan como preanotaciones revisables.

## Benchmarks y rendimiento
Datos publicados en la model card sobre 2.176 puzzles nuevos y resultado del modelo base:

| Modelo | Precisión en puzzles | Longitud mediana de respuesta (tokens) |
|---|---|---|
| Qwen3-1.7B (base) | 0,4 % | 4609 |
| qwen3-1.7b-conlang (versión anterior) | 14,6 % | 4295 |
| qwen3-1.7b-conlang-v2 (este modelo) | 14,2 % | 406 |
| qwen3-1.7b-conlang-v3 (versión posterior) | 21,7 % | No disponible |
| qwen3-4b-conlang (4B) | 26,2 % | No disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 3,4 GB solo de pesos más overhead de activaciones y caché KV; en cuantización 8 bits en torno a 1,8-2 GB y en 4 bits en torno a 1-1,5 GB (estimación estándar para 1,72 B parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 sin cuantizar; RTX 3060/4060/4090, A100, H100 son válidas; el autor indica que "funciona en una GPU de gaming ordinaria".
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB) y modelos superiores; incluso en GPUs de 6-8 GB con cuantización.
- Opciones de despliegue: transformers (código de ejemplo del autor), vLLM con `vllm serve EastonS/qwen3-1.7b-conlang-v2 --max-model-len 8192`, y Text Generation Inference (tag `text-generation-inference`); compatible con endpoints.
- Latencia y throughput: no disponibles de forma publicada; como referencia indirecta, la reducción de longitud mediana de respuesta a 406 tokens (frente a 4295 de la versión anterior) implica un coste de decodificación aproximadamente 10 veces menor en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en puzzles conlang | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EastonS/qwen3-1.7b-conlang-v2 | 1,72 B | 8192 (despliegue) | 14,2 % | Apache 2.0 | Hugging Face |
| EastonS/qwen3-1.7b-conlang-v3 | 1,72 B (base Qwen3-1.7B) | No disponible | 21,7 % | No disponible | Hugging Face |
| EastonS/qwen3-1.7b-conlang (v1) | 1,72 B | No disponible | 14,6 % | No disponible | Hugging Face |
| EastonS/qwen3-4b-conlang | ~4 B | No disponible | 26,2 % | No disponible | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,72 B | No disponible en la información | 0,4 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Existe una versión más reciente, EastonS/qwen3-1.7b-conlang-v3, con mejor precisión (21,7 % frente a 14,2 %) en 2.176 puzzles; para nuevos proyectos conviene evaluar v3 antes que v2.
- Precisión absoluta baja: solo el 14,2 % de los puzzles se resuelven correctamente, por lo que no es fiable como traductor automático de lenguas inventadas sin verificación humana.
- El modelo está entrenado para un formato muy específico de prompt (gramática, glosario, ejemplos, frase y petición de respuesta dentro de etiquetas answer); otros formatos pueden degradar el resultado.
- Idiomas soportados únicamente inglés; no hay evidencia de que el formato funcione en castellano.
- Riesgo de alucinación en reglas gramaticales: el modelo puede inventar reglas o ignorar restricciones de morfología dadas en el prompt, como se ve en el ejemplo del autor donde mezcla piezas al razonar.
- Licencia Apache 2.0 permite uso comercial, pero no hay declaraciones sobre sesgos ni sobre datos de entrenamiento adicionales que puedan afectar a temas sensibles.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no debe asumirse su disponibilidad.
- La cuantización no está validada oficialmente por el autor; los resultados con GGUF/4 bits son estimaciones no verificadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/EastonS/qwen3-1.7b-conlang-v2
- Versión posterior v3: https://huggingface.co/EastonS/qwen3-1.7b-conlang-v3
- Versión anterior: https://huggingface.co/EastonS/qwen3-1.7b-conlang
- Modelo 4B conlang: https://huggingface.co/EastonS/qwen3-4b-conlang
- Demo interactiva (Space): https://huggingface.co/spaces/EastonS/read-an-invented-language
- Código de entrenamiento (GitHub): https://github.com/EastonSell/conlang-rl
- Dataset de puzzles: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- Dataset de trazas de razonamiento: https://huggingface.co/datasets/EastonS/conlang-reasoning-traces
- Benchmark en Kaggle: https://www.kaggle.com/benchmarks/tasks/eastonsell/conlang-translation-puzzles
