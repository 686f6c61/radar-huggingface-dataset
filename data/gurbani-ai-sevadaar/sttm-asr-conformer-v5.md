# Gurbani-AI-sevadaar/sttm-asr-conformer-v5

## Resumen

`sttm-asr-conformer-v5` es un modelo de reconocimiento automático del habla (ASR) especializado en gurbani, el corpus de escrituras sikh en escritura gurmukhi (idioma punjabi, código `pa`). Lo desarrolla el proyecto Gurbani-AI-sevadaar y se publica en Hugging Face bajo licencia Apache 2.0, con acceso restringido que exige aceptar condiciones. Está construido sobre una arquitectura Conformer con cabeceras CTC y RNNT, implementada en la librería NeMo de NVIDIA, y deriva del modelo previo `sttm-asr-conformer-v4`.

El modelo aborda un problema muy concreto: la transcripción de recitaciones y cantos sikh (kirtan, sehaj-path y nitnem) cuyas condiciones acústicas —canto melismático, reverberación de templo, coro y acompañamiento instrumental— degradan gravemente los sistemas ASR genéricos entrenados en habla estándar. Para ello se ha entrenado sobre varios corpus propios del autor (`gurbani-kirtan-v4-sgpc`, `gurbani-kirtan-v4-mixed`, `gurbani-kirtan-v3`, `gurbani-kirtan-v2`, `gurbani-sehaj-path-v3-pangati`, `gurbani-sehajpath-v2` y `gurbani-nitnem-bani-v4`).

Es relevante porque cubre un nicho sin apenas alternativas abiertas: ASR para gurmukhi litúrgico con evaluación declarada en conjuntos propios y métricas separadas para CTC y RNNT. El repositorio ocupa 1,6 GB e incluye artefactos en formato ONNX además de los pesos NeMo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder convolucional + atención) con cabeceras CTC y RNNT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | no disponible (se referencia el modelo base cuantizado `sttm-asr-conformer-v4`) |
| Idiomas soportados | punjabi (`pa`), en escritura gurmukhi |
| Licencia | Apache 2.0 |
| Formato de pesos | NeMo (`.nemo`) y ONNX |
| Libreria | NeMo |
| Tamano del repositorio | 1,6 GB |
| Modelo base | `Gurbani-AI-sevadaar/sttm-asr-conformer-v4` |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo sigue el esquema Conformer, habitual en ASR moderno: un encoder que combina bloques de atención multi-cabeza con convoluciones profundas para capturar dependencias locales y globales en la secuencia de audio. Sobre el encoder se sitúan dos cabeceras de decodificación, CTC y RNNT (transducer), lo que permite elegir entre decodificación greedy rápida y una decodificación transducer con mejor precisión en los conjuntos evaluados.

No se han publicado en la información disponible el número de parámetros, la duración total de audio de entrenamiento ni detalles sobre aumentación de datos o ajuste fino. Los conjuntos de datos referenciados en las etiquetas del repositorio indican que el entrenamiento se apoya en corpus propios de kirtan, sehaj-path y nitnem, con variantes `sgpc` y `mixed`, lo que sugiere una mezcla de grabaciones de recitación litúrgica y cantos con acompañamiento. Tampoco se documenta el uso de técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla en punjabi (gurmukhi) orientado a recitación religiosa sikh.
- Transcripción de kirtan (canto con acompañamiento instrumental y coro).
- Transcripción de sehaj-path y nitnem, con segmentación por pangati según los corpus de entrenamiento.
- Decodificación dual: CTC greedy y RNNT greedy, con métricas reportadas para ambas.
- Exportación a ONNX para despliegue en entornos sin NeMo.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio más allá del ASR: no disponible (no es un modelo de lenguaje generativo).
- Capacidades multilingües: limitadas al punjabi; no se declaran otros idiomas.

## Casos de uso

