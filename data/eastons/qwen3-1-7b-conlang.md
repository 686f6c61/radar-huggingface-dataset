# EastonS/qwen3-1.7b-conlang

## Resumen

EastonS/qwen3-1.7b-conlang es un ajuste fino (LoRA + RL) del modelo Qwen/Qwen3-1.7B de Alibaba, orientado a un nicho muy específico: razonamiento y traducción sobre lenguas construidas (conlangs) inventadas ad hoc para cada problema. El autor, EastonS, lo entrena en dos fases: primero con supervisión sobre 8.223 trazas de razonamiento correctas generadas por modelos mayores, y después con 230 pasos de aprendizaje por refuerzo con recompensa binaria (GRPO) mediante la herramienta conlang-rl.

El problema que aborda es el de los "puzzles de traducción de lenguas inventadas", un benchmark de razonamiento lingüístico donde el modelo debe inferir gramática, orden de palabras y sistema de casos a partir de tres frases de ejemplo (modo grammar) o de 8 a 16 ejemplos sin explicación (modo olympiad). El modelo base Qwen3-1.7B obtiene un 0,4 % de acierto; este ajuste sube al 14,6 %. Es relevante ahora porque el autor publica trazas, conjuntos de datos y un benchmark reproducible, y porque existe una versión posterior (conlang v3) con 17,7 % y respuestas unas 10 veces más cortas.

Arquitectura: transformer decoder-only de 1.700 millones de parámetros con modo de razonamiento (etiquetas think), contexto nativo de Qwen3-1.7B no confirmado en la información proporcionada. Repo de 7,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA/RL mergeado |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento usó 8.192 tokens y el benchmark generó hasta 7.168 tokens nuevos |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/GPTQ/AWQ) |
| Idiomas soportados | Inglés (etiqueta de idioma: en); salida en otros alfabetos (hebreo, árabe) solo dentro del puzzle de conlang |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); adaptador PEFT en rl-adapter/ y rama v1-sft |
| Librería | transformers, PEFT, text-generation-inference, endpoints compatibles |
| Modelo base | Qwen/Qwen3-1.7B |
| Versión más reciente | EastonS/qwen3-1.7b-conlang-v3 |
| Tamaño del repositorio | 7,2 GB |
| Etiquetas técnicas | lora, peft, reasoning, distillation, reinforcement-learning, grpo, linguistics, conlang, translation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso con modo de razonamiento explícito en etiquetas think, y se ajusta en dos etapas secuenciales. En la primera (SFT, rama v1-sft) se aplica LoRA de rango 32, alpha 64 y dropout 0,05 sobre las proyecciones q/k/v/o y gate/up/down, con AdamW, tasa de aprendizaje 0,0002, 11 pasos de warmup, decaimiento coseno, 374 pasos de 22 ejemplos (un ejemplo por forward, sin padding), clipping de gradiente 1,0 y precisión mixta fp16. Los datos son 8.223 de las 8.722 trazas del split de entrenamiento `solved` de EastonS/conlang-reasoning-traces (22.097.491 tokens totales, 16.637.218 de razonamiento y respuesta), generadas por modelos grandes (mayoritariamente gpt-oss-120b y DeepSeek-V4.1-Flash) sobre problemas de traducción en lenguas inventadas. Por modo: 8.173 trazas de grammar y solo 50 de olympiad, porque las trazas olympiad son largas y pocas caben en 8.192 tokens. El formato de entrenamiento coloca el puzzle como turno de usuario y, como turno del asistente, etiquetas think con el razonamiento del profesor seguido de la respuesta; la pérdida se calcula solo sobre el turno del asistente.

La segunda etapa es aprendizaje por refuerzo: 230 pasos de RL de grupo (GRPO) sobre puzzles generados en fresco, con recompensa 1 por respuesta correcta y 0 en caso contrario, usando la herramienta de código abierto conlang-rl. El adaptador resultante se guarda en `rl-adapter/` y también se fusiona en los pesos de v1-sft para producir `model.safetensors`. El autor advierte que la actualización del RL es pequeña (aproximadamente el 0,07 % del tamaño de cada peso), por lo que en bfloat16 se pierde parte de ella: en una respuesta de benchmark de 600 tokens, el fichero fusionado movió las log-probabilidades aproximadamente un 77 % de lo que mueve el adaptador, aunque puntuado por separado rinde igual. El paso 230 se eligió tras puntuar varios checkpoints sobre el mismo conjunto de 240 puzzles, lo que infla ligeramente el resultado.

## Capacidades

