# freyavoice/miskal-en

## Resumen

Freya STT Nano (miskal-en) es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por freyavoice, diseñado para funcionar en entornos con recursos muy limitados. Con 22,0 millones de parámetros y un peso en disco de tan solo 5,9 MB, el modelo combina un codificador recurrentemente aplicado (looped encoder) con pesos ternarios y de baja precisión codificados mediante entropía, junto con un decodificador RNN-T sin estado. Existe una variante opcional, miskal-en-lm, que añade un modelo de lenguaje externo ternario de 1,9 MB para mejorar la precisión.

El modelo resuelve el problema de la transcripción de voz en dispositivos y entornos donde el consumo de memoria y el tamaño del binario son críticos: el pico de memoria residente oscila entre 14 MB y 37 MB según la duración del clip y el modo de decodificación. Su relevancia actual radica en que ofrece un WER medio del 11,34 % (10,67 % con el modelo de lenguaje) sobre siete conjuntos de prueba abiertos, con un rendimiento de 40x tiempo real en un solo hilo de CPU de escritorio, lo que lo sitúa como una alternativa ultraligera frente a modelos ASR convencionales de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador en bucle (looped encoder) con pila de bloques compartida aplicada 8 veces y retroalimentación CTC entre pasadas; decodificador RNN-T sin estado |
| Parametros totales | 22,0 M (miskal-en); el modelo de lenguaje externo de miskal-en-lm añade un Transformer ternario de 1,9 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ternarios y de baja precisión codificados con entropía en el archivo `.fry`; kernels int8 y f32 en el motor Rust |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fry` (contenedor LCT3 para los pesos; TLM2 para el modelo de lenguaje opcional) |

## Arquitectura y entrenamiento

El modelo emplea un codificador en bucle en el que una pila de bloques compartida se aplica 8 veces, con una ruta de retroalimentación CTC entre pasadas. Los pesos son ternarios y de baja precisión, codificados mediante entropía dentro del archivo `.fry`, lo que explica el reducido tamaño de 5,9 MB para 22,0 M de parámetros. El decodificador es un RNN-T sin estado. La variante miskal-en-lm incorpora un modelo de lenguaje externo basado en un Transformer ternario de 1,9 MB que se aplica durante la decodificación con un peso de 0,3 y un bonus de inserción de 1,0.

El tokenizador es SentencePiece con 1024 piezas (`spm-en-1024-v1.model`). La decodificación utilizada para obtener las puntuaciones publicadas emplea 8 bucles, haz RNN-T de 8 con fusión de prefijos ("sum"), sesgo de blank de −0,5, peso CTC de 0,5, tres desplazamientos de trama (0 / 27 / 53 ms) re-puntuados conjuntamente y normalización RMS de la entrada a −20 dB. La salida es en minúsculas, con los números escritos como palabras y sin puntuación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en inglés con salida en minúsculas, números como palabras y sin puntuación.
- Decodificación greedy o con haz RNN-T (beam 8 con fusión de prefijos) y re-puntuación CTC.
- Integración de un modelo de lenguaje externo opcional (miskal-en-lm) para reducir el WER.
- Ejecución en CPU con kernels int8 y f32 mediante el motor Rust `lct`, con un rendimiento de 40x tiempo real en un hilo y 63x en tres hilos sobre clips de 38 s.
- Uso mediante CLI (`miskal run`) y API de Python (`miskal.transcribe`).
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción en dispositivos embebidos: el modelo cabe en 14-37 MB de RAM residente según la duración del clip, lo que permite integrarlo en dispositivos con memoria muy limitada donde otros modelos ASR no caben.
- Subtitulado y transcripción de reuniones en tiempo real: con 40x tiempo real en un solo hilo de CPU, puede transcribir clips de 38 s en menos de un segundo, adecuado para aplicaciones de dictado o actas automáticas.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con NumPy como única dependencia, permite transcribir grandes volúmenes de audio en infraestructura estándar sin aceleradores.
- Aplicaciones de línea de comandos y scripts: la CLI `miskal run` y la API de Python facilitan la integración en pipelines de procesamiento de audio.
- Transcripción de audio de baja latencia en aplicaciones de accesibilidad: el reducido tamaño y el bajo consumo de memoria permiten ejecutarlo en portátiles y equipos de escritorio modestos.
- Evaluación y prototipado de sistemas ASR: al ser un modelo pequeño con licencia Apache 2.0 y puntuaciones publicadas en siete conjuntos de prueba, sirve como línea base ligera para comparar sistemas de reconocimiento de voz.

## Benchmarks y rendimiento

Puntuaciones WER / CER (%) sobre conjuntos de prueba abiertos:

| Test set | miskal-en | miskal-en-lm |
|---|---|---|
| AMI | 11,88 / 7,00 | 11,48 / 6,90 |
| Earnings-22 | 14,26 / 7,05 | 12,59 / 6,55 |
| GigaSpeech | 11,24 / 5,95 | 10,72 / 5,80 |
| SPGISpeech | 5,80 / 2,94 | 5,30 / 2,76 |
| URGENT-2024 | 20,92 / 13,50 | 20,41 / 13,51 |
| Monsoon | 10,13 / 5,13 | 9,39 / 4,96 |
| VoxPopuli | 5,18 / 2,53 | 4,82 / 2,57 |
| **Media** | **11,34 / 6,30** | **10,67 / 6,15** |

El motor Rust con kernels int8 por defecto obtiene 4,79 / 2,57 en VoxPopuli con miskal-en-lm. Las puntuaciones de miskal-en provienen del motor Rust (kernels int8); las de miskal-en-lm, del decodificador de PyTorch. La model card incluye una gráfica comparativa de WER frente a tamaño de modelo que sitúa a miskal-en y miskal-en-lm frente a asr4all y Moonshine (evaluados por los autores en los mismos siete conjuntos) y frente a otros modelos con sus puntuaciones publicadas.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo no requiere GPU. El pico de memoria residente en CPU es de 14 MB (5 s, greedy) a 37 MB (38 s, con modelo de lenguaje).
- GPU recomendadas: no disponibles; el motor de referencia es CPU (x86 con AVX-512 VNNI para los kernels int8).
- Cabe en cualquier equipo consumer: el consumo de memoria es inferior a 40 MB en todos los escenarios medidos.
- Opciones de despliegue: motor Rust `lct` (Linux, macOS y Windows), paquete `miskal` de PyPI con NumPy como única dependencia, y decodificador de PyTorch para miskal-en-lm.
- Latencia y throughput: 40x tiempo real en un hilo de CPU de escritorio y 63x en tres hilos sobre clips de 38 s con miskal-en-lm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio (7 sets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| miskal-en | 22,0 M | No disponible | 11,34 % | Apache 2.0 | Hugging Face, PyPI |
| miskal-en-lm | 22,0 M + LM de 1,9 MB | No disponible | 10,67 % | Apache 2.0 | Hugging Face, PyPI |
| asr4all | No disponible | No disponible | No disponible (evaluado por los autores en la gráfica) | No disponible | No disponible |
| Moonshine | No disponible | No disponible | No disponible (evaluado por los autores en la gráfica) | No disponible | No disponible |

La model card menciona comparaciones gráficas con asr4all y Moonshine, pero no se proporcionan sus cifras concretas ni sus especificaciones en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- La salida es en minúsculas, sin puntuación y con los números escritos como palabras, lo que puede requerir post-procesado para muchos casos de uso.
- El WER en URGENT-2024 es notablemente alto (20,92 % / 20,41 %), lo que indica un rendimiento inferior en audio con condiciones más difíciles.
- No se dispone de información sobre sesgos, datos de entrenamiento ni riesgo de alucinación específico del modelo.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales.
- El formato de pesos `.fry` (contenedor LCT3) es específico de Freya y requiere el motor `lct` o la librería `miskal`; no es compatible directamente con ecosistemas como llama.cpp, vLLM u Ollama.
- Los pesos son byte a byte idénticos a `miskal-en.lct2` de la versión v1; si ya se dispone de ese archivo, puede renombrarse a `miskal-en.fry`.

## Enlaces

- Hugging Face: https://huggingface.co/freyavoice/miskal-en
- Sitio del proyecto: https://www.freyavoice.ai/miskal
- Repositorio del motor Rust: https://github.com/freyavoiceai/miskal
- Paquete en PyPI: https://pypi.org/project/miskal/
- Versión v1 de los pesos: https://huggingface.co/freyavoice/miskal-en/resolve/v1/miskal-en.lct2
