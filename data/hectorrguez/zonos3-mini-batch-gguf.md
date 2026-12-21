# HectorRguez/ZONOS3-Mini-Batch-GGUF

## Resumen

ZONOS3-Mini-Batch-GGUF es un repositorio de pesos GGUF preconvertidos para el modelo de síntesis de voz (text-to-speech) Zyphra/ZONOS3-Mini, publicado por el desarrollador HectorRguez. No se trata de un modelo nuevo, sino de una cuantización y empaquetado en formato GGUF/GGML del modelo base de Zyphra, pensado para alimentar un motor de inferencia offline en C++/CUDA denominado zonos3-batch. El objetivo es eliminar la conversión en CPU durante el arranque en frío y habilitar síntesis de voz por lotes en GPU con un consumo de VRAM reducido (4,5 GB según la model card).

El modelo base cuenta con aproximadamente 886 millones de parámetros (dato de los metadatos del Hub) y soporta diez idiomas: inglés, español, francés, alemán, italiano, portugués, chino, coreano, hindi y telugu. El repositorio incluye tres ficheros GGUF: un backbone sin cuantizar en F16 y dos vocoders preempaquetados (zac-full y zac-keep2) que reducen el coste de arranque. La licencia es Apache 2.0, heredada del modelo original, mientras que el código del motor es MIT.

