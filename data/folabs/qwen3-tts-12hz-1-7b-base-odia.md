# folabs/Qwen3-TTS-12Hz-1.7B-Base-Odia

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-Odia es un modelo de síntesis de voz (text-to-speech) desarrollado por folabs, consistente en un ajuste fino del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base para añadir el idioma odia (oriya, código `or`). El modelo conserva los diez idiomas originales del base y añade el odia como nueva entrada en el mapa de idiomas, denominada `odia`, en la fila 2158 del control de codec.

La relevancia de esta versión (v3) radica en que el odia es un idioma de bajos recursos con escasa cobertura en sistemas TTS comerciales, y este modelo lo habilita mediante ajuste fino supervisado con evaluación cuantitativa. La tercera versión mejora la fluidez de la segunda: reduce los sonidos alargados de 2,9 a 0,8 por minuto, el tiempo de habla de 1,32x a 1,19x respecto a hablantes nativos, y el error de carácter del 16,6% al 13,8%, manteniendo el rendimiento en inglés e hindi sin empeorar.

El modelo requiere tres condiciones de uso específicas: escribir el odia en alfabeto devanagari (proporcionando el script `odia_text.py`), solicitar explícitamente el idioma `odia`, y desactivar la entrada de texto en streaming (`non_streaming_mode=True`), ya que el odia necesita más tokens de texto por segundo de habla de los que soporta el modo streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz basado en codec a 12 Hz; arquitectura interna no detallada) |
| Parametros totales | 1.928.677.440 (~1,93 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con pesos en safetensors de precisión completa; se usa `bfloat16` en inferencia) |
| Idiomas soportados | or (odia), hi (hindi), en (inglés); el modelo base soporta además otros diez idiomas no listados aquí |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) del Qwen3-TTS-12Hz-1.7B-Base, un sistema TTS basado en un codec de audio a 12 Hz. La arquitecura interna del transformer o del decodificador no se detalla en la información proporcionada. El ajuste añade el idioma odia como nueva entrada en el mapa de idiomas del modelo base, en la fila 2158 del control de codec, manteniendo los idiomas originales con sus nombres y filas.

El entrenamiento de la tercera versión se basó en autoentrenamiento sobre la propia salida del modelo: la segunda versión leyó cada frase de entrenamiento de FLEURS Odia seis veces, con voces de hablantes de entrenamiento de FLEURS Odia (embedding de hablante o, en una cuarta parte, un clip de referencia). Cada toma fue evaluada por un reconocedor de voz (Omnilingual ASR CTC 1B), un clasificador de idioma y un medidor de sonidos alargados y tiempo de habla. Se generaron 581 pares de preferencia (máximo dos por frase), donde se prefería la toma fluida (sin sonidos alargados, al menos un 8% más rápida, reconocida como odia y con un error de carácter no superior en más de 3 puntos al mejor de la frase) sobre una más lenta. Los datasets empleados en el ajuste incluyen `ai4bharat/indicvoices_r`, `mythicinfinity/libritts_r` y `google/fleurs`. No se menciona el uso de RLHF o DPO explícitamente.

## Capacidades

- Síntesis de voz (text-to-speech) en odia, hindi e inglés, con la arquitectura de Qwen3-TTS-12Hz-1.7B-Base.
- Clonación de voz: permite generar habla en la voz de un hablante de referencia mediante `generate_voice_clone` con un clip de audio de unos segundos y su transcripción.
- Control de idioma explícito mediante el parámetro `language="odia"`.
- Generación de audio en streaming (la salida de audio en streaming no se ve afectada por la restricción de entrada de texto).
- Evaluación de calidad mediante clasificador de idioma y ASR; el modelo mantiene la inteligibilidad en inglés e hindi.
- No se informa de soporte de tool calling, agentes, visión ni otras capacidades multimodales en la información disponible.

## Casos de uso

