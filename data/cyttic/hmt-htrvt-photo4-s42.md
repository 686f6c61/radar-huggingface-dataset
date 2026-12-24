# cyttic/hmt-htrvt-photo4-s42

## Resumen

`cyttic/hmt-htrvt-photo4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) entrenado por el autor `cyttic` dentro de un estudio de aumentación de datos denominado *htr-metrics-transfer* (oleada 1). El modelo emplea una arquitectura `htrvt` con decodificación CTC y está orientado a la transcripción de escritura manuscrita en hebreo (`he`), con 13,8 millones de parámetros en pesos completos y un repositorio de apenas 0,1 GB en formato safetensors.

Su relevancia es acotada pero concreta: se trata de un punto de control experimental que documenta el efecto de una receta de aumentación (`photo4`, semilla 42) sobre la transferencia de métricas de reconocimiento, con resultados medidos sobre el conjunto de test *HHD Option-B* (CER 0,0711 y WER 0,3114 en decodificación greedy sin modelo de lenguaje). Es útil para investigadores que comparan estrategias de aumento de datos en HTR, no como modelo de propósito general.

No se trata de un modelo de lenguaje: no genera texto libre, no razona y no soporta herramientas. Es un reconocedor secuencia-a-secuencia/CTC especializado en líneas o regiones de texto manuscrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `htrvt` (reconocimiento de texto manuscrito basado en transformer/vision, según la nomenclatura del autor) con cabeza CTC |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 (Creative Commons Atribución-NoComercial-CompartirIgual 4.0) |
| Formato de pesos | safetensors |

Otros metadatos del Hub: ID `cyttic/hmt-htrvt-photo4-s42`, pipeline no disponible, etiquetas `htr`, `ctc`, `region:us`, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-11-01 y actualizado el 2026-12-17.

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `htrvt` y el método de decodificación como CTC (*Connectionist Temporal Classification*), lo que implica una salida por fotograma alineada de forma implícita con la secuencia objetivo, sin necesidad de alineamientos carácter a carácter. El modelo tiene 13,8 millones de parámetros, un tamaño propio de modelos ligeros de reconocimiento de líneas manuscritas, y se distribuye exclusivamente en safetensors.

El entrenamiento forma parte de un estudio de aumentación (*Augmentation study (htr-metrics-transfer), wave 1*) con la receta `photo4` y semilla 42. Los datos de entrenamiento provienen de `cyttic/hhd-optionb-split` (partición de entrenamiento) excluyendo los escritores del conjunto de desarrollo, una separación por escritor que evita fuga de identidad entre train y evaluación. La evaluación se realizó sobre el test *HHD Option-B* con decodificación greedy y sin modelo de lenguaje, obteniendo CER 0,0711 y WER 0,3114. No se especifican el número de tokens de entrenamiento, la composición completa del dataset, ni si hubo etapas de ajuste con RLHF o DPO (poco habitual en HTR). Los detalles se remiten a un archivo `results.json` no incluido en la información disponible.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo sobre imágenes, con salida de secuencia de caracteres.
- Decodificación CTC greedy (la evaluación publicada usa greedy sin modelo de lenguaje).
- Métricas reportadas de carácter y palabra: CER 0,0711 y WER 0,3114 sobre *HHD Option-B test*.
- Segmentación implícita por fotograma gracias a CTC; no requiere alineamiento explícito en inferencia.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: únicamente hebreo (`he`).
- No dispone de modo de razonamiento ni de capacidades de visión general (solo lectura de texto manuscrito).

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe líneas o regiones de texto escaneado y produce una secuencia de caracteres evaluada con CER/WER, adecuado para fondos documentales con escritura hebrea moderna.
- Evaluación de técnicas de aumento de datos: al estar asociado a una receta concreta (`photo4`, semilla 42), sirve como punto de control reproducible para comparar el impacto de la aumentación en la transferencia de métricas entre particiones.
- Línea base de investigación en HTR: con 13,8 millones de parámetros y decodificación greedy sin LM, es una referencia ligera y rápida para medir la contribución de modelos de lenguaje o de post-procesado sobre el mismo conjunto *HHD Option-B*.
- Integración en pipelines de OCR histórico: puede encadenarse tras un detector de líneas o regiones para transcribir manuscritos hebreos en procesos por lotes, dado su tamaño reducido y su formato safetensors.
- Validación de separación por escritor: útil para comprobar protocolos de evaluación que excluyen escritores del conjunto de desarrollo del entrenamiento, un caso frecuente en proyectos de paleografía y archivística.
- Prototipado académico sin modelo de lenguaje: al no depender de un LM externo en su configuración publicada, permite medir el rendimiento bruto del reconocedor en entornos con recursos limitados.
- Extracción de texto para motores de búsqueda documental en hebreo: la salida CTC puede indexarse tras un post-procesado mínimo, aunque el WER de 0,3114 exige revisión humana en producción.

## Benchmarks y rendimiento

| Conjunto | Decodificacion | LM | CER | WER |
|---|---|---|---|---|
| HHD Option-B test | Greedy | No | 0,0711 | 0,3114 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible, ya que el modelo no es un modelo de lenguaje generalista. Tampoco se proporcionan comparativas numéricas frente a otros modelos del mismo estudio en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 13,8 millones de parámetros en safetensors (aproximadamente 55 MB en fp32, unos 28 MB en fp16/bf16), el modelo cabe holgadamente en cualquier GPU con más de 1 GB de VRAM, incluyendo GPUs integradas y aceleradores de borde.
- GPU recomendadas: no se requieren GPU de gama alta; cualquier RTX 4090, A100 o H100 está sobredimensionada. Una GPU consumer modesta (GTX 1660, RTX 3060) o incluso CPU es suficiente para inferencia por lotes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: al ser un modelo especializado con pesos safetensors y no un modelo de lenguaje, no aplica vLLM, llama.cpp, Ollama ni TGI en su uso estándar; el despliegue se realiza con PyTorch/Transformers u otro runtime que cargue safetensors. No se han publicado variantes GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con 13,8 millones de parámetros, la latencia esperada por línea es baja, pero no hay cifras publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-photo4-s42 | 13.821.574 | no disponible | CER 0,0711 / WER 0,3114 (HHD Option-B test, greedy, sin LM) | cc-by-nc-sa-4.0 | Hugging Face |
| Otros modelos del estudio `hmt-htrvt` (otras recetas de aumentación) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Modelos HTR generalistas para hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica fiable con alternativas de la misma categoría. Las variantes del propio estudio (`wave 1`, recetas de aumentación distintas y semillas distintas) son el término de comparación natural, pero sus métricas no están incluidas en esta ficha.

## Limitaciones y advertencias

- Licencia cc-by-nc-sa-4.0: prohíbe el uso comercial y exige compartir igual las obras derivadas, además de atribución. No es apta para productos comerciales sin autorización expresa del autor.
- Ámbito lingüístico restringido a hebreo (`he`); no se garantiza funcionamiento en otros alfabetos o idiomas.
- WER de 0,3114 en el conjunto de evaluación: aunque el CER es bajo (0,0711), la tasa de error por palabra es alta, por lo que no es adecuada para transcripción automática sin revisión humana.
- Evaluación en decodificación greedy y sin modelo de lenguaje: los resultados publicados no reflejan el rendimiento con corrección por LM, que sería distinto.
- La evaluación se limita a un único conjunto (*HHD Option-B test*) y a una única semilla (42); no hay evidencia de robustez frente a dominios, soportes o caligrafías distintas de las del dataset.
- Separación por escritor en entrenamiento reduce el riesgo de fuga, pero también limita la cobertura de estilos de escritura no vistos.
- Riesgo de alucinación en sentido estricto no aplica (no es un modelo generativo libre); el riesgo equivalente es la inserción, omisión o sustitución de caracteres, especialmente en palabras con WER elevado.
- No se han publicado requisitos de preprocesado (tamaño de imagen, normalización de líneas) ni el contenido de `results.json`, lo que dificulta la reproducción exacta de las métricas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un artefacto de investigación sin validación externa conocida.
- No se especifica la longitud de contexto ni la longitud máxima de línea soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-photo4-s42
- Dataset referenciado en la model card: `cyttic/hhd-optionb-split` (referencia textual; no se proporciona URL en la información disponible)
- Archivo `results.json` mencionado en la model card: no disponible como enlace en la información proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada
