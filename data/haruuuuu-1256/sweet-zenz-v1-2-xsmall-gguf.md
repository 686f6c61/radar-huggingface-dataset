# haruuuuu-1256/sweet-zenz-v1.2-xsmall-gguf

## Resumen

sweet-zenz-v1.2-xsmall-gguf es la distribucion en formato GGUF del modelo sweet-zenz-v1.2-xsmall, un modelo GPT-2 de aproximadamente 22,5 millones de parametros disenado especificamente para la conversion kana-kanji (かな漢字変換) en teclados japoneses (IME). Lo desarrolla el autor independiente haruuuuu-1256 y esta pensado para integrarse en Zenzai, el motor de conversion del teclado japones AzooKey, sobre llama.cpp.

El modelo se obtiene por destilacion del modelo mayor sweet-zenz-v1.2-small (unos 90M de parametros) sobre la base zenz-v3.1-xsmall, seguido de un ajuste con GRPO y una mezcla de pesos con sweet-zenz-v1-xsmall. El resultado mejora a su predecesor en la evaluacion AJIMEE-Bench (de 68,0 a 72,5) y en la coincidencia exacta sobre registros reales de IME (de 80,22 a 82,69), a costa de un ligero retroceso en vocabulario de nicho como VRChat o terminos de LLM locales.

