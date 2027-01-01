# iamrlufe/GigaAM-Multilingual-v2-sherpa-onnx

## Resumen

GigaAM-Multilingual-v2 en formato sherpa-onnx es un paquete de reconocimiento automático del habla (ASR) derivado del modelo `ai-sage/GigaAM-Multilingual-v2` de los autores de GigaAM (Salute Developers), publicado por el usuario `iamrlufe`. El repositorio agrupa tres variantes del mismo sistema: una versión cuantizada a 4 bits (463 MB), una copia sin cambios de la conversión a 8 bits de Gramjr (793 MB) y una copia de los pesos originales (1,6 GB). El modelo base es un transductor Neuronal (NeMo transducer) que reconoce kazajo, ruso e inglés, además de otros idiomas presentes en el modelo original.

El valor de esta publicación es que permite ejecutar el transductor de forma totalmente local, sin conexión, en dispositivos móviles y plataformas con ONNX Runtime. La versión de 4 bits se generó con `MatMulNBitsQuantizer` (bloque 64, simétrico, `accuracy_level=4`) sobre los 236 pesos MatMul del codificador del modelo original, manteniendo el resto en fp32, y con una pérdida de precisión que el autor describe como dentro del ruido estadístico según sus propias mediciones en FLEURS.

Es relevante porque demuestra que un transductor multilingüe puede caber en menos de 500 MB con un WER de entre 2,3 % y 4,8 % en lectura en voz alta, lo que abre la puerta a transcripción offline en kazajo y ruso en dispositivos sin GPU dedicada. La licencia MIT del modelo original se mantiene en todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor neuronal (NeMo transducer: encoder + decoder + joiner) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (variante `8bit/`); 4 bits en pesos MatMul del codificador, `MatMulNBits`, bloque 64, simétrico, `accuracy_level=4` (variante `4bit/`); fp32 en el resto de pesos |
| Idiomas soportados | kk (kazajo), ru (ruso), en (inglés) y otros idiomas del modelo original (no detallados) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.onnx`, `joiner.onnx`, `tokens.txt`); repo con safetensors para los pesos originales |

## Arquitectura y entrenamiento

El modelo es un transductor neuronal exportado al formato que consume sherpa-onnx (`nemo_transducer`), compuesto por tres ficheros ONNX: el codificador (`encoder.int8.onnx`), el decodificador (`decoder.onnx`) y el joiner (`joiner.onnx`). La variante de 4 bits se obtuvo partiendo del modelo original (no del 8 bits), exportando el codificador a ONNX con el script `export_v2.py` del repositorio de Gramjr en modo de idioma `auto`, y comprimiendo 236 capas MatMul a 4 bits mediante `MatMulNBitsQuantizer` (bloque 64, simétrico, `accuracy_level=4`). Los pesos restantes del codificador permanecen en fp32, y `decoder.onnx`, `joiner.onnx` y `tokens.txt` son idénticos a los de la versión de 8 bits.

No se ha realizado reentrenamiento ni ajuste fino; es una cuantización post-entrenamiento. El autor indica que una cuantización a 3 bits aumenta aproximadamente un tercio los errores y a 2 bits el modelo produce texto vacío, por lo que 4 bits se presenta como el punto de equilibrio. Los datos de entrenamiento originales (número de horas, composición, uso de técnicas como especulación o atención lineal) no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en kazajo, ruso e inglés, y otros idiomas heredados del modelo original.
- Ejecución en local sin conexión mediante sherpa-onnx y ONNX Runtime.
- Soporte para cuantización 4 bits y 8 bits con el mismo pipeline de inferencia (el fichero de 4 bits conserva el nombre `encoder.int8.onnx` para sustituir al de 8 bits sin cambiar código).
- Aceleración en ARM mediante KleidiAI cuando ONNX Runtime se compila con esa opción (relevante para iOS y dispositivos ARM).
- No se mencionan capacidades de traducción, diarización, puntuación, timestamps o detección de hablante en la información disponible.
- No es un modelo de propósito general: no realiza generación de texto, razonamiento, código, visión ni math.

## Casos de uso

- Transcripción offline en dispositivos móviles (iOS y Android): el paquete `4bit/` ocupa 463 MB y, con ONNX Runtime compilado con KleidiAI, procesa una grabación de 3 min 53 s en 15 s con 820 MB de pico de memoria en un iPhone 16 Pro Max y 4 hilos, lo que lo hace viable para dictado y notas de voz en el dispositivo.
- Notas de reuniones en ruso o kazajo en equipos sin GPU: el modelo base está entrenado para estos idiomas y el formato sherpa-onnx se integra en aplicaciones de escritorio con ONNX Runtime, sin depender de servicios en la nube.
- Subtitulado y transcripción de contenido en inglés y ruso en entornos con recursos limitados: la variante de 8 bits mantiene un WER de 4,5 % en inglés y 2,3 % en ruso en FLEURS, suficiente para transcripción de lectura en voz alta.
- Asistentes de voz locales en automoción o entornos industriales sin conectividad: se puede empaquetar el modelo de 4 bits en sistemas embebidos ARM con ONNX Runtime, priorizando bajo consumo de memoria sobre latencia absoluta.
- Transcripción de audio histórico en kazajo: el modelo cubre kk con un WER de 3,7 % en FLEURS con 4 bits, útil para digitalización de archivos de radio o entrevistas.
- Procesamiento por lotes en CPU para pipelines de datos: sherpa-onnx permite ejecutar el transductor en servidores sin GPU, y el tamaño reducido de la variante de 4 bits (463 MB) facilita desplegar múltiples instancias en memoria.
- Dictado multilingüe en aplicaciones de productividad: la combinación de ruso, inglés y kazajo permite alternar entre idiomas en la misma aplicación sin recompilar el frontend, siempre que el usuario no mezcle idiomas dentro de una misma frase (no verificado en la model card).

## Benchmarks y rendimiento

Word error rate (WER) medido sobre 261 clips de FLEURS sin dígitos en el texto (57 en kazajo, 88 en ruso, 116 en inglés):

| Variante | kk | ru | en |
|---|---|---|---|
| 8 bits | 3,8 % | 2,3 % | 4,5 % |
| 4 bits | 3,7 % | 2,5 % | 4,8 % |

Rendimiento en iPhone 16 Pro Max (grabación de 3 min 53 s, 4 hilos):

| Variante y build | Tiempo | Memoria en pico |
|---|---|---|
| 8 bits, build estándar | 17 s | 1082 MB |
| 4 bits, build estándar | 28 s | 751 MB |
| 4 bits, build con KleidiAI | 15 s | 820 MB |
| 8 bits, build con KleidiAI | 16 s | 1943 MB |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada en inferencia: 463 MB de pesos para la variante 4 bits y 793 MB para la 8 bits; el autor midió 820 MB de pico en iPhone 16 Pro Max con KleidiAI (4 bits) y 1082 MB con build estándar (8 bits); sin KleidiAI, la variante de 8 bits con KleidiAI llega a 1943 MB.
- GPU recomendadas: la información disponible no incluye datos para GPUs de escritorio ni para A100, H100 o RTX 4090; el diseño está orientado a CPU y dispositivos ARM.
- Cabe en hardware de consumo: sí, en móviles ARM y en CPUs x86 por el tamaño del fichero (463 MB en 4 bits). No se han publicado pruebas en GPU de consumo como RTX 4090.
- Opciones de despliegue: sherpa-onnx (formato `nemo_transducer`), ONNX Runtime; los ficheros son ONNX, por lo que se pueden usar en cualquier runtime compatible. En iOS se recomienda compilar ONNX Runtime 1.28.2 con KleidiAI habilitado (eliminando `--no_kleidiai` en la configuración de compilación) para aprovechar la aceleración en ARM.
- Latencia y throughput: 3 min 53 s de audio procesados en 15 s (4 bits con KleidiAI) o 16-17 s (8 bits) en iPhone 16 Pro Max con 4 hilos, lo que supone un factor de tiempo real de aproximadamente 3,9-4,4×.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| GigaAM-Multilingual-v2 (4 bits, sherpa-onnx) | no disponible | no disponible | kk, ru, en y otros | MIT | ONNX | WER FLEURS 3,7 % / 2,5 % / 4,8 % |
| GigaAM-Multilingual-v2 (8 bits, sherpa-onnx) | no disponible | no disponible | kk, ru, en y otros | MIT | ONNX | WER FLEURS 3,8 % / 2,3 % / 4,5 % |
| GigaAM-Multilingual-v2 (original) | no disponible | no disponible | kk, ru, en y otros | MIT | safetensors | referencia de la cuantización |
| Whisper-large-v3 (familias comparables) | no disponible | no disponible | multilingüe amplio | MIT | safetensors, GGUF, ONNX | no disponible en la información |

No se han publicado en la información proporcionada resultados comparativos contra otros sistemas ASR como Whisper, Vosk o wav2vec2.

## Limitaciones y advertencias

- Las mediciones de WER son sobre 261 clips de FLEURS en lectura en voz alta; el autor señala explícitamente que no se han probado habla espontánea, ruido ni mezcla de idiomas dentro de una misma frase.
- El modelo de 4 bits solo es rápido en ARM cuando ONNX Runtime se compila con KleidiAI; las builds precompiladas de iOS pueden carecer de esa opción, con lo que la variante de 4 bits resulta más lenta que la de 8 (28 s frente a 17 s en la prueba del autor).
- El fichero de 4 bits mantiene el nombre `encoder.int8.onnx` por compatibilidad, lo que puede inducir a error si se inspecciona sin leer la documentación.
- Con 3 bits el WER aumenta aproximadamente un tercio y con 2 bits el modelo produce texto vacío: no se recomienda bajar de 4 bits.
- El modelo está especializado en ASR; no ofrece razonamiento, generación de texto libre, tool calling ni otras capacidades de un LLM.
- Los idiomas del modelo original distintos de kk, ru y en no están enumerados en la model card; conviene validar antes de asumir cobertura adicional.
- No se han publicado datos sobre sesgos, robustez frente a acentos o calidad en hablantes no nativos.
- La licencia MIT permite uso comercial, pero se debe conservar el fichero `LICENSE` y los avisos de copyright.
- El repositorio no incluye datos de entrenamiento ni del proceso de ajuste del modelo original, por lo que no se puede auditar la composición del dataset.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamrlufe/GigaAM-Multilingual-v2-sherpa-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Conversión a 8 bits de Gramjr: https://huggingface.co/Gramjr/GigaAM-Multilingual-v2-sherpa-onnx
- Repositorio de los autores de GigaAM: https://github.com/salute-developers/GigaAM
