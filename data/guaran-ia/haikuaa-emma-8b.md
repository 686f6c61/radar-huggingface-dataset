# guaran-ia/haikuaa-emma-8b

## Resumen

haikuaa-emma-8b es un modelo de lenguaje base de 8.031 millones de parametros desarrollado por guaran-ia, un proyecto orientado a construir tecnologia linguistica para el guarani. Se obtiene mediante preentrenamiento continuado (continued pretraining) sobre el modelo MaLA-LM/emma-500-llama3.1-8b-bi, que a su vez deriva de la arquitectura Llama 3.1 8B. El objetivo es mejorar la competencia del modelo en guarani, un idioma de bajos recursos, sin degradar su rendimiento en espanol e ingles.

La intervencion tecnica consiste en ampliar el vocabulario con 100 tokens nuevos aprendidos de texto en guarani (inicializando las filas de embedding y de salida a partir de las piezas que sustituyen) y aplicar un preentrenamiento selectivo: se entrenan los embeddings de entrada, la capa de salida, los dos primeros y los dos ultimos bloques del transformer y la normalizacion final (aproximadamente el 24 % de los parametros), mientras que los bloques intermedios permanecen congelados. El entrenamiento utiliza unos 39 millones de palabras, con un corpus central en guarani de unos 26 millones de palabras y una muestra del 25 % de un pool sintetico, mas ejemplos extractivos de QA en espanol (SQAC) e ingles (SQuAD).

Es relevante porque demuestra que un ajuste quirurgico de vocabulario y bloques perifericos sobre un modelo multilingue existente puede multiplicar el rendimiento en un idioma de bajos recursos: la media de MultiWikiQA F1 y Belebele pasa de 26,8 a 45,2 puntos porcentuales respecto al modelo base sin tocar. No obstante, es un modelo base sin ajuste de instrucciones ni de seguridad, pensado para continuar texto y como punto de partida para fine-tuning posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) |
| Parametros totales | 8.031.113.216 (8,03 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.1 8B; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el autor recomienda cargar en bfloat16, que es como se evaluo) |
| Idiomas soportados | guarani (gn), espanol (es), ingles (en) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy de Meta) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.1 8B, adaptado desde MaLA-LM/emma-500-llama3.1-8b-bi. La adaptacion combina dos tecnicas: extension de vocabulario y preentrenamiento continuado selectivo. Se anadieron 100 tokens nuevos aprendidos de texto en guarani, y las filas correspondientes de la matriz de embeddings de entrada y de la capa de salida se inicializaron a partir de las piezas que reemplazan, de modo que el modelo parte de un estado ya informado en lugar de inicializacion aleatoria.

El preentrenamiento selectivo congela los bloques intermedios del transformer y entrena solo los embeddings de entrada, la capa de salida, los dos primeros y los dos ultimos bloques y la normalizacion final, lo que supone aproximadamente el 24 % de los parametros. Los datos ascienden a unos 39 millones de palabras: un corpus central en guarani de unos 26 millones de palabras (FineWeb2, HPLT, MADLAD-400, noticias paraguayas, Wikipedia en guarani, el lado guarani de corpus paralelos, transcripciones de voz, libros y otros textos), una muestra del 25 % de un pool sintetico en guarani (traducciones automaticas, texto generado por gramatica y por LLM) y ejemplos extractivos de QA en espanol (SQAC, 5 % de las palabras) e ingles (SQuAD, 10 %). El calendario de entrenamiento es de una epoca, con bloques de 512 tokens, learning rate pico de 5e-5 con warmup y decaimiento coseno. No se menciona RLHF ni DPO: es un modelo base de continuacion de texto.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto en guarani, espanol e ingles.
- Mejora sustancial en comprension lectora y QA en guarani respecto al modelo base (MultiWikiQA F1 de 15,4 a 51,3).
- Razonamiento basico y conocimiento enciclopedico en guarani (gn-PIQA 58,0; gn-Global-MMLU-Lite 35,2).
- Aritmetica basica en guarani (gn-MGSM 21,5, con una traduccion nueva aun no publica).
- Capacidad de inferencia linguistica en guarani limitada: empeora en gn-WNLI (42,9 frente a 49,0 del base).
- No incluye tool calling, function calling, modo de razonamiento explicito ni capacidades de vision o audio: es un modelo base sin ajuste de instrucciones.
- No dispone de etiquetas think ni de modo thinking.
- Multilingue en los tres idiomas declarados (gn, es, en), con el guarani como foco principal.

## Casos de uso

- Continuacion y generacion de texto en guarani: el modelo puede completar articulos, noticias o textos divulgativos en guarani a partir de un prefijo, gracias a la extension de vocabulario y al corpus de preentrenamiento continuado en ese idioma.
- Punto de partida para fine-tuning de instrucciones en guarani: al ser un modelo base con licencia Llama 3.1, se puede ajustar con datos de instrucciones en guarani para construir un asistente conversacional especifico del idioma.
- Traduccion asistida guarani-espanol e ingles: el modelo ha visto el lado guarani de corpus paralelos y puede usarse como componente de sistemas de traduccion o como generador de candidatos en pipelines de post-edicion.
- Investigacion en procesamiento de lenguas de bajos recursos: sirve como linea base reproducible para estudiar el efecto de la extension de vocabulario y del preentrenamiento selectivo frente a modelos multilingues genericos.
- Generacion de material educativo en guarani: puede redactar explicaciones, resumenes o ejercicios escolares en guarani, aunque requiere revision humana por el riesgo de alucinacion.
- Sistemas de recuperacion aumentada (RAG) sobre documentos en guarani: combinado con un indice vectorial, puede responder preguntas sobre corpus en guarani; su mejora en MultiWikiQA (51,3 F1) lo hace util para QA extractivo y generativo.
- Normalizacion y limpieza de texto en guarani: puede completar o reescribir fragmentos de transcripciones de voz y textos historicos para alimentar corpus posteriores.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, mayor es mejor):

