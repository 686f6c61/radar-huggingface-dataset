# milk-labs/skim-0.5_cohere-transcribe-2.0-nano

## Resumen

Skim 0.5.2 es un modelo de reconocimiento automático del habla (ASR) en inglés que transcribe audio localmente y devuelve marcas de tiempo a nivel de palabra en segundos. Lo desarrolla milk-labs como una cuantización de cuatro bits del modelo Cohere Transcribe 2.0 Nano de CohereLabs, empaquetada junto con un pipeline de Transformers personalizado y una CLI (`milk-asr`) que permite ejecutarlo tanto en CPU como en CUDA sin necesidad de cuenta ni GPU dedicada.

El modelo resuelve el problema de la transcripción offline con alineación temporal precisa: no requiere conexión tras la primera carga y expone directamente los intervalos de inicio y fin de cada palabra, algo útil para subtitulado, indexación de audio o pipelines de diarización. Su tamaño reducido (unos 240 millones de parámetros en pesos completos, repo de 0,5 GB y descarga de pesos de 289 MB en SafeTensors) lo sitúa en la franja de modelos ligeros aptos para ejecución en portátil.

La relevancia actual reside en la combinación de licencia Apache 2.0, soporte de marcas de tiempo por palabra y un formato de pesos empaquetado en cuatro bits que reduce el peso en disco y memoria. La versión 0.5.2 añade una demo y un pipeline de Transformers respecto a la 0.5, manteniendo sin cambios los pesos y la política de decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (derivada de Cohere Transcribe 2.0 Nano; capas empaquetadas en cuatro bits con código personalizado) |
| Parametros totales | 240.515.447 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; se recomienda usar clips de menos de 35 segundos y segmentar grabaciones largas |
| Tipos de cuantizacion | 4 bits empaquetado (pesos SafeTensors personalizados); export compacto equivalente; ejecución en BF16 en GPU CUDA o FP32 en CPU |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (289,19 MB por defecto) y export compacto (219,94 MB); ambos con 1.270 tensores idénticos en nombres, formas, tipos y bytes |

## Arquitectura y entrenamiento

Skim 0.5.2 es una cuantización del modelo CohereLabs/cohere-transcribe-2.0-nano, no un entrenamiento propio. La model card indica explícitamente que los pesos y la política de decodificación no cambian respecto a la versión 0.5, y que la relación con el modelo base es de cuantización. La arquitectura subyacente es la de Cohere Transcribe 2.0 Nano, un modelo de reconocimiento del habla con encoder y decoder; sobre ella, milk-labs aplica un empaquetado de pesos en cuatro bits que exige código personalizado (`modeling_skim.py`) para desempaquetar las capas en tiempo de carga.

En ejecución, el modelo opera con operaciones densas: el empaquetado afecta al almacenamiento de pesos, no al tipo de cómputo. El dispositivo se selecciona automáticamente, prefiriendo una GPU CUDA con soporte nativo de BF16 y recurriendo a FP32 en CPU en caso contrario. La decodificación admite dos estilos (verbatim por defecto y `clean`, que reduce muletillas y repeticiones) y la alineación de palabras se puede desactivar para obtener solo texto. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Transcripción de voz a texto en inglés a partir de archivos WAV o FLAC, bytes codificados, arrays NumPy mono float a 16 kHz o diccionarios con `array` y `sampling_rate`.
- Marcas de tiempo a nivel de palabra en segundos (inicio y fin de cada palabra), activables o desactivables.
- Procesamiento por lotes secuencial de varios archivos en una sola llamada al pipeline.
- Ejecución offline tras la primera carga, con `local_files_only=True` o `--offline`, y caché configurable.
- Modo de bajo consumo de memoria (`low_memory` / `--low-memory`) que desempaqueta las proyecciones del encoder bajo demanda.
- Salida estructurada en JSON con ruta, modelo, texto, palabras, `mean_logprob` y política de decodificación.
- Dos estilos de transcripción: verbatim (por defecto) y `clean`.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada más allá del propio ASR ni razonamiento multi-paso; es un modelo especializado en una única tarea.

## Casos de uso

