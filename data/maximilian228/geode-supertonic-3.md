# Maximilian228/Geode-Supertonic-3

## Resumen

Geode-Supertonic-3 es una redistribución cuantizada a int8 en formato ONNX del modelo de síntesis de voz Supertonic 3 de Supertone Inc., preparada para su uso en el dispositivo (on-device) dentro de la aplicación Android Geode. El modelo original es un sistema text-to-speech (TTS) que cubre 31 idiomas, y esta versión concreta ha sido convertida por el proyecto sherpa-onnx y publicada sin modificaciones por el autor Maximilian228.

La relevancia de esta ficha radica en que ejemplifica un caso de despliegue TTS en móvil con requisitos de memoria y latencia muy ajustados: el conjunto de pesos ocupa unos 0,1 GB en el repositorio y aproximadamente 300 MB en memoria residente durante la inferencia, con un factor de tiempo real (RTF) medido de 0,48 en un Snapdragon 720G. No se dispone de información sobre arquitectura interna, número de parámetros ni datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con componentes text_encoder, duration_predictor, vector_estimator y vocoder en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | 31: en, ko, ja, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | BigScience Open RAIL-M (modelo base); MIT para el código de Supertone incluido |
| Formato de pesos | ONNX int8 (`text_encoder.int8.onnx`, `duration_predictor.int8.onnx`, `vector_estimator.int8.onnx`, `vocoder.int8.onnx`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Supertonic 3. Lo que sí se documenta es su descomposición en cuatro módulos ONNX cuantizados a int8: un codificador de texto, un predictor de duración, un estimador de vectores (vector_estimator) y un vocoder. Esta estructura es coherente con pipelines TTS modernos basados en difusión o flow matching, pero no se confirma el mecanismo exacto en la documentación proporcionada.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El único dato de entrenamiento indirecto es la cobertura de 31 idiomas. La cuantización a int8 fue realizada por el proyecto sherpa-onnx (release `sherpa-onnx-supertonic-3-tts-int8-2026-05-11`), y los archivos publicados son copia byte a byte de esa conversión, verificada por sha256.

## Capacidades

- Síntesis de voz (text-to-speech) en 31 idiomas, incluyendo español, inglés, coreano, japonés, árabe, hindi y la mayoría de lenguas europeas.
- Diez estilos de voz predefinidos en `voice.bin`: cinco voces femeninas (F1-F5, speaker ids 0-4) y cinco masculinas (M1-M5, speaker ids 5-9).
- Ejecución on-device en Android mediante sherpa-onnx o el motor int8 propio de Geode.
- Funcionamiento offline: los archivos se descargan bajo demanda y se abren en memoria solo durante la lectura de una respuesta.
- No se documentan capacidades de clonación de voz, control de emoción, tool calling ni razonamiento; es un modelo exclusivamente TTS.

## Casos de uso

- Lectura en voz alta de respuestas de asistentes en Android: el modelo se integra en la app Geode para leer respuestas generadas por un LLM, con un consumo de unos 300 MB en memoria solo mientras se reproduce el audio y funcionamiento completamente offline.
- Accesibilidad para personas con discapacidad visual: al soportar 31 idiomas y ejecutarse en el dispositivo, permite leer contenido de aplicaciones sin conexión y sin enviar texto a servidores externos.
- Navegación manos libres en vehículo: el modo de voz de Geode combina entrada de voz y lectura de respuestas, y este modelo aporta la salida TTS con latencia baja (RTF 0,48 en hardware modesto).
- Aprendizaje de idiomas: la cobertura de 31 idiomas y las diez voces permiten practicar pronunciación y escucha en múltiples lenguas desde un móvil de gama media.
- Sistemas de megafonía o kioscos embebidos: el formato ONNX int8 y el bajo consumo de memoria lo hacen apto para dispositivos con recursos limitados que necesiten TTS multilingüe.
- Prototipado de pipelines TTS con sherpa-onnx: al ser una conversión estándar y verificada, sirve como referencia reproducible para evaluar calidad y latencia antes de integrar el modelo base en producción.
- Generación de audiolibros o contenido narrado en lote: las diez voces permiten alternar narradores, aunque la licencia RAIL-M impone restricciones sobre el uso y la divulgación de contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, WER, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad realizadas por el autor en un Redmi Note 9 Pro (Snapdragon 720G, dos núcleos Cortex-A76) con sherpa-onnx 2.0.1 y 2 hilos:

| Metrica | Valor |
|---|---|
| Frase de 7,6 s en ucraniano | 3,6 s (RTF 0,48) |
| Tiempo de apertura del modelo | ~1,7 s |
| Memoria residente durante la inferencia | ~300 MB |
| Hilos adicionales (4 hilos) | sin mejora (núcleos A55 de baja potencia) |
| Motor propio de Geode en Snapdragon 8 Elite | 0,19 s de trabajo por segundo de audio (frente a 0,32 de sherpa-onnx) |

## Requisitos de hardware

- VRAM/RAM estimada: unos 300 MB residentes durante la inferencia en el dispositivo; el repositorio ocupa 0,1 GB en disco.
- GPU recomendadas: no se especifican GPU de escritorio; el caso de uso documentado es CPU móvil (Snapdragon 720G y Snapdragon 8 Elite).
- Cabe en hardware consumer: sí, en móviles Android de gama media; no hay datos para GPU de escritorio.
- Opciones de despliegue: sherpa-onnx (versión 2.0.1 documentada), motor int8 propio de Geode (versión 0.10.12 o superior), y en general cualquier runtime capaz de ejecutar ONNX int8.
- Latencia y throughput: RTF 0,48 en Snapdragon 720G con 2 hilos; 0,19 s de trabajo por segundo de audio en Snapdragon 8 Elite con el motor de Geode.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo base Supertonic 3 de Supertone cubre 31 idiomas y diez voces, y esta versión int8 está optimizada para Android on-device; no se han encontrado en la documentación alternativas concretas con las que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La licencia BigScience Open RAIL-M impone restricciones de uso (Attachment A): prohibición de usos ilegales, daño a menores, difusión de información falsa verificable, presentar contenido generado sin indicar que es artificial, difamación, acoso y suplantación de personas sin consentimiento (deepfakes). Es obligatorio leer el texto completo antes de usar el modelo.
- El modelo no debe presentarse como si el audio generado fuera humano sin divulgarlo; esto afecta a aplicaciones de locución, audiolibros y atención al cliente.
- Riesgo de alucinación no aplica en el sentido habitual de LLM, pero sí existe riesgo de pronunciación incorrecta, entonación deficiente o errores en idiomas con menor cobertura de datos.
- No hay información sobre sesgos de voz (género, acento, edad) ni sobre la calidad relativa entre los 31 idiomas.
- La cuantización int8 puede degradar la calidad del audio respecto al modelo base en punto flotante; no se han publicado mediciones comparativas.
- El modelo está pensado para Android on-device; no hay documentación sobre despliegue en servidor, GPU de escritorio ni integración con frameworks como vLLM o TGI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una redistribución reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-Supertonic-3
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Release de modelos TTS de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models
- Mirror de la conversión int8: https://huggingface.co/csukuangfj2/sherpa-onnx-supertonic-3-tts-int8-2026-05-11
- Aplicación Geode en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
- Web de Geode: https://geode.tifu.xyz
