# FenrirData/Furedo-TTS-1-Nano

## Resumen

Furedo-TTS-1-Nano (v1.2.2) es un modelo text-to-speech compacto de 18,1 millones de parametros desarrollado por Fenrir Data Analytics Co., Ltd. (Taiwan). Resuelve la generacion de voz en mandarin de Taiwan y hokkien taiwanes (taigi), dos variedades que la mayoria de los modelos chinos de TTS ignoran al priorizar acentos continentales. Ademas habla ingles, japones y coreano, y permite mezclar las cinco lenguas en una misma frase con una unica voz consistente.

Su relevancia tecnica radica en el despliegue: los pesos ONNX ocupan 20,7 MiB (25,1 MiB el paquete completo con el modulo G2P de cinco lenguas), lo que permite ejecucion en navegador (WASM) o en CPU sin GPU, y funcionamiento offline una vez cargado. Incluye un normalizador de texto para unidades, importes, telefonos, identificadores y simbolos cientificos, y un sistema de controles en linea (pausas, digitos, deletreo, pronunciacion y entonacion) disenado para ser emitido directamente por un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo neuronal de sintesis de voz (text-to-speech) exportado a ONNX; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 18,1 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX de 20,7 MiB; no se documentan variantes cuantizadas) |
| Idiomas soportados | zh (mandarin de Taiwan), nan (hokkien taiwanes), en, ja, ko |
| Licencia | furedo-community-1.0 (categorizada como "other" en Hugging Face) |
| Formato de pesos | ONNX (ejecutable en navegador via WASM); muestras de audio a 24 kHz |

Datos adicionales: pipeline `text-to-speech`, tamano de repo 0,1 GB, 959 descargas y 7 likes en el momento de la consulta, creado el 29 de diciembre de 2026 y actualizado el 31 de diciembre de 2026.

## Arquitectura y entrenamiento

La informacion disponible describe un modelo de TTS de 18,1 millones de parametros con pesos ONNX pensado para inferencia en CPU y en navegador mediante WASM. No se detalla en la model card la arquitectura concreta (encoder-decoder, difusion, VITS u otra) ni el conjunto de datos de entrenamiento, el numero de tokens, las horas de audio o si se aplico alguna fase de alineamiento o RLHF. Lo que si se documenta es el paquete de grafema-a-fonema (G2P) para cinco lenguas que acompana al modelo (25,1 MiB en total).

Las innovaciones tecnicas destacables que si aparecen explicitamente son: mezcla fluida de las cinco lenguas en una sola frase con voz unica y sin cortes, mediante etiquetas de lengua tipo XML/SSML (`<ja>`, `<nan>`, `<ko>`, `<en>`, `<zh>`) que no colisionan con los controles `[...]`; conmutacion automatica para kana, hangul y palabras en ingles con `lang="auto"`; normalizador inteligente para importes (`NT$2,480`), telefonos (`0928-615-390`), matriculas (`TW7940KP`), temperaturas (`24°C`) y unidades cientificas (`μg/m³`, `mmHg`); controles en linea `[digits:]`, `[spell:]`, `[say:]`, `[pause:]`, `[rise]`/`[fall]`; dictado de pronunciacion mediante zhuyin y Tailo; y soporte de doblaje sincronizado con subtitulos SRT con marcas de voz `[F]`/`[M]`.

## Capacidades

- Sintesis de voz (TTS) en mandarin de Taiwan con lectura de zhuyin, incluida la posibilidad de introducir zhuyin puro como texto de entrada.
- Hokkien taiwanes (taigi) con transcripcion Tailo incrustada para desambiguar pronunciacion.
- Ingles, japones y coreano en el mismo modelo y con la misma voz.
- Mezcla de cualquier combinacion de las cinco lenguas dentro de una misma frase, con etiquetas de lengua o con deteccion automatica en `lang="auto"`.
- Normalizador de texto para numeros, divisas, telefonos, correos, direcciones, porcentajes, temperaturas, unidades y simbolos cientificos.
- Controles en linea: pausas (`[pause:400ms]`), lectura digito a digito (`[digits:]`), deletreo (`[spell:]`), pronunciacion alterna (`[say:]`) y entonacion ascendente o descendente (`[rise]`, `[fall]`).
- Diccionario personalizado por idioma (`zh`, `nan`, `en`) con entrada en zhuyin o Tailo.
- Doblaje sincronizado a partir de lineas con marcas de tiempo SRT y asignacion de voz femenina o masculina.
- Ejecucion en navegador (WASM) y en CPU, con funcionamiento offline tras la carga.
- Orientado a ser dirigido por un LLM: el diseno de etiquetas de lengua evita conflictos con JSON, f-strings y comparaciones del tipo `x < 5`.

## Casos de uso

