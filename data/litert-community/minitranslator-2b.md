# litert-community/MiniTranslator-2B

## Resumen

MiniTranslator-2B es un modelo de traduccion automatica de 2.000 millones de parametros desarrollado por Caldalis y empaquetado por la comunidad litert-community para el runtime LiteRT-LM de Google. Resuelve el problema de la traduccion multilingue en dispositivo (on-device), permitiendo traducir entre chino, ingles y otras 20 lenguas sin conexion a la nube ni envio de datos a servidores externos. Su relevancia actual radica en que demuestra que un modelo de traduccion de calidad puede ejecutarse en telefonos moviles de gama alta con aceleracion por GPU y CPU.

El repositorio que nos ocupa no contiene los pesos originales en formato convencional, sino un unico fichero `MiniTranslator-2B_int8.litertlm` de 2,55 GB con cuantizacion dinamica INT8, optimizado para el runtime LiteRT-LM v0.20.1. El modelo base es Caldalis/MiniTranslator-2B, de arquitectura no especificada en la informacion disponible, con una ventana de contexto efectiva de 4.096 tokens (prompt mas respuesta combinados). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La propuesta de valor es clara: traduccion de 22 idiomas con latencia de primera respuesta de unos 4,4 segundos y velocidad de decodificacion de 15-16 tokens por segundo en un Snapdragon Galaxy S26, todo ello en local. Esto lo hace adecuado para aplicaciones de traduccion en tiempo real, viajes, atencion al cliente multilingue y escenarios con requisitos estrictos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2B (2.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (prompt + respuesta combinados) |
| Tipos de cuantizacion | INT8 dinamica (unico formato publicado en este repo) |
| Idiomas soportados | 22: zh, en, ja, ko, ar, de, fr, es, ru, bn, cs, et, fa, he, id, kn, ro, ta, te, tl, tr, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, INT8 dinamico, 2,55 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (transformer, MoE, SSM u otra), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio litert-community se centra en el empaquetado y la ejecucion con LiteRT-LM, no en los detalles de entrenamiento del modelo original.

La innovacion tecnica destacable de este repositorio es el propio proceso de conversion a LiteRT-LM: los pesos se almacenan en una seccion TFLiteWeights y el runtime genera una cache de CPU de 2,26 GB en el primer uso. El modelo se ejecuta con decodificacion greedy (`--top-k 1`), que el autor original recomienda para traduccion. La cuantizacion INT8 dinamica reduce el tamano a 2,55 GB manteniendo, segun las comprobaciones de salida documentadas, resultados identicos o equivalentes al modelo original en FP32/BF16 para las pruebas realizadas. El runtime soporta ejecucion en CPU y GPU en Android, y solo CPU en macOS (la GPU del Mac M4 Max no fue verificada).

## Capacidades

- Traduccion automatica entre 22 idiomas, incluyendo chino, ingles, japones, coreano, arabe, aleman, frances, espanol, ruso, bengali, checo, estonio, persa, hebreo, indonesio, kannada, rumano, tamil, telugu, tagalo, turco y ucraniano.
- Traduccion bidireccional: el prompt especifica el idioma de destino en lenguaje natural (por ejemplo, "Translate the following text into Chinese" o "将以下文本翻译成英语").
- Salida controlada: con la instruccion adecuada ("Output only the translation"), el modelo devuelve unicamente el texto traducido, sin explicaciones adicionales.
- Ejecucion en dispositivo sin conexion, con backend CPU o GPU.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No se menciona un modo de razonamiento (thinking mode); las pruebas se realizaron con "thinking off".

## Casos de uso

- Traduccion en tiempo real en aplicaciones moviles: el modelo se ejecuta en el propio telefono (Snapdragon Galaxy S26, Pixel 11 Pro) con 15-16 tokens/s de decodificacion, lo que permite traducir mensajes de chat o correos sin enviar datos a la nube. Es adecuado por su tamano reducido (2,55 GB) y su licencia Apache 2.0.
- Privacidad en traduccion de documentos sensibles: al ejecutarse en local, contratos, informes medicos o comunicaciones internas no salen del dispositivo, cumpliendo requisitos de RGPD y confidencialidad.
- Atencion al cliente multilingue: integrado en una app de soporte, puede traducir las consultas de usuarios en 22 idiomas al idioma del agente y viceversa, con contexto de hasta 4.096 tokens por interaccion.
- Traduccion para viajeros sin conectividad: en zonas sin cobertura, el modelo traduce menus, senales o conversaciones en el dispositivo, con latencia de primera respuesta de unos 4,4 segundos.
- Localizacion de contenido en pipelines de publicacion: traduccion de articulos, descripciones de producto o entradas de blog a multiples idiomas mediante scripts que invocan el runtime LiteRT-LM, con salida limpia (solo traduccion) gracias a la instruccion "Output only the translation".
- Traduccion de subtitulos o transcripciones: con 4.096 tokens de contexto se pueden procesar fragmentos de dialogo de varios minutos; la decodificacion greedy y la salida controlada facilitan el postprocesado automatico.
- Integracion en asistentes de voz o chat en dispositivos embebidos: el modelo cabe en telefonos de gama alta y puede combinarse con reconocimiento de voz local para un pipeline de traduccion completamente offline.

## Benchmarks y rendimiento

La model card proporciona datos de velocidad de ejecucion, no de calidad de traduccion (BLEU, COMET u otras metricas). Se presentan a continuacion los datos de rendimiento disponibles:

| Metrica | Snapdragon Galaxy S26 (CPU, 4 hilos) |
|---|---|
| Prefill | 235,40–238,76 tokens/s |
| Decodificacion | 15,30–16,37 tokens/s |
| Tiempo hasta el primer token | 4,35–4,42 s |

Prueba realizada con LiteRT-LM v0.20.1 el 2026-12-05, con un prefill de 1.024 tokens y 256 tokens decodificados. No se han publicado resultados de benchmarks de calidad de traduccion (MMLU, HumanEval, GSM8K, BLEU, COMET) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero INT8 ocupa 2,55 GB; el runtime genera ademas una cache de CPU de 2,26 GB en el primer uso, por lo que se recomienda disponer de al menos 5-6 GB de memoria libre.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; las pruebas se realizaron en la GPU integrada de un Snapdragon Galaxy S26 y un Pixel 11 Pro (Android), y en la CPU de un Mac M4 Max.
- Cabe en GPU de consumo: no hay datos para GPU de escritorio; en moviles de gama alta (Snapdragon Galaxy S26, Pixel 11 Pro) funciona tanto en CPU como en GPU.
- Opciones de despliegue: LiteRT-LM v0.20.1 (requiere Python 3.10 o superior) mediante el comando `litert-lm run --from-huggingface-repo litert-community/MiniTranslator-2B MiniTranslator-2B_int8.litertlm --backend cpu --top-k 1 --prompt ...`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Snapdragon Galaxy S26 (CPU, 4 hilos), 235-239 tokens/s de prefill, 15-16 tokens/s de decodificacion y 4,35-4,42 s hasta el primer token. En Mac M4 Max (CPU) se verifico la correccion de las respuestas, pero no se publicaron cifras de velocidad.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. No obstante, por categoria (traduccion multilingue de ~2B parametros y despliegue en dispositivo) podrian considerarse alternativas como NLLB-200 o M2M-100, pero no se han proporcionado datos de parametros, contexto, rendimiento ni licencia de estos en la informacion disponible, por lo que la comparacion cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Formato on-device |
|---|---|---|---|---|
| MiniTranslator-2B (este repo) | 2B | 4.096 tokens | Apache 2.0 | LiteRT-LM INT8 |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ventana de contexto limitada: el prompt (incluidos los tokens que anade la plantilla de chat) y la respuesta deben caber juntos en 4.096 tokens; textos largos requieren fragmentacion.
- Solo se publica cuantizacion INT8 en este repositorio; no hay versiones FP16, BF16 ni GGUF para otros runtimes.
- Dependencia del runtime LiteRT-LM: la version 0.20.1 es la verificada; versiones anteriores (0.18.1, 0.19.0, 0.20.0) presentan problemas documentados como `DEADLINE_EXCEEDED` en llamadas bloqueantes de mas de 10 minutos, fallos en cascada tras un error de contexto y un SIGSEGV en Pixel 8a con builds Android de 0.18.0/0.18.1.
- En scripts, es necesario anadir `< /dev/null` al comando para evitar que `litert-lm run` lea la entrada estandar hasta el final y se quede bloqueado.
- Descargas interrumpidas pueden dejar ficheros corruptos en la cache (`~/.litert-lm/cache/huggingface/litert-community/MiniTranslator-2B/`) sin aviso de error; si aparecen bus errors o `too large for file size`, hay que borrar el fichero y volver a descargar.
- Riesgo de alucinacion y variacion en la traduccion: las comprobaciones de salida muestran diferencias menores entre ejecuciones (por ejemplo, `该模型没有默认的系统提示。` frente a `该模型没有默认的系统提示词。`), atribuibles a la cercania de los logits de los dos tokens candidatos.
- No se documentan sesgos linguisticos ni de dominio; al ser un modelo de traduccion, puede fallar en jerga tecnica, dialectos o textos muy especializados.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar el aviso de licencia y atribucion.
- No se dispone de informacion sobre el proceso de entrenamiento ni sobre evaluaciones de calidad (BLEU/COMET), lo que dificulta estimar su rendimiento frente a modelos especializados de traduccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/MiniTranslator-2B
- Modelo base: https://huggingface.co/Caldalis/MiniTranslator-2B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Issue LiteRT-LM #3986 (crash en Pixel 8a): https://github.com/google-ai-edge/LiteRT-LM/issues/3986
