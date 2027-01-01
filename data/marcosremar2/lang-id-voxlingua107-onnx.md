# marcosremar2/lang-id-voxlingua107-onnx

## Resumen

`marcosremar2/lang-id-voxlingua107-onnx` es una conversión a ONNX cuantizada en 8 bits del modelo `speechbrain/lang-id-voxlingua107-ecapa`, un identificador de idioma hablado basado en arquitectura ECAPA-TDNN y entrenado por los autores de SpeechBrain sobre el conjunto VoxLingua107. El modelo recibe características log-mel (Fbank, 60 bandas) extraídas de audio a 16 kHz en mono y devuelve log-probabilidades sobre 107 idiomas, indicando en cuál está hablando una persona.

La aportación de esta versión no es un nuevo entrenamiento, sino la exportación a ONNX y la cuantización dinámica a `QUInt8` (8 bits por canal), que reduce el tamaño de los pesos de 85 MB a aproximadamente 22 MB (el archivo `lang-id.int8.onnx` ocupa 21.923.076 bytes) manteniendo las predicciones prácticamente idénticas al original en las comprobaciones publicadas. Resulta relevante para despliegues en producción con requisitos de huella de memoria reducidos, entornos sin PyTorch o inferencia en CPU mediante ONNX Runtime.

El identificador de idioma es útil como componente previo en pipelines de transcripción, enrutado de llamadas, subtitulado y moderación de contenido, donde saber el idioma antes de invocar un ASR específico o una respuesta localizada reduce errores y coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (identificador de idioma hablado, SpeechBrain) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada variable en frames de 60 bandas mel; comprobaciones realizadas con los primeros 5 s de audio) |
| Tipos de cuantizacion | int8 dinámica por canal (`QUInt8`, `onnxruntime.quantization.quantize_dynamic`) |
| Idiomas soportados | 107 idiomas (multilingüe; códigos del conjunto VoxLingua107, con `iw` para hebreo y `jw` para javanés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`lang-id.int8.onnx`), etiquetas en `labels.txt` |

## Arquitectura y entrenamiento

La red es una ECAPA-TDNN de SpeechBrain, sin cambios arquitectónicos respecto al modelo original `speechbrain/lang-id-voxlingua107-ecapa`. Las características acústicas no están dentro del grafo: el usuario debe extraerlas con `Fbank(n_mels=60)` sobre audio a 16 kHz mono y restar después la media de cada banda a lo largo de la utterance, produciendo una entrada float32 de forma `[1, frames, 60]`. La salida es `logp`, un vector float32 `[1, 107]` de log-probabilidades sobre los 107 idiomas definidos en `labels.txt`.

El entrenamiento original se realizó sobre VoxLingua107, un conjunto de audio de YouTube recopilado automáticamente. Esta versión solo cambia formato y tamaño de pesos: exportación a ONNX sin las características de entrada y cuantización a 8 bits por canal con `quantize_dynamic` de ONNX Runtime. El script `convert.py` reproduce la conversión a partir del commit `0253049ae131d6a4be1c4f0d8b0ff483a0f8c8e9` del modelo original. Los autores originales reportan un 6,7 % de error sobre el conjunto de desarrollo de VoxLingua107.

## Capacidades

- Identificación de idioma hablado entre 107 idiomas a partir de audio de entrada.
- Salida en forma de log-probabilidades, útil para comparar solo las puntuaciones de un subconjunto de idiomas candidatos cuando se conoce el dominio.
- Inferencia con ONNX Runtime sin dependencia de PyTorch en tiempo de ejecución (aunque la extracción de Fbank del ejemplo usa SpeechBrain y PyTorch).
- Entrada de duración variable; las comprobaciones publicadas se hicieron sobre los 5 primeros segundos de cada grabación.
- No incluye detección de voz, segmentación ni reconocimiento de hablante: solo clasificación de idioma.
- No dispone de tool calling, modo de razonamiento ni capacidades de agente; es un clasificador de audio.

## Casos de uso

- Enrutado de llamadas en centros de atención telefónica: antes de invocar un ASR concreto o un agente por idioma, se pasa el audio por el modelo y se selecciona la cadena de reconocimiento y respuesta adecuada.
- Transcripción multilingüe: predecir el idioma dominante de cada segmento para configurar modelos ASR específicos o verificar que el idioma detectado coincide con el configurado.
- Subtitulado y doblaje: identificación automática del idioma de material audiovisual antes de aplicar pipelines de traducción.
- Moderación y análisis de contenido: detectar idiomas presentes en grabaciones de usuario para aplicar políticas por región o idioma.
- Clasificación de corpus de audio: organizar bases de grabaciones procedentes de distintas fuentes por idioma, como paso previo al etiquetado manual.
- Despliegue en entornos con memoria limitada: el archivo ONNX int8 de ~22 MB puede integrarse en servicios CPU o dispositivos de borde donde no es viable cargar PyTorch o el modelo de 85 MB.

