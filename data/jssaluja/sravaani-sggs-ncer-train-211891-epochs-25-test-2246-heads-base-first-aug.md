# jssaluja/sravaani-sggs-ncer-train-211891-epochs-25-test-2246-heads-base-first-aug

## Resumen

Este modelo es un ajuste fino (fine-tuning) con CTC del codificador FastConformer preentrenado SraVaani-1.0 de ARTPARK-IISc, especializado en reconocimiento automático del habla (ASR) para discurso religioso en panyabí (Gurbani). Emplea una nueva cabeza CTC con un vocabulario SentencePiece (BPE) de 512 piezas adaptado al texto Gurbani, y se ha entrenado sobre un corpus privado de audio Gurbani en panyabí.

El modelo final es el promedio de los pesos de las épocas 21 a 25 y se decodifica con CTC voraz (greedy). Se evaluó sobre 2.246 clips divididos en dos dominios: Paath (recitación, 1.569 clips) y Kirtan (canto devocional, 677 clips), además de 117 clips de música sin voz para medir falsos positivos. El resultado global es un WER de 0,1388 y un CER de 0,0444.

Es relevante porque cubre un nicho poco atendido: ASR de alta precisión para recitación y canto religioso en panyabí, con métricas específicas para letras base y letras iniciales, y con control explícito de alucinaciones sobre segmentos musicales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador) con cabeza CTC; ajuste fino del modelo base SraVaani-1.0 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | panyabí (código `pan`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (librería NeMo; repositorio de 157,8 GB) |

## Arquitectura y entrenamiento

El modelo parte del codificador FastConformer preentrenado SraVaani-1.0 (ARTPARK-IISc), una arquitectura de tipo Conformer con mecanismos de atención eficiente orientada a ASR. Sobre ese codificador se añade una nueva cabeza CTC y se sustituye el vocabulario por uno SentencePiece (BPE) de 512 piezas específico para texto Gurbani. El ajuste fino se realizó sobre un corpus privado de habla Gurbani en panyabí, con 25 épocas.

La decodificación es CTC voraz (greedy). El modelo publicado es la media de los pesos de las épocas 21, 22, 23, 24 y 25, una técnica de promediado de checkpoints que suele reducir la varianza y mejorar la estabilidad del reconocimiento. Además de la cabeza principal, el autor reporta cabezas auxiliares para "letras base" y "primeras letras", con métricas CER específicas. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF/DPO (no aplicables en un modelo ASR CTC).

## Capacidades

- Reconocimiento automático del habla (ASR) en panyabí, con decodificación CTC voraz.
- Especialización en dos dominios: Paath (recitación de escrituras) y Kirtan (canto devocional).
- Métricas específicas para letras base y letras iniciales mediante cabezas auxiliares.
- Control de alucinaciones sobre segmentos musicales: en la evaluación, solo 2 de 117 clips de música produjeron texto (1,71 %).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR, no un LLM).
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al panyabí (`pan`).

## Casos de uso

- Transcripción de recitación religiosa (Paath): el modelo puede transcribir grabaciones de recitación con un WER de 0,1321 y un CER de 0,0392 en el split Paath, adecuado para digitalizar y buscar textos recitados.
- Transcripción de canto devocional (Kirtan): con un WER de 0,1791 y CER de 0,0751, sirve para generar subtítulos o índices de himnos y composiciones cantadas.
- Archivado y búsqueda de audio Gurbani: al convertir audio en texto permite indexar y recuperar fragmentos por contenido en bibliotecas de audio religioso.
- Filtrado de segmentos musicales sin voz: el bajo índice de falsos positivos (1,71 % de clips musicales con texto) permite usar el modelo para detectar y descartar segmentos instrumentales en pipelines de procesamiento.
- Evaluación de calidad de grabaciones: las métricas diferenciadas por dominio (Paath vs. Kirtan) permiten comparar la calidad de transcripción entre tipos de contenido y detectar grabaciones problemáticas.
- Investigación en ASR de bajos recursos: como punto de partida para experimentos de ajuste fino con vocabularios BPE específicos de dominio y promediado de checkpoints en lenguas y dominios poco representados.
- Subtitulado automático de emisiones religiosas: integrable en pipelines de transcripción por lotes con NeMo para generar subtítulos en panyabí de programas de recitación y canto.