- Atención al cliente en odia: el modelo puede generar avisos y respuestas habladas en odia para usuarios de ese idioma, un mercado sin cobertura habitual en TTS comerciales, con la ventaja de que el ajuste fue evaluado específicamente con voz femenina y masculina.
- Accesibilidad y lectura en voz alta: conversión de textos en odia (noticias, documentos, libros) a audio para personas con discapacidad visual o para consumo en movilidad, previa transliteración con `odia_text.py`.
- Preservación y promoción de lenguas minoritarias: generación de contenido audiovisual en odia (anuncios, podcasts, material educativo) a partir de texto escrito, manteniendo la inteligibilidad medida (96,7% de reconocimiento como odia por clasificador de idioma).
- Asistentes de voz multilingües para India: integración en asistentes que ya usan el modelo base en hindi e inglés, añadiendo odia sin degradar el rendimiento en las otras lenguas (error de carácter en inglés 0,8%, en hindi 2,0%).
- Clonación de voz para locutores: reproducción de la voz de un locutor concreto (por ejemplo, un presentador de noticias) en odia, utilizando un clip de referencia de unos segundos.
- Sistemas de megafonía y anuncios automáticos: generación de avisos públicos en odia para transporte, aeropuertos o instituciones, donde el modelo produce habla inteligible aunque con un error de palabra del 54,7% frente a grabaciones humanas.
- Evaluación y benchmarking de TTS en lenguas indic: el modelo sirve como referencia reproducible para investigar síntesis en odia, dado que se publican métricas detalladas (error de carácter, error de palabra, sonidos alargados, tiempo de habla).

## Benchmarks y rendimiento

Evaluación en odia (100 frases de test de FLEURS Odia, tres voces, 300 clips por fila; segunda y tercera versión medidas en la misma ejecución):

| Habla | Sonidos alargados por minuto | Tiempo de habla | Pausas breves por minuto | Error de carácter | Error de palabra | Reconocida como odia | Nunca se detuvo |
|---|---|---|---|---|---|---|---|
| Grabaciones de personas | 0,1 | 1,00x | 129 | 6,0% | 23,7% | 91,0% | no disponible |
| Grabaciones de personas, a través del codec del modelo | 0,4 | 1,06x | 128 | 10,7% | 33,1% | 82,0% | no disponible |
| Segunda versión (v2), `odia` | 2,9 | 1,32x | 53 | 16,6% | 65,6% | 98,7% | 0,0% |
| Tercera versión (v3), `odia` | 0,8 | 1,19x | 69 | 13,8% | 54,7% | 96,7% | 0,0% |

Evaluación en inglés e hindi (100 frases de test de FLEURS por idioma, 3 repeticiones, 600 clips por fila):

| Medida | Segunda versión | Tercera versión |
|---|---|---|
| Inglés reconocido como inglés (`english`) | 99,0% | 98,7% |
| Error de carácter en inglés (`english`) | 0,9% | 0,8% |
| Hindi reconocido como hindi (sin idioma indicado) | 99,5% | 99,8% |
| Error de carácter en hindi | 1,9% | 2,0% |

Notas del autor: los cambios en sonidos alargados, tiempo de habla, pausas breves, error de carácter y error de palabra son mayores que lo explicable por azar. El cambio en "reconocida como odia" (98,7% a 96,7%) no se distingue del azar. El codec establece un techo: las propias grabaciones humanas codificadas y decodificadas por el codec ya puntúan un 10,7% de error de carácter bajo el juez. Ningún clip en inglés ni hindi falló en detenerse.

## Requisitos de hardware

- VRAM estimada: 1.928.677.440 parámetros. En `bfloat16` (configuración usada en el ejemplo del autor) los pesos ocupan unos 3,9 GB; con overhead de inferencia conviene prever entre 5 y 8 GB de VRAM.
- GPU recomendadas: el script de ejemplo usa `device_map="cuda:0"` con `dtype=torch.bfloat16`; cabe holgadamente en GPUs consumer como RTX 4090, RTX 4080, RTX 3090 o RTX 3070 (8 GB o más). GPUs de centro de datos (A100, H100, L40, H20) sobran.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 8 GB de VRAM en bfloat16.
- Opciones de despliegue: librería `qwen-tts` (probada con la versión 0.1.1); el autor menciona `superrabbit_language.json` para sistemas de serving. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se proporcionan cifras. Como referencia del cálculo, el tamaño del repo es de 12,3 GB, coherente con pesos en bfloat16 junto con archivos auxiliares. La inferencia debe hacerse con la entrada de texto en modo no streaming (`non_streaming_mode=True`) para el idioma odia; el streaming de audio de salida sigue disponible.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de TTS en odia en la información proporcionada. La comparativa más directa es contra la versión anterior del mismo ajuste y el modelo base:

