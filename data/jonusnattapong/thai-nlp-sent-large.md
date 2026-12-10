# JonusNattapong/thai-nlp-sent-large

## Resumen

thai-nlp-sent-large es un modelo de segmentación de frases en tailandés desarrollado por JonusNattapong como parte del proyecto thai-nlp. Se trata de un fine-tuning de intfloat/multilingual-e5-large (arquitectura XLM-RoBERTa, 558,8 millones de parámetros) configurado como clasificador de tokens con una única etiqueta: `XLMRobertaForTokenClassification` con `num_labels=1`. El modelo predice, para cada token, si en su interior termina una frase, lo que permite dividir texto tailandés en oraciones incluso cuando no hay espacios ni puntuación.

El problema que resuelve es específico del tailandés: el idioma no usa espacios entre palabras ni separadores de frase convencionales, lo que complica tareas posteriores de NLP (traducción, resumen, recuperación). El modelo maneja tres variantes de entrada: texto tal como se escribe, texto sin espacios y texto tipo ASR (sin espacios ni puntuación).

Es relevante por su rendimiento declarado en el benchmark OpenThai2.0-NLP-Core-Benchmark (F1 de frontera medio de 81,7 sobre 12 conjuntos), superando al sistema de referencia OpenThai2.0-NLP-Core-Lite (78,6), y por ofrecer una versión cuantizada a 8 bits (397 MB) para el runtime Rust del proyecto, con una pérdida de precisión mínima (88,8 frente a 88,7 F1 en validación ALT sin espacios).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder), `XLMRobertaForTokenClassification` con `num_labels=1` |
| Parámetros totales | 558.841.857 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de multilingual-e5-large; no declarada en la model card) |
| Tipos de cuantización | fp16 (checkpoint Hugging Face); 8 bits con vocabulario podado a 48.221 piezas (`sentence-q8.model`, 397 MB) |
| Idiomas soportados | tailandés (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (Hugging Face); formato propietario `.model` para el runtime Rust de thai-nlp |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-large, un encoder XLM-RoBERTa multilingüe, y se fine-tunea como clasificador de tokens con una sola logit por token que indica si una frase termina dentro de ese token. La decisión de frontera se toma con un umbral de −0,5, elegido sobre 9 conjuntos de desarrollo (validación ALT, dev UD Thai-TUD y validación OPUS-100 en tres formas) antes de evaluar una sola vez sobre los conjuntos de test.

El entrenamiento consistió en dos épocas sobre una NVIDIA L4 (batch 32, learning rate 2e-5, bf16), con 14,3 millones de tokens por época. Cada documento se presenta en una de tres formas: tal como se da, frases unidas por un espacio cuando ya contenían espacios, y sin espacios ni puntuación. Los datos incluyen UD Thai-TUD train (CC BY-SA 4.0), ALT Parallel Corpus train (CC BY 4.0, excluyendo artículos del test ALT del benchmark), 100.000 pares de una frase de scb-mt-en-th-2020 (CC BY-SA 4.0), frases de Tatoeba agrupadas en documentos cortos, 7.686 documentos sintéticos en 24 registros escritos por Qwen3-8B (Apache 2.0), y párrafos de Wikipedia tailandesa y wisesight-sentiment donde solo se conocen los finales de párrafo. Se eliminaron documentos que contuvieran frases de test del benchmark y no se usó ningún corpus no comercial (BEST, ORCHID, TED).

## Capacidades

- Segmentación de frases en tailandés mediante clasificación de tokens (detección de frontera de frase).
- Procesamiento de texto tal como se escribe, sin espacios y tipo ASR (sin espacios ni puntuación).
- Etiquetado a nivel de token con una única logit por token y umbral configurable (−0,5 por defecto).
- Inferencia en CPU mediante el runtime Rust de thai-nlp con el modelo cuantizado a 8 bits.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de clasificación.
- Capacidad monolingüe: solo tailandés.

## Casos de uso

- Preprocesado para pipelines de traducción automática: dividir texto tailandés en frases antes de enviarlo a un motor de traducción, ya que el tailandés carece de separadores de frase y los sistemas de MT rinden mejor con segmentación explícita.
- Transcripción de ASR: los textos generados por reconocimiento de voz carecen de puntuación y espacios; el modelo segmenta esas salidas en frases para su posterior alineación o subtitulado.
- Indexación y recuperación de documentos: dividir corpus tailandeses (Wikipedia, noticias) en oraciones para construir índices de búsqueda o bases de datos vectoriales a nivel de frase.
- Resumen extractivo: la segmentación previa en frases es un paso necesario para seleccionar oraciones candidatas en sistemas de resumen de documentos tailandeses.
- Procesamiento por lotes en GPU: con el checkpoint Hugging Face en fp16 se puede procesar grandes volúmenes de texto en GPU, adecuado para tareas offline donde prima la precisión sobre la latencia.
- Despliegue en entornos sin GPU: la versión `sentence-q8.model` (397 MB) permite ejecutar la segmentación en CPU con el runtime Rust, útil para servicios ligeros o procesamiento local.
- Análisis lingüístico y anotación de corpus: generar fronteras de frase como paso previo a anotaciones morfológicas o sintácticas en proyectos de NLP tailandés.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la parte de frases de OpenThai2.0-NLP-Core-Benchmark, F1 de frontera:

| Sistema | Media de 12 | Tal como se escribe | Sin espacios | Tipo ASR |
|---|---:|---:|---:|---:|
| thai-nlp-sent-large (este modelo) | 81,7 | 84,4 | 81,1 | 79,7 |
| OpenThai2.0-NLP-Core-Lite (tabla del autor) | 78,6 | 84,2 | 76,6 | 75,1 |

Desglose por conjunto (F1 de frontera):

| Conjunto | Tal como se escribe | Sin espacios | Tipo ASR |
|---|---:|---:|---:|
| ALT | 91,9 | 90,0 | 87,0 |
| PUD | 90,7 | 86,7 | 85,7 |
| sukity | 79,8 | 79,5 | 78,8 |
| OPUS-100 | 75,1 | 68,2 | 67,3 |

En validación ALT sin espacios, el checkpoint PyTorch obtiene 88,7 F1 y la versión cuantizada `sentence-q8.model` 88,8 F1.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp16 para el checkpoint Hugging Face (558,8 M de parámetros); alrededor de 400 MB para la versión cuantizada a 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; el autor entrenó en una NVIDIA L4. Para lotes grandes, A100 o H100 permiten mayor throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) con 2 GB o más de VRAM.
- Opciones de despliegue: Hugging Face Transformers (PyTorch), runtime Rust propio de thai-nlp (`thai-nlp sent`), y potencialmente ONNX u otros runtimes de clasificación de tokens; no se declara soporte explícito de vLLM, llama.cpp, Ollama ni TGI (son runtimes orientados a generación).
- Latencia y throughput: en el runtime Rust sobre CPU x86-64 de 4 núcleos con AVX2, 28.576 caracteres (78 KB) de texto ALT en 175 s tras 6,5 s de carga, unos 160 caracteres por segundo. En GPU con el checkpoint Hugging Face el rendimiento es muy superior, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (media 12) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thai-nlp-sent-large | 558,8 M | no disponible | 81,7 | CC BY-SA 4.0 | Hugging Face |
| OpenThai2.0-NLP-Core-Lite | no disponible | no disponible | 78,6 | no disponible | no disponible |
| intfloat/multilingual-e5-large (base) | 558,8 M | no disponible | no aplica (no segmenta frases) | MIT | Hugging Face |

