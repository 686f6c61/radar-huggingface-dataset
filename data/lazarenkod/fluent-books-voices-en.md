# lazarenkod/fluent-books-voices-en

## Resumen

Fluent Books Voices EN (ronda r6) es una familia de ocho modelos ligeros de síntesis de voz (text-to-speech) en inglés, publicados por el desarrollador lazarenkod para la aplicación de lectura Fluent Books. Cada archivo ONNX contiene una única voz con los pesos ya integrados: cuatro voces americanas (af_heart, af_kore, am_michael, am_fenrir) y cuatro británicas (bf_emma, bf_isabella, bm_george, bm_fable). El modelo resuelve la lectura en voz alta de libros directamente en el procesador del teléfono, sin depender de la nube.

Técnicamente son estudiantes destilados de las voces inglesas de Kokoro-82M, uno por voz, con la receta pequeña "A" de 8,6 MB por archivo. La entrada es una secuencia de identificadores de fonemas estilo espeak según el vocabulario de Kokoro (114 símbolos) más un parámetro de velocidad; la salida es una forma de onda a 24 kHz junto con la duración de cada token. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia reside en el tamaño extremo: permite TTS neuronal de calidad aceptable en dispositivos móviles con un coste de almacenamiento mínimo, a costa de una fidelidad inferior a la del profesor y de artefactos audibles en algunas voces. Es una opción práctica para aplicaciones de lectura offline en inglés, no para producción de audio de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de síntesis de voz destilada de Kokoro-82M, exportada a ONNX (una voz por archivo) |
| Parametros totales | No disponible (pesos cuantizados a int8 de 8,63 MB por voz) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de longitud variable de fonemas, salida `S = 600 * sum(durations)` muestras a 24 kHz |
| Tipos de cuantizacion | int8 (archivos `_int8.onnx`) |
| Idiomas soportados | Inglés (variantes americana y británica) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

Cada uno de los ocho archivos es un estudiante independiente destilado de una voz concreta de Kokoro-82M (af_heart, af_kore, am_michael, am_fenrir, bf_emma, bf_isabella, bm_george, bm_fable). Se entrenaron sobre habla sintetizada por las voces del profesor y sobre frases extraídas de libros de dominio público. La receta empleada es la "A" pequeña, que produce modelos de 8,63 MB cuantizados a int8 y exportados a ONNX para ejecución en CPU móvil.

La interfaz es explícita: `input_ids` es `[0] + ids + [0]` en int64 con forma `[1,N]`, `speed` es un float32 de forma `[1]`, y la salida incluye la forma de onda `[1,S]` y las duraciones por token `[1,T]`. El texto debe normalizarse previamente (números, abreviaturas, fechas) antes de convertirlo a fonemas con el vocabulario de Kokoro. El entrenamiento se realizó en noviembre de 2026 con las herramientas del proyecto Fluent Books (`tools/distill`).

## Capacidades

- Síntesis de voz en inglés a partir de fonemas Kokoro (estilo espeak) con control de velocidad.
- Ocho voces predefinidas: cuatro americanas y cuatro británicas, con identidad de hablante fijada en los pesos.
- Salida de forma de onda a 24 kHz junto con duraciones por token, útil para sincronización y alineación.
- Ejecución en CPU mediante ONNX Runtime, sin GPU.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- Multilingüismo limitado al inglés; no cubre otras lenguas.

## Casos de uso

