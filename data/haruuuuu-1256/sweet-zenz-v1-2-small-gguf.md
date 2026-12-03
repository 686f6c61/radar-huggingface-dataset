# haruuuuu-1256/sweet-zenz-v1.2-small-gguf

## Resumen

sweet-zenz-v1.2-small es un modelo de lenguaje especializado en conversion kana-kanji (かな漢字変換) para japones, es decir, la tarea de transformar una secuencia de lectura en katakana o hiragana en el texto japones correcto con la mezcla adecuada de kanji, katakana, hiragana y caracteres alfanumericos. Lo desarrolla el usuario haruuuuu-1256 y se distribuye como un derivado del modelo base sweet-zenz-v1.1-small, afinado adicionalmente con datos conversacionales, japones sencillo (やさしい日本語) y texto japones extraido de Common Crawl.

El modelo cuenta con aproximadamente 90,45 millones de parametros y sigue una arquitectura GPT-2 (transformer decoder-only) adaptada al formato de prompt de Zenzai, el motor de conversion kana-kanji del IME AzooKey. Esta pensado para integrarse en Zenzai a traves de llama.cpp, no como un modelo generativo de proposito general, y su ventana de contexto efectiva esta acotada por el formato de prompt: un maximo de 40 caracteres de contexto izquierdo mas la lectura a convertir.