| Tarea | haikuaa-emma-8b | emma-500-llama3.1-8b-bi (sin tocar) |
|---|---:|---:|
| Media de MultiWikiQA F1 y Belebele accuracy | 45,2 | 26,8 |
| MultiWikiQA F1 | 51,3 | 15,4 |
| Belebele accuracy | 39,1 | 38,1 |
| gn-PIQA | 58,0 | 57,0 |
| gn-Global-MMLU-Lite | 35,2 | 33,0 |
| gn-MGSM (traduccion nueva, no publica) | 21,5 | 18,7 |
| gn-WNLI | 42,9 | 49,0 |

La mejora principal se concentra en MultiWikiQA (comprension lectora en guarani), con un salto de 35,9 puntos. Belebele, PIQA, Global-MMLU-Lite y MGSM mejoran de forma moderada, mientras que WNLI empeora 6,1 puntos. No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar fuera de los indicados.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: unos 16 GB solo para los pesos (8,03 mil millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 18-20 GB para contextos moderados.
- En cuantizacion de 8 bits: aproximadamente 8-9 GB de VRAM; en 4 bits: unos 4,5-5,5 GB, aunque el autor no publica cuantizaciones oficiales ni recomienda ninguna.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para produccion; una RTX 4090 (24 GB) puede cargar el modelo en bfloat16 con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 y en tarjetas de 8-12 GB si se cuantiza a 8 o 4 bits (cuantizacion no oficial).
- Opciones de despliegue: transformers (recomendado por el autor, con `dtype=torch.bfloat16` y `device_map="auto"`), text-generation-inference (el repo incluye el tag), endpoints compatibles; vLLM, llama.cpp y Ollama no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en guarani | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| haikuaa-emma-8b | 8,03 B | no disponible | Media MultiWikiQA/Belebele 45,2 | Llama 3.1 Community License | Hugging Face (guaran-ia/haikuaa-emma-8b) |
| emma-500-llama3.1-8b-bi | 8,03 B (aprox.) | no disponible | Media MultiWikiQA/Belebele 26,8 | Llama 3.1 Community License | Hugging Face (MaLA-LM/emma-500-llama3.1-8b-bi) |
| Llama 3.1 8B | 8,03 B | 128 K tokens (segun documentacion de Meta; no verificado en esta fuente) | No disponible | Llama 3.1 Community License | Hugging Face (meta-llama) |

La comparativa directa disponible es con su modelo base emma-500-llama3.1-8b-bi, sobre el que mejora 18,4 puntos en la media de MultiWikiQA y Belebele. Frente a Llama 3.1 8B original no hay datos de evaluacion en guarani en la informacion proporcionada. No se dispone de comparativas con otros modelos especificos de guarani en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado a instrucciones ni tiene tuning de seguridad. No debe usarse directamente como asistente conversacional sin fine-tuning previo.
- Riesgo de alucinacion: al ser un modelo de continuacion de texto entrenado con datos limitados en guarani, puede generar contenido plausible pero incorrecto, especialmente en datos factuales y numericos.
- Empeora en inferencia linguistica en guarani: gn-WNLI cae de 49,0 a 42,9 respecto al modelo base, lo que sugiere que la adaptacion no beneficia a todas las tareas por igual.
- Cobertura de idiomas limitada a gn, es y en; no se garantiza un comportamiento correcto en otros idiomas.
- Licencia Llama 3.1 Community License: el uso comercial esta sujeto a los terminos de Meta y a su Acceptable Use Policy; es necesario revisar el archivo NOTICE del repositorio.
- El pool de datos sinteticos en guarani (traducciones automaticas y texto generado por LLM) puede introducir sesgos y errores sistematicos en el modelo.
- La evaluacion en gn-MGSM usa una traduccion nueva no publicada, por lo que esos resultados no son verificables de forma independiente por terceros.
- El modelo se evaluo en bfloat16; el uso en otras precisiones o cuantizaciones puede degradar el rendimiento y no esta documentado por el autor.
- Repositorio recien creado (22 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guaran-ia/haikuaa-emma-8b
- Modelo base: https://huggingface.co/MaLA-LM/emma-500-llama3.1-8b-bi
- Licencia Llama 3.1 (referenciada en el repo como LICENSE): https://huggingface.co/guaran-ia/haikuaa-emma-8b/blob/main/LICENSE
- Acceptable Use Policy de Meta (referenciada como USE_POLICY.md): https://huggingface.co/guaran-ia/haikuaa-emma-8b/blob/main/USE_POLICY.md
- NOTICE del repositorio: https://huggingface.co/guaran-ia/haikuaa-emma-8b/blob/main/NOTICE
