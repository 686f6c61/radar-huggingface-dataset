# lirpa62/Supertonic-3-int8_for_Chzzk-Platter

## Resumen

Supertonic 3 (int8) for Chzzk Platter es una copia cuantizada a int8 del modelo de sintesis de voz Supertonic 3, desarrollado originalmente por Supertone Inc. y publicado en el repositorio archivado `supertone-oss-archive/supertonic-3`. La modificacion la firma el usuario `lirpa62` y su proposito es servir como voz integrada de la funcion de lectura en voz alta de la extension de navegador Chzzk Platter, destinada a la plataforma de streaming CHZZK.

El cambio respecto al original es exclusivamente de compresion: los pesos en float32 se almacenan como int8 simetrico por canal, con nodos `DequantizeLinear` delante de ellos, mientras que el calculo sigue ejecutandose en float32. Esto reduce el tamano total de unos 400 MB a unos 102 MB, lo que permite distribuir el modelo a clientes finales y ejecutarlo en el navegador mediante ONNX Runtime Web con WebGPU o WASM como respaldo.

No se ha reentrenado ni ajustado nada; la verificacion de calidad se hizo escuchando frases en coreano, sin poder distinguir la salida int8 de la original. Es relevante para desarrolladores que necesiten un TTS multilingue ligero, ejecutable localmente en el cliente y con licencia OpenRAIL-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (TTS basado en ONNX con modulos separados: duration-predictor, text-encoder, vector-estimator y vocoder) |
| Parametros totales | No disponible (pesos almacenados en int8; tamano total aproximado de 102 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | int8 simetrico por canal con `DequantizeLinear`; computo en float32 |
| Idiomas soportados | 31: ko, en, ja, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | BigScience OpenRAIL-M (restricciones de uso en Attachment A) |
| Formato de pesos | ONNX (cuatro ficheros: duration-predictor, text-encoder, vector-estimator y vocoder) mas `supertonic3-voices.json` |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion disponible. Lo que si se documenta es la descomposicion en cuatro grafos ONNX: un predictor de duracion, un codificador de texto, un estimador de vectores y un vocoder. El modelo base fue entrenado por Supertone Inc. y archivado en `supertone-oss-archive/supertonic-3` (commit `aafc6e32416a594460b32413efc49d7fe4ce6d46`); no se dispone de datos sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La modificacion de `lirpa62` no altera el entrenamiento: unicamente sustituye los pesos float32 por int8 simetrico por canal, insertando nodos `DequantizeLinear` para que el computo se realice en float32. El fichero `supertonic3-voices.json` fusiona el `tts.json` original, `unicode_indexer.json` y diez estilos de voz predefinidos (F1-F5 y M1-M5), con valores redondeados a siete decimales. Cada fichero ONNX incluye una entrada de metadatos `modification_notice`.

## Capacidades

- Sintesis de voz (text-to-speech) en 31 idiomas, incluidos coreano, ingles, japones, espanol, aleman, frances, portugues, hindi y arabe.
- Diez estilos de voz predefinidos: cinco femeninos (F1-F5) y cinco masculinos (M1-M5).
- Control de duracion mediante un predictor especifico, lo que permite ajustar el ritmo de la locucion.
- Ejecucion local en el navegador a traves de ONNX Runtime Web, con aceleracion por WebGPU y respaldo WASM.
- Integracion en extensiones de navegador para lectura en voz alta de texto de chat.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Lectura en voz alta de chat en directo: la extension Chzzk Platter descarga los ficheros tras el consentimiento del usuario y sintetiza los mensajes de chat en su equipo, sin enviar texto ni audio a ningun servidor, gracias a los 31 idiomas y a los diez estilos de voz.
- Extensiones de navegador con privacidad por diseno: al ejecutarse en ONNX Runtime Web (WebGPU o WASM), el modelo permite ofrecer TTS sin backend propio ni coste de inferencia en la nube.
- Accesibilidad web: lectura de articulos, correos o notificaciones para usuarios con discapacidad visual, con la ventaja de que el modelo cabe en unos 102 MB y se puede empaquetar o descargar bajo demanda.
- Sistemas de aviso en tiempo real: notificaciones de escritorio o alertas de monitorizacion leidas en voz alta en el idioma del usuario, con latencia controlada por el vocoder y el predictor de duracion.
- Aplicaciones de escritorio Electron o Tauri: al ser ONNX, el modelo se integra en clientes de escritorio multiplataforma sin depender de APIs externas de sintesis.
- Prototipado de asistentes conversacionales multilingues: util para validar interfaces de voz en 31 idiomas antes de invertir en un TTS de mayor calidad o en un servicio gestionado.
- Generacion de audiolibros o contenido hablado ligero: para volumenes moderados y contenido no critico, la reduccion de 400 MB a 102 MB facilita la distribucion del modelo junto a la aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion descrita es una prueba de escucha subjetiva con frases en coreano, en la que la salida int8 no se pudo distinguir de la original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo completo ocupa unos 102 MB en disco, por lo que el consumo de memoria en inferencia es del orden de cientos de megabytes, incluyendo buffers de computo en float32.
- GPU recomendadas: no se especifican. Al ejecutarse via ONNX Runtime Web, la aceleracion depende del soporte WebGPU del navegador; en WASM funciona en CPU.
- Compatibilidad con GPU de consumo: si, al tratarse de un modelo de ~102 MB es apto para equipos de consumo, aunque no se documentan modelos concretos de GPU.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM) es el entorno documentado; al ser ficheros ONNX estandar, son compatibles con otros runtimes ONNX, aunque no se detallan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base sin cuantizar, `supertone-oss-archive/supertonic-3`, del que este repositorio es una copia int8:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supertonic 3 (int8) for Chzzk Platter | No disponible (~102 MB en disco) | No aplica (TTS) | Equivalente al original segun prueba de escucha en coreano | OpenRAIL-M | Hugging Face, 0 descargas, 0 likes |
| Supertonic 3 (original) | No disponible (~400 MB en disco) | No aplica (TTS) | Referencia | OpenRAIL-M | Repositorio archivado |

## Limitaciones y advertencias

- La licencia BigScience OpenRAIL-M impone restricciones de uso en el Attachment A, aplicables a cualquier usuario de los ficheros: prohibe suplantar a personas reales, acosar o generar desinformacion.
- La verificacion de calidad se realizo unicamente con frases en coreano; no hay evidencia publicada del comportamiento en los otros 30 idiomas.
- El computo sigue siendo en float32 pese a almacenar los pesos en int8, por lo que la ganancia es de tamano en disco y de ancho de banda de memoria, no de velocidad de calculo.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de pronunciacion incorrecta en idiomas o dominios no evaluados.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- El proyecto Chzzk Platter es independiente y no esta afiliado ni patrocinado por NAVER Corp.; CHZZK y 치지직 son marcas registradas de NAVER.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte documentado.
- El modelo base esta archivado, lo que limita el mantenimiento y las actualizaciones futuras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lirpa62/Supertonic-3-int8_for_Chzzk-Platter
- Modelo base: https://huggingface.co/supertone-oss-archive/supertonic-3
- Codigo fuente original: https://github.com/supertone-oss-archive/supertonic
- Extension Chzzk Platter en Chrome Web Store: https://chromewebstore.google.com/detail/mmcdopjdafojenfpidgohjbejlckageb
