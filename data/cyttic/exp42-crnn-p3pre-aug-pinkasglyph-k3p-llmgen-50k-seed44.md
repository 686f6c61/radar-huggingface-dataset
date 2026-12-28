# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed44

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red convolucional recurrente (CRNN) con capa de pérdida CTC, desarrollado por el usuario de Hugging Face cyttic dentro de la serie experimental "exp42" del proyecto Pinkas. El modelo no genera texto libre: está entrenado para transcribir líneas de manuscrito histórico hebreo en los llamados *pinkas* (registros comunitarios manuscritos), un corpus de gran interés para la investigación filológica y para la digitalización de archivos.

Se trata de un modelo pequeño, con 5.329.926 parámetros según los metadatos del Hub, entrenado desde cero (sin pesos preentrenados ni inicialización desde un modelo de lenguaje) sobre un conjunto sintético propio denominado `cyttic/heb-pinkasglyph-k3p-llmgen-50k`, con aumento de datos activado durante el entrenamiento y la semilla 44. El repositorio es de tamaño prácticamente nulo (0.0 GB reportados), lo que confirma que se distribuye únicamente el checkpoint final y los artefactos de evaluación.

Su relevancia es acotada pero concreta: proporciona una línea base reproducible de lectura de manuscritos hebreos con métricas publicadas (CER 0.3373 y WER 0.8379 sobre 3 páginas de desarrollo, 108 líneas) y un protocolo experimental documentado, lo que permite comparar variantes de la misma familia y reutilizar el pipeline de generación sintética. No es un modelo de propósito general ni un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por líneas, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors, sin versiones cuantizadas) |
| Idiomas soportados | no disponible en las etiquetas del Hub; la tarea declarada es lectura de manuscritos hebreos (*pinkas*) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabeza CTC, el esquema clásico para reconocimiento de texto en imagen: un extractor convolucional procesa la imagen de la línea y una capa recurrente modela la secuencia de características antes de aplicar la decodificación CTC *greedy* en inferencia. El nombre del checkpoint desglosa la configuración del experimento: prefijo `exp42`, variante `old_k3p_pre_s44`, preentrenamiento desde cero (`pretrain from scratch`), semilla 44 y generación de datos mediante `heb-pinkasglyph-k3p-llmgen-50k`, un conjunto sintético de 50.000 muestras producido con un generador tipo LLM de glifos hebreos.

El entrenamiento incorpora aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`. No se documenta en la información disponible el número exacto de tokens o épocas, la composición detallada del conjunto sintético ni si hubo fases posteriores de ajuste supervisado o refinamiento. Los datos reales de evaluación y referencia proceden del corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito (OCR) sobre líneas o páginas de manuscritos hebreos del tipo *pinkas*.
- Transcripción de secuencia completa mediante CTC, sin segmentación previa por carácter.
- Evaluación reproducible con métricas CER y WER y predicciones por línea en `dev_predictions.tsv`.
- Robustez parcial frente a variación de contraste: la evaluación de desarrollo se realizó con imágenes contrast-stretched.
- No dispone de generación de texto libre, razonamiento, matemáticas ni código.
- No soporta tool calling, function calling ni uso como agente.
- No se documentan capacidades multimodales más allá de la entrada de imagen (sin audio ni vídeo).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Digitalización de archivos comunitarios históricos: transcripción automática de líneas de *pinkas* para crear índices de búsqueda sobre manuscritos hebreos, aprovechando que el modelo está entrenado específicamente sobre ese dominio gráfico.
- Línea base para investigación en HTR (handwritten text recognition): punto de partida reproducible con semilla y configuración fijas para comparar nuevas arquitecturas sobre el mismo conjunto sintético `heb-pinkasglyph-k3p-llmgen-50k`.
- Generación de datos de preentrenamiento: el pipeline sintético y los pesos asociados permiten estudiar cómo el volumen de datos generados por LLM afecta al CER en lectura de glifos.
- Preetiquetado asistido para anotadores humanos: el modelo propone transcripciones iniciales de líneas que un revisor corrige, reduciendo el coste de etiquetado de nuevos fondos documentales.
- Evaluación de técnicas de aumento de datos: el checkpoint con `aug` activado sirve como referencia para medir el efecto de la augmentación frente a variantes sin ella de la misma serie experimental.
- Integración en entornos de bajo coste: con ~5,3 millones de parámetros puede ejecutarse en CPU o en GPU de gama baja dentro de un pipeline de digitalización por lotes.
- Investigación en OCR de escrituras históricas de bajo recurso: el modelo y el corpus sintético permiten experimentar con transferencia a otras colecciones hebreas manuscritas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| CER | 0.3373 | Dev, 3 páginas, 108 líneas | Imágenes con contraste estirado, decodificación greedy |
| WER | 0.8379 | Dev, 3 páginas, 108 líneas | Imágenes con contraste estirado, decodificación greedy |

No se han publicado resultados de benchmarks en la información disponible más allá de los arriba indicados; no hay datos de MMLU, HumanEval, GSM8K ni comparaciones frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en precisión nativa, dado el tamaño de 5,3 millones de parámetros; no se dispone de mediciones oficiales.
- GPU recomendadas: no hay recomendación publicada; el tamaño permite ejecución en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Cabe en GPU consumer: sí, con holgura, en modelos de gama de entrada.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato publicado es safetensors, por lo que la inferencia requiere cargar el checkpoint con el código de la serie `exp42_pinkas`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed44 | 5.329.926 | no aplica (OCR por líneas) | CER 0.3373 / WER 0.8379 en dev | MIT | Hugging Face, 0 descargas |
| Otras variantes de la serie exp42 de cyttic | no disponible | no aplica | no disponible | no disponible | no disponible en la información proporcionada |
| Modelos HTR genéricos (p. ej. familia Kraken o Calamari) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El WER de 0.8379 indica que la mayoría de las palabras transcritas contienen algún error; el modelo no es apto para transcripción directa sin revisión humana.
- La evaluación se limita a 3 páginas y 108 líneas de desarrollo, una muestra muy pequeña que reduce la fiabilidad estadística de las métricas.
- Las métricas se obtuvieron sobre imágenes con contraste estirado; el rendimiento puede degradarse en documentos sin ese preprocesado.
- Riesgo de alucinación en el sentido de sustituciones de glifos: CTC greedy puede producir caracteres plausibles pero incorrectos, especialmente en abreviaturas y escritura cursiva.
- El modelo está entrenado sobre datos sintéticos generados por LLM; existe una brecha de dominio frente a manuscritos reales que no se ha cuantificado.
- No se documenta evaluación sobre otros idiomas ni sobre hebreo moderno impreso.
- La licencia MIT permite uso comercial, pero los datos de referencia Pinkas están bajo CC-BY-4.0, por lo que conviene verificar obligaciones de atribución al redistribuir derivados.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día (2026-12-28): es un artefacto experimental sin validación comunitaria.
- No se publica código de inferencia ni instrucciones de uso en la model card, lo que dificulta la reproducibilidad fuera del entorno del autor.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed44
- Dataset sintético citado: `cyttic/heb-pinkasglyph-k3p-llmgen-50k` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Pinkas Dataset (Zenodo 2019): Rabaev, Kurar Barakat, El-Sana, licencia CC-BY-4.0 (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Archivos del repositorio mencionados: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento
