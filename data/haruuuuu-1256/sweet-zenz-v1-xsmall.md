# haruuuuu-1256/sweet-zenz-v1-xsmall

## Resumen

sweet-zenz-v1-xsmall es un modelo de conversión de kana a kanji (かな漢字変換) para japonés, desarrollado por el usuario haruuuuu-1256 y publicado en Hugging Face. Se trata de un fine-tuning por destilación del modelo base Miwa-Keita/zenz-v3.1-xsmall, que a su vez es un GPT-2 de aproximadamente 22,5 millones de parámetros especializado en la tarea de conversión de entrada japonesa. El modelo está pensado para integrarse en Zenzai, el motor de conversión de la aplicación de teclado AzooKey, que emplea llama.cpp como backend de inferencia.

El problema que aborda es la desambiguación de homófonos y el reconocimiento de vocabulario especializado (términos de VRChat, modelos LLM locales, jerga de internet y nombres propios) en la conversión kana-kanji. Para ello se destila el modelo mayor sweet-zenz-v1-small (unos 90M de parámetros) sobre la arquitectura xsmall, logrando mejoras notables en esas categorías manteniendo un tamaño muy reducido (22,5M de parámetros, pesos bf16 de pocos megabytes y GGUF de 18-26 MB).

La relevancia actual radica en su eficiencia extrema: cabe en cualquier dispositivo, incluyendo entornos móviles y de escritorio, y ofrece una precisión en homófonos claramente superior a la del modelo base del mismo tamaño, con una licencia CC BY-SA 4.0 que permite uso y redistribución con atribución y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 22.511.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el formato de prompt admite hasta 40 caracteres de contexto izquierdo) |
| Tipos de cuantizacion | bf16 (safetensors), GGUF Q8_0 (26 MB, recomendado), GGUF Q5_K_M (18 MB) |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (bf16) y GGUF |

## Arquitectura y entrenamiento

El modelo es un GPT-2 decoder-only de 22,5M de parámetros, derivado de zenz-v3.1-xsmall. La tarea se formula como generación condicionada a un prompt con el formato `[<contexto izquierdo, máx. 40 caracteres>]<entrada en katakana><resultado de conversión></s>`, idéntico al de la familia zenz-v3. El tokenizador GGUF emplea el pre-tokenizer `gpt2-small-japanese-char`, con los mismos IDs de BOS/EOS/PAD que el GGUF oficial de zenz-v3.1-xsmall.

El entrenamiento consta de dos fases. Primero, destilación desde el modelo profesor sweet-zenz-v1-small: se usan sus salidas greedy como objetivo y se minimiza la entropía cruzada por token junto con la divergencia KL respecto a la distribución del profesor, durante 3.000 pasos, con prompts de los datos públicos del profesor y de la porción Wikipedia de zenz-v2.5-dataset. Después, un ajuste con GRPO durante 600 pasos, con la misma configuración que el profesor (recompensa por coincidencia tolerante a variantes ortográficas, penalización por descontrol y regularización KL con β=0,1). El dropout se desactivó pese a que zenz-v3.x lo fija en 0,1, porque activarlo disparaba la pérdida. Los datos de entrenamiento son todos públicos y con licencia explícita (Wikipedia, Wiktionary, SudachiDict, hololive-dictionary, MDN, documentación de Python, Kubernetes, Transformers, entre otros), más diccionarios y ejemplos de términos de VRChat, LLM locales y jerga de internet creados por el autor.

## Capacidades

- Conversión kana-kanji (かな漢字変換) para entrada japonesa, con contexto izquierdo de hasta 40 caracteres.
- Desambiguación de homófonos mejorada respecto al modelo base del mismo tamaño.
- Reconocimiento reforzado de términos de VRChat, LLM locales, jerga de internet y nombres propios.
- Manejo de vocabulario técnico (documentación de MDN, Python, Kubernetes, Transformers).
- Generación de texto breve condicionada a prompt; no es un modelo conversacional general.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al japonés (con términos alfanuméricos y en katakana).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Motor de conversión en teclados japoneses: integración en Zenzai/AzooKey como backend de conversión kana-kanji, donde el modelo recibe el contexto de la frase y la entrada en katakana y devuelve el texto kanji, con un tamaño que permite ejecución local en el dispositivo.
- Entrada en dispositivos móviles y de bajos recursos: los GGUF de 18-26 MB permiten desplegar la conversión en teléfonos y equipos sin GPU, manteniendo latencia baja gracias al reducido número de parámetros.
- Procesamiento de jerga y comunidades en línea: al reforzar términos de VRChat y jerga de internet, resulta adecuado para usuarios que escriben en contextos de comunidades virtuales donde los modelos genéricos fallan en homófonos y neologismos.
- Transcripción y normalización de texto japonés: puede usarse para convertir entradas fonéticas (katakana) en texto kanji en pipelines de posprocesado de ASR o de dictado por voz.
- Asistencia a la escritura técnica: con mejoras en documentación técnica (MDN, Python docs), sirve para entornos de desarrollo donde se redacta documentación en japonés y se necesita conversión precisa de términos.
- Corrección de nombres propios: su mejora en la categoría de nombres propios lo hace útil en aplicaciones de gestión de contactos o formularios donde la conversión de nombres es crítica.
- Prototipado e investigación en conversión japonesa: al ser pequeño y con licencia abierta, es un punto de partida para experimentos de destilación y ajuste con GRPO en tareas de transliteración.

