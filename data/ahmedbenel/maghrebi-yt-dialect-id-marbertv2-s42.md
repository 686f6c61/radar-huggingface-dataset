# AhmedBenel/maghrebi-yt-dialect-id-marbertv2-s42

## Resumen

Maghrebi-yt-dialect-id-marbertv2-s42 es un modelo de clasificación de texto obtenido por ajuste fino (fine-tuning) de MARBERTv2 sobre comentarios de YouTube en dialectos magrebíes. Lo desarrolla AhmedBenelkhiraoui (junto con El Bazi y Moussa en el artículo asociado) y resuelve una tarea concreta de identificación de dialecto: asignar a cada texto una de tres etiquetas, argelino (DZ), marroquí (MA) o tunecino (TN). Es relevante porque los dialectos magrebíes están infrarrepresentados en los recursos de PLN en árabe y porque el corpus de entrenamiento es multiescritura (árabe y latino), lo que refleja el uso real en redes sociales.

El modelo parte de MARBERTv2, un encoder BERT de 162,8 millones de parámetros preentrenado específicamente para árabe y dialectos árabes. Sobre esa base se ha ajustado con un objetivo de clasificación de tres clases y una ventana de 128 tokens, suficiente para comentarios cortos. Con un macro-F1 de test de 74,97 ± 0,63 sobre cinco semillas, es un recurso útil como componente de enrutamiento lingüístico o de análisis sociolingüístico, no como clasificador de alta precisión en producción crítica.

La ficha se basa únicamente en la model card y en los metadatos de Hugging Face; no hay publicación revisada por pares disponible todavía (el artículo está en revisión) ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MARBERTv2 fine-tuned) |
| Parametros totales | 162.843.651 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe dialectal magrebí (DZ, MA, TN), en escritura árabe y latina; no se declaran idiomas en la model card |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT estándar heredado de UBC-NLP/MARBERTv2, con 12 capas y 162,8 millones de parámetros, adaptado mediante fine-tuning supervisado a una cabeza de clasificación de tres clases (0 = DZ, 1 = MA, 2 = TN). El ajuste se realizó sobre el split de entrenamiento del dataset Maghrebi YouTube Dialects v2, con learning rate 2e-5, 3 épocas, batch size 32 y longitud máxima de 128 tokens. La semilla utilizada es 42, de ahí el sufijo del identificador.

No se documenta en la model card el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador. La innovación principal no está en la arquitectura sino en los datos: el corpus es multiescritura (comentarios en árabe y en transliteración latina) y está etiquetado a nivel de canal de YouTube, es decir, con etiquetas débiles de país del canal en lugar de etiquetas por comentario. Esta decisión introduce ruido controlado y se reconoce explícitamente en la model card, que remite a la dataset card para los detalles.

## Capacidades

- Clasificación de texto en tres clases: argelino (DZ), marroquí (MA) y tunecino (TN).
- Manejo de texto dialectal magrebí en escritura árabe y en escritura latina (transliteración).
- Procesamiento de comentarios cortos de redes sociales (hasta 128 tokens).
- Inferencia rápida y ligera al ser un encoder de 162,8 M de parámetros.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- No incluye modo thinking, visión ni audio.
- Capacidad multilingüe limitada a los dialectos magrebíes cubiertos; no se declaran idiomas adicionales.

## Casos de uso

- Enrutamiento lingüístico en pipelines de PLN: usar el modelo como primer filtro para dirigir comentarios magrebíes a los modelos o recursos específicos de cada dialecto (DZ, MA o TN), con un coste computacional bajo.
- Análisis de audiencia en YouTube y redes sociales: clasificar comentarios por dialecto para medir la distribución geográfica de la audiencia de un canal o de una campaña.
- Moderación y análisis de contenido regional: priorizar o etiquetar comentarios por dialecto antes de aplicar reglas de moderación específicas por país.
- Investigación sociolingüística: cuantificar el uso de escritura árabe frente a transliteración latina por comunidad dialectal en corpus de comentarios.
- Anotación asistida de datasets: preetiquetar grandes volúmenes de comentarios magrebíes para revisión humana posterior, reduciendo el coste de anotación manual.
- Detección de procedencia en sistemas de recomendación: incorporar la señal de dialecto como característica para personalizar contenido regional en plataformas de vídeo.
- Filtrado de datos para entrenamiento de LLM: separar subconjuntos dialectales magrebíes dentro de corpus árabes más amplios antes de un preentrenamiento o ajuste fino.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en test (media de 5 semillas) | 74,97 ± 0,63 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento es el macro-F1 sobre el conjunto de test del dataset Maghrebi YouTube Dialects v2, con etiquetas débiles a nivel de canal.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,65 GB solo para pesos; en la práctica, 1-2 GB con activaciones y overhead.
- VRAM estimada en fp16/bf16: aproximadamente 0,33 GB para pesos; menos de 1 GB en total.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes a gran escala.
- Opciones de despliegue: transformers (PyTorch), vLLM no aplica de forma habitual a encoders de clasificación, TGI, ONNX Runtime, o exportación a GGUF para llama.cpp/Ollama si se convierte el encoder.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por lote en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maghrebi-yt-dialect-id-marbertv2-s42 | 162,8 M | 128 tokens | Clasificación DZ/MA/TN | CC-BY-4.0 | Hugging Face |
| UBC-NLP/MARBERTv2 (base) | 162,8 M | 512 tokens (arquitectura BERT) | Representaciones de árabe y dialectos | no disponible en la información | Hugging Face |
| MARBERT (v1) | ~162 M | 512 tokens | Representaciones de árabe y dialectos | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a tamaño, contexto y licencia. El modelo aquí descrito es un ajuste fino específico de tarea sobre MARBERTv2, no un modelo de propósito general.

## Limitaciones y advertencias

- Etiquetas débiles: las etiquetas proceden del país del canal de YouTube, no del comentario individual, lo que introduce ruido y limita el techo de precisión.
- Riesgo de confusión entre dialectos vecinos: DZ, MA y TN comparten léxico y estructuras, y el macro-F1 de ~75 indica un margen de error apreciable.
- Ventana de contexto de 128 tokens: los comentarios más largos se truncan, lo que puede perder señal dialectal.
- Sesgo de dominio: entrenado solo con comentarios de YouTube; el rendimiento puede degradarse en otros géneros (prensa, literatura, habla transcrita).
- Sesgo de escritura: el equilibrio entre árabe y transliteración latina en el corpus condiciona el comportamiento; no se documenta la distribución exacta.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar a los autores y el artículo asociado.
- Artículo en revisión: los resultados no han pasado revisión por pares en el momento de redactar esta ficha.
- Sin datos de benchmarks estándar ni de calibración; no se recomienda su uso como única señal en decisiones automatizadas de alto impacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhmedBenel/maghrebi-yt-dialect-id-marbertv2-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/AhmedBenel/maghrebi-yt-dialects-v2
- Modelo base MARBERTv2: https://huggingface.co/UBC-NLP/MARBERTv2
- Artículo asociado: en revisión, sin enlace disponible en la información proporcionada.