La relevancia de esta version radica en las mejoras medidas frente a v1.1 en terminologia de VRChat, jerga de internet, documentacion tecnica y desambiguacion de homofonos del corpus JWTD, a costa de un ligero retroceso en la coincidencia de frecuencia de lecturas cortas y en el dominio subcultural. Se ofrece en cuantizaciones GGUF Q8_0 (recomendada) y Q5_K_M, lo que permite ejecutarlo en CPU con un consumo de memoria muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 90.450.432 (aprox. 90M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible como ventana formal; el formato de prompt admite hasta 40 caracteres de contexto izquierdo mas la lectura de entrada |
| Tipos de cuantizacion | GGUF Q8_0 (recomendada) y GGUF Q5_K_M; pesos originales en bf16 (safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (bf16) en el repo base; GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT-2 con unos 90M de parametros, especializado en la prediccion de la secuencia de conversion a partir de un prompt con el formato `[<contexto izquierdo max. 40 caracteres>]<lectura en katakana><resultado></s>`, identico al de la familia zenz-v3. El tokenizer GGUF declara `tokenizer.ggml.pre = gpt2-small-japanese-char`, el mismo pre-tokenizer que los GGUF oficiales de zenz-v3.1, lo que implica que este GGUF solo es utilizable con la build de llama.cpp que emplea Zenzai y no con el llama.cpp upstream.

El entrenamiento parte de sweet-zenz-v1.1-small mediante SFT adicional de 750 pasos sobre aproximadamente 480.000 ejemplos: 24.298 ejemplos de auto-destilacion en los que v1.1 acertaba (para preservar sus convenciones de escritura), unos 200.000 pares de conversion publicos (Wikipedia, Wiktionary, JWTD, documentacion tecnica), 50.000 de RealPersonaChat, 60.000 de Tatoeba, 50.000 de SNOW (japones sencillo) y 100.000 pares generados a partir de texto japones de Common Crawl (CC-MAIN-2026-47, WET), mas 20.000 ejemplos de distribucion previa de lecturas cortas. Tras el SFT se aplica una mezcla de pesos: 35% del modelo afinado y 65% de v1.1, para equilibrar precision general y vocabulario de dominio. El dropout se desactiva (frente al 0,1 de zenz-v3.x) porque su activacion disparaba la perdida sobre las propias salidas del modelo. Las lecturas de entrenamiento se asignaron con SudachiPy y SudachiDict (full, 2026-10-15), con fijacion manual de lectura para algunos terminos.

## Capacidades

- Conversion kana-kanji: transforma lecturas en katakana/hiragana en texto japones con la mezcla correcta de kanji, katakana, hiragana y caracteres alfanumericos.
- Desambiguacion de homofonos usando hasta 40 caracteres de contexto izquierdo.
- Cobertura de vocabulario tecnico: documentacion de MDN, Python, Kubernetes, Transformers, Hugging Face LLM Course y Microsoft Generative AI for Beginners.
- Cobertura de jerga: terminos de VRChat, jerga de internet (ネット語), terminologia de LLM locales y cadenas alfanumericas.
- Manejo de japones sencillo (やさしい日本語) gracias al corpus SNOW.
- Tolerancia a variacion de notacion (kana/kanji, letras latinas/katakana, notacion numerica, espacios) en la evaluacion.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito; no es un modelo de chat ni de generacion libre.
- Multilingue: exclusivamente japones; no se documenta soporte de otros idiomas.

## Casos de uso

- IME japones de escritorio: integracion en AzooKey u otro frontend que use Zenzai para convertir lo que el usuario teclea en kana a la frase final con kanji, aprovechando el contexto izquierdo de hasta 40 caracteres para desambiguar homofonos.
- Conversion en moviles y dispositivos de bajos recursos: con unos 90M de parametros y cuantizacion Q8_0, el modelo cabe en memoria muy reducida y puede ejecutarse en CPU, lo que lo hace viable en telefonos o equipos sin GPU.
- Procesamiento por lotes de transcripciones: conversion de grandes volumenes de texto en kana (por ejemplo, subtitulos o transcripciones ASR) a japones escrito correcto, con throughput alto por el tamano reducido del modelo.
- Normalizacion de texto japones en pipelines de NLP: uso como paso previo a indexacion, busqueda o analisis morfologico para obtener la forma escrita canonica de terminos a partir de su lectura.
- Soporte a comunidades de VRChat y contenido subcultural: la version v1.2 mejora especificamente terminologia de VRChat (88,6 en coincidencia tolerante a variantes frente a 85,7 de v1.1), util para chats y documentacion de esas comunidades.
- Documentacion tecnica en japones: conversion de terminos y frases en guias de MDN, Python, Kubernetes o Transformers, donde el modelo alcanza 91,0 de coincidencia tolerante a variantes.
- Entornos de investigacion sobre IME y conversion kana-kanji: modelo pequeno y reproducible para experimentar con tecnicas de decodificacion, mezcla de pesos o datos de aumento sin grandes requisitos de computo.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificacion greedy. La metrica es coincidencia tolerante a variantes de notacion salvo donde se indica "completo". En negrita, el mejor valor del modelo sin cuantizar.

| Evaluacion | zenz-v3.1-small | sweet-zenz-v1.1 | sweet-zenz-v1.2 | v1.2 Q8_0 | v1.2 Q5_K_M |
|---|---|---|---|---|---|
| AJIMEE-Bench (200 preguntas, acc@1 exacto) | 87,0 | 88,0 | **89,0** | 88,5 | 86,0 |
| AJIMEE-Bench MinCER (menor es mejor) | **1,58** | 1,64 | 1,59 | 1,60 | 1,89 |
| Coincidencia de frecuencia en lecturas cortas (sin contexto) | 77,9 | **82,9** | 81,9 | 82,4 | 81,5 |
| Homofonos cotidianos (40 frases, autor) | 82,5 | 87,5 | 87,5 | 87,5 | 87,5 |
| Homofonos JWTD (1.000 preguntas) | 61,3 | 63,2 | **63,9** | 63,8 | 62,9 |
| Homofonos JWTD, frases largas (300 preguntas) | 52,0 | 57,0 | 57,3 | 56,7 | 56,3 |
| Wikipedia de zenz-v2.5-dataset (2.000 ejemplos) | **84,5** | 83,8 | 83,7 | 83,6 | 83,9 |
| Terminos de VRChat (105 frases, autor) | 84,8 | 85,7 | **88,6** | 86,7 | 86,7 |
| Terminos de VRChat (coincidencia exacta) | 44,8 | 54,3 | **55,2** | 54,3 | 56,2 |
| Terminos de LLM locales (46 frases, autor) | 84,8 | **87,0** | **87,0** | **87,0** | **87,0** |
| Jerga de internet (40 frases, autor) | 92,5 | 92,5 | **95,0** | 92,5 | 92,5 |
| Alfanumericos (30 frases, autor, exacto) | 50,0 | 56,7 | 56,7 | 56,7 | 56,7 |
| Wikipedia subcultura | **82,4** | 81,4 | 81,2 | 81,6 | 82,0 |
| Wikipedia articulos nuevos (2024 en adelante) | 76,6 | 77,0 | 77,6 | 76,8 | 76,8 |
| Documentacion tecnica (MDN / Python docs) | 90,2 | 90,8 | **91,0** | 90,8 | 90,2 |
| Nombres propios | 64,6 | 65,4 | 64,4 | 64,6 | 64,4 |
| Wiktionary | 81,6 | 83,8 | 84,2 | 84,0 | no disponible |

Ademas, el autor reporta sobre 364 entradas reales de IME: coincidencia exacta 87,64 y coincidencia tolerante a variantes 94,78.

## Requisitos de hardware

- VRAM estimada: con Q8_0, aproximadamente 0,1 GB de pesos mas overhead de contexto; con Q5_K_M, algo menos. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requieren; cualquier GPU con al menos 1-2 GB libres (por ejemplo, GTX 1050, RTX 3050, RTX 4090) puede ejecutarlo, y la CPU es una opcion perfectamente valida.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual, e incluso en dispositivos integrados.
- Opciones de despliegue: llama.cpp a traves de la integracion Zenzai (build especifica, no el llama.cpp upstream); el repo base `sweet-zenz-v1.2-small` con safetensors es para Transformers.
- Latencia y throughput: no se publican cifras concretas. Por el tamano (90M) y la cuantizacion, la inferencia por conversion es del orden de milisegundos en CPU moderna, pero es una estimacion no verificada en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sweet-zenz-v1.2-small | aprox. 90M | contexto izquierdo de 40 caracteres en el prompt | CC BY-SA 4.0 | safetensors + GGUF Q8_0/Q5_K_M | Mejor AJIMEE-Bench (89,0) y VRChat (88,6) de la familia |
| sweet-zenz-v1.1-small | aprox. 90M | idem | CC BY-SA 4.0 | safetensors + GGUF | Mejor en lecturas cortas (82,9) y Wikipedia subcultura (81,4); opcion si se prioriza ese dominio |
| sweet-zenz-v1.2-xsmall | aprox. 22,5M | idem | no disponible en la informacion | safetensors + GGUF | Version mas pequena de la misma generacion; prioriza tamano y velocidad |
| zenz-v3.1-small | no disponible | idem | no disponible en la informacion | GGUF oficial | Referencia externa; mejor MinCER (1,58) y Wikipedia (84,5), peor en VRChat y jerga |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en conversion kana-kanji; no es un chatbot ni un generador de texto libre, y no soporta tool calling, agentes ni vision.
- Solo japones; no hay soporte documentado de otros idiomas.
- El contexto izquierdo esta limitado a 40 caracteres, lo que puede ser insuficiente para desambiguar homofonos en frases muy largas o con dependencias lejanas.
- Retrocesos medidos frente a v1.1: coincidencia de frecuencia en lecturas cortas (81,9 frente a 82,9), Wikipedia subcultura (81,2 frente a 81,4) y nombres propios (64,4 frente a 65,4). Si el caso de uso prioriza esos dominios, v1.1 puede ser preferible.
- El GGUF no se puede abrir con el llama.cpp upstream; requiere la build que usa Zenzai. Esto limita la portabilidad a otros runners.
- Parte del entrenamiento usa texto de Common Crawl con derechos de los sitios originales; el autor advierte que las obras de paginas web pueden haber influido en el modelo y que no se concede licencia de redistribucion sobre ese contenido. Revisar derechos antes de uso comercial de las salidas.
- Licencia CC BY-SA 4.0: el uso comercial esta permitido, pero las obras derivadas deben compartirse bajo la misma licencia y con atribucion.
- Riesgo de alucinacion en el sentido de producir conversiones plausibles pero incorrectas, especialmente en nombres propios (64,4 de coincidencia tolerante) y cadenas alfanumericas (56,7 de coincidencia exacta).
- No se documentan sesgos especificos mas alla de los derivados del corpus web y de los diccionarios usados; conviene auditar terminos sensibles en despliegues publicos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small-gguf
- Modelo base sin cuantizar: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small
- Version anterior v1.1: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.1-small
- Version anterior v1.1 GGUF: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.1-small-gguf
- Version xsmall v1.2: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall
- Version xsmall v1.2 GGUF: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall-gguf
- Version v1-small: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-small
- Version v1-small GGUF: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-small-gguf
- Version v1-xsmall (destilada): https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-xsmall
- Version v1-xsmall GGUF: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-xsmall-gguf
- Zenzai / AzooKeyKanaKanjiConverter: https://github.com/azooKey/AzooKeyKanaKanjiConverter
- Dataset zenz-v2.5-dataset: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- Tatoeba: https://tatoeba.org/
- SNOW (japones sencillo): https://www.jnlp.org/GengoHouse/snow/top
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- hololive-dictionary: https://github.com/heppokofrontend/hololive-dictionary
- Dataset de errores de entrada en Wikipedia japonesa v2: https://nlp.ist.i.kyoto-u.ac.jp/?日本語Wikipedia入力誤りデータセット
