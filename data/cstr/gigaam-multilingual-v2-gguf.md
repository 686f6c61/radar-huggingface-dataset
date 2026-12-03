# cstr/gigaam-multilingual-v2-GGUF

## Resumen

GigaAM-Multilingual-v2 GGUF es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) ai-sage/GigaAM-Multilingual-v2, publicada por el usuario cstr para su uso con el motor de inferencia CrispASR. No se trata de un modelo de lenguaje generativo, sino de un sistema ASR especializado en transcripción de audio a texto, con soporte para 21 idiomas y una arquitectura basada en RNN-T (transductor recurrente neuronal). El modelo original lo desarrolla el equipo ai-sage bajo licencia MIT.

El paquete incluye cuatro variantes de pesos que combinan dos "cabezas" de salida (e2e, con puntuación y mayúsculas; raw, en minúsculas y sin puntuación) con dos niveles de cuantización (F16 y Q8_0). Con 776,7 millones de parámetros, el modelo está pensado para despliegue en entornos con recursos moderados: la variante Q8_0 ocupa unos 860 MB y la F16 alrededor de 1,58 GB.

Su relevancia radica en la cobertura multilingüe (incluye ruso, inglés, kazajo, kirguís, uzbeco, bielorruso, francés, español, entre otros) y en la verificación realizada por el autor de la conversión, que contrastó cada fichero GGUF contra la decodificación PyTorch del checkpoint original en varios idiomas, con tasas de error de carácter (CER) inferiores a 0,02 en F16 y a 0,10 en Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transductor recurrente neuronal), modelo ASR |
| Parametros totales | 776.724.412 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0 |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente, ai-sage/GigaAM-Multilingual-v2, emplea una arquitectura de transductor recurrente neuronal (RNN-T), habitual en reconocimiento de voz por su capacidad de alinear secuencias de audio y texto sin segmentación previa. La conversión GGUF mantiene dos cabezas de salida independientes: la variante e2e produce texto con puntuación y mayúsculas, mientras que la variante raw genera texto en minúsculas y sin puntuación. Cada fichero contiene una sola cabeza.

Los detalles concretos de entrenamiento del modelo original (número de horas de audio, composición del dataset, técnicas de aumento de datos o ajuste fino) no están disponibles en la información proporcionada. La conversión a GGUF se realizó con el script `models/convert-gigaam-v4-to-gguf.py` del repositorio CrispASR, y el autor verificó cada fichero contra la decodificación PyTorch del checkpoint original (revisión `rnnt`, hash `c21483b5e185ff32f6fb2e2c801f92f4e7fbfee8`) usando clips en inglés, ruso, alemán, kazajo y rumano, tanto con indicación explícita de idioma como en modo `auto`.

## Capacidades

- Transcripción de audio a texto (ASR) en 21 idiomas: ruso, inglés, kazajo, kirguís, uzbeco, bielorruso, francés, español, bashkir, georgiano, armenio, rumano, turcomano, azerbaiyano, tayiko, alemán, italiano, neerlandés, polaco, portugués y tártaro.
- Salida con puntuación y mayúsculas mediante la cabeza e2e.
- Salida en minúsculas sin puntuación mediante la cabeza raw, útil para normalización posterior.
- Detección automática de idioma (`-l auto`) o indicación explícita del idioma (`-l kk`).
- Soporte de mezcla de idiomas en una misma indicación (por ejemplo `-l ru-en`).
- Integración con el motor CrispASR mediante el backend `gigaam`.
- No dispone de tool calling, capacidades de agente ni generación de texto libre: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas multilingües: la cobertura de 21 idiomas y la cabeza e2e con puntuación permiten generar actas legibles directamente, sin postprocesado de formato.
- Subtitulado automático de vídeo: la variante raw, en minúsculas y sin puntuación, encaja en pipelines que aplican su propia segmentación y formateo de subtítulos.
- Atención al cliente con análisis de llamadas: transcribir grabaciones en ruso, inglés o español para extraer métricas de calidad y palabras clave, con la variante Q8_0 por su menor huella de memoria.
- Procesamiento de audio en lenguas de Asia Central: kazajo, kirguís, uzbeco, turcomano, tayiko y tártaro están poco cubiertos por modelos ASR generalistas, lo que hace relevante esta variante.
- Archivado y búsqueda de contenido audiovisual: transcribir grandes volúmenes de audio con la variante Q8_0 (860 MB) en servidores modestos para indexar y buscar por texto.
- Sistemas embebidos o de borde: la cuantización Q8_0 y el formato GGUF permiten ejecutar la transcripción en dispositivos con memoria limitada mediante CrispASR.
- Dictado y asistentes de voz: la baja latencia esperable de un modelo de 777 millones de parámetros y la detección automática de idioma facilitan el uso interactivo.

## Benchmarks y rendimiento

El autor de la conversión reporta verificaciones de fidelidad frente al checkpoint PyTorch original, no benchmarks estándar de ASR (WER/CER sobre corpus públicos):

| Variante | CER maximo reportado | Idiomas de verificacion |
|---|---|---|
| F16 (e2e y raw) | <= 0,02 | en, ru, de, kk, ro |
| Q8_0 (e2e y raw) | <= 0,10 | en, ru, de, kk, ro |

No se han publicado resultados de benchmarks estándar (WER sobre LibriSpeech, Common Voice u otros corpus) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 0,86 GB para la variante Q8_0 y unos 1,58 GB para F16, más el margen del runtime de CrispASR.
- Cabe en GPUs de consumo: cualquier GPU con 2 GB o más de VRAM puede ejecutar la variante Q8_0; con 3 GB o más, la F16.
- GPUs recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100 para procesamiento por lotes de alto volumen; también es viable en CPU.
- Despliegue: motor CrispASR con backend `gigaam`; no se mencionan soportes para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje y no a este tipo de arquitectura ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia estructural, se puede contrastar con otros ASR multilingües de tamaño similar, pero sin cifras verificadas no es posible establecer una comparación cuantitativa rigurosa.

| Modelo | Parametros | Idiomas | Licencia | Formato |
|---|---|---|---|---|
| GigaAM-Multilingual-v2 GGUF (este) | 776,7 M | 21 | MIT | GGUF |
| Alternativas ASR multilingües | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es exclusivamente un modelo ASR: no genera texto libre, no razona y no soporta tool calling ni agentes.
- La variante Q8_0 presenta una degradación medible frente a F16 (CER hasta 0,10 frente a 0,02 en las pruebas del autor); para aplicaciones sensibles a la precisión conviene usar F16.
- La verificación de fidelidad se limitó a cinco idiomas (inglés, ruso, alemán, kazajo y rumano); el comportamiento en el resto de los 21 idiomas no está documentado en la model card.
- No se documentan sesgos demográficos, acústicos ni de dominio del modelo original.
- Riesgo de alucinación y errores de transcripción inherente a todo sistema ASR, especialmente en audio con ruido, acentos no representados o vocabulario técnico.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base ai-sage/GigaAM-Multilingual-v2 y del motor CrispASR por separado.
- El modelo depende del ecosistema CrispASR; no se garantiza compatibilidad con otros runtimes GGUF orientados a LLM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/gigaam-multilingual-v2-GGUF
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Motor CrispASR: https://github.com/CrispStrobe/CrispASR
- Revisión del checkpoint original: `c21483b5e185ff32f6fb2e2c801f92f4e7fbfee8` (rama `rnnt`)