| Modelo | Parametros | Idiomas | Licencia | Error de carácter en odia | Error de palabra en odia | Reconocida como odia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| folabs/Qwen3-TTS-12Hz-1.7B-Base-Odia (v3) | ~1,93B | or, hi, en (+ diez del base) | Apache 2.0 | 13,8% | 54,7% | 96,7% | Hugging Face, tags `v1`/`v2`/`v3` |
| folabs/Qwen3-TTS-12Hz-1.7B-Base-Odia (v2, tag `v2`) | ~1,93B | or, hi, en | Apache 2.0 | 16,6% | 65,6% | 98,7% | Hugging Face, tag `v2` |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | ~1,93B | diez idiomas del base (sólo odia no soportado; en odia no es inteligible) | no disponible en la información | no aplica | no aplica | no aplica | Hugging Face |

El modelo base, según el autor, al recibir odia en su script original habla de forma no inteligible; se requiere la transliteración a devanagari y el ajuste fino para obtener odia utilizable.

## Limitaciones y advertencias

- El odia debe escribirse en alfabeto devanagari, letra a letra, con `odia_text.py` (solo librería estándar). Si se pasa en script odia, la salida es como la del modelo base y no es inteligible.
- Obligatorio indicar `language="odia"`; en caso contrario el modelo lee el devanagari como hindi.
- Obligatorio `non_streaming_mode=True` para la entrada de texto en odia; el streaming de texto no lleva suficientes tokens por segundo de habla para este idioma. El streaming del audio de salida no se ve afectado.
- El error de palabra en odia (54,7%) sigue siendo considerablemente superior al de grabaciones humanas (23,7%); el modelo es inteligible pero no de calidad de locución humana.
- Techo del codec: las grabaciones humanas a través del codec del modelo ya dan un 10,7% de error de carácter, lo que limita la medición de calidad real para un oyente nativo.
- El reconocimiento como odia empeoró de 98,7% a 96,7% respecto a la versión anterior, cambio no distinguible del azar estadísticamente.
- Los cambios se validaron frente a la versión anterior en inglés e hindi con intervalos de confianza del 95% acotados (1 punto de error de carácter y 5 puntos de "reconocida como el idioma"); no se detalla el rendimiento en el resto de los diez idiomas del base.
- Licencia Apache 2.0: permite uso comercial y modificación, con las obligaciones estándar de atribución y aviso; el modelo base Qwen es de Qwen y debe verificarse su licencia y términos de uso aplicables.
- No se informa de sesgos específicos del ajuste; el reconocimiento de hablantes se basa en FLEURS Odia (voces de entrenamiento) y el rendimiento puede degradarse fuera de ese dominio (ruido, acentos, habla espontánea).
- Requiere la librería `qwen-tts` 0.1.1 (versión probada); no se documenta compatibilidad con otras versiones ni con otros runtimes.
- No hay datos públicos de latencia, throughput ni consumo de VRAM medidos; las estimaciones de hardware son deducidas del tamaño de parámetros.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/folabs/Qwen3-TTS-12Hz-1.7B-Base-Odia)
- [Modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base)
- [Dataset ai4bharat/indicvoices_r](https://huggingface.co/datasets/ai4bharat/indicvoices_r)
- [Dataset mythicinfinity/libritts_r](https://huggingface.co/datasets/mythicinfinity/libritts_r)
- [Dataset google/fleurs](https://huggingface.co/datasets/google/fleurs)
- Scripts y archivos incluidos en el repositorio: `odia_text.py` (transliteración odia a devanagari), `superrabbit_language.json` (configuración de idioma para serving), `generation_config.json` (ajustes de muestreo).
