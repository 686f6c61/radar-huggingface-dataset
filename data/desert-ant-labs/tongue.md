# desert-ant-labs/tongue

## Resumen

Tongue es un modelo de identificacion de idioma (language identification) desarrollado por Desert-Ant Labs, disenado especificamente para texto muy corto: es capaz de determinar el idioma de una frase a partir de tan solo tres palabras. Cubre 84 idiomas y esta pensado para ejecutarse en el propio dispositivo (on-device), sin conexion y sin runtime de inferencia dedicado, lo que lo hace adecuado para moviles, navegadores y entornos embebidos.

El modelo se distribuye como pesos int8 de aproximadamente 2 MB, empaquetados dentro del SDK de Desert-Ant, sin tokenizer ni fichero de vocabulario asociado. Segun la model card, una deteccion tarda decenas de microsegundos, lo que lo situa en la categoria de utilidades de latencia ultrabaja para campos de busqueda, mensajes de chat o entrada de teclado.

La propuesta diferencial es su comportamiento ante ambiguedad: cuando la entrada es genuinamente ambigua (por ejemplo, "la casa", que puede ser italiano o espanol), el modelo devuelve multiples candidatos con una marca de "demasiado ajustado para decidir" en lugar de forzar una unica prediccion. El modelo esta disponible en formato ONNX y se ofrece bajo una licencia propia de codigo disponible de Desert-Ant Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificacion de texto; pesos en ONNX int8) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (disenado para texto muy corto, desde 3 palabras) |
| Tipos de cuantizacion | int8 (pesos de ~2 MB) |
| Idiomas soportados | 84 (af, am, ar, as, az, be, bg, bn, bo, ca, chr, cs, cy, da, de, dv, el, en, eo, es, et, eu, fa, fi, fr, ga, gl, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mk, ml, mn, mr, ms, my, ne, nl, no, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, st, sv, sw, syr, ta, te, th, tl, tr, ug, uk, ur, vi, xh, yo, zh) |
| Licencia | desert-ant-labs-source-available (codigo disponible, no open source OSI) |
| Formato de pesos | ONNX int8 (`tongue_int8.bin` + `tongue_meta.json`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, capas, dimensiones) ni los datos de entrenamiento empleados: no se especifica el numero de tokens, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO. Lo que si se conoce es el resultado empaquetado: un modelo de clasificacion de texto exportado a ONNX con pesos cuantizados a int8, de aproximadamente 2 MB, que se ejecuta sin tokenizer ni vocabulario externo.

La innovacion tecnica destacable no esta en la arquitectura sino en el diseno de despliegue: el modelo se integra dentro del SDK (Swift, Kotlin, JavaScript/TypeScript) y no requiere runtime de inferencia separado, de modo que la funcion `detect` es sincrona. Ademas, el modelo expone incertidumbre de forma nativa mediante el campo `isTooCloseToCall` y una lista de candidatos con probabilidades, lo que permite gestionar casos ambiguos sin forzar una etiqueta unica.

## Capacidades

- Identificacion de idioma en texto corto: funciona desde tan solo tres palabras, segun la model card.
- Cobertura de 84 idiomas, incluyendo alfabetos latino, cirilico, arabe, devanagari, han, hangul, tailandes, entre otros.
- Deteccion de ambiguedad: devuelve multiples candidatos con probabilidad y un indicador `isTooCloseToCall` cuando la entrada es genuinamente ambigua.
- Salida estructurada: idioma principal, nivel de fiabilidad (`confident`), lista de predicciones con probabilidades.
- Ejecucion on-device y offline: sin descarga en tiempo de ejecucion, sin runtime de inferencia, sin conexion a red para la inferencia.
- Inferencia sincrona en Swift y Kotlin (sin `await`), y carga asincrona en JavaScript.
- Soporte multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes: es exclusivamente un clasificador de idioma.

## Casos de uso

