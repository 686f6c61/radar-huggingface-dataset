# elbehiry/lara-swedish-lexicon

## Resumen

Lära Swedish pronunciation lexicon es un léxico de pronunciación del sueco que mapea formas léxicas (lemas y flexiones) a su transcripción fonética en IPA. Lo desarrolla el autor elbehiry para la aplicación de aprendizaje de sueco Lära, que ejecuta voces Piper de sueco mediante sherpa-onnx 2.x. Como esa versión de sherpa-onnx ya no incluye espeak-ng, la aplicación realiza la fonemización por su cuenta consultando este fichero y recurriendo a reglas de segmentación de compuestos y de ortografía para las palabras ausentes.

No es un modelo neuronal ni un sistema de TTS en sí: es un recurso léxico auxiliar de aproximadamente 207.700 entradas en formato TSV, pensado para ser consultado por búsqueda binaria sobre los bytes en crudo. Las transcripciones emplean los mismos símbolos IPA (con marcas de acento `ˈ`/`ˌ` y de longitud `ː`) con los que se entrenaron las voces Piper `sv_SE`, de modo que la salida es directamente compatible con sus ficheros `tokens.txt`.

Su relevancia es acotada pero práctica: resuelve el paso de grafema a fonema en un pipeline de TTS sueco sin depender de espeak-ng en tiempo de ejecución, y ofrece un formato indexable y estable (fijado por commit y SHA-256) para integrarlo en aplicaciones móviles o de escritorio con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (recurso léxico, no red neuronal); consumido por Piper / sherpa-onnx |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Sueco (sv) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | TSV en UTF-8 (`sv-lexicon.tsv`), una entrada `palabra<TAB>ipa` por línea; ~207.700 entradas |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento en el sentido habitual. El recurso es un léxico generado por un script (`scripts/tts/build_swedish_lexicon.py` del repositorio de Lära) que sigue tres pasos: primero recopila el vocabulario a partir de todos los lemas y flexiones de Folkets lexikon y de todas las palabras que aparecen al menos 5 veces en la lista de frecuencias del sueco de OpenSubtitles 2018; después fonemiza cada palabra con espeak-ng 1.52 (voz `sv`) mediante `espeak_TextToPhonemes` en modo IPA, la misma llamada que realiza piper-phonemize; y por último escribe las entradas ordenadas por punto de código Unicode.

El diseño incorpora dos decisiones técnicas destacables. La primera es el orden por punto de código: como el orden de bytes UTF-8 coincide con el orden de puntos de código, un consumidor puede hacer búsqueda binaria sobre los bytes del fichero sin cargarlo entero en memoria, algo relevante en dispositivos con poca RAM. La segunda es la limpieza del corpus: se excluyen las palabras cuya fonemización contiene un espacio (espeak las leía como varias palabras) y se eliminan los marcadores de cambio de idioma de espeak como `(en)`. El fichero se fija por commit y SHA-256, de modo que no se modifica in situ; cualquier revisión se publica como un commit nuevo.

## Capacidades

- Conversión de palabra sueca a transcripción IPA con marcas de acento y longitud, en el alfabeto que esperan las voces Piper `sv_SE`.
- Cobertura de lemas y formas flexivas del sueco procedentes de Folkets lexikon, más vocabulario frecuente de subtítulos.
- Consulta eficiente por búsqueda binaria sobre bytes, sin necesidad de cargar el fichero completo en memoria.
- Integración con pipelines de TTS basados en Piper y sherpa-onnx 2.x que hayan dejado de incluir espeak-ng.
- Punto de partida para fonemización con respaldo: la aplicación que lo usa recurre a segmentación de compuestos y reglas ortográficas cuando la palabra no está en el léxico.
- No ofrece generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente.

## Casos de uso

