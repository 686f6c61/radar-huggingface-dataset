# lzrpw/mbart-50-toki-pona

## Resumen

`lzrpw/mbart-50-toki-pona` es un modelo de traduccion automatica basado en mBART-50 (611 M de parametros) y afinado por el usuario lzrpw para traducir entre toki pona y ocho idiomas naturales: ingles, aleman, frances, espanol, portugues, ruso y chino, ademas de la propia toki pona. Resuelve un problema muy concreto: la ausencia de soporte de toki pona en los modelos de traduccion multilingues habituales, que no disponen ni de codigo de idioma propio ni de datos suficientes en esa lengua construida.

El modelo reutiliza el codigo de idioma `sw_KE` (suajili) para representar toki pona, ya que mBART-50 no tiene un codigo especifico. No traduce suajili. Segun la model card, la direccion hacia toki pona es la mas solida, y el modelo esta pensado para textos cortos y sencillos (frases, relatos breves, conversacion cotidiana), no para parrafos tecnicos largos.

Es relevante para desarrolladores e investigadores interesados en lenguas de bajos recursos o construidas, en traduccion multilingue de bajo coste computacional y en el reutilizacion de checkpoints multilingues preentrenados para dominios con muy pocos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50), preentrenado con denoising y afinado para traduccion |
| Parametros totales | 611.129.542 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via CTranslate2 u otras herramientas, no documentada por el autor) |
| Idiomas soportados | tok (toki pona, codigo `sw_KE`), en, de, fr, es, pt, ru, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mbart-large-50-many-to-many-mmt`, un transformer encoder-decoder multilingue de 611 M de parametros. El afinado se realizo durante 4.000 pasos de 8.192 tokens, con AdamW, learning rate 5e-5 con decaimiento lineal tras 400 pasos de warm-up, label smoothing de 0,1 y secuencias de hasta 512 tokens. El checkpoint publicado corresponde al ultimo paso, que tambien obtuvo la mejor puntuacion en los conjuntos de desarrollo.

La composicion de datos combina pares de traduccion de Tatoeba (toki pona con ingles, aleman, frances, espanol, portugues, ruso y chino), frases de cursos y lecciones de toki pona alojados en GitHub en varios idiomas, la traduccion al toki pona del juego A Dark Room, las listas de palabras sona Linku y lipu sona emparejadas con otros idiomas, traducciones al toki pona generadas por Claude (preguntas y respuestas, glosarios, *The Problems of Philosophy* de Bertrand Russell) y relatos y articulos traducidos automaticamente, usados solo en la direccion toki pona a ingles. Para preservar el resto de idiomas, el 12 % de los tokens fueron traducciones entre lenguas naturales (News Commentary y Tatoeba). Un 27 % correspondio a tareas de denoising (restauracion de texto en toki pona y mixto toki pona/ingles con spans enmascarados), siguiendo el preentrenamiento de mBART.

Se trata de un reentrenamiento del 20 de diciembre de 2026 del modelo que genero las traducciones de mBART en los datasets `toki-pona-mt-*`; los pesos originales se perdieron y se reprodujo con los mismos datos y ajustes, con puntuaciones dentro de un punto de las originales.

## Capacidades

- Traduccion de texto entre toki pona y ingles, aleman, frances, espanol, portugues, ruso y chino, en ambas direcciones.
- Traduccion entre lenguas naturales (por ejemplo, aleman a ingles e ingles a aleman), gracias al 12 % de datos de retencion multilingue.
- Tarea de denoising de texto en toki pona y mixto toki pona/ingles, heredada del preentrenamiento de mBART.
- Generacion de texto con decodificacion por beam search (4 beams recomendados por el autor para mayor fidelidad) o greedy.
- No dispone de tool calling, function calling, modo de razonamiento, vision ni audio.
- Soporte multilingue limitado a los ocho idiomas indicados; no traduce suajili pese a usar su codigo.

## Casos de uso

- Traduccion de frases y textos breves entre toki pona y espanol o ingles en aplicaciones educativas: el modelo esta afinado para frases sencillas y conversacion cotidiana, con chrF++ de 67,5 en Tatoeba ingles hacia toki pona.
- Localizacion de contenidos de cursos y lecciones de toki pona: los datos de entrenamiento incluyen frases de cursos y lecciones de GitHub, lo que favorece este dominio concreto (chrF++ de 73,0 hacia toki pona en frases de cursos).
- Traduccion de relatos cortos y cuentos: el autor indica que el modelo es adecuado para historias y conversacion diaria; se puede integrar en un pipeline de traduccion por frases con beam search de 4 haces.
- Traduccion inversa (toki pona a ingles o espanol) para revision de textos generados en toki pona: util para comprobar la fidelidad de traducciones hacia toki pona, aunque con menor calidad (chrF++ de 44,9 en Tatoeba ingles desde toki pona).
- Traduccion multilingue de bajo coste en entornos con recursos limitados: con 611 M de parametros y conversion a CTranslate2 (el autor reporta aproximadamente el doble de velocidad), cabe en GPU consumer y permite desplegar un traductor multilingue en servidores modestos.
- Traduccion de preguntas y respuestas o glosarios en toki pona: el modelo fue entrenado con preguntas y respuestas y listas de palabras (sona Linku, lipu sona), por lo que puede usarse en herramientas de consulta terminologica.
- Traduccion entre lenguas naturales en un pipeline multilingue pequeno: el modelo mantiene capacidad de traduccion aleman-ingles (chrF++ de 60,5 en News Commentary) y ingles-aleman (56,0), lo que permite reutilizarlo como traductor generico de ocho idiomas sin cargar otro modelo.

## Benchmarks y rendimiento

El autor publica puntuaciones chrF++ sobre datos reservados, con beam search (mayor es mejor):

| Conjunto | Hacia toki pona | Desde toki pona |
|---|---|---|
| Tatoeba, ingles | 67,5 | 44,9 |
| 80 preguntas cortas, ingles | 62,2 | 38,6 |
| Frases de cursos y lecciones, ingles | 73,0 | 27,2 |
| Tatoeba, media de de, fr, es, pt, ru, zh | 69,9 | 36,5 |

Ademas, en News Commentary el modelo obtiene 60,5 de aleman a ingles y 56,0 de ingles a aleman.

En una prueba ciega con 30 parrafos en ingles, un juez Claude evaluo entre el 40 y el 53 % de las traducciones del modelo original como totalmente fieles, segun la ejecucion; la mayoria de los textos enciclopedicos sencillos fueron fieles, pero pocos textos cientificos. Un fine-tune de TranslateGemma obtuvo un 67 % en la misma prueba.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,5 GB de pesos mas activaciones y cache; en fp16/bf16 alrededor de 1,3 GB.
- Cabe en GPU consumer de gama media y baja (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en CPU para lotes pequenos.
- GPU recomendadas para produccion: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o L4 para alto throughput.
- Opciones de despliegue: Hugging Face Transformers (`MBartForConditionalGeneration`), CTranslate2 (el autor reporta aproximadamente el doble de velocidad tras la conversion), y despliegue via TGI o servidores propios basados en Transformers. No se documenta soporte directo en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; el autor solo indica la mejora relativa de CTranslate2 y recomienda beam search de 4 haces (mas lento que greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lzrpw/mbart-50-toki-pona | 611 M | 512 tokens | tok + en, de, fr, es, pt, ru, zh | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | 611 M | 512 tokens | 50 idiomas (sin toki pona) | MIT (licencia de fairseq para pesos preentrenados) | Hugging Face |
| lzrpw/translategemma-4b-toki-pona-lora | no disponible (base TranslateGemma 4B) | no disponible | toki pona y otros | no disponible | Hugging Face |
| Modelos NLLB-200 (por ejemplo, distil-600M) | 600 M aprox. (distil) | 512 tokens | 200 idiomas (sin toki pona) | CC-BY-NC 4.0 en la mayoria de variantes | Hugging Face |

El modelo se distingue de mBART-50 original por el soporte de toki pona; frente al fine-tune de TranslateGemma, es mucho mas pequeno (611 M frente a 4 B) aunque con menor fidelidad en parrafos segun la prueba ciega del autor.

## Limitaciones y advertencias

- Parrafos largos: en la prueba ciega con 30 parrafos en ingles, solo entre el 40 y el 53 % de las traducciones se consideraron totalmente fieles; los textos cientificos rinden peor.
- Terminos tecnicos: terminos relacionados colapsan a menudo en la misma frase en toki pona (por ejemplo, "rods and cones"), lo que puede producir contradicciones internas.
- Numeros y nombres propios: los numeros son incorrectos con frecuencia y los nombres se escriben de forma inconsistente.
- Entradas largas: pueden caer en bucles de repeticion.
- Direccion asimetrica: la traduccion desde toki pona es notablemente peor que hacia toki pona (chrF++ de 27,2 frente a 73,0 en frases de cursos).
- Codigo de idioma: toki pona usa `sw_KE`, reutilizado del suajili; el modelo no traduce suajili, lo que puede confundir a usuarios que asuman ese codigo para suajili.
- Licencia: MIT para el modelo, pero los textos de entrenamiento conservan sus propias licencias y no forman parte del repositorio; conviene revisar las condiciones de los datasets de origen si se redistribuyen datos.
- Sesgos: no se documentan sesgos especificos; al tratarse de una lengua construida con pocos hablantes y datos generados en parte por modelos (Claude) y traduccion automatica, existe riesgo de sesgo de dominio y de errores propagados desde esos datos.
- En produccion: se recomienda usar beam search de 4 haces y limitar la longitud de entrada; el modelo no es adecuado para traduccion de documentos largos ni textos tecnicos sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lzrpw/mbart-50-toki-pona
- Modelo base: https://huggingface.co/facebook/mbart-large-50-many-to-many-mmt
- Dataset de ejemplo: https://huggingface.co/datasets/lzrpw/toki-pona-mt-apache
- Fine-tune alternativo de TranslateGemma: https://huggingface.co/lzrpw/translategemma-4b-toki-pona-lora
- CTranslate2: https://github.com/OpenNMT/CTranslate2