## Benchmarks y rendimiento

Resultados publicados en la model card comparando el original en PyTorch con esta versión ONNX en ONNX Runtime 1.32 sobre procesador Xeon (primeros 5 s de cada grabación):

| Grabaciones | Idioma correcto, original | Idioma correcto, ONNX int8 | Misma respuesta que el original |
|---|---|---|---|
| Inglés leído (FLEURS), 70 | 69 | 69 | 70 |
| Francés leído (FLEURS), 70 | 68 | 68 | 70 |
| Portugués leído (FLEURS), 70 | 67 | 67 | 70 |
| Español, frases espontáneas cortas entre inglés (Bangor Miami), 49 | 26 | 24 | 46 |

La diferencia máxima observada en una log-probabilidad fue de 1,89, con mediana 0,22. Los autores originales reportan un 6,7 % de error sobre el conjunto de desarrollo de VoxLingua107. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU o HumanEval, que no aplican a este tipo de modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en cifras concretas; el peso del modelo int8 es de unos 22 MB, por lo que la huella de memoria es muy pequeña y el cuello de botella suele ser la extracción de Fbank y el propio runtime.
- GPU recomendadas: no se documentan; al ser un modelo ONNX, puede ejecutarse en CPU o GPU con los proveedores de ONNX Runtime (CUDA, DirectML, etc.).
- Cabe en cualquier GPU consumer y en CPU sin problemas de memoria.
- Opciones de despliegue: ONNX Runtime (servidor o embebido en servicio Python), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles. Las pruebas se hicieron en un Xeon con ONNX Runtime 1.32 y `onnxruntime` 1.22 en procesadores con AMX, donde se documentó un problema numérico con entradas de cierta longitud; conviene comparar resultados con otra máquina antes de confiar en ese entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `marcosremar2/lang-id-voxlingua107-onnx` | no disponible (pesos int8 de ~22 MB) | no disponible | Misma respuesta que el original en 70/70, 70/70, 70/70 y 46/49 en las muestras probadas | Apache 2.0 | Hugging Face, ONNX |
| `speechbrain/lang-id-voxlingua107-ecapa` | no disponible (pesos ~85 MB) | no disponible | 6,7 % de error en dev de VoxLingua107 | Apache 2.0 | Hugging Face, PyTorch/SpeechBrain |

No se dispone de datos sobre otros modelos de identificación de idioma hablado en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial; los autores de SpeechBrain no participan en su publicación.
- Los autores originales advierten de un rendimiento peor probablemente en idiomas menos representados, voces femeninas, voces infantiles, personas con trastornos del habla y acentos extranjeros, porque los datos de entrenamiento son grabaciones de YouTube recopiladas automáticamente.
- El habla espontánea corta es difícil para el modelo original: en la prueba Bangor Miami el original acertó 26 de 49 y esta versión 24 de 49. Si se conoce el conjunto de idiomas candidatos, se recomienda comparar únicamente las puntuaciones de esos idiomas.
- La salida no es una etiqueta de idioma fiable en el sentido absoluto: es un vector de log-probabilidades, y conviene postprocesar (por ejemplo, umbrales o normalización sobre candidatos).
- Los códigos de idioma son los originales y están desactualizados en dos casos: hebreo como `iw` (actual `he`) y javanés como `jw` (actual `jv`); hay que mapearlos si el sistema aguas abajo usa códigos ISO actuales.
- Las características Fbank no están incluidas en el grafo ONNX; si la extracción no coincide con la del original (60 bandas mel, 16 kHz mono, sustracción de la media por banda), el resultado se degrada.
- Se documentó un comportamiento numérico incorrecto con ONNX Runtime 1.22 en procesadores Xeon con AMX para ciertas longitudes de entrada; validar la versión del runtime y el hardware antes de desplegar.
- La licencia Apache 2.0 permite uso comercial; hay que consultar los requisitos de atribución correspondientes al modelo original de SpeechBrain.
- El repositorio aparece con tamaño de 0.0 GB y sin descargas ni likes en el momento de la consulta; conviene verificar la integridad con los SHA-256 publicados.

## Enlaces

- Hugging Face: https://huggingface.co/marcosremar2/lang-id-voxlingua107-onnx
- Modelo original: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Paper SpeechBrain: https://arxiv.org/abs/2106.04624
- Dataset VoxLingua107: https://arxiv.org/abs/2106.04624 (referencia en los tags; paper de Valk y Alumäe en IEEE SLT 2021)
- SpeechBrain: https://speechbrain.github.io/