La comparación con OpenThai2.0-NLP-Core-Lite procede de la tabla del propio autor; no se dispone de especificaciones independientes de ese sistema. El modelo base multilingual-e5-large se incluye como referencia de origen, no como alternativa funcional.

## Limitaciones y advertencias

- La poesía y las letras de canciones largas divididas línea a línea son el caso más débil (conjunto sukity tal como se escribe).
- El gold de OPUS-100 sigue líneas de subtítulos, por lo que sus puntuaciones son bajas para todos los sistemas, no solo para este.
- Con 560 M de parámetros es preciso pero lento en CPU; el autor planea modelos destilados más pequeños.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El modelo es monolingüe (solo tailandés) y discriminativo: no genera texto ni soporta tool calling.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir fronteras de frase erróneas en registros alejados de los datos de entrenamiento (textos legales muy formales, chat informal extremo).
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir; conviene revisar las implicaciones para productos propietarios.
- El modelo base multilingual-e5-large tiene licencia MIT, pero el fine-tuning se distribuye bajo CC BY-SA 4.0.
- No se declara la longitud de contexto efectiva; para documentos muy largos conviene trocear la entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JonusNattapong/thai-nlp-sent-large
- Repositorio del proyecto thai-nlp: https://github.com/dek1billiontoken/thai-nlp
- Dataset del benchmark: https://huggingface.co/datasets/iapp/OpenThai2.0-NLP-Core-Benchmark
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Corpus OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