- Lectura en voz alta de libros en una app móvil: el modelo convierte secuencias de fonemas en audio a 24 kHz en el propio procesador del teléfono, con 8,63 MB por voz, lo que permite empaquetar varias voces sin inflar el APK.
- Audiolibros offline: al no requerir conexión ni servidor, encaja en escenarios sin red o con privacidad estricta, donde el texto no debe salir del dispositivo.
- Accesibilidad para personas con discapacidad visual: lectura de contenido textual largo con voces americanas y británicas seleccionables por preferencia del usuario.
- Aprendizaje de idiomas: práctica de pronunciación y escucha con variantes americana y británica, ajustando la velocidad mediante el parámetro `speed`.
- Prototipado rápido de interfaces de voz: integración en demos y pruebas de UX con ONNX Runtime antes de invertir en un TTS de mayor calidad.
- Sincronización de subtítulos y resaltado de texto: las duraciones por token permiten alinear el audio con el texto resaltado en pantalla.
- Generación de avisos y notificaciones habladas en aplicaciones de lectura o asistentes domésticos de bajo consumo.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 60 frases reservadas (WER con Whisper, UTMOS frente al profesor y similitud de hablante):

| Voz | UTMOS (profesor) | WER % | Similitud de voz | Características marcadas por el detector |
|---|---|---|---|---|
| af_heart | 4,40 (4,51) | 2,6 | 0,961 | 0 |
| am_michael | 4,18 (4,32) | 3,3 | 0,971 | 1 (fase) |
| am_fenrir | 4,28 (4,45) | 3,4 | 0,956 | 2 (fase, ruido) |
| af_kore | 4,43 (4,49) | 3,3 | 0,959 | 2 (fase, ruido) |
| bm_fable | 4,08 (4,30) | 3,1 | 0,968 | 2 (fase, ruido) |
| bf_isabella | 4,08 (4,38) | 3,3 | 0,968 | 2 (fase, ruido) |
| bf_emma | 4,19 (4,37) | 3,3 | 0,971 | 2 (claridad, ritmo) |
| bm_george | 3,98 (4,28) | 3,3 | 0,973 | 6 (fase, ruido, tono, vocal, ritmo, nivel) |

El detector de artefactos audibles (`tools/distill/artifact_card31.py`) es una guía automática, no una escucha humana; el autor recomienda elegir la voz a oído.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU mediante ONNX Runtime.
- Huella de almacenamiento: 8,63 MB por voz (ocho voces, aproximadamente 69 MB en total).
- Cabe en cualquier dispositivo móvil o de escritorio, incluidos teléfonos de gama baja.
- Despliegue: ONNX Runtime; no se citan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Fluent Books Voices EN r6 | 8,63 MB por voz (int8) | No aplica | Apache-2.0 | Hugging Face | TTS destilado, 8 voces, ejecución en CPU |
| Kokoro-82M (profesor) | 82 M | No aplica | Apache-2.0 | Hugging Face | Mayor calidad; origen de las voces destiladas |
| Alternativas TTS pequeñas | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Procedencia de los datos del profesor: los estudiantes se entrenaron con habla sintetizada por Kokoro-82M; el origen de los datos de sus voces no está confirmado por los autores del repositorio, aunque los pesos se declaran Apache-2.0 sobre la lectura de esas fuentes.
- Artefactos audibles: el detector marca características en la mayoría de las voces; bm_george acumula seis (fase, ruido, tono, vocal, ritmo, nivel) a partir de un conjunto de solo doce grabaciones del profesor.
- Calidad inferior al profesor: la UTMOS cae entre 0,06 y 0,30 puntos respecto a la voz original según la voz.
- Normalización obligatoria del texto: números, abreviaturas y fechas deben convertirse antes de la fonemización.
- Solo inglés: no hay soporte de otras lenguas ni de code-switching.
- Riesgo de alucinación acústica: como todo TTS, puede producir pronunciaciones erróneas en palabras fuera del dominio de entrenamiento.
- Sesgos: no se documentan sesgos específicos de género, acento o edad más allá de las ocho voces fijas.
- Para producción: validar cada voz a oído antes de desplegarla; el detector automático no sustituye la escucha humana.

## Enlaces

- Hugging Face: https://huggingface.co/lazarenkod/fluent-books-voices-en
- Kokoro-82M (modelo profesor): no disponible en la información proporcionada
- Repositorio del proyecto Fluent Books (`tools/distill`): no disponible en la información proporcionada
- Paper o blog del método de destilación: no disponible en la información proporcionada
