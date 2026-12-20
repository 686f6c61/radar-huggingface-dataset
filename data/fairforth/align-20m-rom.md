# Fairforth/align-20m-rom

## Resumen

Fairforth Align, romanized (align-20m-rom) es un modelo de alineamiento forzado de palabras para audio, desarrollado por Fairforth. Su tarea no es transcribir, sino asignar marcas temporales a palabras cuando ya se dispone del texto, algo habitual en pipelines de subtitulado, diarización de hablantes y sincronización de transcripciones. Está pensado para herramientas que romanizan el texto antes de alinear, como ctc-forced-aligner y whisper-diarization.

Es un Wav2Vec2ForCTC estándar con un vocabulario latino de 32 letras, destilado a partir del modelo de 315 millones de parámetros xls-r-300m-forced-aligner. El resultado es un modelo de 16,4 millones de parámetros (66 MB en safetensors, 23 MB cuantizado) que, según el autor, iguala la precisión de su profesor con un tamaño 19 veces menor: error mediano de 23,0 ms en tres idiomas no vistos en entrenamiento y de 20,0 ms en inglés de lectura (LibriSpeech, 40 clips).

Su relevancia práctica está en el coste: un alineador de 16 MB puede ejecutarse en CPU, en navegador o en entornos con recursos muy limitados, manteniendo la precisión de un modelo de 1,3 GB. Se entrenó sobre 575 horas de habla leída en 60 idiomas procedentes de FLEURS y se publica con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC (transformer CTC) |
| Parametros totales | 16.403.168 (16,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | safetensors de 66 MB y version cuantizada de 23 MB; exportaciones ONNX en `onnx/` |
| Idiomas soportados | 60 idiomas: af, am, ar, az, be, bg, bn, bs, cy, de, el, en, es, et, fa, fi, fr, gu, ha, he, hi, hu, hy, id, is, ja, ka, kk, km, kn, ko, lo, lt, mk, ml, mn, mr, ms, mt, my, ne, pa, pl, ps, pt, ru, sr, sw, ta, te, th, tr, uk, ur, uz, vi, yo, yue, zh, zu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Tamano del repositorio | 0,2 GB |
| Vocabulario | 32 letras latinas (texto romanizado) |
| Modelo base | 13fragments/xls-r-300m-forced-aligner |
| Dataset de entrenamiento | google/fleurs |

## Arquitectura y entrenamiento

El modelo es un `Wav2Vec2ForCTC` convencional: una red convolucional de extracción de características seguida de un encoder transformer y una cabeza CTC sobre un vocabulario de 32 letras latinas. Al ser una arquitectura estándar de la librería transformers, carga en cualquier entorno donde cargue el modelo profesor, sin código personalizado. La salida CTC se usa para alineamiento forzado: dado un audio y una transcripción, se calculan las marcas temporales de cada palabra mediante programación dinámica CTC.

El entrenamiento se realizó por destilación del modelo 13fragments/xls-r-300m-forced-aligner (315 M de parámetros) sobre 575 horas de habla leída en 60 idiomas de FLEURS. La model card no detalla hiperparámetros, composición exacta del dataset ni si hubo etapas adicionales de ajuste. La innovación principal es la compresión: el modelo estudiante de 16,4 M reproduce el error mediano del profesor (23,0 ms en DoReCo dev en tres idiomas no vistos; 20,0 ms en LibriSpeech) con una diferencia de +1,0 ms (intervalo del 95 %: −1,5 a +4,5 ms) en las mismas grabaciones.

## Capacidades

- Alineamiento forzado de palabras: genera marcas temporales de inicio y fin para cada palabra cuando se proporciona el audio y su transcripción.
- Salida de timestamps a nivel de palabra, apta para subtítulos y sincronización.
- Soporte de texto romanizado: espera el texto en alfabeto latino de 32 letras, por lo que encaja en pipelines que romanizan antes de alinear.
- Multilingüe: cubre 60 idiomas, incluidos idiomas con escritura no latina (árabe, hindi, chino, japonés, coreano, tailandés, etc.) siempre que el texto se romanice.
- Compatibilidad con ctc-forced-aligner y whisper-diarization mediante la opción `--romanize`.
- Exportación ONNX para onnxruntime, lo que permite inferencia en navegador y en entornos sin PyTorch.
- No realiza transcripción: no convierte audio en texto; requiere la transcripción como entrada.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio generativo.

## Casos de uso

- Subtitulado automático de vídeo: dado un vídeo con transcripción (por ejemplo, generada por Whisper), el modelo asigna tiempos a cada palabra para producir subtítulos SRT/VTT sincronizados; su tamaño de 16 MB permite ejecutarlo en el mismo pipeline o incluso en el navegador.
- Diarización de hablantes con whisper-diarization: la herramienta necesita marcas temporales de palabras para segmentar y asignar hablantes; al-20m-rom se usa con `--romanize` en lugar del modelo profesor de 1,3 GB, reduciendo el consumo de memoria del pipeline.
- Sincronización de transcripciones en aplicaciones de karaoke o lectura asistida: el modelo marca cada palabra sobre el audio para resaltarla en tiempo real; su latencia baja y su tamaño permiten ejecución local en dispositivos modestos.
- Indexación y búsqueda en archivos de audio: alinear transcripciones con audio permite crear índices con marcas temporales para saltar a la frase exacta en un podcast o una grabación larga.
- Evaluación de calidad de ASR: comparar las marcas temporales del modelo con referencias permite detectar desalineaciones o errores de segmentación en sistemas de reconocimiento de voz.
- Procesamiento por lotes en servidores sin GPU: el modelo cuantizado (23 MB) y las exportaciones ONNX permiten alinear miles de horas de audio en CPU con onnxruntime, sin necesidad de aceleradores.
- Integración en herramientas de accesibilidad: generación de transcripciones sincronizadas para personas con discapacidad auditiva en aplicaciones web, aprovechando la exportación ONNX para ejecución en el cliente.

## Benchmarks y rendimiento

| Metrica | Este modelo | Profesor (315 M) |
|---|---|---|
| Parametros | 16,4 M | 315 M |
| Tamano de fichero | 66 MB (23 MB cuantizado) | 1,3 GB |
| Error mediano, 3 idiomas no vistos en entrenamiento (DoReCo dev) | 23,0 ms | 23,0 ms |
| Error mediano, ingles de lectura (LibriSpeech, 40 clips) | 20,0 ms | 20,0 ms |
| Diferencia frente al profesor en las mismas grabaciones | +1,0 ms (IC 95 %: −1,5 a +4,5 ms) | referencia |

Las mediciones se realizaron a través de ctc-forced-aligner frente a marcas temporales de referencia. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de texto generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66 MB de pesos más activaciones); el modelo cuantizado de 23 MB reduce aún más el consumo.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de memoria, y también en CPU.
- Opciones de despliegue: transformers (PyTorch), onnxruntime (exportaciones ONNX en `onnx/`), ctc-forced-aligner, whisper-diarization, y `pip install fairforth-align` para el modelo en escritura nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El tamaño reducido sugiere tiempos de inferencia del orden de milisegundos por clip en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (error mediano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fairforth/align-20m-rom | 16,4 M | no aplica (audio) | 23,0 ms (DoReCo dev), 20,0 ms (LibriSpeech) | Apache 2.0 | Hugging Face, ONNX |
| 13fragments/xls-r-300m-forced-aligner (profesor) | 315 M | no aplica (audio) | 23,0 ms (DoReCo dev), 20,0 ms (LibriSpeech) | no disponible | Hugging Face |
| Fairforth/align-20m (escritura nativa) | 16,4 M (mismo tamano) | no aplica (audio) | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card. No se dispone de datos de otros alineadores forzados (por ejemplo, basados en Whisper o en MMS) en la informacion proporcionada.

## Limitaciones y advertencias

- No transcribe: solo añade marcas temporales a texto ya existente; debe combinarse con un ASR como Whisper para obtener las palabras.
- Entrenado solo con habla leída (FLEURS): el rendimiento en habla espontánea, con ruido o con solapamiento de hablantes puede degradarse; no hay datos publicados al respecto.
- Requiere texto romanizado: si se usa con texto en escritura original (árabe, chino, etc.) sin romanizar, los resultados no serán correctos; para esos casos el autor remite al modelo Fairforth/align-20m.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con FLEURS, puede heredar los sesgos de dominio y de acento de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir alineamientos incorrectos si la transcripción no coincide con el audio.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveat para producción: la model card no documenta hiperparámetros de entrenamiento ni evaluación en habla espontánea; conviene validar el error mediano en el dominio concreto antes de desplegar.
- El repositorio tiene solo 3 descargas y 0 likes en el momento de la consulta, por lo que la comunidad de usuarios es muy reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fairforth/align-20m-rom
- Modelo base (profesor): https://huggingface.co/13fragments/xls-r-300m-forced-aligner
- Modelo en escritura nativa: https://huggingface.co/Fairforth/align-20m
- ctc-forced-aligner: https://github.com/MahmoudAshraf97/ctc-forced-aligner
- whisper-diarization: https://github.com/MahmoudAshraf97/whisper-diarization
- Harness de evaluacion DoReCo: https://github.com/Cis-Labs-Hub/forced-aligner
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
