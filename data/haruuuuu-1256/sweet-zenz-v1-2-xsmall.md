# haruuuuu-1256/sweet-zenz-v1.2-xsmall

## Resumen

sweet-zenz-v1.2-xsmall es un modelo compacto de conversión de kana a kanji (かな漢字変換) desarrollado por el usuario haruuuuu-1256 y publicado en Hugging Face. Se trata de un fine-tune derivado de zenz-v3.1-xsmall mediante destilación del modelo mayor sweet-zenz-v1.2-small, seguido de un entrenamiento con GRPO y una mezcla de pesos con sweet-zenz-v1-xsmall. Con aproximadamente 22,5 millones de parámetros, está diseñado específicamente para integrarse en el motor de conversión Zenzai del teclado japonés AzooKey.

El modelo resuelve un problema muy concreto: la conversión eficiente de lecturas en katakana a texto japonés con la ortografía kanji correcta, incluyendo la desambiguación de homófonos y el manejo de vocabulario especializado. Su tamaño reducido permite ejecución en CPU o en hardware muy limitado, lo que lo hace adecuado para IME (input method editors) de escritorio y móviles donde la latencia es crítica.

La versión 1.2 mejora respecto a la v1 en la evaluación AJIMEE-Bench (de 68,0 a 72,5 en precisión exacta) y en la coincidencia exacta sobre registros reales de usuarios (de 80,22 a 82,69), a costa de un ligero descenso en vocabulario de nicho como VRChat o terminología de LLM locales. La arquitectura es un transformer GPT-2 con tokenizador específico para caracteres japoneses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2 (decoder-only) |
| Parametros totales | 22.511.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la entrada de contexto izquierdo se limita a 40 caracteres) |
| Tipos de cuantizacion | bf16 (safetensors), Q8_0 y Q5_K_M (GGUF) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0, Q5_K_M) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 original adaptada al dominio de la conversión kana-kanji, con un tokenizador de caracteres japoneses (pre-tokenizer `gpt2-small-japanese-char`). El proceso de entrenamiento consta de tres fases. Primero, una destilación de 3.000 pasos desde sweet-zenz-v1.2-small como profesor, minimizando la entropía cruzada por token y la divergencia KL respecto a la distribución del profesor, usando prompts del dataset de entrenamiento de v1.2 (datos públicos más Common Crawl) y de la porción Wikipedia de zenz-v2.5-dataset. Segundo, un ajuste con GRPO de 600 pasos sobre 71.930 prompts que incluyen vocabulario de dominio, homófonos y frases conversacionales, con una recompensa basada en coincidencia tolerante a variantes ortográficas y regularización KL con β=0,1. Tercero, una mezcla de pesos: 65% del modelo destilado y ajustado con GRPO y 35% de sweet-zenz-v1-xsmall, para equilibrar la conversión general y el vocabulario especializado.

Una decisión técnica destacable es la desactivación del dropout (configurado a 0,1 en zenz-v3.x pero deshabilitado durante el entrenamiento porque provocaba picos de pérdida). Los datos de entrenamiento provienen de Wikipedia japonesa (dump de 2026-11-01), Wiktionary, el corpus de errores de entrada de Wikipedia v2, RealPersonaChat, Tatoeba, SNOW T15/T23, SudachiDict, hololive-dictionary, documentación técnica traducida (MDN, Python, Kubernetes, Transformers, LLM Course, Microsoft Generative AI) y Common Crawl (CC-MAIN-2026-47), con filtrado de contenido adulto, spam y expresiones ofensivas.

## Capacidades