Esta publicacion concreta contiene los pesos cuantizados en GGUF (Q8_0 de 25 MB y Q5_K_M de 18 MB), lo que permite ejecutar la conversion en CPU con un consumo de memoria minimo. Es relevante para desarrolladores que construyen IME japoneses o herramientas de transliteracion con requisitos estrictos de latencia y huella de memoria, donde un modelo de 22,5M de parametros es mucho mas adecuado que un LLM generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), destilado de zenz-v3.1-xsmall |
| Parametros totales | 22.511.616 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el formato de prompt admite hasta 40 caracteres de contexto izquierdo) |
| Tipos de cuantizacion | GGUF Q8_0 (25 MB, recomendada) y Q5_K_M (18 MB); safetensors bf16 en el repo base |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (ggml-model-Q8_0.gguf, ggml-model-Q5_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT-2 con unos 22,5M de parametros, derivado de zenz-v3.1-xsmall. El entrenamiento consta de tres fases. Primero, destilacion del profesor sweet-zenz-v1.2-small durante 3.000 pasos, minimizando la entropia cruzada por token y la divergencia KL respecto a la distribucion del profesor, con prompts procedentes de los datos de entrenamiento de v1.2 (datos publicos mas Common Crawl) y de la parte de Wikipedia de zenz-v2.5-dataset. Segundo, un ajuste con GRPO sobre 71.930 prompts (vocabulario de dominio, homonimos y conversacion) durante 600 pasos, con una recompensa basada en coincidencia tolerante a variantes ortograficas y regularizacion KL con beta 0,1. Tercero, una mezcla de pesos: 65% del modelo destilado y ajustado con GRPO y 35% de sweet-zenz-v1-xsmall, para equilibrar la conversion general y el vocabulario de dominio.

Un detalle tecnico relevante es que, aunque la configuracion de zenz-v3.x define dropout 0,1, el autor lo desactiva durante el entrenamiento porque activarlo dispara la perdida. El formato de prompt es el de zenz-v3: contexto izquierdo de hasta 40 caracteres entre corchetes, la lectura en katakana y la secuencia de cierre con etiqueta de fin. Los metadatos GGUF (pre-tokenizer `gpt2-small-japanese-char`, IDs de BOS/EOS/PAD) coinciden con los del GGUF oficial de zenz-v3.1-xsmall.

## Capacidades

- Conversion kana-kanji: transforma lecturas en katakana en texto japones con la ortografia kanji adecuada, usando hasta 40 caracteres de contexto izquierdo.
- Desambiguacion de homonimos: selecciona el kanji correcto segun el contexto inmediato (evaluado en JWTD).
- Conversion de vocabulario de dominio: terminos de VRChat, LLM locales, jerga de internet, vocabulario tecnico (MDN, Python, Kubernetes) y nombres propios.
- Manejo de variantes ortograficas: produce salidas tolerantes a diferencias entre kana/kanji, letras latinas/katakana, cifras y espacios.
- Conversion de lecturas cortas: buena cobertura de lecturas frecuentes sin contexto (83,7 de coincidencia de frecuencia).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento; es un modelo especializado de conversion, no un asistente general.
- Capacidad multilingue: practicamente nula fuera del japones; solo maneja terminos en alfabeto latino incrustados en texto japones.

## Casos de uso

- Motor de conversion en IME de escritorio: integrado en Zenzai (AzooKey) sobre llama.cpp, convierte en tiempo real las lecturas katakana que introduce el usuario en kanji, con una huella de 18-25 MB que permite ejecutarlo en segundo plano sin impacto perceptible en el sistema.
- IME en dispositivos de bajos recursos: gracias a sus 22,5M de parametros y a la cuantizacion Q5_K_M de 18 MB, cabe en moviles, Raspberry Pi o navegadores mediante WebAssembly, donde un LLM generalista no seria viable.
- Herramientas de transcripcion y subtitulado japones: postprocesado de texto fonetico para reconstruir la ortografia kanji correcta en subtitulos generados automaticamente, usando el contexto de la frase previa.
- Normalizacion de texto para pipelines de NLP: conversion de corpus en kana a kanji antes de tareas de analisis morfologico o busqueda, aprovechando la tolerancia a variantes ortograficas.
- Correccion de entradas en formularios y buscadores japoneses: desambiguacion de homonimos en campos de texto corto con contexto limitado, donde el modelo rinde mejor que alternativas mayores en AJIMEE-Bench.
- Prototipado e investigacion en conversion kana-kanji: al ser un modelo pequeno, entrenable y con pesos abiertos, sirve como base para experimentos de destilacion, GRPO o mezcla de pesos en tareas de transliteracion.
- Asistentes de escritura para japones: sugerencia de kanji alternativos en editores de texto, con la ventaja de que el modelo puede ejecutarse localmente y sin conexion.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificacion greedy (coincidencia tolerante a variantes ortograficas salvo donde se indica "completa"):

| Evaluacion | zenz-v3.1-xsmall Q5 | v1 xsmall Q8 | v1.2 xsmall (bf16) | v1.2 Q8 | v1.2 Q5 |
|---|---|---|---|---|---|
| AJIMEE-Bench (200 preguntas, acc@1 completa) | 68,5 | 68,0 | 72,5 | 72,0 | 71,5 |
| AJIMEE-Bench MinCER (menor es mejor) | no disponible | no disponible | 4,05 | 4,05 | 4,30 |
| Coincidencia de frecuencia en lecturas cortas | no disponible | no disponible | 83,7 | 83,7 | 83,2 |
| zenz-v2.5-dataset Wikipedia (2.000) | 76,2 | 79,2 | 78,3 | 78,3 | 77,8 |
| JWTD homonimos (1.000) | 48,8 | 58,8 | 55,0 | 55,0 | 54,2 |
| JWTD homonimos, texto largo (300) | 36,0 | 46,0 | 40,0 | 39,3 | 41,3 |
| VRChat (105 frases) | 77,1 | 91,4 | 88,6 | 89,5 | 90,5 |
| Jerga de internet (40 frases) | 90,0 | 95,0 | 92,5 | 92,5 | 92,5 |
| Terminos de LLM locales (46 frases) | 69,6 | 89,1 | 84,8 | 84,8 | 84,8 |
| Wikipedia subcultura | 76,2 | 81,6 | 78,2 | 78,0 | 78,8 |
| Wikipedia articulos nuevos (2024+) | 67,4 | 72,4 | 71,2 | 71,2 | 72,2 |
| Documentacion tecnica (MDN / Python) | 82,2 | 88,8 | 87,2 | 86,4 | 87,6 |
| Wiktionary | 73,6 | 79,6 | 77,6 | 78,0 | 76,8 |
| Nombres propios | 49,8 | 57,2 | 51,6 | 51,8 | 51,2 |
| Registros de usuario (364, coincidencia completa) | no disponible | 80,22 | 82,69 | 82,42 | 82,14 |
| Registros de usuario (364, tolerante) | no disponible | 93,68 | 92,86 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en cualquier cuantizacion; el archivo Q8_0 ocupa 25 MB y el Q5_K_M 18 MB, y la inferencia cabe holgadamente en memoria compartida de CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) puede ejecutarlo sin problema, pero no aporta ventaja significativa frente a CPU para este tamano.
- Cabe en cualquier GPU consumer, incluida la gama integrada; tambien en moviles y en WebAssembly.
- Opciones de despliegue: llama.cpp con el pre-tokenizer `gpt2-small-japanese-char` (el llama.cpp estandar no abre estos GGUF; se necesita la variante que usa Zenzai), y Zenzai como integracion de referencia. vLLM, TGI u Ollama no estan documentados para este modelo.
- Latencia y throughput: no se publican cifras de latencia o tokens por segundo en la informacion disponible; por el tamano del modelo, se espera una latencia inferior a la de un LLM generalista, pero el dato no esta cuantificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AJIMEE-Bench (completa) | Registros de usuario (completa) | Licencia | Formato |
|---|---|---|---|---|---|---|
| sweet-zenz-v1.2-xsmall (este, Q8) | 22,5M | hasta 40 caracteres de contexto izquierdo | 72,0 | 82,42 | CC BY-SA 4.0 | GGUF, safetensors |
| sweet-zenz-v1-xsmall (Q8) | 22,5M | hasta 40 caracteres de contexto izquierdo | 68,0 | 80,22 | CC BY-SA 4.0 | GGUF, safetensors |
| zenz-v3.1-xsmall (Q5) | no disponible | no disponible | 68,5 | no disponible | no disponible | GGUF |
| sweet-zenz-v1.2-small (bf16) | ~90M | hasta 40 caracteres de contexto izquierdo | no disponible | no disponible | CC BY-SA 4.0 | safetensors, GGUF |