## Benchmarks y rendimiento

Resultados de la model card (decodificación greedy, coincidencia tolerante a variantes ortográficas; comparación con zenz-v3.1-xsmall en Q5_K_M):

| Evaluación | zenz-v3.1-xsmall Q5_K_M | sweet-zenz-v1-xsmall Q8_0 | sweet-zenz-v1-xsmall Q5_K_M |
|---|---|---|---|
| AJIMEE-Bench (200 preguntas, acc@1 exacta) | 68,5 | 68,0 | 67,0 |
| zenz-v2.5-dataset parte Wikipedia (2.000) | 76,2 | 79,2 | 78,2 |
| JWTD homófonos (1.000) | 48,8 | 58,8 | 59,0 |
| JWTD homófonos, textos largos (300) | 36,0 | 46,0 | 44,7 |
| Términos VRChat (105 frases, autor) | 77,1 | 91,4 | 91,4 |
| Jerga de internet (40 frases, autor) | 90,0 | 95,0 | 95,0 |
| Términos LLM locales (46 frases, autor) | 69,6 | 89,1 | 87,0 |
| Wiktionary | 73,6 | 79,6 | 79,6 |
| Wikipedia subcultura | 76,2 | 81,6 | 81,4 |
| Wikipedia artículos nuevos (desde 2024) | 67,4 | 72,4 | 70,8 |
| Documentación técnica (MDN / Python docs) | 82,2 | 88,8 | 88,4 |
| Nombres propios | 49,8 | 57,2 | 55,4 |

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en bf16 (22,5M de parámetros); los GGUF ocupan 18-26 MB en disco.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en dispositivos móviles; el cuello de botella no es la memoria sino el backend de inferencia.
- Opciones de despliegue: llama.cpp a través de Zenzai (backend previsto); Transformers para los pesos safetensors. El GGUF requiere el pre-tokenizer `gpt2-small-japanese-char` y no se abre en el llama.cpp upstream, igual que ocurre con el GGUF oficial de zenz.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia muy baja en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sweet-zenz-v1-xsmall | 22,5M | no disponible (contexto izquierdo de 40 caracteres) | CC BY-SA 4.0 | safetensors + GGUF |
| zenz-v3.1-xsmall (base) | ~22,5M | no disponible | según modelo base | safetensors + GGUF |
| sweet-zenz-v1-small (profesor) | ~90M | no disponible | CC BY-SA 4.0 | safetensors + GGUF |
| sweet-zenz-v1.2-xsmall (versión más reciente del autor) | ~22,5M | no disponible | CC BY-SA 4.0 | safetensors + GGUF |

Rendimiento comparado: en las evaluaciones de la model card, sweet-zenz-v1-xsmall supera a zenz-v3.1-xsmall en homófonos (58,8 frente a 48,8 en JWTD), términos de VRChat (91,4 frente a 77,1) y nombres propios (57,2 frente a 49,8), con paridad en AJIMEE-Bench (68,0 frente a 68,5). Frente al profesor sweet-zenz-v1-small, la model card no ofrece cifras directas de comparación.

## Limitaciones y advertencias

- Sesgos: el vocabulario está sesgado hacia los dominios de los datos de entrenamiento (Wikipedia, documentación técnica, VRChat, jerga de internet); puede fallar en dominios no representados.
- Alucinación: al ser un modelo generativo, puede producir conversiones incorrectas o repetir la salida; la model card señala que persiste cierta tendencia a la repetición en entradas largas.
- Contexto limitado: el contexto izquierdo se limita a 40 caracteres, lo que restringe la desambiguación en frases largas.
- Idioma: solo japonés; no es un modelo multilingüe ni conversacional.
- Licencia: CC BY-SA 4.0, lo que obliga a atribución y a compartir las obras derivadas bajo la misma licencia; conviene revisar las licencias del modelo base, del profesor y de los datos.
- Despliegue: el GGUF no es compatible con el llama.cpp upstream; requiere el pre-tokenizer específico usado por Zenzai.
- Evaluación: varias pruebas se basan en conjuntos pequeños creados por el autor, con solapamiento de vocabulario con los datos de entrenamiento; los resultados con pocas frases pueden variar varios puntos.
- Producción: no se han publicado datos de latencia ni de throughput; conviene medirlos en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-xsmall
- GGUF del modelo: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-xsmall-gguf
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.1-xsmall
- Modelo profesor: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-small
- Versión más reciente xsmall: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall
- Zenzai (AzooKey KanaKanjiConverter): https://github.com/azooKey/AzooKeyKanaKanjiConverter
- Dataset zenz-v2.5-dataset: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Dataset de errores de entrada de Wikipedia japonesa v2: https://nlp.ist.i.kyoto-u.ac.jp/?日本語Wikipedia入力誤りデータセット
- RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- hololive-dictionary: https://github.com/heppokofrontend/hololive-dictionary