- Conversión kana-kanji: transforma lecturas en katakana a texto japonés con la ortografía correcta, incluyendo desambiguación de homófonos.
- Uso de contexto izquierdo: acepta hasta 40 caracteres de contexto previo para mejorar la selección de kanji en función del texto circundante.
- Manejo de vocabulario especializado: términos de VRChat, LLM locales, jerga de internet, documentación técnica y nombres propios.
- Conversión de lecturas cortas: mantiene una precisión del 83,7% en lecturas cortas sin contexto no vistas durante el entrenamiento.
- Integración con Zenzai: diseñado para el motor de conversión del teclado AzooKey, con formato de prompt compatible con zenz-v3.
- Inferencia en CPU: el tamaño de 22,5M de parámetros permite ejecución en hardware muy limitado.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre; su función está acotada a la conversión de entrada.

## Casos de uso

- Teclados IME japoneses en escritorio: el modelo se integra en Zenzai para ofrecer conversión kana-kanji en tiempo real con latencia mínima gracias a sus 22,5M de parámetros y su cuantización Q8_0 de 25 MB.
- Teclados IME en dispositivos móviles: el reducido consumo de memoria y la posibilidad de ejecución en CPU lo hacen viable en smartphones donde otros modelos mayores no caben.
- Procesamiento por lotes de textos japoneses: conversión de grandes volúmenes de lecturas en katakana a kanji en pipelines de preprocesamiento lingüístico, con throughput alto por su tamaño reducido.
- Normalización de entradas en sistemas de búsqueda: conversión de consultas de usuario escritas en kana a su forma kanji canónica antes de indexar o buscar.
- Asistentes de escritura para documentación técnica: el modelo rinde bien en texto técnico (87,2% en MDN y Python docs), por lo que puede asistir en la conversión de términos técnicos japoneses.
- Herramientas de accesibilidad: conversión de entrada para usuarios que escriben en kana y necesitan asistencia para seleccionar el kanji correcto en contextos conversacionales.
- Investigación en modelos compactos: como caso de estudio de destilación, GRPO y mezcla de pesos aplicados a un dominio lingüístico muy específico con recursos mínimos.

## Benchmarks y rendimiento

Resultados de la model card (decodificación greedy, coincidencia tolerante a variantes ortográficas salvo donde se indica coincidencia exacta):

