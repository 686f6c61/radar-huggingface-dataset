# kimitonatsu/ciada

## Resumen

Ciada es un modelo de alineamiento forzado (*forced alignment*) de voz desarrollado por kimitonatsu. Dada una grabación de audio y su transcripción, localiza con precisión los límites temporales de cada palabra y de cada fonema. Es un modelo especializado en una tarea concreta, no un modelo de lenguaje generalista: no transcribe, sino que sincroniza un texto ya conocido con la señal de audio.

El paquete completo ocupa 21 MB, se distribuye como modelos ONNX de pequeño tamaño y puede ejecutarse en CPU sin conexión a internet. Según la model card, cubre 1.000 o más idiomas, de los cuales 102 están integrados de serie. Su propuesta de valor es la combinación de cobertura lingüística amplia, huella mínima y robustez frente a ruido: el propio autor reporta una precisión claramente superior a la de Montreal Forced Aligner y al alineador de Meta MMS en su benchmark.

Es relevante ahora porque el alineamiento forzado es un componente habitual en pipelines de subtitulado, doblaje, anotación fonética y datasets de síntesis de voz, y tradicionalmente ha exigido modelos pesados o dependencias pesadas. Ciada reduce ese coste a un paquete ligero ejecutable localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varios modelos ONNX especializados: `speech.onnx` (reconocimiento de sonidos, derivado de ZIPA small), `listen.onnx` y `pairs.onnx` (detección de límites entre sonidos), `letters.onnx` (lectura de ortografía inglesa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de alineamiento, no de contexto secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 102 integrados de serie (entre ellos es, en, fr, de, it, pt, ru, zh, ja, ar, hi...); cobertura anunciada de más de 1.000 idiomas |
| Licencia | Apache 2.0 (`speech.onnx` derivado de ZIPA small, CC BY 4.0) |
| Formato de pesos | ONNX |
| Tamano del paquete | 21 MB |
| Libreria | `ciada` (Python, instalable con `pip install ciada`) |
| Ejecucion | Offline, en CPU |

## Arquitectura y entrenamiento

Ciada no es un transformer generativo, sino una cadena de modelos ONNX pequeños que cooperan en la tarea de alineamiento. `speech.onnx` identifica qué sonidos están presentes en la grabación y está derivado de ZIPA small (licencia CC BY 4.0). Los modelos `listen.onnx` y `pairs.onnx` sitúan la frontera entre dos sonidos consecutivos, y `letters.onnx` convierte la ortografía inglesa en unidades fonéticas, entrenado a partir del CMU Pronouncing Dictionary.

Según la model card, Ciada se entrenó con dos tipos de ruido (personas hablando y siseo), lo que explica su ventaja en condiciones acústicas degradadas frente a alineadores usados tal como se publicaron. No se detallan en la información disponible el número de tokens, la composición exacta del dataset de entrenamiento ni el uso de técnicas de refinamiento como RLHF o DPO.

## Capacidades

- Alineamiento forzado palabra a palabra: devuelve inicio y fin de cada palabra del transcript.
- Alineamiento a nivel de fonema: identifica inicio y fin de cada sonido.
- No realiza transcripción automática: requiere el texto de antemano.
- Cobertura de 102 idiomas integrados y más de 1.000 anunciados.
- Soporte específico para ortografía inglesa mediante `letters.onnx` y el CMU Pronouncing Dictionary.
- Ejecución offline y en CPU con paquete de 21 MB.
- Interfaz de línea de comandos simple: `ciada clip.wav "what was said" en`.

## Casos de uso

- **Generación de subtítulos sincronizados**: dado un audio y su transcripción (por ejemplo, de un ASR previo), Ciada devuelve marcas de tiempo por palabra, lo que permite construir ficheros SRT o VTT con tiempos precisos sin alineamiento global aproximado.
- **Anotación fonética para investigación en lingüística**: el alineamiento a nivel de sonido con marcas de inicio y fin facilita la extracción de segmentos acústicos para estudios de duración, coarticulación o variación dialectal.
- **Datasets para síntesis de voz (TTS)**: en pipelines de entrenamiento de modelos TTS, es necesario segmentar locuciones largas en unidades alineadas con su texto; Ciada automatiza esa segmentación en CPU y sin GPU.
- **Doblaje y localización**: al sincronizar el texto traducido con la locución original, el modelo permite medir y ajustar la duración de cada fragmento para que encaje en la pista de audio.
- **Evaluación de calidad de grabaciones**: al disponer de marcas de tiempo fiables pese al ruido (siseo o habla de fondo), Ciada puede detectar regiones donde la locución se desvía del guion o donde hay silencios anómalos.
- **Alineamiento multilingüe en corpus de bajo recursos**: gracias a los 102 idiomas integrados y a la cobertura anunciada de más de 1.000, es útil para procesar corpus en lenguas poco dotadas donde no hay alineadores maduros.
- **Pipelines de anotación asistida**: integrar Ciada en una herramienta de anotación para pre-rellenar marcas de tiempo que después un operador revisa, reduciendo el trabajo manual.

## Benchmarks y rendimiento

Resultados reportados en la model card: porcentaje de bordes de palabra dentro de 25 ms, media de diez idiomas, con 570 grabaciones y ruido 10 dB por debajo del hablante. Ciada fue entrenada con los dos tipos de ruido empleados; los demás alineadores se usaron tal como se publicaron.

| Modelo | Limpio | Personas hablando | Siseo |
|---|---:|---:|---:|
| Ciada | 82.2% | 77.8% | 79.4% |
| Montreal Forced Aligner | 71.8% | 57.4% | 55.4% |
| Meta MMS aligner | 41.1% | 40.0% | 40.4% |

No se han publicado en la información disponible otros benchmarks como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- **VRAM**: no requiere GPU; el paquete ocupa 21 MB y está diseñado para ejecutarse en CPU.
- **GPU recomendadas**: no aplica; funciona en CPU sin aceleración.
- **Consumer GPU**: no es necesaria; cualquier equipo con Python basta.
- **Despliegue**: paquete Python `ciada` instalable vía `pip install ciada`, con CLI integrada y modelos ONNX estándar; compatible con runtimes ONNX.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Característica | Ciada | Montreal Forced Aligner | Meta MMS aligner |
|---|---|---|---|
| Tamaño | 21 MB | no disponible | no disponible |
| Idiomas | 102 integrados / 1.000+ anunciados | no disponible | no disponible |
| Licencia | Apache 2.0 (con componente CC BY 4.0) | no disponible | no disponible |
| Ejecución en CPU | sí | sí (no confirmado en la info) | no disponible |
| Precisión (limpio, bordes ≤25 ms) | 82.2% | 71.8% | 41.1% |
| Precisión (con ruido de habla) | 77.8% | 57.4% | 40.0% |
| Precisión (con siseo) | 79.4% | 55.4% | 40.4% |

Los datos de tamaño, idiomas y licencia de Montreal Forced Aligner y Meta MMS aligner no se detallan en la información proporcionada.

## Limitaciones y advertencias

- **No transcribe**: Ciada exige el texto exacto de la grabación; si el transcript contiene errores, el alineamiento puede degradarse.
- **Evaluación lingüística desigual**: según la model card, la mayoría de sus idiomas no han sido comparados con límites de palabra anotados o corregidos por personas; solo algunos aparecen verificados (ver enlace de idiomas).
- **Idioma inglés**: el componente `letters.onnx` está enseñado con el CMU Pronouncing Dictionary y por tanto centrado en ortografía inglesa; el soporte de otras lenguas puede depender más de `speech.onnx` y los modelos de fronteras.
- **Riesgo de alucinación**: al ser un alineador, no genera texto, pero puede producir marcas de tiempo erróneas en audio muy degradado o con transcripciones incorrectas.
- **Licencia**: el paquete es Apache 2.0, pero `speech.onnx` deriva de ZIPA small (CC BY 4.0), por lo que conviene mantener la atribución correspondiente en usos derivados.
- **Caveats de producción**: el proyecto es muy reciente (creado el 2026-12-29), con 0 descargas y 0 likes en el momento de la consulta; la fiabilidad a escala de producción aún no está avalada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kimitonatsu/ciada
- Código: https://github.com/moglearn/ciada
- Demo: https://ciada.dev/demo/
- Documentación: https://ciada.dev/docs/
- Metodología de los benchmarks: https://ciada.dev/benchmarks/
- Idiomas verificados: https://ciada.dev/languages/