- Transcripción de kirtan en directo o grabado: el modelo está entrenado específicamente con corpus de kirtan (`gurbani-kirtan-v2` a `v4`), por lo que maneja mejor que un ASR genérico el canto melismático y el acompañamiento instrumental de las grabaciones de templo.
- Digitalización de archivos de sehaj-path: permite convertir grabaciones largas de recitación en texto gurmukhi alineado por pangati, aprovechando los corpus `gurbani-sehaj-path-v3-pangati` y `gurbani-sehajpath-v2` usados en el entrenamiento.
- Subtitulado y búsqueda en vídeos de nitnem: al transcribir las bani de nitnem (`gurbani-nitnem-bani-v4`), se pueden generar subtítulos y habilitar búsqueda por texto sobre el archivo audiovisual.
- Asistencia a la lectura para fieles: integración en aplicaciones móviles que muestren la pangati correspondiente mientras el usuario recita, usando la salida RNNT para mayor precisión.
- Indexación de archivos históricos de gurdwara: transcripción por lotes con la cabecera CTC (más rápida) para catalogar horas de grabación y localizar fragmentos por texto.
- Despliegue en dispositivos con ONNX Runtime: los artefactos ONNX permiten ejecutar la inferencia en servidores sin GPU o en entornos embebidos donde NeMo no está disponible.
- Evaluación comparativa de sistemas ASR para gurmukhi: el modelo sirve como línea base reproducible con métricas WER y CER declaradas por el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, sobre el conjunto `Gurbani-AI-sevadaar/gurbani-asr-v4-eval` (split `test`). Todas las métricas figuran como no verificadas (`verified: false`). La información disponible no identifica a qué subconjunto corresponde cada bloque de resultados, por lo que se listan tal cual se publicaron.

| Metrica | Valor |
|---|---|
| WER (CTC, greedy) | 44,5 |
| CER (CTC, greedy) | 19,6 |
| WER (RNNT, greedy) | 34,0 |
| CER (RNNT, greedy) | 20,8 |
| WER (CTC, greedy) | 23,5 |
| CER (CTC, greedy) | 7,8 |
| WER (RNNT, greedy) | 20,2 |
| CER (RNNT, greedy) | 7,3 |
| WER (CTC, greedy) | 0,7 |
| CER (CTC, greedy) | 0,4 |
| WER (RNNT, greedy) | 0,4 |
| CER (RNNT, greedy) | 0,3 |

Observación: en los bloques con WER alto, RNNT mejora a CTC (34,0 frente a 44,5); en el bloque intermedio RNNT también mejora (20,2 frente a 23,5). En el bloque de WER muy bajo (0,7 y 0,4) ambos decodificadores son prácticamente equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,6 GB, lo que da una cota superior aproximada del espacio necesario para cargar los pesos en memoria; el consumo real depende del backend (NeMo o ONNX Runtime) y de la longitud de audio procesada.
- GPU recomendadas: no disponible en la información proporcionada. Al ser un Conformer de tamaño moderado, es esperable que funcione en GPU consumer, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no disponible (sin datos de VRAM publicados).
- Opciones de despliegue: NeMo (librería nativa del modelo) y ONNX Runtime (hay artefactos ONNX en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado en la información disponible modelos comparables de ASR para gurbani o punjabi litúrgico. Como referencia de categoría, cabría comparar con modelos ASR multilingües de uso común (por ejemplo, Whisper o los modelos Indic de AI4Bharat, mencionados en las etiquetas del repositorio), pero no se dispone de sus métricas sobre este conjunto de evaluación, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento en gurbani | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sttm-asr-conformer-v5 | no disponible | no disponible | WER 0,4–44,5 según bloque (autor) | Apache 2.0 | Hugging Face, acceso restringido |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las métricas de benchmarks están declaradas por el autor y marcadas como no verificadas; no hay evaluación independiente.
- El WER en el bloque más difícil alcanza 44,5 (CTC) y 34,0 (RNNT), lo que indica un rendimiento insuficiente para transcripción automática sin revisión en esas condiciones.
- El modelo está especializado en un dominio muy estrecho (gurbani, kirtan, sehaj-path, nitnem) y en un único idioma y escritura; no se debe esperar buen rendimiento en punjabi conversacional ni en otros idiomas.
- No se documentan sesgos, composición exacta del dataset ni procedencia de las grabaciones, lo que limita la evaluación de su generalización.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede afectar a la automatización de pipelines.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones adicionales del acceso restringido.
- No se dispone de información sobre latencia, throughput ni requisitos de hardware, por lo que el dimensionamiento en producción debe medirse empíricamente.
- Al ser un modelo ASR y no un modelo de lenguaje, no ofrece generación de texto, tool calling ni razonamiento; cualquier funcionalidad de ese tipo debe aportarse con un componente adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v5
- Modelo base: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v4
- Conjunto de evaluación: https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-asr-v4-eval
- Conjuntos de entrenamiento referenciados:
  - https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-kirtan-v4-sgpc
  - https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-kirtan-v4-mixed
  - https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-kirtan-v3
  - https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-kirtan-v2
  - https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-sehaj-path-v3-pangati
  - https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-sehajpath-v2
  - https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-nitnem-bani-v4