- Subtitulado automático de vídeo: el modelo devuelve inicio y fin de cada palabra en segundos, lo que permite generar archivos de subtítulos con sincronización fina sin post-procesar el texto a mano.
- Indexación y búsqueda de audio: transcribir archivos de reuniones o pódcast en local y almacenar el JSON con marcas de tiempo para localizar frases concretas dentro de la grabación.
- Notas de voz en aplicaciones de escritorio: al ejecutarse en CPU con un peso de 289 MB, puede integrarse en herramientas de escritorio que transcriben dictados sin enviar audio a la nube.
- Procesamiento por lotes en servidores sin GPU: el pipeline acepta listas de grabaciones y las transcribe secuencialmente, adecuado para colas de trabajo nocturnas en máquinas solo CPU.
- Transcripción de reuniones segmentada: al recomendar clips de menos de 35 segundos, se puede segmentar una reunión larga y sumar el inicio del segmento a cada marca de tiempo para reconstruir la transcripción completa.
- Prototipado e investigación en ASR: al ser una cuantización de cuatro bits con licencia Apache 2.0 y pesos verificables por SHA-256, sirve como base reproducible para experimentos de alineación temporal o de decodificación.
- Cumplimiento y privacidad: el modo offline y la ejecución local permiten transcribir grabaciones sensibles sin que el audio salga del equipo, usando un kernel local en Jupyter o Colab.

## Benchmarks y rendimiento

La model card menciona una sección de resultados de benchmark ("Benchmark results" y "Decoding and evaluation"), pero en la información proporcionada no se incluyen las cifras. Por tanto:

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM: la model card indica que hay que presupuestar varios GB de RAM o VRAM; el peso descargado es de 289,19 MB (SafeTensors) o 219,94 MB (compacto), más unos 3,5 MB de archivos del procesador y el espacio adicional de PyTorch.
- GPU: se selecciona automáticamente una GPU CUDA con soporte nativo de BF16 cuando está disponible; en caso contrario, se ejecuta en FP32 sobre CPU.
- GPU de consumo: el tamaño del modelo permite ejecución en GPU de consumo, aunque la información disponible no especifica modelos concretos ni cifras de VRAM medidas.
- Despliegue: paquete `milk_asr` con CLI (`milk-asr`) y API Python (`Skim.from_pretrained()`), pipeline de Transformers con `trust_remote_code=True` y revisión fijada (`v0.5.2`), notebook de demostración en Jupyter o Colab, y wheel `milk_asr-0.5.2-py3-none-any.whl`.
- Instalación en Linux solo CPU: requiere instalar previamente las wheels de CPU de PyTorch antes de las dependencias del paquete o del pipeline.
- Latencia y throughput: no disponibles en la información proporcionada; el modo `low_memory` reduce memoria residente y típicamente aumenta la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skim 0.5.2 (este modelo) | 240,5 M (pesos completos) | clips recomendados < 35 s; marcas por palabra | inglés | Apache 2.0 | Hugging Face, wheel y pipeline |
| CohereLabs/cohere-transcribe-2.0-nano (modelo base) | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face |
| Otras alternativas ASR ligeras | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe declarado.
- Recomendado para clips de menos de 35 segundos; las grabaciones largas deben segmentarse y sumar manualmente el desplazamiento a cada marca de tiempo.
- El audio se promedia a mono y se remuestrea a 16 kHz, lo que puede degradar la calidad en grabaciones con múltiples canales o ruido.
- Riesgo de alucinación y de repeticiones en pasajes con ruido o silencios; el modo `clean` mitiga muletillas y repeticiones, pero altera el texto verbatim.
- Los pesos empaquetados en cuatro bits requieren código personalizado (`modeling_skim.py`) y `trust_remote_code=True`, lo que implica ejecutar Python del repositorio; se recomienda revisar el código o usar el wheel para evitarlo.
- El paquete descarga datos del modelo y verifica cada archivo contra hashes SHA-256 fijados; un clon completo del repositorio descarga ambos formatos de pesos.
- La licencia Apache 2.0 permite uso comercial, pero la información disponible no detalla condiciones adicionales del modelo base más allá de su identificación.
- No se han publicado cifras de benchmarks en la información disponible, por lo que no es posible validar el rendimiento frente a alternativas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
- Notebook de demostración: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/resolve/main/Try-Skim.ipynb
- Pesos SafeTensors: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/blob/main/model.safetensors
- Código del paquete: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/tree/main/milk_asr
- Dependencias del pipeline: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/resolve/v0.5.2/requirements.txt
- Wheel del paquete: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/resolve/main/releases/milk_asr-0.5.2-py3-none-any.whl
