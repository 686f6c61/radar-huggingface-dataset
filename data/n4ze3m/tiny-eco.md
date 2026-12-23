# n4ze3m/tiny-eco

## Resumen

tiny-eco es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por n4ze3m, diseñado para ejecutarse en un único hilo de CPU tanto en Node.js como en el navegador. Con 9,95 millones de parámetros, el modelo lee ficheros de audio y genera subtítulos en directo a partir de entrada de 16 kHz mono, lo que lo convierte en una alternativa extremadamente ligera frente a los modelos ASR basados en servidor.

El modelo emplea una arquitectura Conformer de 16 capas con capa CTC que puntúa 256 word pieces cada 40 ms de audio, complementada con una cabeza de contexto de etiquetas que corrige las puntuaciones usando los dos word pieces previos (Logit-Residual Label-Context CTC) y un lector de búsqueda por prefijos asistido por una lista de palabras y una tabla de contexto. Su relevancia radica en que ofrece reconocimiento de voz funcional en entornos con recursos muy limitados (navegador, dispositivos embebidos) con un peso de apenas 20 MB en fp16.

Junto al modelo principal, el repositorio incluye "Everyday Talk v6", un reconocedor de 14,88 millones de parámetros orientado a turnos de micrófono completos, con versiones anteriores (v1 a v5) accesibles desde una revisión previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer de 16 capas con capa CTC y cabeza de contexto de etiquetas (Logit-Residual Label-Context CTC) |
| Parametros totales | 9.947.502 (modelo principal); 14,88 M en Everyday Talk v6 |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible (modelo ASR, no de lenguaje; procesa audio en tramas de 40 ms) |
| Tipos de cuantizacion | fp16 (20,1 MB), fp32 (39,7 MB), int8 (14,6 MB) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (tiny-eco.fp16.onnx, tiny-eco.onnx, tiny-eco.int8.onnx); PyTorch (tiny-eco.pt); componentes binarios auxiliares (head.bin, context.bin, words.tsv.gz) y model.json |
| Entrada | Audio mono a 16 kHz |
| Salida | Palabras en minusculas, sin puntuacion, mayusculas ni digitos |

## Arquitectura y entrenamiento

El modelo se compone de tres elementos: un encoder Conformer de 16 capas con capa CTC que emite puntuaciones sobre 256 word pieces cada 40 ms de audio; una cabeza de contexto de etiquetas (0,56 MB) que añade una corrección a esas puntuaciones usando los dos word pieces ya escritos, sin necesidad de ejecutar el encoder más de una vez; y un lector de búsqueda por prefijos asistido por una lista de palabras (0,98 MB comprimida) y una tabla de contexto de palabras (10,0 MB) que modela qué palabras tienden a seguir a cuáles. La lista de palabras y la tabla de contexto son datos almacenados, no pesos aprendidos.

El entrenamiento empleó LibriSpeech, Common Voice, People's Speech, VoxPopuli, YODAS, AMI (a través de LoquaciousSet), Earnings-22 y un conjunto de datos privado del autor. Para el etiquetado y el entrenamiento se usaron ibm-granite/granite-speech-5.0-470m-turboctc y Reson8/Rumble-2-Flash, aunque ninguno de los dos es necesario en inferencia. Las frases sintéticas de la tabla de contexto de palabras fueron generadas con Claude Haiku. No se especifica el número total de tokens de audio ni si hubo fases de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en inglés a partir de audio mono de 16 kHz.
- Generación de subtítulos en directo con una latencia aproximada de 1,2 segundos respecto al hablante.
- Transcripción de ficheros de audio completos mediante el script read.mjs.
- Ejecución en un único hilo de CPU, en Node.js o en el navegador.
- Salida en palabras en minúsculas (sin puntuación, mayúsculas ni dígitos).
- Versión Everyday Talk v6 para turnos de micrófono completos, con votación entre lecturas a velocidades ligeramente distintas.
- No soporta tool calling, agentes, visión ni audio de entrada distinto de voz en inglés.

## Casos de uso

- Subtitulado en directo en el navegador: el modelo puede generar live captions en una aplicación web sin backend, con 1,2 s de retraso, gracias a la ejecución en un hilo de CPU y a los pesos ONNX de 20 MB en fp16.
- Transcripción local de notas de voz: para aplicaciones de escritorio o móvil que procesan ficheros WAV de 16 kHz sin enviar audio a la nube, reduciendo costes y cumpliendo requisitos de privacidad.
- Accesibilidad en tiempo real: integración en herramientas de ayuda a personas con discapacidad auditiva que necesiten subtítulos continuos en inglés sobre equipos modestos.
- Dictado por voz en editores de texto: el modelo transcribe turnos de micrófono completos con Everyday Talk v6, adecuado para aplicaciones de toma de notas donde no se requiere puntuación.
- Procesamiento por lotes de grabaciones cortas: transcripción de comandos o consultas de voz en pipelines locales donde el coste por inferencia en GPU no está justificado.
- Prototipado de asistentes de voz embebidos: el tamaño reducido (9,95 M de parámetros) permite desplegar ASR en Raspberry Pi o navegadores sin dependencias de servidor.
- Análisis de llamadas o reuniones en inglés: transcripción de clips de conversación (evaluado en AMI, Earnings22, VoxPopuli) para extracción posterior de texto.