Es relevante ahora porque demuestra un flujo de despliegue de TTS offline en GPUs de gama media (el autor reporta 364× tiempo real en una NVIDIA L4 con ~8 s de arranque en frío), orientado a casos de uso como la generación de audiolibros a partir de EPUB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de síntesis de voz; arquitectura interna del backbone no detallada en la información proporcionada) |
| Parametros totales | 886.318.952 (~886 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (backbone y vocoder); el repositorio no detalla otros niveles de cuantización |
| Idiomas soportados | en, es, fr, de, it, pt, zh, ko, hi, te |
| Licencia | Apache 2.0 (pesos); MIT (código del motor zonos3-batch) |
| Formato de pesos | GGUF / GGML (backbone-f16.gguf, zac-full.gguf, zac-keep2.gguf) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del backbone de ZONOS3-Mini (tipo de transformer, mecanismos de atención, códec de audio o diseño del vocoder). Lo que sí se detalla es el empaquetado realizado por el autor del repositorio: el backbone se convierte a GGUF en F16 sin cuantizar a partir de los safetensors originales de Zyphra, y el vocoder se preempaqueta en dos variantes (zac-full de 2,0 GB y zac-keep2 de 354 MB, frente a los 2,2 GB y 452 MB en F32 del upstream) mediante la herramienta zonos3-prepack. Este preempaquetado evita la conversión en CPU en el arranque en frío del motor.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas internas del modelo (decodificación especulativa, atención lineal, etc.). La innovación destacable del repositorio es de infraestructura: un motor C++/CUDA de inferencia por lotes con arranque en frío de ~8 s y 364× tiempo real en una L4.

## Capacidades

- Síntesis de voz (text-to-speech) offline en diez idiomas: inglés, español, francés, alemán, italiano, portugués, chino, coreano, hindi y telugu.
- Generación de audio por lotes en GPU mediante el motor zonos3-batch (C++/CUDA).
- Soporte de voces con nombre propio en los ejemplos de la model card (Imogen, Jett, Thaddeus, Rodrigo), lo que sugiere capacidad de selección de voz o clonación, aunque la model card no detalla el mecanismo.
- Ejecución completamente offline, sin dependencia de servicios en la nube.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión; es un modelo específico de TTS.

## Casos de uso

- Generación de audiolibros: el caso de uso declarado por el autor (audioepub.com convierte EPUB a M4B usando este motor en GPUs L4). El rendimiento de 364× tiempo real permite sintetizar un audiolibro de 16,5 horas en minutos.
- Síntesis por lotes de contenido editorial: artículos, boletines o documentación técnica convertidos a audio de forma masiva, aprovechando el procesamiento batch del motor.
- Accesibilidad: lectura en voz alta de textos para personas con discapacidad visual, con soporte multilingüe para diez idiomas.
- Locución para vídeo y pódcast: generación de narraciones con voces predefinidas (los ejemplos incluyen estilos de explicador y documental) sin coste por petición.
- Integración en pipelines de CI/CD de contenido: producción automática de versiones en audio de releases o changelogs en varios idiomas.
- Prototipado de asistentes de voz offline: al ejecutarse sin conexión y con 4,5 GB de VRAM, es viable en entornos con requisitos de privacidad o sin acceso a internet.
- Localización de contenido: síntesis en español, francés, alemán, italiano, portugués, chino, coreano, hindi y telugu a partir de un único motor.

## Benchmarks y rendimiento

La model card incluye una gráfica de benchmarks en GPU (tiempo de síntesis de un audiolibro de 16,5 horas en una NVIDIA L4) y reporta las siguientes cifras de rendimiento del motor:

| Metrica | Valor |
|---|---|
| Throughput en NVIDIA L4 | 364× tiempo real |
| Arranque en frío | ~8 s |
| VRAM utilizada | 4,5 GB |
| Tamano zac-full.gguf | 2,0 GB (vs. 2,2 GB F32 upstream) |
| Tamano zac-keep2.gguf | 354 MB (vs. 452 MB F32 upstream) |

No se han publicado resultados de benchmarks de calidad (MOS, WER, comparativas con otros sistemas TTS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,5 GB según la model card (con el motor zonos3-batch en una L4).
- GPU recomendadas: NVIDIA L4 es la referencia medida por el autor; al requerir CUDA, se necesita una GPU NVIDIA. No se detallan otras GPU probadas.
- Cabe en GPU de consumo: con 4,5 GB de VRAM es plausible en tarjetas consumer NVIDIA con 6 GB o más, aunque la información proporcionada no confirma pruebas en RTX 3060, 4060, 4090 u otras.
- Opciones de despliegue: imágenes Docker CUDA preconstruidas (ghcr.io/hectorrguez/zonos3-batch:{full,keep2}), wrapper de Python y el motor C++/CUDA del repositorio GitHub. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 364× tiempo real en L4 y ~8 s de arranque en frío.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada que permitan contrastar ZONOS3-Mini con otros sistemas TTS (por ejemplo, modelos de la familia Kokoro, XTTS o Piper). La información disponible solo permite comparar el empaquetado GGUF frente al formato original:

| Aspecto | ZONOS3-Mini-Batch-GGUF | Zyphra/ZONOS3-Mini (upstream) |
|---|---|---|
| Formato | GGUF/GGML preempaquetado | Safetensors |
| Vocoder | Preempaquetado (2,0 GB / 354 MB) | F32 (2,2 GB / 452 MB) |
| Arranque en frío | ~8 s (sin conversión CPU) | Requiere conversión en CPU |
| Licencia | Apache 2.0 | Apache 2.0 |

Comparativa con otros modelos TTS: no disponible.

## Limitaciones y advertencias

- La información disponible no documenta sesgos conocidos del modelo base ni del empaquetado.
- Riesgo de alucinación o artefactos de audio: no se han publicado métricas de calidad (MOS, inteligibilidad) en la información proporcionada; conviene evaluar muestras antes de producción.
- La model card no detalla limitaciones de longitud de texto ni de contexto; el comportamiento con entradas muy largas no está documentado.
- Aunque se listan diez idiomas, no hay datos sobre la calidad relativa entre ellos; los ejemplos publicados solo cubren inglés y español.
- Restricciones de licencia: pesos bajo Apache 2.0, que permite uso comercial con atribución y avisos; el código del motor es MIT. Se deben conservar los ficheros LICENSE y NOTICE.
- Requiere GPU NVIDIA con CUDA; no hay soporte documentado para CPU, Apple Silicon ni ROCm.
- El repositorio tiene 0 likes y 862 descargas en el momento de la consulta; es un proyecto reciente (creado en diciembre de 2026) y de un único autor, lo que implica menor madurez y soporte comunitario que el modelo upstream.
- Dependencia de un motor específico (zonos3-batch): los GGUF están pensados para ese runtime, no necesariamente compatibles con llama.cpp u otros motores GGUF genéricos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HectorRguez/ZONOS3-Mini-Batch-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Motor zonos3-batch (GitHub): https://github.com/HectorRguez/zonos3-batch
- Herramienta de preempaquetado: https://github.com/HectorRguez/zonos3-batch/blob/main/cpp/zonos3-prepack.cpp
- Imágenes Docker CUDA: ghcr.io/hectorrguez/zonos3-batch:{full,keep2}
- Aplicación de audiolibros: https://audioepub.com
