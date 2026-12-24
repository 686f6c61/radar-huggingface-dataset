# local-factories/voice-helpers

## Resumen

`local-factories/voice-helpers` es un repositorio espejo de descarga que reúne copias sin modificar de tres modelos de audio y voz publicados por terceros: `facebook/w2v-bert-2.0` (codificador de representaciones de voz de Meta), `funasr/campplus` (modelo de reconocimiento de hablante de CAM++ / 3D-Speaker de Alibaba) y `nvidia/bigvgan_v2_22khz_80band_256x` (vocoder neuronal de NVIDIA). El autor, `local-factories`, no ha reentrenado, convertido ni editado ninguno de los ficheros: cada archivo es idéntico bit a bit al original (mismo SHA-256).

El propósito del repositorio es servir de espejo de descarga, no de paquete de inferencia unificado. No existe un pipeline declarado, no hay idiomas declarados y cada carpeta se rige por su propia licencia (por eso la licencia global figura como `other` / `per-folder`). El tamaño total del repositorio es de 3,3 GB.

Su relevancia es logística: permite obtener en una sola descarga los tres componentes habituales de una cadena de voz (representaciones de voz, verificación de hablante y síntesis de audio a 22 kHz) cuando no se quiere depender de tres repositorios separados, siempre que se respeten las licencias de cada fabricante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: repositorio espejo con tres modelos independientes (codificador W2V-BERT 2.0, modelo de hablante CAM++, vocoder BigVGAN v2) |
| Parametros totales | No disponible (no declarado; el repo ocupa 3,3 GB en safetensors y otros formatos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica a modelos de audio) |
| Tipos de cuantizacion | No disponible (se distribuyen los pesos originales sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | per-folder: MIT (`w2v-bert-2.0/`, `bigvgan_v2_22khz_80band_256x/`) y Apache-2.0 (`campplus/`) |
| Formato de pesos | safetensors (según los tags del repositorio) |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio ni una arquitectura única. Agrupa tres artefactos con arquitecturas distintas:

- `w2v-bert-2.0/`: codificador de voz de Meta basado en la combinación de Wav2Vec 2.0 y BERT (extracción de representaciones auto-supervisada sobre audio de voz). Se distribuye sin modificar respecto a la revisión `da985ba0` de `facebook/w2v-bert-2.0`.
- `campplus/`: modelo de verificación e identificación de hablante CAM++ (CAM++) del proyecto 3D-Speaker / FunASR de Alibaba, distribuido sin modificar respecto a la revisión `e4b6ede7` de `funasr/campplus`, con su `MODEL_LICENSE` y `NOTICE` originales.
- `bigvgan_v2_22khz_80band_256x/`: vocoder neuronal BigVGAN v2 de NVIDIA para síntesis de audio a 22 kHz con 80 bandas y factor de sobremuestreo 256x, sin modificar respecto a la revisión `633ff708` de `nvidia/bigvgan_v2_22khz_80band_256x`.

No hay datos de entrenamiento, número de tokens, composición de dataset ni técnicas de alineación (RLHF/DPO) en la información disponible, dado que el autor del repositorio no entrenó ninguno de los modelos.

## Capacidades

- Extracción de representaciones de voz con W2V-BERT 2.0 (entrada de audio, salida de características latentes).
- Verificación e identificación de hablante con CAM++ (embeddings de hablante).
- Síntesis de audio a 22 kHz mediante el vocoder BigVGAN v2 (conversión de espectrograma a forma de onda).
- Uso combinado potencial en cadenas de voz: representaciones → reconocimiento/verificación → síntesis.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales texto-vision.
- No es un modelo de lenguaje: no genera texto ni responde instrucciones.

## Casos de uso

- Verificación biométrica de hablante en aplicaciones de acceso o antifraude: usar `campplus/` para obtener embeddings de hablante y comparar similitud coseno entre muestras. Adecuado por ser el modelo de referencia de 3D-Speaker/FunASR.
- Reconocimiento y diarización de hablantes en pipelines de transcripción: combinar `w2v-bert-2.0/` como extractor de características con `campplus/` para segmentar quién habla en cada tramo.
- Generación de voz sintética a 22 kHz: usar `bigvgan_v2_22khz_80band_256x/` como etapa final de un pipeline TTS que produzca espectrogramas mel.
- Espejo interno de descarga en entornos con acceso restringido a Hugging Face: el repositorio permite obtener los tres modelos en una sola descarga de 3,3 GB, verificando SHA-256 contra los originales.
- Reproducibilidad de experimentos: fijar las revisiones `da985ba0`, `e4b6ede7` y `633ff708` desde este espejo para garantizar pesos idénticos a los publicados por los fabricantes.
- Evaluación comparativa de componentes de voz en investigación: disponer de codificador, modelo de hablante y vocoder en un mismo snapshot facilita la reproducibilidad de benchmarks internos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del componente. El repositorio completo ocupa 3,3 GB en disco, por lo que la inferencia de cada componente por separado requiere menos memoria que ese total.
- GPU recomendadas: no especificadas por el autor; los modelos originales (W2V-BERT 2.0, CAM++, BigVGAN v2) se ejecutan típicamente en GPU CUDA, pero no hay datos en la información proporcionada.
- Encaje en GPU de consumo: no disponible (no se declara).
- Opciones de despliegue: no se declara ninguna (ni vLLM, ni llama.cpp, ni Ollama, ni TGI). El repositorio es un espejo de pesos, no un paquete con código de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| `local-factories/voice-helpers` (este repo) | Espejo de 3 modelos de voz | per-folder (MIT y Apache-2.0) | Hugging Face, 3,3 GB | Copias idénticas de los originales, sin pipeline declarado |
| `facebook/w2v-bert-2.0` | Codificador de voz | MIT | Hugging Face | Original del codificador incluido en este espejo |
| `funasr/campplus` | Modelo de hablante | Apache-2.0 | Hugging Face | Original del modelo CAM++ incluido en este espejo |
| `nvidia/bigvgan_v2_22khz_80band_256x` | Vocoder | MIT | Hugging Face | Original del vocoder incluido en este espejo |

No hay modelos alternativos de terceros comparados en la información disponible.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por su autor: no hay garantías técnicas propias, solo las de los fabricantes originales.
- La licencia es por carpeta (`per-folder`): MIT para `w2v-bert-2.0/` y `bigvgan_v2_22khz_80band_256x/`, Apache-2.0 para `campplus/`. Cualquier uso comercial debe verificar la licencia de cada carpeta y el `LICENSES.md` del repositorio.
- No hay página de modelo con pipeline de inferencia, ejemplos de uso ni código asociado en la información disponible.
- Los idiomas soportados no están declarados; el comportamiento multilingüe de cada componente debe consultarse en los repositorios originales.
- El espejo no está afiliado ni respaldado por Meta, Alibaba o NVIDIA; los ficheros se suministran "AS IS", sin garantía.
- El tamaño del repositorio (3,3 GB) puede ser excesivo si solo se necesita uno de los tres componentes; conviene descargar solo la carpeta relevante.
- Posible riesgo de obsolescencia: si los fabricantes publican nuevas revisiones, este espejo no se actualiza automáticamente y quedará fijado a las revisiones indicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/local-factories/voice-helpers
- Fichero de licencias del repositorio: https://huggingface.co/local-factories/voice-helpers/blob/main/LICENSES.md
- Original W2V-BERT 2.0: https://huggingface.co/facebook/w2v-bert-2.0
- Original CAM++: https://huggingface.co/funasr/campplus
- Original BigVGAN v2 22 kHz: https://huggingface.co/nvidia/bigvgan_v2_22khz_80band_256x
