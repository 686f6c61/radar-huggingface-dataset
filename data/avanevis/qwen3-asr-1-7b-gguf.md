# avanevis/qwen3-asr-1.7b-gguf

## Resumen

`avanevis/qwen3-asr-1.7b-gguf` es una copia sin modificaciones del modelo de reconocimiento automático del habla (ASR) Qwen3-ASR 1.7B en formato GGUF con cuantización Q4_K, publicada por AvaNevis. El modelo original pertenece al Qwen Team de Alibaba Cloud y está disponible en Hugging Face como `Qwen/Qwen3-ASR-1.7B`. La conversión a GGUF procede de `cstr/qwen3-asr-1.7b-GGUF`, realizada para el proyecto CrispASR.

El modelo resuelve transcripción de voz a texto multilingüe de alta precisión en 52 idiomas y dialectos, incluido persa/farsi, y está pensado para ejecutarse en Windows, macOS y Linux mediante la librería ggml. Su relevancia radica en que permite desplegar un ASR multilingüe de ~1,7B de parámetros en hardware de consumo gracias a la cuantización Q4_K, con un único archivo GGUF de 1,6 GB.

Esta ficha describe la copia alojada por AvaNevis, que no introduce cambios respecto al original: todos los archivos son idénticos byte a byte al repositorio de origen. El modelo base tiene 2.349.243.536 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3-ASR-1.7B; no se detalla en la información proporcionada) |
| Parametros totales | 2.349.243.536 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (única cuantización publicada en este repo) |
| Idiomas soportados | 52 idiomas y dialectos: ar, cs, da, de, el, en, es, fa, fi, fil, fr, hi, hu, id, it, ja, ko, mk, ms, nl, pl, pt, ro, ru, sv, th, tr, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería ggml) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base Qwen3-ASR 1.7B (tipo de transformer, mecanismos de atención, datos de entrenamiento, número de tokens, uso de RLHF/DPO u otras innovaciones técnicas). Se trata de un modelo de la familia Qwen3 orientado a reconocimiento automático del habla, con pipeline `automatic-speech-recognition` y salida de transcripción de voz a texto.

El artefacto publicado por AvaNevis es una cuantización Q4_K del modelo base, convertida a GGUF por el proyecto CrispASR. No se han aplicado modificaciones ni reentrenamiento: la copia es byte a byte idéntica al repositorio `cstr/qwen3-asr-1.7b-GGUF` en el commit `4ce923c5130a538937b4e692d97f80e92414aea7`. No hay información disponible sobre el proceso de cuantización (calibración, pérdida de precisión) ni sobre el dataset de entrenamiento del modelo original.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) multilingüe en 52 idiomas y dialectos.
- Soporte de persa/farsi, destacado explícitamente en la model card.
- Cobertura de idiomas europeos, asiáticos y de Oriente Medio (árabe, chino, cantonés, hindi, japonés, coreano, turco, vietnamita, etc.).
- Ejecución local en Windows, macOS y Linux mediante la librería ggml.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada más allá del ASR, ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo puede convertir audio a texto sin enviar datos a servicios en la nube, gracias a su formato GGUF ejecutable con ggml en equipos de escritorio.
- Subtitulado multilingüe de vídeo: con cobertura de 52 idiomas y dialectos, es adecuado para generar subtítulos en contenidos con mezcla de idiomas o en mercados como persa, árabe o cantonés.
- Dictado por voz en aplicaciones de escritorio: integrable en herramientas de productividad en Windows, macOS y Linux mediante el runtime ggml, con un archivo de 1,6 GB.
- Atención al cliente con transcripción de llamadas: permite procesar grabaciones de soporte en varios idiomas para análisis de calidad y generación de informes.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos audiovisuales, ejecutándose en hardware de consumo.
- Archivado y búsqueda de audio: transcripción por lotes de archivos de audio históricos para indexación y búsqueda textual posterior.
- Investigación en ASR multilingüe: base cuantizada para experimentar con reconocimiento de voz en idiomas de bajos recursos como filipino, macedonio o cantonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K ocupa 1,6 GB (1.607.208.832 bytes), por lo que la inferencia cabe en GPUs con 2-4 GB de VRAM, además de la memoria para el audio de entrada y buffers del runtime.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente.
- Cabe en GPU consumer: sí, dado el tamaño del archivo cuantizado.
- Opciones de despliegue: librería ggml; el modelo está asociado al proyecto CrispASR. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Esta copia es un espejo de terceros (AvaNevis) y no cuenta con el respaldo de los autores originales, que no endorsan a AvaNevis; para nuevas versiones o soporte debe acudirse al repositorio original `Qwen/Qwen3-ASR-1.7B`.
- Solo se publica la cuantización Q4_K; no hay versiones de mayor precisión (por ejemplo, Q8_0 o F16) en este repositorio, lo que puede implicar pérdida de precisión frente al modelo original.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones específicas de contexto o idioma en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución a los autores originales.
- Al ser una cuantización, la precisión en idiomas de bajos recursos o audio ruidoso puede degradarse respecto al modelo base; no hay datos publicados que lo confirmen.
- El modelo no incorpora capacidades de razonamiento, tool calling ni agentes; su uso está limitado a transcripción de voz a texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/avanevis/qwen3-asr-1.7b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Conversión GGUF original: https://huggingface.co/cstr/qwen3-asr-1.7b-GGUF
- Commit de origen: https://huggingface.co/cstr/qwen3-asr-1.7b-GGUF/tree/4ce923c5130a538937b4e692d97f80e92414aea7
- Proyecto CrispASR: https://github.com/CrispStrobe/CrispASR
- Sitio de AvaNevis: https://avanevis.com
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