- Generación de texto y razonamiento en inglés con modo de razonamiento explícito (etiquetas think), con cierre de razonamiento antes de responder.
- Traducción entre inglés y lenguas inventadas a partir de una gramática esquemática con tres frases de ejemplo (modo grammar) o de 8 a 16 frases sin explicación (modo olympiad).
- Inferencia de gramática, orden de palabras y sistema de casos a partir de ejemplos, incluido el modo olympiad (aunque con rendimiento 0,000 en el benchmark publicado).
- Manejo de escrituras no latinas sin vocales: hebreo y árabe (0,058 y 0,067 de acierto respectivamente, frente a 0,229 en escritura latina).
- Traducción en ambos sentidos: hacia la lengua inventada (0,104) y hacia inglés (0,188).
- Formato de respuesta estructurado con etiquetas `<answer>` (el 76 % de las muestras las usó) y etiquetas think para el razonamiento.
- Capacidad multilingüe general: no documentada; el modelo está etiquetado solo para inglés y no se publican resultados fuera del dominio conlang.
- Tool calling, function calling, visión, audio y uso como agente: no disponibles en la información proporcionada.

## Casos de uso

- **Investigación en razonamiento lingüístico:** servir de línea base reproducible para estudiar si un modelo pequeño puede inferir una gramática desde ejemplos. El benchmark de 240 puzzles de Kaggle, con split de test aislado y lenguas con combinaciones de orden de palabras y casos inéditas, permite medir de forma controlada sin contaminación.
- **Destilación de modelos grandes a pequeños:** las trazas de gpt-oss-120b y DeepSeek-V4.1-Flash sobre 8.722 puzzles convierten el conjunto EastonS/conlang-reasoning-traces en material de entrenamiento para destilar capacidad de razonamiento estructurado en modelos de menos de 2.000 millones de parámetros, con un formato de prompt/respuesta listo para usar.
- **Evaluación de pipelines de RL con recompensa verificable:** el caso encaja con GRPO clásico, recompensa 1/0 y verificador determinista (el último `<answer>` debe coincidir con la referencia). Sirve para probar infraestructuras de RL como conlang-rl o similares en un dominio donde la recompensa es automática y no hay anotador humano.
- **Diagnóstico de modelos de lenguaje pequeños en tareas de inferencia estructural:** con 1.700 millones de parámetros y 4.295 tokens de salida mediana, permite analizar el consumo de presupuesto de razonamiento (el 24 % de las muestras alcanzó el límite de tokens) en un entorno de una sola GPU doméstica.
- **Desarrollo de prototipos lingüísticos y herramientas para aficionados a las lenguas construidas:** el modelo traduce frases a una lengua inventada dada su gramática esquemática, utilizable en cuadernos de trabajo, wikis de conlangs o juegos de deducción lingüística donde el usuario aporta las reglas y el modelo las aplica.
- **Pruebas de equivalencia entre adaptador y pesos fusionados:** para equipos que trabajan con PEFT, el repositorio conserva el adaptador RL y los pesos fusionados, lo que permite reproducir la pérdida de precisión de bfloat16 en fusiones de baja magnitud (se midió que el fusionado reproduce el 77 % del desplazamiento de log-probabilidades del adaptador).
- **Demo interactiva para divulgación:** el Space de Hugging Face permita a un usuario inventar una lengua y ver cómo responde el modelo, útil para demostraciones en docencia o charlas sobre razonamiento en LLM.

## Benchmarks y rendimiento

Evaluación sobre los 240 puzzles del split de test de EastonS/conlang-translation-puzzles (tarea de benchmark de Kaggle), sin trazas ni puzzles de RL provenientes de test. Prompt idéntico (puzzle en un único mensaje de usuario, razonamiento activado), muestreo temperature 0,6, top-p 0,95, top-k 20, hasta 7.168 tokens nuevos, comprobador del benchmark (el último `<answer>` tras el razonamiento debe coincidir con la referencia). Media de 2 muestras por puzzle; el ± es un intervalo de confianza del 95 % sobre puzzles. Ejecutado en una RTX 5070 Ti con vLLM en bfloat16.