## Benchmarks y rendimiento

Word error rate (%) en siete conjuntos de test públicos en inglés, con el scorer del Open ASR Leaderboard:

| Modelo | Mean | AMI | Earnings22 | GigaSpeech | SPGISpeech | URGENT 2024 | Monsoon | VoxPopuli |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| tiny-eco | 11,37 | 12,15 | 13,72 | 11,45 | 5,23 | 21,87 | 10,46 | 4,69 |
| Sin tabla de contexto de palabras | 11,86 | 12,58 | 14,63 | 11,85 | 5,55 | 22,46 | 11,11 | 4,86 |

El autor advierte que estos conjuntos se leyeron repetidamente durante el desarrollo, por lo que no son datos no vistos. Para Everyday Talk v6 se reporta que, con su helper de micrófono, reconoció 3.619 de 4.074 comandos en Tiny Duo (frente a 3.596 con v5) y que en 8.261 clips de conversación con padding el WER bajó del 30,48% al 30,10%; la votación entre lecturas a velocidades distintas explica la mejora en conversación y aumenta la latencia, y los pesos de v5 con el mismo método de votación obtuvieron 30,03%.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está pensado para CPU en un único hilo. El fichero principal en fp16 ocupa 20,1 MB y en int8 14,6 MB.
- GPU recomendadas: no aplica; no se documentan requisitos de GPU.
- Cabe en cualquier CPU consumer, incluidos entornos de navegador y dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (Node.js o navegador), script read.mjs del repositorio, y pesos PyTorch (tiny-eco.pt) para uso con Python.
- Latencia y throughput: los subtítulos en directo corren aproximadamente 1,2 s por detrás del hablante; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio (Open ASR LB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-eco | 9,95 M | No aplica (ASR) | 11,37 | Apache-2.0 | Hugging Face + GitHub |
| ibm-granite/granite-speech-5.0-470m-turboctc | 470 M | No aplica (ASR) | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Reson8/Rumble-2-Flash | No disponible | No aplica (ASR) | No disponible en la informacion | No disponible en la informacion | Hugging Face |

Los dos modelos citados por el autor se usaron para etiquetado y entrenamiento, no como alternativas de inferencia, y no se dispone de sus métricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés y solo entrada de audio mono a 16 kHz.
- La salida son palabras en minúsculas: sin puntuación, mayúsculas ni dígitos.
- Peor rendimiento con acentos fuertes, ruido y nombres propios nuevos.
- Los subtítulos en directo tienen unos 1,2 s de retraso.
- Los benchmarks reportados se obtuvieron sobre conjuntos leídos repetidamente durante el desarrollo, por lo que no son mediciones en datos no vistos.
- La lista de palabras y la tabla de contexto son datos almacenados, no pesos aprendidos; su procedencia incluye frases sintéticas generadas con Claude Haiku.
- El conjunto de datos privado usado en entrenamiento puede no abrirse, lo que limita la reproducibilidad completa.
- El modelo principal (raíz del repo) es el de 9,95 M para subtítulos; Everyday Talk v6 (14,88 M) es una variante distinta con su propio README y no aparece en la rama principal salvo la versión actual.
- Licencia Apache-2.0 para código y pesos, sin restricciones comerciales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/n4ze3m/tiny-eco
- Demo: https://tiny-eco.n4ze3m.com
- Código: https://github.com/n4ze3m/tiny-eco
- Everyday Talk v6: https://huggingface.co/n4ze3m/tiny-eco/tree/main/everyday-talk-v6
- README de Everyday Talk v6: https://huggingface.co/n4ze3m/tiny-eco/blob/main/everyday-talk-v6/README.md
- Revision anterior (v1 a v5): https://huggingface.co/n4ze3m/tiny-eco/tree/32a49359dae4969f34fdd0433695af1534021ced
- FORMAT.md: https://huggingface.co/n4ze3m/tiny-eco/blob/main/FORMAT.md
- SOURCES.md: https://huggingface.co/n4ze3m/tiny-eco/blob/main/SOURCES.md
- ibm-granite/granite-speech-5.0-470m-turboctc: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Reson8/Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
