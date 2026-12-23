# Assistant2525/kokoro-multi-lang-v1_0-fp16

## Resumen

`kokoro-multi-lang-v1_0-fp16` es un paquete de síntesis de voz (TTS) publicado por el usuario Assistant2525 en Hugging Face. No es un modelo de lenguaje, sino el paquete `kokoro-multi-lang-v1_0` de sherpa-onnx con el archivo `model.onnx` convertido de float32 a float16, distribuido como archivo comprimido `kokoro-multi-lang-v1_0-fp16.tar.bz2`.

El modelo subyacente es Kokoro-82M v1.0 de hexgrad, un modelo TTS de 82 millones de parámetros basado en StyleTTS 2, exportado a ONNX por sherpa-onnx (k2-fsa) y posteriormente convertido a precisión float16. El paquete incluye el modelo, el banco de voces (`voices.bin`), tokens, léxicos para inglés (US y GB) y chino, y datos de eSpeak NG para fonemización multilingüe.

Es relevante para desarrolladores que necesitan desplegar TTS multilingüe en local con sherpa-onnx en entornos con recursos limitados, ya que la conversión a float16 reduce el tamaño del modelo y el consumo de memoria respecto a la versión float32 original. El repositorio ocupa aproximadamente 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (modelo TTS neuronal), exportado a ONNX |
| Parametros totales | 82 millones (Kokoro-82M v1.0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | float16 (conversion desde float32); el paquete original es float32 |
| Idiomas soportados | Ingles (US y GB) y chino, segun los lexicos incluidos; eSpeak NG aporta datos de fonemizacion adicionales |
| Licencia | multiple-licenses (Apache-2.0, MIT, GPL-3.0-or-later, CC BY 3.0 y CC BY 4.0 segun componente) |
| Formato de pesos | ONNX (`model.onnx`), empaquetado en `kokoro-multi-lang-v1_0-fp16.tar.bz2` |

## Arquitectura y entrenamiento

El modelo subyacente es Kokoro-82M v1.0 de hexgrad, cuya model card declara `base_model: yl4579/StyleTTS2-LJSpeech`. El codigo de Kokoro esta adaptado de StyleTTS 2 de Li et al. La arquitectura es, por tanto, StyleTTS 2, un modelo de sintesis de voz neuronal que combina un generador acustico con un discriminador de estilo y un modelo de duracion de fonemas. El modelo fue exportado a ONNX por sherpa-onnx (scripts `export_onnx.py` y `add_meta_data.py`) y posteriormente convertido a float16 en este repositorio.

El paquete incluye componentes auxiliares para el pipeline TTS: `voices.bin` (banco de voces de Kokoro-82M), `tokens.txt` (vocabulario del `config.json` de Kokoro-82M), lexicos para ingles US/GB generados desde misaki, lexico chino generado con el G2P chino de misaki y listas de pypinyin, ficheros FST para fechas, numeros y telefonos en chino, diccionarios de cppjieba para segmentacion china y datos de eSpeak NG para fonemizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue: ingles (US y GB) y chino, con datos de fonemizacion de eSpeak NG.
- Gestion de voces multiples mediante `voices.bin` (banco de voces de Kokoro-82M).
- Normalizacion de texto para chino: fechas, numeros y telefonos mediante ficheros FST.
- Segmentacion de texto chino mediante diccionarios de cppjieba.
- Conversion de texto a fonemas para ingles mediante lexicos generados desde misaki.
- Ejecucion en local mediante sherpa-onnx (runtime ONNX).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Sintesis de voz en local para asistentes de voz: el modelo puede generar audio a partir de texto en ingles y chino sin depender de servicios en la nube, usando el runtime ONNX de sherpa-onnx y el banco de voces incluido.
- Lectura de textos en aplicaciones de accesibilidad: integracion en lectores de pantalla o aplicaciones de lectura que convierten texto en voz en tiempo real, aprovechando el tamano reducido del modelo en float16 (0,2 GB).
- Generacion de audio para contenidos en ingles y chino: produccion de locuciones para videos, podcasts o audiolibros en entornos con recursos limitados.
- Normalizacion y lectura de fechas, numeros y telefonos en chino: los ficheros FST incluidos permiten que el pipeline convierta correctamente expresiones numericas y de fecha antes de la sintesis.
- Despliegue en dispositivos edge: la precision float16 y el formato ONNX permiten ejecutar el modelo en dispositivos con poca memoria, como Raspberry Pi o moviles, mediante sherpa-onnx.
- Pruebas de pipelines TTS multilingues: util para desarrolladores que evaluan la calidad de Kokoro-82M en ingles y chino antes de integrarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,2 GB en float16, por lo que el modelo cabe en memoria de cualquier GPU consumer moderna.
- GPU recomendadas: no disponible; al ser un modelo de 82M parametros en ONNX float16, es ejecutable en CPU y en GPU de gama baja.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria libre, aunque no se proporcionan cifras oficiales.
- Opciones de despliegue: sherpa-onnx (runtime ONNX), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kokoro-multi-lang-v1_0-fp16 (este) | 82M | no disponible (TTS) | multiple-licenses | Hugging Face (Assistant2525) |
| Kokoro-82M v1.0 (hexgrad) | 82M | no disponible (TTS) | Apache-2.0 | Hugging Face (hexgrad) |
| StyleTTS2-LJSpeech (yl4579) | no disponible | no disponible (TTS) | sin licencia declarada | Hugging Face (yl4579) |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de benchmarks ni de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia multiple: el paquete combina componentes con licencias distintas (Apache-2.0, MIT, GPL-3.0-or-later, CC BY 3.0 y CC BY 4.0). En particular, `espeak-ng-data/` esta bajo GPL-3.0-or-later, lo que puede afectar a la distribucion comercial del paquete completo.
- La licencia de StyleTTS 2 obliga a informar a los oyentes de que las muestras de voz son sintetizadas, salvo permiso del hablante de la voz clonada.
- Cinco voces de `voices.bin` tienen creditos CC BY (tres de Koniwa `tnc` bajo CC BY 3.0 y `ff_siwis` bajo CC BY 4.0), lo que exige atribucion.
- El repositorio `yl4579/StyleTTS2-LJSpeech` no declara licencia, lo que introduce incertidumbre juridica sobre ese componente.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la calidad de la sintesis depende de la fonemizacion y normalizacion de texto; errores en fechas, numeros o telefonos en chino pueden producir lecturas incorrectas.
- Idiomas limitados a ingles (US y GB) y chino segun los lexicos incluidos; no se declaran otros idiomas.
- El modelo es TTS exclusivamente: no soporta generacion de texto, razonamiento, codigo ni tool calling.
- La informacion sobre rendimiento, latencia y requisitos de hardware no esta disponible en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Assistant2525/kokoro-multi-lang-v1_0-fp16
- Licencia del paquete: https://huggingface.co/Assistant2525/kokoro-multi-lang-v1_0-fp16/blob/main/LICENSE
- Carpeta de licencias: https://huggingface.co/Assistant2525/kokoro-multi-lang-v1_0-fp16/tree/main/licenses
- Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Creditos de voces de Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md
- Codigo de Kokoro: https://github.com/hexgrad/kokoro
- StyleTTS 2 (yl4579): https://github.com/yl4579/StyleTTS2
- Licencia de StyleTTS 2: https://github.com/yl4579/StyleTTS2#license
- sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
- kokoro-onnx (taylorchu): https://github.com/taylorchu/kokoro-onnx/releases/tag/v0.2.0
- kokoro-onnx (thewh1teagle): https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files
- misaki (hexgrad): https://github.com/hexgrad/misaki
- pypinyin: https://github.com/mozillazg/python-pinyin
- cppjieba: https://github.com/yanyiwu/cppjieba
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
- Koniwa tnc: https://github.com/koniwa/koniwa
- SIWIS: https://datashare.ed.ac.uk/handle/10283/2353
