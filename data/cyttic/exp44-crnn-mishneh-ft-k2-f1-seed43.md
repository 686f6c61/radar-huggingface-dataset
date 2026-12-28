# cyttic/exp44-crnn-mishneh-ft-k2-f1-seed43

## Resumen

`exp44-crnn-mishneh-ft-k2-f1-seed43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *Handwritten Text Recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de un modelo CRNN (red neuronal convolucional recurrente) con cabecera CTC para lectura de líneas de manuscrito hebreo, desarrollado en el marco del experimento `exp44` sobre el método de "páginas sin anotar" (*unlabelled-pages method*). Concretamente, esta ejecución (`a_f1_ft_s43`) corresponde a un ajuste fino desde el modelo preentrenado `cyttic/exp44-crnn-mishneh-pre-k2-f1-seed43`, con semilla 43 y sobre el *fold* 1.

El modelo está especializado en un único corpus: el manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV, escritura sefardí). El conjunto de entrenamiento consta de 153 líneas transcritas procedentes de 2 páginas, y el desarrollo se ha evaluado sobre 2 páginas (152 líneas) con decodificación greedy, obteniendo CER 0,0462 y WER 0,2113. El repositorio ocupa 0,0 GB y contiene 5.329.926 parámetros en formato safetensors, bajo licencia MIT.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible para validar un método de entrenamiento con pocas líneas anotadas en HTR de hebreo medieval. Resulta útil para quienes trabajen en transcripción de manuscritos históricos con recursos de anotación muy escasos y quieran comparar resultados de ajuste fino por *fold* y semilla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (entrenado sobre líneas en hebreo de un manuscrito concreto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN estándar para HTR a nivel de línea: capas convolucionales para extracción de características visuales seguidas de capas recurrentes y una salida CTC que permite alinear secuencias de caracteres sin segmentación previa. No se dispone en la información proporcionada de detalles sobre el número de capas, canales, tipo de capa recurrente (LSTM o GRU), dimensión del *feature map* ni sobre el uso de técnicas como *attention* lineal o decodificación especulativa.

El entrenamiento parte de un modelo preentrenado (`exp44-crnn-mishneh-pre-k2-f1-seed43`) y se ajusta fino con 153 líneas transcritas de 2 páginas del manuscrito *Mishneh Torah* (British Library, Or. 10037, siglo XV, escritura sefardí). El experimento se enmarca en el método de "páginas sin anotar" (`exp44`), orientado a aprovechar material no trascrito. No se indica si se emplearon datos sintéticos adicionales durante el ajuste fino, aunque la model card señala que las imágenes de línea y los conjuntos sintéticos no se publican en este repositorio. Las transcripciones proceden del HTR Winter School 2025, grupo de hebreo (coordinado por Bianca Plattner), bajo licencia CC BY-SA 4.0.

## Capacidades

- Reconocimiento de escritura manuscrita hebrea a nivel de línea de texto.
- Decodificación greedy con alineamiento CTC, sin necesidad de segmentación previa en caracteres o palabras.
- Especialización en escritura sefardí del siglo XV (manuscrito *Mishneh Torah*, Or. 10037).
- Ajuste reproducible por *fold* y semilla (semilla 43, *fold* 1) para experimentación comparativa.
- Capacidad de ajuste fino con muy pocas líneas anotadas (153 líneas en 2 páginas).
- No se indican capacidades de generación de texto general, razonamiento, código, matemáticas, visión de propósito general, *tool calling*, agentes, ni modo de razonamiento extendido.

## Casos de uso

- Transcripción asistida de líneas del *Mishneh Torah* (Or. 10037): el modelo convierte imágenes de línea en texto hebreo con un CER de 0,0462 sobre el conjunto de desarrollo, lo que permite transcribir páginas no anotadas del mismo manuscrito con revisión humana posterior.
- Validación de métodos de HTR con anotación mínima: sirve como punto de referencia reproducible (semilla y *fold* fijos) para comparar el método de páginas sin anotar frente a otras estrategias de ajuste fino.
- Generación de transcripciones preliminares para proyectos de catalogación: bibliotecas y archivos pueden obtener texto inicial de líneas manuscritas antes de la revisión filológica.
- Búsqueda y recuperación de texto en colecciones manuscritas digitalizadas: permite indexar líneas transcritas por el modelo y facilitar consultas sobre el contenido del manuscrito.
- Investigación en filología hebrea medieval: el modelo ayuda a estudiar variantes de escritura sefardí y a documentar lecturas de un testimonio concreto.
- Base para ajustes finos adicionales: al estar bajo licencia MIT y en formato safetensors, puede reutilizarse como punto de partida para otros manuscritos o corpus con anotación escasa.

## Benchmarks y rendimiento

Únicos resultados disponibles: conjunto de desarrollo de 2 páginas (152 líneas), decodificación greedy.

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0462 |
| WER (Word Error Rate) | 0,2113 |
| Conjunto de evaluación | 2 páginas, 152 líneas, decodificación greedy |
| Conjunto de entrenamiento | 153 líneas transcritas de 2 páginas |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 21 MB solo para pesos (5,33 M de parámetros), más activaciones; no se dispone de mediciones reales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por tamaño de modelo; no se han publicado recomendaciones específicas (A100, H100, RTX 4090 u otras).
- Cabe en GPU consumer: sí, por el reducido número de parámetros, aunque no se han documentado pruebas concretas.
- Opciones de despliegue: no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato de pesos es safetensors, orientado a cargadores de PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de HTR hebreo con los que establecer una comparativa. Se indica "no disponible".

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp44-crnn-mishneh-ft-k2-f1-seed43 | 5.329.926 | No disponible | MIT | Hugging Face (cyttic) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ámbito muy restringido: entrenado sobre 153 líneas de 2 páginas de un único manuscrito; la generalización a otros manuscritos, autores o tradiciones de escritura no está documentada y probablemente sea limitada.
- Las imágenes de línea y los conjuntos sintéticos no se publican, lo que dificulta reproducir exactamente el entrenamiento y la evaluación.
- Riesgo de alucinación textual: como todo modelo CTC, puede producir caracteres o palabras plausibles pero incorrectas, especialmente en zonas dañadas o de escritura ambigua.
- Conjunto de evaluación muy pequeño (2 páginas, 152 líneas), por lo que las métricas pueden no ser representativas.
- Idiomas soportados no documentados oficialmente; aunque el entrenamiento es en hebreo, no se garantiza cobertura de vocabulario más allá del corpus.
- Licencia MIT: uso comercial permitido; sin embargo, las transcripciones de origen proceden del HTR Winter School 2025 bajo CC BY-SA 4.0, por lo que conviene verificar las obligaciones de atribución y *share-alike* de los datos subyacentes.
- No hay información sobre sesgos conocidos ni sobre el impacto de la cuantización en el rendimiento.
- El repositorio figura con 0 descargas y 1 "like", lo que sugiere un uso experimental y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k2-f1-seed43
- Modelo base (preentrenado): https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f1-seed43
- Transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imágenes, British Library / National Library of Israel): no disponible como enlace directo en la información proporcionada
- Paper o blog del método exp44: no disponible