| Métrica | Qwen3-1.7B | SFT (v1-sft) | SFT + adaptador RL | Este repo (model.safetensors) |
|---|---|---|---|---|
| Global | 0,004 ± 0,006 | 0,110 ± 0,035 | 0,133 ± 0,037 | **0,146 ± 0,040** |
| Modo grammar | 0,008 | 0,221 | 0,267 | 0,292 |
| Modo olympiad | 0,000 | 0,000 | 0,000 | 0,000 |
| Escritura latina | 0,008 | 0,204 | 0,213 | 0,229 |
| Escritura hebrea | 0,000 | 0,008 | 0,058 | 0,058 |
| Escritura árabe | 0,000 | 0,025 | 0,050 | 0,067 |
| Hacia la lengua | 0,000 | 0,092 | 0,083 | 0,104 |
| Hacia inglés | 0,008 | 0,129 | 0,183 | 0,188 |
| Usó la etiqueta answer | 79 % | 76 % | 69 % | 76 % |
| Cerró el razonamiento | 92 % | 76 % | 70 % | 76 % |
| Alcanzó el límite de tokens | 9 % | 24 % | 31 % | 24 % |
| Tokens de salida medianos | 4.609 | 3.333 | 5.021 | 4.295 |

Diferencias significativas: este repo frente a v1-sft suma +3,5 puntos (IC 95 % de +0,8 a +6,3, emparejado por puzzle; 24 puzzles mejores y 8 peores). El adaptador RL sobre v1-sft suma +2,3 puntos (IC 95 % de -0,2 a +4,8; 21 mejores y 9 peores). Las dos versiones RL difieren en 1,2 puntos (IC 95 % de -1,3 a +3,8), dentro del ruido. El SFT aportó +10,6 puntos (IC 95 % ± 3,4) sobre Qwen3-1.7B.

Referencias externas citadas por el autor: gemini-3.8-flash obtuvo 0,733 en los mismos 240 puzzles (versión 1 del benchmark de Kaggle, una muestra por puzzle); la misma receta supervisada sobre Qwen3-0.6B (EastonS/qwen3-0.6b-conlang) pasó de 0,000 a 0,069. La versión posterior v3 obtiene 17,7 %, y la variante Qwen3-4B Conlang alcanza 24,8 % en el mismo benchmark. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.700 millones de parámetros en bfloat16, aproximadamente 3,4 GB solo de pesos más caché KV y activaciones (el autor ejecutó vLLM en bfloat16 sobre una RTX 5070 Ti de 16 GB, con hasta 7.168 tokens generados). En cuantización de 8 bits cabría en unos 2-2,5 GB y en 4 bits por debajo de 1,5 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 cómodo con contexto largo; el autor usó RTX 5070 Ti. También cabe en RTX 4090, RTX 3090, L40S, A10G, A100 y H100 sin problemas; el propio autor indica haber puntuado el SFT sobre Kaggle con 2x T4.
- Cabe en GPU de consumo: sí, en tarjetas de 8-16 GB (RTX 3060 Ti, 4060 Ti, 4070, 5070 Ti, 4090) en bfloat16 o fp16 con contexto moderado; con cuantizaciones de terceros cabría en tarjetas de 4-6 GB.
- Opciones de despliegue: transformers con PEFT (cargar `rl-adapter/` sobre v1-sft) o `model.safetensors` directo; text-generation-inference y endpoints compatibles (tags oficiales); vLLM, que es lo que usó el autor para el benchmark; llama.cpp/Ollama/TGI no están confirmados oficialmente para este repo, aunque el modelo base Qwen3-1.7B sí tiene soporte maduro en esos motores.
- Latencia y throughput estimados: no disponibles de forma explícita. Sí se conoce que las muestras del benchmark generaron una mediana de 4.295 tokens de salida y que el 24 % alcanzó el límite de 7.168 tokens; la evaluación sobre 240 puzzles con 2 muestras por puzzle cabe en una sola RTX 5070 Ti. En la evaluación previa sobre Kaggle (2x T4) se cortó a las 2 horas por modelo.
- Nota de fusión: si se usa el adaptador, hay que tener en cuenta que la actualización RL supone alrededor del 0,07 % del tamaño de cada peso y bfloat16 solo retiene aproximadamente el 77 % de su efecto; el autor no apreció diferencia de rendimiento entre ambas opciones en el benchmark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Global conlang | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EastonS/qwen3-1.7b-conlang (este) | 1.700 M | No disponible | 0,146 ± 0,040 | Apache 2.0 | Hugging Face, safetensors |
| EastonS/qwen3-1.7b-conlang-v3 | 1.700 M | No disponible | 0,177 | Apache 2.0 | Hugging Face; respuestas ~10 veces más cortas |
| EastonS/qwen3-0.6b-conlang | 600 M | No disponible | 0,069 | No disponible en la información proporcionada | Hugging Face; misma receta supervisada |
| EastonS/qwen3-4b-conlang | 4.000 M (Qwen3-4B) | No disponible | 0,248 | No disponible en la información proporcionada | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.700 M | No disponible | 0,004 ± 0,006 | Apache 2.0 | Hugging Face, ampliamente soportado |
| gemini-3.8-flash (referencia cerrada del autor) | No disponible | No disponible | 0,733 (1 muestra, versión 1 del benchmark) | Propietaria | API |

