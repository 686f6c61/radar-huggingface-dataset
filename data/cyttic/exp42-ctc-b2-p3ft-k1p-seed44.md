# cyttic/exp42-ctc-b2-p3ft-k1p-seed44

## Resumen

exp42-ctc-b2-p3ft-k1p-seed44 es un modelo de reconocimiento óptico de escritura manuscrita histórica desarrollado por el usuario cyttic (Cyttyc) en el marco de una serie de experimentos denominada "Pinkas pilot" (exp42). Se trata de un lector CTC basado en un codificador ViT (Vision Transformer) que se ha afinado a partir del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k`, con semilla 44 y un conjunto de solo 12 líneas reales del Pinkas Dataset procedentes de una página de adaptación.

El modelo resuelve la transcripción automática de manuscritos hebreos históricos del corpus Pinkas (registros comunitarios judíos), un dominio de gran dificultad por la variabilidad caligráfica, la presencia de abreviaturas y el estado de conservación de los documentos. Es relevante como pieza de investigación en reconocimiento de texto manuscrito (HTR) de bajo recurso, no como modelo de propósito general.

Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado exclusivamente a la tarea CTC de reconocimiento de líneas. Su rendimiento declarado en el conjunto de desarrollo es muy limitado (CER 0,5772, WER 0,9994), lo que refleja un ajuste fino sobre muy pocos datos reales y un dominio especialmente difícil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de líneas manuscritas |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por línea, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (dominio: hebreo manuscrito histórico del Pinkas Dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo ViT + CTC: un codificador Vision Transformer procesa la imagen de una línea de texto manuscrito y una capa de clasificación con pérdida CTC (Connectionist Temporal Classification) produce la secuencia de caracteres sin necesidad de alineación previa. Es el esquema estándar en sistemas HTR modernos tipo TrOCR o similares, adaptado aquí a escritura hebrea histórica.

El entrenamiento parte del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k` (un modelo preentrenado/ajustado previamente en la misma serie) y se afina con solo 12 líneas reales del Pinkas Dataset correspondientes a 1 página de adaptación, con semilla 44. Los datos proceden del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se documentan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF/DPO (no aplicable en HTR). La innovación principal es el ajuste de bajo recurso sobre líneas reales para medir la transferencia desde un modelo preentrenado en glifos sintéticos o generados.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes de manuscritos hebreos históricos.
- Transcripción con decodificación greedy CTC.
- Adaptación a dominio mediante ajuste fino con pocas líneas reales (few-shot domain adaptation).
- Procesamiento de imágenes con contraste estirado (contrast-stretched), según el protocolo de evaluación declarado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión general, audio ni capacidades multimodales más allá de la lectura de líneas.
- Capacidades multilingües: no disponible; el modelo está especializado en el dominio hebreo del Pinkas.

## Casos de uso

- Investigación en HTR de bajo recurso: sirve como punto de partida para estudiar cuánto mejora un modelo preentrenado al añadir unas pocas líneas reales de un manuscrito concreto, con métricas CER/WER reproducibles.
- Transcripción asistida de registros comunitarios históricos: se puede usar para generar borradores de transcripción de líneas del Pinkas que un paleógrafo revise después, dado el elevado CER que hace inviable el uso autónomo.
- Generación de datos de entrenamiento: las predicciones del modelo (dev_predictions.tsv) pueden emplearse para análisis de errores y para construir conjuntos de pseudo-etiquetas en pipelines de HTR.
- Evaluación comparativa de estrategias de adaptación: al estar publicado con semilla fija (44) y logs de entrenamiento, permite reproducir y comparar variantes de ajuste fino en la misma serie exp42.
- Digitalización de archivos judíos históricos: integrado en un pipeline de segmentación de líneas + reconocimiento, puede priorizar qué páginas requieren revisión humana según la confianza de la salida CTC.
- Docencia y experimentación en visión por computador: ejemplo compacto (87 M de parámetros, 0,3 GB) de ViT + CTC para prácticas de HTR sin necesidad de grandes recursos de GPU.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,5772 |
| WER (Word Error Rate) | 0,9994 |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de desarrollo (no hay MMLU, HumanEval, GSM8K ni comparaciones con otros sistemas HTR).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 87,3 M de parámetros (aproximadamente 0,35 GB de pesos), más el coste de activaciones de imágenes; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son más que suficientes. También es viable en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier modelo con 4 GB o más (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: al ser un modelo de visión con safetensors, requiere cargarlo con PyTorch/Transformers o un script propio; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros sistemas HTR (como TrOCR, Kraken o modelos específicos de manuscritos hebreos), ni datos de rendimiento de alternativas en el mismo corpus.

## Limitaciones y advertencias

- Rendimiento muy bajo en el conjunto de desarrollo: CER 0,5772 y WER 0,9994 implican que la práctica totalidad de las palabras se transcriben mal; no es apto para producción sin revisión humana intensiva.
- Entrenamiento con solo 12 líneas reales de una página de adaptación: alto riesgo de sobreajuste y de escasa generalización a otras páginas, escribas o manuscritos.
- Sesgos conocidos: no documentados; el modelo está limitado al dominio del Pinkas Dataset y a la escritura hebrea histórica representada en él.
- Riesgo de alucinación: en CTC no aplica en el sentido de los LLM, pero sí puede producir secuencias de caracteres plausibles pero incorrectas en zonas degradadas de la imagen.
- Limitaciones de contexto o idioma: no disponible; no hay evidencia de soporte fuera del hebreo manuscrito del corpus.
- Restricciones de licencia: el modelo se publica bajo MIT, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que exige atribución en usos derivados de los datos.
- Caveats para producción: sin pipeline declarado, sin variantes cuantizadas y con métricas de desarrollo muy pobres; debe considerarse un artefacto de investigación, no un componente listo para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k1p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/record/3236201 (referencia citada en la model card; URL exacta no verificada en la información disponible)
