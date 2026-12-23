# kjarni-ai/g2p_multilingual_byT5_tiny_8_layers_100

## Resumen

`kjarni-ai/g2p_multilingual_byT5_tiny_8_layers_100` es un modelo de conversion grafema-fonema (G2P, grapheme-to-phoneme) basado en ByT5 tiny de 8 capas, empaquetado por kjarni-ai para ejecutarse localmente con la libreria Kjarni. Su tarea es transformar una palabra y un codigo de idioma en su transcripcion fonetica en IPA: por ejemplo, la entrada `<eng-us>: barbecued` produce `ˈbɑɹbɪkjud`. No es un modelo de proposito general, sino un componente especializado de un pipeline de sintesis de voz (TTS), donde se invoca para resolver palabras que los diccionarios de pronunciacion no cubren.

El modelo procede de `charsiu/g2p_multilingual_byT5_tiny_8_layers_100` (proyecto CharsiuG2P de Jian Zhu, Cong Zhang y David Jurgens), con pesos convertidos de `pytorch_model.bin` a safetensors sin cambios y el tokenizador ByT5 de `google/byt5-small`. Con unos 7,28 millones de parametros y un repositorio de 29 MB, es lo bastante pequeno para descargarse y ejecutarse dentro de una pagina web; la propia model card lo situa como la variante ligera frente a `g2p_multilingual_byT5_small_100` (1,2 GB), mas precisa.

Su relevancia actual radica en que cubre aproximadamente 100 idiomas con un modelo de 29 MB y licencia MIT, lo que permite integrar transcripcion fonetica en aplicaciones de navegador, moviles o entornos sin GPU, algo inviable con los modelos G2P de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder ByT5 (T5 con tokenizacion a nivel de byte) |
| Parametros totales | 7.280.000 (7,28 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Aproximadamente 100 (según CharsiuG2P); la model card cita `eng-us`, `eng-uk`, `ice`, `ger`, `fra` como ejemplos |
| Licencia | MIT |
| Formato de pesos | safetensors (embeddings de entrada y salida atados a `shared.weight`, almacenados una sola vez) |
| Tamano del repositorio | 29 MB |
| Libreria | kjarni (0.9.2 o superior, nombre interno `byt5-g2p-tiny`) |
| Pipeline en el Hub | text-generation (la model card declara `text2text-generation`) |
| Modelo base | charsiu/g2p_multilingual_byT5_tiny_8_layers_100 |

## Arquitectura y entrenamiento

Se trata de un modelo ByT5 (T5 con vocabulario de bytes en lugar de subpalabras BPE), configurado con 8 capas de encoder y 8 de decoder y unos 7,28 M de parametros. La tokenizacion a nivel de byte permite procesar sin problemas alfabetos no latinos y caracteres Unicode, lo que explica su cobertura de unos 100 idiomas. El prompt sigue el formato de los autores (`<codigo_idioma>: palabra`) y la decodificacion es greedy.

Los pesos son los originales de CharsiuG2P, publicados en el articulo "ByT5 model for massively multilingual grapheme-to-phoneme conversion" (Zhu, Zhang y Jurgens, 2022, arXiv:2204.03067). kjarni-ai no ha reentrenado el modelo: solo ha convertido los pesos a safetensors y ha incorporado los ajustes del tokenizador de `google/byt5-small`. La model card indica que, con el mismo prompt y decodificacion greedy, la salida de Kjarni coincide con la de transformers sobre los pesos originales, verificado en 27 palabras en ingles e islandes. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Conversion grafema-fonema (G2P): transforma una palabra en su transcripcion IPA, condicionada por codigo de idioma.
- Cobertura multilingue de aproximadamente 100 idiomas, con codigos del proyecto CharsiuG2P (`eng-us`, `eng-uk`, `ice`, `ger`, `fra`, etc.).
- Procesamiento a nivel de byte (ByT5), lo que permite manejar alfabetos no latinos y caracteres Unicode sin tokenizacion subpalabra.
- Inferencia por lotes: `pronounce_batch` / `PronounceBatch` en las distintas APIs para procesar varias palabras de un mismo idioma.
- Integracion en pipelines TTS: pensado para alimentar un sintetizador (la model card menciona Kokoro) con pronunciaciones de palabras ausentes en diccionarios.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es un modelo text2text especializado.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Sintesis de voz en navegador: el modelo (29 MB) puede descargarse dentro de una pagina web y resolver en cliente la pronunciacion IPA de palabras que el diccionario del TTS no contiene, evitando una llamada al servidor.
- Sistemas TTS multilingues en produccion: integrado en un pipeline de texto a voz para generar fonemas de nombres propios, extranjerismos o terminos tecnicos en cualquiera de los ~100 idiomas soportados.
- Aplicaciones educativas de idiomas: generacion automatica de transcripciones IPA para ejercicios de pronunciacion de vocabulario, con ejecucion local en movil o escritorio.
- Procesamiento de diccionarios y lexicos: conversion masiva de listas de palabras a IPA mediante `pronounce_batch` para construir o completar diccionarios de pronunciacion.
- Accesibilidad y lectura asistida: generacion de guias de pronunciacion para lectores de pantalla o aplicaciones de aprendizaje de lectura en varios idiomas.
- Herramientas de desarrollo en multiples lenguajes: la libreria Kjarni ofrece APIs en Python, Rust, C#, C++ y Go, lo que permite incrustar la transcripcion fonetica en backends o aplicaciones nativas sin dependencias de GPU.
- Normalizacion fonetica en investigacion linguistica: obtencion rapida de transcripciones IPA de corpus de palabras para analisis comparativos entre idiomas.

## Benchmarks y rendimiento

Resultados publicados por los autores de CharsiuG2P sobre palabras de test reservadas (500 por idioma, para idiomas con mas de 3000 entradas de diccionario). Metricas: phone error rate (PER) y word error rate (WER).

| Modelo | PER | WER |
|---|---|---|
| g2p_multilingual_byT5_tiny_8_layers_100 (este modelo, 29 MB) | 0,107 | 0,314 |
| g2p_multilingual_byT5_tiny_12_layers_100 | 0,098 | 0,287 |
| g2p_multilingual_byT5_tiny_16_layers_100 (83 MB) | 0,096 | 0,281 |
| g2p_multilingual_byT5_small_100 (1,2 GB) | 0,089 | 0,261 |

En terminos practicos, aproximadamente uno de cada nueve fonemas es incorrecto y una de cada tres palabras contiene al menos un error. Los pesos son los originales sin modificar, por lo que estas cifras aplican tal como se publicaron.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en fp32 para los 7,28 M de parametros; cabe holgadamente en CPU y en cualquier GPU.
- GPU recomendadas: ninguna en particular; el modelo esta disenado para ejecutarse en CPU, en navegador o en dispositivos de gama baja. Funciona en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) sin requisitos especiales.
- Cabe en GPU consumer: si, en todas; tambien en moviles y navegadores.
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++, Go); los pesos safetensors son compatibles con transformers usando el tokenizador de `google/byt5-small`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | PER | WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| g2p_multilingual_byT5_tiny_8_layers_100 (este) | 7,28 M | 29 MB | 0,107 | 0,314 | MIT | Hugging Face, Kjarni |
| g2p_multilingual_byT5_tiny_12_layers_100 | no disponible | no disponible | 0,098 | 0,287 | MIT (CharsiuG2P) | Hugging Face |
| g2p_multilingual_byT5_tiny_16_layers_100 | no disponible | 83 MB | 0,096 | 0,281 | MIT (CharsiuG2P) | Hugging Face |
| g2p_multilingual_byT5_small_100 | no disponible | 1,2 GB | 0,089 | 0,261 | MIT (CharsiuG2P) | Hugging Face, Kjarni (`byt5-g2p`) |