## Benchmarks y rendimiento

Resultados declarados por el autor (el `model-index` de la model card está vacío; los datos provienen de las tablas del README). Los errores son fracciones; menor es mejor.

| Split | Clips | WER | CER | NCER | CCER | Clips de música con texto |
|:--|--:|--:|--:|--:|--:|--:|
| Overall | 2246 | 0,1388 | 0,0444 | 0,0297 | 0,0510 | - |
| Paath | 1569 | 0,1321 | 0,0392 | 0,0222 | 0,0452 | - |
| Kirtan | 677 | 0,1791 | 0,0751 | 0,0735 | 0,0848 | - |
| Music | 117 | - | - | - | - | 2 (1,71 %) |

Cabezas auxiliares (CER de letras base y primeras letras frente a las mismas letras extraídas de la salida principal):

| Split | CER letras base | Igual, desde salida principal | CER primeras letras | Igual, desde salida principal |
|:--|--:|--:|--:|--:|
| Overall | 0,0280 | 0,0297 | 0,0277 | 0,0274 |
| Paath | 0,0207 | 0,0222 | 0,0208 | 0,0210 |
| Kirtan | 0,0711 | 0,0735 | 0,0685 | 0,0656 |

Evolución por época (selección): la época 1 parte de un WER global de 0,5480; la época 13 baja a 0,1789; la época 21 alcanza 0,1440; la época 24 logra el mejor WER global por época con 0,1395; la época 25 queda en 0,1447. El modelo publicado promedia las épocas 21-25 y obtiene 0,1388 en global.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 157,8 GB, lo que sugiere checkpoints de gran tamaño; el tamaño exacto de parámetros no se indica.
- GPU recomendadas: no disponible. Al ser un modelo NeMo/FastConformer, se recomienda GPU con soporte CUDA (por ejemplo, A100 o H100 para inferencia por lotes), pero no hay datos oficiales de requisitos.
- ¿Cabe en GPU de consumo? No disponible; sin el número de parámetros no puede determinarse.
- Opciones de despliegue: la librería declarada es NeMo (`library_name: nemo`), por lo que el despliegue natural es mediante NVIDIA NeMo. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Parámetros | Contexto | Licencia | Disponibilidad |
|:--|:--|:--|:--|:--|:--|:--|
| jssaluja/sravaani-sggs-ncer-train-211891-epochs-25-test-2246-heads-base-first-aug | ASR CTC (FastConformer) | pan | no disponible | no disponible | no disponible | Hugging Face (348 descargas) |
| ARTPARK-IISc/SraVaani-1.0 (modelo base) | ASR (FastConformer) | pan | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas ASR en panyabí (p. ej. Whisper) | ASR seq2seq | multilingüe | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos comparativos de benchmarks frente a otros modelos ASR en panyabí en la información proporcionada. El único punto de referencia directo es el modelo base SraVaani-1.0, del que este modelo es un ajuste fino con vocabulario BPE de 512 piezas y cabeza CTC específica para Gurbani.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- Sesgo de dominio: entrenado exclusivamente con habla Gurbani en panyabí; el rendimiento fuera de Paath y Kirtan (p. ej., panyabí conversacional) no está evaluado.
- El WER en Kirtan (0,1791) es notablemente peor que en Paath (0,1321), por lo que el canto devocional presenta mayor tasa de error.
- Riesgo de alucinación en segmentos musicales: aunque bajo (2 de 117 clips con texto), no es nulo; en producción conviene añadir un detector de voz o umbral de confianza.
- El modelo es un ASR CTC: no genera texto libre, no razona ni soporta instrucciones; no debe usarse como LLM.
- Idioma limitado a panyabí (`pan`); no hay soporte multilingüe declarado.
- Tamaño del repositorio muy elevado (157,8 GB), lo que implica costes de almacenamiento y descarga considerables.
- No hay resultados en el `model-index` oficial; los benchmarks proceden de tablas del README y no han sido verificados de forma independiente.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-25-test-2246-heads-base-first-aug
- Modelo base SraVaani-1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
