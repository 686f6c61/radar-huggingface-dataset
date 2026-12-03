# haruuuuu-1256/sweet-zenz-v1.2-small

## Resumen

sweet-zenz-v1.2-small es un modelo GPT-2 de aproximadamente 90 millones de parámetros, especializado en conversión de kana a kanji (かな漢字変換) para japonés. Lo desarrolla el usuario haruuuuu-1256 como una evolución de sweet-zenz-v1.1-small, y está diseñado específicamente para integrarse en Zenzai, el motor de conversión del teclado japonés AzooKey. No es un modelo de propósito general: es un componente de infraestructura para IME (input method editors) que resuelve el problema de desambiguar la lectura en kana y producir la representación kanji correcta según el contexto.

La versión 1.2 incorpora datos adicionales de conversación, japonés sencillo (やさしい日本語) y texto japonés de Common Crawl, entrenados mediante SFT sobre el modelo 1.1. El resultado es una mejora en dominios específicos como terminología de VRChat, jerga de internet y documentación técnica, a costa de un ligero retroceso en la coincidencia de frecuencia de lecturas cortas. Con 90,45 millones de parámetros reales y un repositorio de 0,2 GB, es un modelo extremadamente ligero pensado para ejecutarse en local con latencia baja.

Su relevancia actual radica en que demuestra que un modelo de 90M parámetros puede superar a alternativas mayores en tareas de conversión kana-kanji cuando se entrena con datos específicos del dominio y se integra en un pipeline de decodificación restringida como Zenzai. La licencia CC BY-SA 4.0 permite uso comercial con atribución y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 90.450.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el formato de prompt admite hasta 40 caracteres de contexto izquierdo) |
| Tipos de cuantizacion | bf16 (safetensors), GGUF Q8_0 y Q5_K_M |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0, Q5_K_M) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT-2 con aproximadamente 90M de parámetros. Se inicializa desde sweet-zenz-v1.1-small y se somete a un SFT adicional de 750 pasos sobre aproximadamente 480.000 ejemplos. La composición del dataset de entrenamiento incluye 24.298 ejemplos de auto-destilación (salidas correctas de v1.1, para preservar sus convenciones de escritura), unos 200.000 pares de conversión de fuentes públicas (Wikipedia, Wiktionary, JWTD, documentación técnica), 50.000 de RealPersonaChat, 60.000 de Tatoeba, 50.000 de SNOW (japonés sencillo) y 100.000 pares generados a partir de texto japonés de Common Crawl. Las lecturas de entrada se asignan con SudachiPy y SudachiDict (full, 2026-10-15), con fijación manual para algunos términos.

Una innovación destacable es la mezcla de pesos: el modelo final combina un 35% de los pesos del modelo ajustado con un 65% de los pesos de v1.1, lo que equilibra la precisión general de conversión con la incorporación de vocabulario de dominio. El dropout se desactiva explícitamente (frente al 0,1 de zenz-v3.x) porque activarlo disparaba la pérdida sobre las propias salidas del modelo. El formato de prompt sigue el esquema de zenz-v3: contexto izquierdo de hasta 40 caracteres entre corchetes, entrada en katakana y resultado de conversión terminado en `</s>`. La decodificación es greedy y el modelo está pensado para operar dentro de Zenzai, que aplica decodificación restringida sobre el grafo de conversión.

## Capacidades

- Conversión kana-kanji (かな漢字変換): transforma lecturas en katakana a la representación kanji/kana correcta según el contexto izquierdo.
- Desambiguación de homófonos: resuelve palabras con la misma lectura pero distinto kanji (同音異義語) usando hasta 40 caracteres de contexto previo.
- Manejo de jerga de internet y terminología de comunidades: entrenado específicamente con vocabulario de VRChat, LLM locales y lenguaje de red.
- Japonés sencillo (やさしい日本語): soporta registros simplificados gracias a los datos de SNOW.
- Terminología técnica: cobertura de documentación de MDN, Python, Kubernetes, Transformers y otros.
- Vocabulario de Wikipedia y Wiktionary: incluye términos enciclopédicos y de diccionario.
- Tolerancia a variación de notación: evaluación con coincidencia que permite variantes kana/kanji, alfabeto/katakana, numerales y espacios.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de conversión, no un LLM conversacional.
- No soporta visión, audio ni modo thinking.

## Casos de uso

- Motor de conversión en IME japonés: integrado en Zenzai dentro de AzooKey, convierte la lectura en katakana que produce el teclado en kanji correcto, usando el contexto de la frase en curso para desambiguar homófonos.
- Teclados y editores de terceros: cualquier aplicación que necesite conversión kana-kanji en local puede usar el GGUF Q8_0 con llama.cpp a través del pre-tokenizer específico de Zenzai, sin depender de servicios en la nube.
- Procesamiento por lotes de textos japoneses: dado un corpus con lecturas en katakana (por ejemplo, generadas con SudachiPy), el modelo puede producir la representación kanji para normalización o indexación.
- Asistentes de escritura para japonés sencillo: gracias a los datos de SNOW, puede ayudar a generar variantes más legibles de términos complejos en contextos de accesibilidad.
- Transcripción y corrección de entradas de voz: combinado con un ASR que emita katakana, puede convertir la salida a kanji en pipelines de subtitulado o dictado.
- Normalización de jerga en comunidades: útil en plataformas de chat o foros japoneses para convertir lecturas de jerga (VRChat, internet) a su forma escrita habitual.
- Herramientas educativas de japonés: para mostrar la conversión de lecturas a kanji con contexto, útil en aplicaciones de aprendizaje de vocabulario.

## Benchmarks y rendimiento

Resultados de evaluación con decodificación greedy. La coincidencia permite variación de notación salvo donde se indica "completo". En negrita, el mejor valor del modelo sin cuantizar.

