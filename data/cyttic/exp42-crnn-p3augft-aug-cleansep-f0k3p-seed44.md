# cyttic/exp42-crnn-p3augft-aug-cleansep-f0k3p-seed44

## Resumen

El modelo `cyttic/exp42-crnn-p3augft-aug-cleansep-f0k3p-seed44` es un checkpoint de reconocimiento óptico de escritura manuscrita (HTR) basado en una red neuronal recurrente convolucional (CRNN) con función de pérdida CTC, entrenado por el autor `cyttic` para leer líneas de manuscrito histórico del corpus Pinkas. Se trata de un ajuste fino (*finetune*) de un modelo previo del mismo autor (`exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k-seed44`) sobre 108 líneas reales del Pinkas, procedentes de 3 páginas del conjunto de adaptación, con incremento de datos activado.

El modelo resuelve el problema de transcripción de líneas manuscritas en hebreo/escritura histórica del corpus Pinkas, un conjunto de datos publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). Su relevancia es acotada: es un experimento de investigación con 5.329.926 parámetros, descargas y likes nulos en el Hub, y sin ficha de pipeline declarada, por lo que debe considerarse un artefacto experimental, no un modelo listo para producción.

No se dispone de información sobre arquitectura detallada, longitudes de contexto, idiomas soportados formalmente ni cuantizaciones. Los únicos datos verificables son el tamaño de parámetros, la licencia MIT, el formato safetensors y las métricas de desarrollo publicadas en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, orientada a la lectura de líneas de imagen manuscrita (*reader*). El checkpoint es un ajuste fino de `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k-seed44`, con semilla 44, sobre 108 líneas reales del corpus Pinkas repartidas en 3 páginas de adaptación. El entrenamiento empleó incremento de datos mediante el módulo `exp42_pinkas/pinkas_augment.py`, con pliegue de rotación A1 y pliegue 0.

Las páginas retenidas (*held-out*) declaradas son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. El conjunto de desarrollo consta de 3 páginas y 108 líneas, evaluadas con estirado de contraste y decodificación voraz (*greedy*). No se especifican el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO (en un modelo CTC de OCR no es lo habitual).

## Capacidades

- Reconocimiento de líneas de manuscrito histórico del corpus Pinkas (transcripción imagen de línea a secuencia de caracteres).
- Decodificación CTC voraz (*greedy*) documentada en la evaluación de desarrollo.
- Incremento de datos en tiempo de entrenamiento (rotación, según el pliegue A1) para robustez frente a variaciones de la escritura.
- Ajuste específico sobre un subconjunto pequeño de páginas reales (108 líneas, 3 páginas), orientado a adaptación de dominio.
- Soporte de *tool calling* / *function calling*: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo *thinking*, visión, audio): no disponibles; el modelo opera sobre imagen de línea manuscrita, no sobre texto.

## Casos de uso

- Transcripción de líneas manuscritas del corpus Pinkas en proyectos de investigación en humanidades digitales: el modelo está ajustado específicamente sobre 108 líneas reales de 3 páginas del corpus, por lo que es adecuado para experimentos controlados de HTR sobre ese material concreto.
- Evaluación comparativa de técnicas de aumento de datos en OCR: al incluir el módulo `exp42_pinkas/pinkas_augment.py` y un pliegue de rotación definido, sirve como punto de referencia para medir el efecto del aumento sobre CER y WER.
- Línea base para ajustes posteriores: al ser un *finetune* de un checkpoint previo con semilla 44, permite reproducir y comparar variantes de adaptación sobre el mismo conjunto de páginas retenidas.
- Reproducción de experimentos académicos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, lo que facilita replicar las métricas publicadas (CER 0,1270; WER 0,4378) en las 3 páginas de desarrollo.
- Prototipado de lectura de líneas en pipelines de digitalización de manuscritos históricos, siempre que las imágenes se preprocesen con estirado de contraste como en la evaluación.
- Estudio de degradación por dominio: las páginas retenidas permiten analizar el comportamiento del modelo fuera de las páginas de adaptación y cuantificar la brecha entre entrenamiento y generalización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de desarrollo sobre 3 páginas (108 líneas, estirado de contraste, decodificación voraz):

| Conjunto | Líneas | CER | WER |
|---|---|---|---|
| Dev (3 páginas Pinkas) | 108 | 0,1270 | 0,4378 |

No se proporcionan comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros en safetensors y tamaño de repositorio de 0,0 GB, el modelo es muy pequeño y cabe holgadamente en cualquier GPU de consumo, así como en CPU.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente. No se requiere A100 ni H100.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: no disponible. El repositorio solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (y, al ser un modelo CTC de OCR, no son las herramientas habituales).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible.

## Limitaciones y advertencias

- Modelo experimental de investigación: 0 descargas, 0 likes, sin pipeline declarado y con tamaño de repositorio de 0,0 GB; no debe asumirse estabilidad para producción.
- Sesgos conocidos: no disponible; el entrenamiento se limita a 108 líneas reales de 3 páginas del corpus Pinkas, lo que implica un riesgo alto de sobreajuste a esas páginas y de escasa generalización a otras manos, épocas o estilos.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de transcripciones erróneas, reflejado en el WER de 0,4378 en desarrollo.
- Limitaciones de contexto o idioma: no disponible; el modelo no procesa texto sino imágenes de líneas, y no se declaran idiomas soportados.
- Restricciones de licencia: el modelo se distribuye bajo MIT, pero los datos de entrenamiento proceden del corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), publicado bajo CC-BY-4.0; cualquier uso debe respetar la atribución de esa licencia.
- Caveat importante: las métricas publicadas (CER 0,1270; WER 0,4378) corresponden a un conjunto de desarrollo muy pequeño (108 líneas) con preprocesado específico (estirado de contraste) y decodificación voraz; no deben extrapolarse a otros conjuntos sin reevaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleansep-f0k3p-seed44
- Modelo base del ajuste fino: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k-seed44
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/ (referencia citada en la model card; no se proporciona URL directa)