- Síntesis de voz sueca en aplicaciones móviles: la app consulta el léxico para obtener la IPA de cada palabra y la pasa a la voz Piper a través de sherpa-onnx, evitando empaquetar espeak-ng y reduciendo el tamaño del binario.
- Aprendizaje de idiomas con retroalimentación fonética: al disponer de la transcripción IPA por palabra, la aplicación puede mostrar la pronunciación junto al texto y comparar la producción del estudiante con la referencia.
- Generación de audio para lectura de textos suecos en entornos sin conexión: el léxico permite fonemizar localmente sin llamadas a servicios externos ni dependencias nativas pesadas.
- Preprocesado de corpus para investigación fonética: sirve como tabla de referencia palabra-IPA para alinear o validar transcripciones en sueco.
- Construcción de diccionarios de pronunciación para otros motores TTS: el formato TSV plano es trivial de parsear y de convertir a otros esquemas (por ejemplo, lexicones de festival o de otros sintetizadores).
- Evaluación de cobertura léxica: al cruzar un corpus con las entradas del fichero se puede medir qué proporción de tokens queda fuera y calibrar las reglas de respaldo para compuestos.
- Pruebas de regresión en pipelines de TTS: al estar fijado por SHA-256, permite verificar que la fonemización produce salidas estables entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un fichero de texto consultado por búsqueda binaria en CPU.
- Huella en disco: unas 207.700 entradas en TSV; el tamaño exacto en megabytes no está indicado en la información disponible.
- Memoria: al poder consultarse sobre los bytes en crudo con búsqueda binaria, no exige cargar el fichero completo en RAM; el consumo depende de la implementación del lector.
- Despliegue: se integra en aplicaciones que usan Piper o sherpa-onnx 2.x; no aplica a vLLM, llama.cpp, Ollama ni TGI, que son motores de modelos generativos.
- Latencia y throughput: no disponibles; dependen del lector y del almacenamiento, no del recurso en sí.

## Comparativa con modelos similares

| Recurso | Tipo | Idiomas | Cobertura | Licencia | Formato |
|---|---|---|---|---|---|
| Lära Swedish lexicon (este) | Léxico palabra-IPA | Sueco | ~207.700 entradas | CC BY-SA 4.0 | TSV UTF-8 |
| espeak-ng (voz `sv`) | Motor de fonemización por reglas | Más de 100 | Vocabulario abierto, basado en reglas | GPL-3.0 | Biblioteca y datos |
| piper-phonemize | Capa de fonemización para Piper | Múltiples | Depende de espeak-ng | MIT (con dependencia GPL) | Código y datos |

La comparación con motores de fonemización es la más pertinente, ya que no existen modelos generativos equivalentes a este recurso. Frente a espeak-ng, el léxico sacrifica generalización (las palabras ausentes necesitan reglas externas) a cambio de no requerir la biblioteca en tiempo de ejecución y de ofrecer consultas O(log n) sobre bytes. No se dispone de datos de precisión comparada entre ambos enfoques en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre el sueco; no sirve para otros idiomas.
- No es un modelo generativo: no produce texto, código ni razonamiento, y no admite instrucciones.
- Las palabras fuera del léxico no tienen transcripción; la calidad depende de las reglas de respaldo (segmentación de compuestos y ortografía) que implemente el consumidor.
- Las transcripciones provienen de espeak-ng 1.52 y heredan sus posibles imprecisiones en nombres propios, préstamos y palabras poco frecuentes.
- Se excluyeron deliberadamente las entradas cuya fonemización contenía espacios, por lo que algunas expresiones multipalabra no están representadas.
- La licencia CC BY-SA 4.0 obliga a atribuir a Folkets lexikon y a OpenSubtitles 2018 y a compartir las obras derivadas bajo la misma licencia; conviene revisar la compatibilidad si se integra en productos con licencias más restrictivas.
- El fichero está fijado por commit y SHA-256 y no se actualiza in situ; las correcciones llegan como commits nuevos, lo que exige gestionar versiones en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso ni de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elbehiry/lara-swedish-lexicon
- Piper: https://github.com/rhasspy/piper
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- Folkets lexikon: https://folkets-lexikon.csc.kth.se
- OpenSubtitles 2018 / FrequencyWords: https://github.com/hermitdave/FrequencyWords
- OpenSubtitles: http://www.opensubtitles.org
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 2.5 (Folkets lexikon): https://creativecommons.org/licenses/by-sa/2.5/