| Evaluacion | zenz-v3.1-small | sweet-zenz-v1.1 | sweet-zenz-v1.2 | v1.2 Q8_0 | v1.2 Q5_K_M |
|---|---|---|---|---|---|
| AJIMEE-Bench (200 preguntas, acc@1 exacto) | 87,0 | 88,0 | **89,0** | 88,5 | 86,0 |
| AJIMEE-Bench MinCER (menor es mejor) | **1,58** | 1,64 | 1,59 | 1,60 | 1,89 |
| Frecuencia de lecturas cortas (sin contexto) | 77,9 | **82,9** | 81,9 | 82,4 | 81,5 |
| Homófonos cotidianos (40 frases) | 82,5 | 87,5 | 87,5 | 87,5 | 87,5 |
| JWTD homófonos (1.000 preguntas) | 61,3 | 63,2 | **63,9** | 63,8 | 62,9 |
| JWTD homófonos texto largo (300 preguntas) | 52,0 | 57,0 | 57,3 | 56,7 | 56,3 |
| Wikipedia zenz-v2.5-dataset (2.000) | **84,5** | 83,8 | 83,7 | 83,6 | 83,9 |
| VRChat (105 frases) | 84,8 | 85,7 | **88,6** | 86,7 | 86,7 |
| VRChat (coincidencia exacta) | 44,8 | 54,3 | **55,2** | 54,3 | 56,2 |
| LLM locales (46 frases) | 84,8 | **87,0** | **87,0** | **87,0** | **87,0** |
| Jerga de internet (40 frases) | 92,5 | 92,5 | **95,0** | 92,5 | 92,5 |
| Alfanuméricos (30 frases, exacto) | 50,0 | 56,7 | 56,7 | 56,7 | 56,7 |
| Wikipedia subcultura | **82,4** | 81,4 | 81,2 | 81,6 | 82,0 |
| Wikipedia artículos nuevos (2024+) | 76,6 | 77,0 | 77,6 | 76,8 | 76,8 |
| Documentación técnica (MDN / Python) | 90,2 | 90,8 | **91,0** | 90,8 | 90,2 |
| Nombres propios | 64,6 | 65,4 | 64,4 | 64,6 | 64,4 |
| Wiktionary | 81,6 | 83,8 | 84,2 | 84,0 | no disponible |

En entradas reales de IME (364 registros de usuario), el modelo alcanza 87,64 de coincidencia exacta y 94,78 con tolerancia de notación.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en bf16 (90M parámetros); aproximadamente 100 MB en GGUF Q8_0 y unos 65 MB en Q5_K_M.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe en iGPUs y en CPU sin problema.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, GTX 1650, etc.) y en hardware integrado.
- Opciones de despliegue: llama.cpp con el pre-tokenizer `gpt2-small-japanese-char` (el GGUF no abre en el llama.cpp upstream, igual que el GGUF oficial de zenz); integración nativa en Zenzai / AzooKey; Transformers para los pesos safetensors.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible. Por el tamaño del modelo y el uso de decodificación greedy con vocabulario restringido, se espera latencia de milisegundos por conversión en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AJIMEE-Bench (exacto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sweet-zenz-v1.2-small | ~90M | contexto izquierdo de 40 caracteres | 89,0 | CC BY-SA 4.0 | safetensors + GGUF |
| sweet-zenz-v1.1-small | ~90M | contexto izquierdo de 40 caracteres | 88,0 | CC BY-SA 4.0 | safetensors + GGUF |
| zenz-v3.1-small | ~90M (no confirmado) | no disponible | 87,0 | no disponible en la información | GGUF oficial |
| sweet-zenz-v1.2-xsmall | ~22,5M | contexto izquierdo de 40 caracteres | no disponible | CC BY-SA 4.0 | safetensors + GGUF |

## Limitaciones y advertencias

- Retroceso en lecturas cortas sin contexto: la coincidencia de frecuencia baja de 82,9 (v1.1) a 81,9; si se prioriza ese caso, v1.1 puede ser mejor opción.
- Ligero descenso en Wikipedia de subcultura (81,4 a 81,2) y en nombres propios (65,4 a 64,4).
- El modelo está entrenado con texto de Common Crawl, por lo que puede reflejar sesgos y contenidos de páginas web; el autor advierte de posibles influencias de obras derivadas de la web y recomienda respetar los derechos de los sitios originales al usar las salidas.
- Riesgo de alucinación: como modelo generativo de conversión, puede producir kanji incorrectos o poco frecuentes en contextos ambiguos, especialmente con lecturas cortas o vocabulario fuera de dominio.
- Solo japonés: no soporta otros idiomas ni tareas de generación libre de texto.
- El GGUF no es compatible con el llama.cpp upstream; requiere el pre-tokenizer específico de Zenzai.
- La licencia CC BY-SA 4.0 exige atribución y compartir igual; para uso comercial es necesario cumplir ambas condiciones.
- El modelo está pensado para operar dentro de Zenzai con decodificación restringida; usarlo como generador libre de texto produciría resultados de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small
- Versión GGUF: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small-gguf
- Modelo base v1.1: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.1-small
- Versión xsmall v1.2: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall
- Zenzai (AzooKey KanaKanjiConverter): https://github.com/azooKey/AzooKeyKanaKanjiConverter
- Dataset zenz-v2.5-dataset: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- Tatoeba: https://tatoeba.org/
- SNOW (corpus de japonés sencillo): https://www.jnlp.org/GengoHouse/snow/top
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- hololive-dictionary: https://github.com/heppokofrontend/hololive-dictionary
- Dataset de errores de entrada de Wikipedia japonesa v2: https://nlp.ist.i.kyoto-u.ac.jp/?日本語Wikipedia入力誤りデータセット