La comparativa es de nicho: no se han identificado otros modelos abiertos entrenados específicamente para traducción de conlangs en la información disponible. Frente al base Qwen3-1.7B, el ajuste mejora el global de 0,4 % a 14,6 %, con la mayor ganancia en modo grammar (0,008 a 0,292) y casi ninguna en modo olympiad (0,000 en ambos). La versión v3 supera a esta en 3,1 puntos y reduce la longitud de las respuestas; la variante de 4B duplica la precisión de esta para el mismo tipo de tarea. El modelo cerrado de referencia (gemini-3.8-flash) se sitúa muy por encima (0,733), aunque con una sola muestra y en la versión 1 del benchmark, lo que limita la comparación directa.

## Limitaciones y advertencias

- Sesgo de nicho: el modelo está entrenado solo sobre puzzles de lenguas inventadas en inglés; no hay evidencia de que sus capacidades generales de conversación o conocimiento se mantengan igual que en el base Qwen3-1.7B.
- Modo olympiad sin rendimiento: 0,000 en todos los modelos de la tabla, incluido este. Los puzzles que solo dan 8-16 frases sin gramática explícita no se resuelven. Además, solo 50 de las 8.223 trazas de entrenamiento son de modo olympiad, por lo que las ganancias del ajuste se concentran en grammar.
- Riesgo de alucinación: en un dominio donde la referencia es un string exacto, cualquier inexactitud cuenta como error. El 24 % de las muestras alcanzó el límite de 7.168 tokens y el 24 % no cerró su razonamiento; una respuesta que no cierra el razonamiento o no emite `<answer>` cuenta como incorrecta (solo el 76 % usó la etiqueta answer).
- Variabilidad estadística: cada puntuación es una única pasada de 2 muestras por puzzle; los intervalos de confianza son amplios (±0,040 en el global). La diferencia entre adaptador y fichero fusionado (1,2 puntos) está dentro del ruido.
- Sesgo de selección del checkpoint: el paso 230 se eligió tras puntuar varios checkpoints sobre los mismos 240 puzzles, lo que infla ligeramente el resultado reportado.
- Limitación idiomática: etiquetado únicamente como inglés; el manejo de escrituras hebrea y árabe solo se ha medido dentro de los puzzles y es bajo (0,058 y 0,067).
- Precisión de la fusión: bfloat16 no retiene toda la actualización RL (alrededor del 77 % del desplazamiento de log-probabilidades del adaptador), aunque el autor no midió diferencia en el resultado. Para reproducir el ajuste exacto conviene usar `rl-adapter/`.
- Licencia: Apache 2.0 para el modelo y el adaptador; conviene verificar las condiciones del modelo base Qwen3-1.7B y de los conjuntos de datos (no se detallan licencias de los datasets en la información proporcionada).
- Existen versiones posteriores (conlang v3 y conlang-4b) con mejor rendimiento; este repositorio es relevante sobre todo para reproducibilidad y como referencia histórica del proceso SFT + RL.
- En producción: no hay cuantizaciones oficiales, no hay soporte oficial documentado en llama.cpp/Ollama, y el consumo de tokens de salida es alto (mediana 4.295), lo que encarece cualquier despliegue por petición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EastonS/qwen3-1.7b-conlang
- Versión posterior (v3): https://huggingface.co/EastonS/qwen3-1.7b-conlang-v3
- Variante de 4B: https://huggingface.co/EastonS/qwen3-4b-conlang
- Variante de 0.6B: https://huggingface.co/EastonS/qwen3-0.6b-conlang
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de trazas de razonamiento: https://huggingface.co/datasets/EastonS/conlang-reasoning-traces
- Dataset de puzzles de traducción: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- Rama v1-sft: https://huggingface.co/EastonS/qwen3-1.7b-conlang/tree/v1-sft
- Repositorio de RL: https://github.com/EastonSell/conlang-rl
- Demo interactiva: https://huggingface.co/spaces/EastonS/read-an-invented-language
- Benchmark de Kaggle: https://www.kaggle.com/benchmarks/tasks/eastonsell/conlang-translation-puzzles