| Evaluacion | zenz-v3.1-xsmall Q5 | v1 xsmall Q8 | v1 xsmall Q5 | v1.2 xsmall | v1.2 Q8 | v1.2 Q5 |
|---|---|---|---|---|---|---|
| AJIMEE-Bench (200 preguntas, acc@1 exacta) | 68,5 | 68,0 | 67,0 | **72,5** | 72,0 | 71,5 |
| AJIMEE-Bench MinCER (menor es mejor) | — | — | — | **4,05** | **4,05** | 4,30 |
| Frecuencia de lecturas cortas (sin contexto) | — | — | — | **83,7** | **83,7** | 83,2 |
| Wikipedia de zenz-v2.5-dataset (2.000) | 76,2 | **79,2** | 78,2 | 78,3 | 78,3 | 77,8 |
| JWTD homófonos (1.000) | 48,8 | **58,8** | 59,0 | 55,0 | 55,0 | 54,2 |
| JWTD homófonos texto largo (300) | 36,0 | **46,0** | 44,7 | 40,0 | 39,3 | 41,3 |
| Términos VRChat (105 frases) | 77,1 | **91,4** | **91,4** | 88,6 | 89,5 | 90,5 |
| Jerga de internet (40 frases) | 90,0 | **95,0** | **95,0** | 92,5 | 92,5 | 92,5 |
| Términos LLM locales (46 frases) | 69,6 | **89,1** | 87,0 | 84,8 | 84,8 | 84,8 |
| Wikipedia subcultura | 76,2 | **81,6** | 81,4 | 78,2 | 78,0 | 78,8 |
| Wikipedia artículos nuevos (2024+) | 67,4 | **72,4** | 70,8 | 71,2 | 71,2 | 72,2 |
| Documentación técnica (MDN / Python) | 82,2 | **88,8** | 88,4 | 87,2 | 86,4 | 87,6 |
| Wiktionary | 73,6 | **79,6** | **79,6** | 77,6 | 78,0 | 76,8 |
| Nombres propios | 49,8 | **57,2** | 55,4 | 51,6 | 51,8 | 51,2 |
| Registros de usuario (364, exacta) | — | 80,22 | — | **82,69** | 82,42 | 82,14 |
| Registros de usuario (364, tolerante) | — | **93,68** | — | 92,86 | 92,xx | — |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16; aproximadamente 25 MB para el GGUF Q8_0 y 18 MB para Q5_K_M.
- GPU recomendadas: cualquier GPU con más de 1 GB de memoria; el modelo cabe holgadamente en GTX 1050, RTX 3060, RTX 4090, A100 o H100, aunque su tamaño hace que la GPU no sea necesaria.
- Cabe en cualquier GPU de consumo e incluso en CPU y dispositivos embebidos; es uno de sus principales atractivos.
- Opciones de despliegue: llama.cpp con el GGUF (el pre-tokenizer `gpt2-small-japanese-char` requiere la versión de llama.cpp que usa Zenzai; el llama.cpp upstream no abre este GGUF), Transformers con los safetensors en bf16, y el motor Zenzai de AzooKey. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada, aunque por el tamaño (22,5M de parámetros) se espera latencia de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AJIMEE-Bench (exacta) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sweet-zenz-v1.2-xsmall | 22,5M | contexto izquierdo 40 caracteres | 72,5 | CC BY-SA 4.0 | Hugging Face (safetensors + GGUF) |
| sweet-zenz-v1.2-small | ~90M | contexto izquierdo 40 caracteres | no disponible | CC BY-SA 4.0 | Hugging Face (safetensors + GGUF) |
| sweet-zenz-v1-xsmall | 22,5M | contexto izquierdo 40 caracteres | 68,0 | CC BY-SA 4.0 | Hugging Face (safetensors + GGUF) |
| zenz-v3.1-xsmall | no disponible | contexto izquierdo 40 caracteres | 68,5 | no disponible | Hugging Face (GGUF) |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en conversión kana-kanji: no genera texto libre, no razona, no soporta tool calling ni agentes.
- Solo soporta japonés; no está entrenado para otros idiomas.
- Descenso respecto a v1 xsmall en vocabulario de nicho: VRChat (88,6 frente a 91,4), términos de LLM locales (84,8 frente a 89,1), Wiktionary (77,6 frente a 79,6) y homófonos JWTD (55,0 frente a 58,8). Si el caso de uso prioriza esos dominios, la v1 xsmall es mejor opción.
- Riesgo de errores en nombres propios (51,6% de coincidencia) y en homófonos de texto largo (40,0%).
- El GGUF no se puede abrir con el llama.cpp upstream; requiere la versión modificada que usa Zenzai. El pre-tokenizer `gpt2-small-japanese-char` es específico de ese ecosistema.
- Los datos de Common Crawl pueden contener obras protegidas de páginas web; el autor advierte de que el modelo puede verse influido por ellas y que el uso de las salidas debe respetar los derechos de los sitios originales.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y compartir igual, lo que obliga a licenciar las obras derivadas bajo la misma licencia.
- El modelo se distribuye sin garantías y con solo 20 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall
- GGUF del modelo: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall-gguf
- Modelo base sweet-zenz-v1.2-small: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small
- Modelo base sweet-zenz-v1-xsmall: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-xsmall
- Modelo de origen zenz-v3.1-xsmall: https://huggingface.co/Miwa-Keita/zenz-v3.1-xsmall
- Dataset zenz-v2.5-dataset: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Motor Zenzai (AzooKey): https://github.com/azooKey/AzooKeyKanaKanjiConverter
- Dataset de errores de entrada de Wikipedia v2: https://nlp.ist.i.kyoto-u.ac.jp/?日本語Wikipedia入力誤りデータセット
- RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- Tatoeba: https://tatoeba.org/
- SNOW (corpus de japonés fácil): https://www.jnlp.org/GengoHouse/snow/top
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- hololive-dictionary: https://github.com/heppokofrontend/hololive-dictionary