- Deteccion de idioma en campos de busqueda: al escribir tres o mas palabras en un buscador, el modelo identifica el idioma en microsegundos para enrutar la consulta al indice o al modelo de recuperacion adecuado, sin salir del dispositivo.
- Entrada de teclado y autocorreccion: el teclado puede detectar el idioma del texto que se esta escribiendo y ajustar diccionarios, sugerencias o disposicion sin enviar pulsaciones a un servidor, lo que preserva la privacidad.
- Enrutado de mensajes de chat: en aplicaciones de mensajeria, el modelo clasifica cada mensaje corto para decidir traduccion automatica, moderacion o respuesta, con latencia de decenas de microsegundos y sin coste de red.
- Preprocesado en pipelines multilingues: como primer paso barato para etiquetar el idioma de registros cortos (titulares, tuits, resenas) antes de pasarlos a modelos mayores o a traductores, reduciendo el coste computacional del pipeline.
- Aplicaciones moviles offline: apps de viaje, diccionarios o asistentes que funcionan sin conexion y necesitan saber en que idioma esta escrito lo que el usuario introduce, aprovechando los 2 MB de pesos empaquetados en el binario.
- Navegador y extensiones: deteccion de idioma en el cliente para personalizar contenido, mostrar avisos de traduccion o filtrar resultados, sirviendo los dos ficheros del modelo desde el propio dominio y evitando llamadas a APIs externas.
- Servidores JVM y Node: integracion en servicios backend para clasificar grandes volumenes de texto corto con un modelo ligero, usando la API de Kotlin (JVM 17+) o JavaScript en Node.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que una deteccion tarda "decenas de microsegundos" y que el modelo ocupa 2 MB en int8, sin cifras de precision, recall o F1 por idioma.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo ocupa ~2 MB en int8 y se ejecuta en CPU.
- GPU: no requiere GPU. Funciona en CPU en todas las plataformas soportadas (iOS, Android, Linux, Windows, navegador, Node).
- GPU de consumo: no aplica; el modelo esta disenado para ejecutarse sin acelerador dedicado.
- Despliegue: SDK propio de Desert-Ant Labs para Swift, Kotlin (Android y JVM 17+) y JavaScript/TypeScript (navegador y Node). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia: decenas de microsegundos por deteccion, segun la model card.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Despliegue |
|---|---|---|---|---|---|
| Tongue (Desert-Ant Labs) | Clasificador de idioma on-device | 84 | ~2 MB int8 | source-available | SDK Swift/Kotlin/JS, ONNX |
| fastText lid.176 | Clasificador de idioma | 176 | ~917 MB (fp32) / reducible | MIT | Biblioteca fastText |
| CLD3 (Google) | Clasificador de idioma | ~100 | varios MB | Apache 2.0 | Biblioteca C++/bindings |
| GlotLID | Clasificador de idioma | >2000 | cientos de MB | Apache 2.0 | Python/PyTorch |

Nota: los datos de los modelos comparables son orientativos y no proceden de la informacion proporcionada sobre Tongue; no se dispone de comparaciones de rendimiento publicadas entre ellos y Tongue.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona, no escribe codigo ni procesa imagenes o audio.
- Disenado para texto muy corto (desde tres palabras); su comportamiento en textos largos o en documentos completos no esta documentado.
- Puede devolver multiples candidatos cuando la entrada es ambigua; el consumidor debe decidir como resolver el caso `isTooCloseToCall`.
- No se han publicado metricas de precision por idioma, por lo que el rendimiento real en idiomas de bajos recursos o alfabetos poco representados no esta cuantificado.
- Licencia `desert-ant-labs-source-available`: no es una licencia open source OSI; el uso comercial esta sujeto a los terminos del enlace de licencia del autor y puede requerir clave de API.
- En produccion, las apps deben configurar una API key antes de la primera carga; en servidores se requiere ademas un secreto de device id y pasar el identificador del dispositivo del usuario final en cada llamada.
- En JVM, la licencia y el identificador de instalacion se guardan en `tongue.properties` con la API key en texto plano; en Windows los permisos dependen de la carpeta, por lo que se recomienda apuntar `DAL_STATE_DIR` a un directorio restringido.
- En navegador, el bundler no sirve ficheros desde `node_modules`: es necesario servir `tongue_int8.bin` y `tongue_meta.json` desde el propio dominio y pasar la ruta con `from`.
- Riesgo de confusion entre idiomas cercanos o frases cortas compartidas (por ejemplo, italiano y espanol en "la casa"), mitigado parcialmente por la salida de candidatos multiples.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/tongue
- Pesos version v1.0.0: https://huggingface.co/desert-ant-labs/tongue/tree/v1.0.0
- Demo: https://desertant.com/models/tongue/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Guia de servidor: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/notes/server.md
- Licencia: https://license.desertant.com/