- Locucion en videos y contenido educativo en Taiwan: el modelo lee zhuyin y hokkien ademas de mandarin de Taiwan, y admite pausas y entonacion controladas para ajustar el ritmo de narracion a guiones largos sin GPU.
- Aplicaciones web con lectura en voz alta en el cliente: al ejecutarse en WASM dentro del navegador, permite asistencia de lectura, avisos y accesibilidad en paginas sin enviar texto a un servidor ni requerir hardware especial.
- Doblaje de subtitulos: la entrada en formato SRT con marcas `[F]`/`[M]` y tiempos permite generar pistas de voz sincronizadas para videos de formacion corporativa o clips cortos.
- Asistentes y bots de atencion vocal en comercio electronico taiwanes: el normalizador convierte importes (`NT$2,480`), codigos de recogida (`TW7940KP`) y telefonos en locucion correcta sin preprocesado adicional.
- Sistemas de megafonia, avisos de tienda y transporte con lectura de unidades y simbolos: temperturas, humedad, calidad del aire (`μg/m³`), presion arterial (`mmHg`) y porcentajes se leen de forma consistente.
- Ensenanza de lenguas y pronunciacion: los controles de zhuyin y Tailo permiten generar pares de texto con pronunciacion corregida para materiales de aprendizaje de taiwanes y mandarin de Taiwan.
- Integracion en pipelines de agentes LLM: el modelo acepta etiquetas de lengua y controles incrustados que un modelo de lenguaje puede emitir directamente para narrar respuestas multiidioma con una sola voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card exclusively aporta muestras de audio (clips generados a 24 kHz) para mezcla de cinco lenguas, normalizacion, unidades cientificas, controles en linea, zhuyin, entonacion, doblaje SRT y diccionario personalizado, sin metricas objetivas como MOS, WER o CER.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para funcionar en CPU sin GPU, con pesos ONNX de 20,7 MiB (25,1 MiB con el modulo G2P).
- Ejecucion en navegador: compatible con WebAssembly, por lo que corre en el cliente con memoria muy reducida en comparacion con modelos de TTS de cientos de millones de parametros.
- GPU: no se indica ninguna GPU recomendada ni requisito minimo de VRAM en la informacion disponible; con 18,1 millones de parametros, el consumo de memoria en GPU seria muy bajo, pero no se documenta soporte acelerado concreto (CUDA, CoreML, DirectML).
- Cabe sobradamente en cualquier GPU de consumo e incluso en dispositivos moviles, dado el tamano del paquete de 0,1 GB.
- Opciones de despliegue documentadas: ONNX Runtime con backend WASM en navegador y ejecucion en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este formato).
- Latencia y throughput: no disponibles. No se publican cifras de tiempo real (RTF) ni de sintesis por segundo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas publicas de modelos TTS abiertos de proposito general. Los valores de los modelos alternativos corresponden a informacion general no verificada en la busqueda.

| Modelo | Parametros | Idiomas | Ejecucion en navegador | Licencia | Notas |
|---|---|---|---|---|---|
| Furedo-TTS-1-Nano | 18,1 M | zh (TW), nan, en, ja, ko | Si (WASM/ONNX) | furedo-community-1.0 | Enfocado en mandarin de Taiwan, zhuyin y taigi |
| Piper (rhasspy) | 5-60 M por voz | multitud de voces por idioma | Si (ONNX/WASM en algunos backends) | MIT (segun proyecto) | Voces separadas por idioma; sin mezcla intra-frase documentada |
| Coqui XTTS v2 | ~470 M | 17 idiomas | No (requiere GPU/CPU con mas recursos) | Coqui Public Model License (no comercial en la version abierta) | Clonacion de voz; no cubre taigi |
| Kokoro | ~82 M | varios idiomas | Si (ONNX) | Apache 2.0 (segun proyecto) | Sin hokkien taiwanes ni zhuyin documentados |

## Limitaciones y advertencias

- Licencia `furedo-community-1.0`: es una licencia propia categorizada como "other"; las condiciones de uso comercial, redistribucion y atribucion no se detallan en la informacion proporcionada y deben consultarse en el archivo LICENSE antes de cualquier despliegue en produccion.
- No se documenta la arquitectura interna ni el dataset de entrenamiento, lo que dificulta evaluar sesgos de voz, acento o cobertura fonetica.
- Ausencia total de metricas objetivas (MOS, CER, WER): el rendimiento debe validarse con pruebas propias antes de adoptar el modelo.
- Riesgo de alucinacion o pronunciacion incorrecta en palabras fuera de vocabulario, nombres propios y terminos tecnicos; la model card propone mitigarlo con diccionario personalizado y controles `[say:]`, zhuyin y Tailo, lo que implica trabajo manual adicional.
- Cobertura de idiomas limitada a cinco lenguas; no se documenta soporte de otros idiomas ni de variedades del chino distintas del mandarin de Taiwan.
- El control de entonacion se limita a `[rise]` y `[fall]`; no se documenta control de emociones, velocidad global ni estilo.
- El doblaje SRT y los controles en linea requieren que el texto de entrada cumpla el formato esperado; entradas mal formadas pueden degradar la sintesis.
- No se especifican requisitos de latencia en tiempo real, aspecto critico para aplicaciones conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FenrirData/Furedo-TTS-1-Nano
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/FenrirData/Furedo-TTS-1-Nano
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/FenrirData/Furedo-TTS-1-Nano/blob/main/LICENSE
- Comunidad en Discord: https://discord.gg/jMThz4HtJJ