La familia CharsiuG2P comparte arquitectura ByT5 y cobertura de ~100 idiomas; la diferencia principal es el compromiso entre tamano y precision. Este modelo es la variante mas ligera, adecuada para entornos con restricciones severas de memoria o ancho de banda, a costa de un PER y WER algo peores que las variantes de 12 y 16 capas y del modelo small.

## Limitaciones y advertencias

- Precision limitada: aproximadamente 1 de cada 9 fonemas es erroneo y 1 de cada 3 palabras contiene al menos un error (PER 0,107; WER 0,314).
- Variacion fuerte por idioma: los idiomas con escritura latina obtienen los mejores resultados; las variedades del chino, el japones, el vietnamita y la mayoria de lenguas asiaticas son mas dificiles, segun el articulo de los autores.
- Idiomas no vistos: el rendimiento en idiomas no incluidos en el entrenamiento es bajo, y los sistemas de escritura no vistos fallan.
- Datos de uzbeko incorrectos: los autores advierten que los datos de `uzb` son erroneos, por lo que su salida no debe confiarse.
- Requiere prompt con formato exacto (`<lang>: word`, tokenizado con `add_special_tokens=False`) y decodificacion greedy para reproducir los resultados publicados.
- No es un modelo generativo de proposito general: no debe usarse para generacion de texto, codigo, razonamiento ni dialogos.
- Licencia MIT: permite uso comercial sin restricciones mas alla de la atribucion, pero el modelo hereda las limitaciones de precision de los pesos originales.
- La model card no documenta sesgos especificos ni riesgos de alucinacion en el sentido habitual de los LLM, aunque si errores sistematicos de transcripcion en los idiomas peor cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/g2p_multilingual_byT5_tiny_8_layers_100
- Modelo base original: https://huggingface.co/charsiu/g2p_multilingual_byT5_tiny_8_layers_100
- Repositorio CharsiuG2P: https://github.com/lingjzhu/CharsiuG2P
- Articulo del modelo: https://arxiv.org/abs/2204.03067
- Tokenizador ByT5 de referencia: https://huggingface.co/google/byt5-small
- Variante small empaquetada por kjarni-ai: https://huggingface.co/kjarni-ai/g2p_multilingual_byT5_small_100
- Plataforma Kjarni: https://kjarni.ai
- Repositorio y releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Libreria Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