## Limitaciones y advertencias

- Solo soporta japones; no es util para otras lenguas ni para tareas generativas generales.
- Riesgo de alucinacion ortografica: puede producir kanji validos pero incorrectos en homonimos, especialmente en textos largos (40,0 en JWTD de texto largo frente a 46,0 de v1 xsmall).
- Retroceso respecto a v1 xsmall en vocabulario de nicho: VRChat (88,6 frente a 91,4), terminos de LLM locales (84,8 frente a 89,1), Wiktionary (77,6 frente a 79,6), JWTD homonimos (55,0 frente a 58,8) y nombres propios (51,6 frente a 57,2).
- El contexto se limita a 40 caracteres a la izquierda; frases mas largas o dependencias lejanas no se resuelven.
- Requiere el pre-tokenizer especifico de Zenzai; el llama.cpp estandar no puede abrir estos GGUF, lo que limita el despliegue a ese ecosistema.
- Licencia CC BY-SA 4.0: obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios que no quieran liberar su codigo.
- Los datos de entrenamiento incluyen Common Crawl, cuyos derechos pertenecen a los sitios originales y no se redistribuyen bajo una licencia concreta; el autor advierte de posibles influencias de obras de la web en las salidas.
- Los datos de evaluacion (AJIMEE-Bench, registros de usuario) no se usaron en el entrenamiento, pero las evaluaciones de VRChat, jerga de internet y terminos de LLM fueron creadas por el propio autor, lo que puede introducir sesgo de evaluacion.
- No dispone de tool calling, agentes, vision ni modo de razonamiento; no debe plantearse como sustituto de un LLM conversacional.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall-gguf
- Modelo base sin cuantizar (safetensors, bf16): https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall
- Modelo profesor sweet-zenz-v1.2-small: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small
- GGUF de sweet-zenz-v1.2-small: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small-gguf
- Modelo predecesor sweet-zenz-v1-xsmall: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-xsmall
- GGUF de sweet-zenz-v1-xsmall: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-xsmall-gguf
- Modelo upstream zenz-v3.1-xsmall: https://huggingface.co/Miwa-Keita/zenz-v3.1-xsmall
- Dataset zenz-v2.5-dataset: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Zenzai (AzooKeyKanaKanjiConverter): https://github.com/azooKey/AzooKeyKanaKanjiConverter
- Dataset de errores de entrada en Wikipedia japonesa v2: https://nlp.ist.i.kyoto-u.ac.jp/?日本語Wikipedia入力誤りデータセット
- RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- Tatoeba: https://tatoeba.org/
- SNOW T15 / T23: https://www.jnlp.org/GengoHouse/snow/top
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- hololive-dictionary: https://github.com/heppokofrontend/hololive-dictionary
