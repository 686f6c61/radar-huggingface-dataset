# coffeecatai/cohere-transcribe-2.0-gguf

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs que transcribe audio en 14 idiomas. Esta ficha corresponde a una conversión a formato GGUF cuantizada en Q4_K_M realizada por el usuario handy-computer y redistribuida por coffeecatai, lo que permite ejecutar el modelo en hardware de consumo mediante motores compatibles con GGUF como llama.cpp.

La arquitectura, identificada como `cohere_v2`, consta de un codificador de 48 capas con dimensión 1280, procesa entradas de audio a 16 kHz con 128 bins mel y está pensada para transcripción multilingüe. El modelo original se publica bajo licencia Apache 2.0, y esta conversión mantiene la misma licencia sin reentrenamiento.

Su relevancia radica en que ofrece una alternativa ligera y desplegable localmente para transcripción multilingüe con precisión competitiva (WER de entre el 2,17 % y el 3,82 % en FLEURS según el autor de la conversión), cubriendo idiomas europeos, asiáticos y árabe en un único archivo de aproximadamente 1,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cohere_v2 (encoder de 48 capas, d=1280, 128 bins mel, entrada 16 kHz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (comprimido en zstd) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo encoder denominada `cohere_v2`, con 48 capas y dimensión oculta de 1280. La entrada de audio se procesa a 16 kHz con 128 bins mel, lo que es estándar en sistemas ASR basados en transformers. No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens de audio vistos durante el preentrenamiento ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La versión distribuida en este repositorio es una conversión directa a GGUF con cuantización Q4_K_M, sin reentrenamiento ni modificación de los pesos más allá de la cuantización. El archivo descomprimido ocupa 1.404.711.296 bytes y se distribuye comprimido con zstd junto con su hash SHA-256.

## Capacidades

- Reconocimiento automático del habla multilingüe en 14 idiomas (inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe).
- Transcripción de audio de 16 kHz con 128 bins mel.
- Inferencia en modo greedy con el idioma especificado como entrada, según los datos de evaluación publicados.
- Ejecución local mediante motores compatibles con GGUF.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio adicional: no disponible.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo puede convertir grabaciones a 16 kHz en texto en cualquiera de los 14 idiomas soportados, con un único archivo GGUF de 1,3 GB desplegable en local para evitar enviar audio a servicios en la nube.
- Subtitulado automático de contenido audiovisual: al soportar inglés, español, francés, alemán, italiano y otros idiomas, permite generar subtítulos en pipelines de postproducción ejecutados en estaciones de trabajo con GPU de consumo.
- Asistentes de voz en aplicaciones de escritorio: la cuantización Q4_K_M reduce los requisitos de memoria, lo que facilita integrar el modelo en aplicaciones de escritorio que transcriben dictado o comandos de voz sin conexión.
- Análisis de llamadas de atención al cliente: la transcripción multilingüe permite procesar grabaciones de centros de contacto en distintos idiomas con un mismo modelo y almacenar el texto resultante para su posterior análisis.
- Generación de actas y notas en entornos sanitarios o legales: la transcripción local de audio sensible evita la exposición de datos a terceros, algo relevante en contextos con requisitos de privacidad.
- Investigación en ASR multilingüe: el formato GGUF y la cuantización Q4_K_M permiten reproducir experimentos de transcripción en hardware modesto, comparando el impacto de la cuantización frente al modelo original de Cohere Labs.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión (FLEURS test, 150 clips por idioma, decodificación greedy, idioma especificado):

| Benchmark | Idioma | WER |
|---|---|---|
| FLEURS test | en_us | 3,82 % |
| FLEURS test | de_de | 2,94 % |
| FLEURS test | fr_fr | 2,83 % |
| FLEURS test | es_419 | 2,17 % |

No se han publicado resultados de benchmarks para el resto de los idiomas soportados ni comparativas directas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 1,3 GB, por lo que la inferencia cabe en GPUs con 2-4 GB de VRAM disponibles, dependiendo del motor y del tamaño del búfer de audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, dado el tamaño del archivo cuantizado.
- Opciones de despliegue: motores compatibles con GGUF (llama.cpp y derivados); no se confirman otros motores en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el modelo original está publicado por Cohere Labs en `CohereLabs/cohere-transcribe-2.0` bajo Apache 2.0, y esta conversión GGUF Q4_K_M procede de `handy-computer/cohere-transcribe-2.0-gguf`. No se han encontrado comparativas con Whisper u otros sistemas ASR en la información disponible.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; los modelos ASR pueden generar texto plausible en segmentos con ruido o silencio.
- La evaluación publicada cubre solo cuatro variantes de idioma (en_us, de_de, fr_fr, es_419) con 150 clips cada una; el rendimiento en el resto de los 14 idiomas no está verificado en esta ficha.
- La cuantización Q4_K_M puede degradar ligeramente la precisión respecto al modelo original en fp16/bf16; no se han publicado comparativas de WER entre ambas versiones.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor de la conversión declara el modelo "AS IS" sin garantías de ningún tipo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se especifican requisitos de formato de audio más allá de la entrada a 16 kHz con 128 bins mel.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/coffeecatai/cohere-transcribe-2.0-gguf
- Modelo original de Cohere Labs: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversión GGUF original de handy-computer: https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf
