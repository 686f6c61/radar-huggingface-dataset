# cyttic/exp42-crnn-p3augft-aug-f0k3p-seed43

## Resumen

`cyttic/exp42-crnn-p3augft-aug-f0k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita histórica, concretamente en las líneas del conjunto de datos Pinkas (registros manuscritos en hebreo de época moderna temprana). Lo desarrolla el usuario de Hugging Face `cyttic` como parte de una serie experimental interna (exp42) orientada a la transcripción automática de manuscritos hebreos antiguos.

Técnicamente es una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, derivada mediante fine-tuning del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`. Cuenta con 5.329.926 parámetros totales, no emplea arquitectura MoE y se distribuye en formato `safetensors`.

Su relevancia es limitada pero específica: no es un modelo de propósito general ni un LLM, sino un componente de lectura de imagen a texto destinado a proyectos de digitalización de archivos históricos en hebreo, con métricas de desarrollo de CER 0,1531 y WER 0,4893 sobre 108 líneas de tres páginas. La publicación se restringe a uso no comercial por licencia CC BY-NC-SA 4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura línea a línea, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles en metadatos; el modelo está orientado a escritura manuscrita hebrea (Pinkas) según la model card |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (repo con `model.safetensors`, `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico CRNN-CTC: extracción de características convolucionales sobre la imagen de una línea de texto, modelado secuencial recurrente (RNN) y cabecera CTC para alineamiento sin segmentación explícita a nivel de carácter. Se obtiene por ajuste fino de un modelo previo preentrenado o preajustado (`exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`), dentro de la run identificada como `crnn_f0k3p_p3augft_aug_s43` con semilla 43.

Los datos de ajuste son reducidos: 108 líneas reales del corpus Pinkas pertenecientes a tres páginas de adaptación. El entrenamiento incorpora aumentación de datos activa mediante el módulo `exp42_pinkas/pinkas_augment.py`, con un pliegue de rotación (A1 rotation fold 0). Las páginas retenidas para validación son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. El corpus original proviene de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC BY 4.0).

## Capacidades

- Transcripción de imagen de línea manuscrita a secuencia de caracteres mediante CRNN + CTC.
- Reconocimiento de escritura manuscrita histórica en hebreo correspondiente al dominio Pinkas (registros y actas manuscritas).
- Salida a nivel de línea con decodificación greedy, según las métricas reportadas en la model card.
- Evaluación reproducible con métricas CER y WER sobre páginas de desarrollo (CER 0,1531, WER 0,4893 en 108 líneas, con contraste estirado).
- No dispone de generación de texto libre, razonamiento, tool calling, agentes, capacidades multimodales de audio ni ventana de contexto textual: es exclusivamente un lector de imagen a texto.

## Casos de uso

- Digitalización de archivos Pinkas: el modelo convierte cada línea escaneada de registros manuscritos hebreos en transcripción con un CER de 0,1531 sobre el conjunto de validación, útil como primer paso de un pipeline de indexación archivística.
- Reconstrucción de libros de actas comunitarios: al ser un CRNN-CTC entrenado sobre líneas de Pinkas, permite transcribir secuencialmente páginas completas siempre que se aplique un detector de líneas previo.
- Investigación en reconocimiento de escritura histórica: sirve como punto de partida para fine-tuning adicional (embebido en un 5,3 M de parámetros) con textos manuscritos similares de época moderna temprana.
- Comparación de técnicas de aumentación: la propia model card cita un módulo de aumentación (`pinkas_augment.py`) y rotación, por lo que el checkpoint puede replicarse en experimentos de ablación sobre OCR manuscrito.
- Búsqueda e indexación de archivos: integrado en un pipeline de OCR → corrección → indexado, permite construir índices de términos y nombres sobre manuscritos hasta ahora no transcritos.
- Reproducción de benchmarks de OCR histórico: el repo incluye `results.json` y `dev_predictions.tsv`, que permiten comparar directamente futuros modelos contra este punto de referencia (CER 0,1531, WER 0,4893).
- Aplicación educativa y de preservación cultural: transcripción asistida de documentos hebreos antiguos en proyectos de memoria histórica, con revisión humana posterior dado el WER del 0,4893.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,1531 | Dev (3 páginas, 108 líneas) | Contraste estirado, decodificación greedy |
| WER | 0,4893 | Dev (3 páginas, 108 líneas) | Contraste estirado, decodificación greedy |

No se han publicado resultados de benchmarks en la información disponible para comparaciones estándar (MMLU, HumanEval, GSM8K u otras), al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 millones de parámetros y formato safetensors es previsible que el peso del modelo occupe unos 21 MB en precisión de 32 bits, aunque el dato no está confirmado en los metadatos.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser sobrada para 5,3 M de parámetros; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, según el recuento de parámetros, aunque no hay confirmación explícita de compatibilidad numerada en la model card.
- Opciones de despliegue: no se citan en la información; al ser un CRNN-CTC y no un transformer, no está claro el soporte en vLLM, TGI o llama.cpp. Requerirá probablemente inferencia mediante PyTorch con el código del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-f0k3p-seed43 | CRNN-CTC (OCR manuscrito) | 5.329.926 | no aplica | CC BY-NC-SA 4.0 | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k (precursor) | CRNN-CTC (OCR manuscrito) | no disponible | no aplica | no disponible | Hugging Face |
| Otros sistemas de OCR de escritura histórica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas numéricas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas. Es un impedimento importante para despliegue en producción comercial.
- El WER de 0,4893 en desarrollo indica que aproximadamente la mitad de las palabras se transcriben incorrectamente en el conjunto de validación; requiere revisión humana o corrección postprocessing para uso real.
- Modelo entrenado sobre solo 108 líneas reales de tres páginas: alta probabilidad de sobreajuste y baja generalización a otros estilos de escritura, otros copistas o páginas fuera del dominio de Pinkas.
- El dominio es específico: escritura manuscrita hebrea de libros Pinkas. Otros idiomas, alfabetos o documentos impresos están fuera de su ámbito.
- Riesgo de alucinación entendido como error de transcripción: las cabeceras CTC no garantizan caracteres reales, y el postprocesado puede introducir texto inexistente en el manuscrito.
- No hay información sobre tipos de cuantización, pipeline oficial en Hugging Face (`pipeline: no disponible`), idiomas soportados, sesgos específicos ni compatibilidad de despliegue en motores estándar.
- Los archivos del repo ocupan 0.0 GB según el Hub, coherente con un checkpoint pequeño, pero no se ha verificado el contenido exacto de todos los ficheros.
- Sin descargas ni likes registrados en el Hub en la fecha de consulta: no hay evidencia pública de uso ni validación por parte de terceros.
- No se han publicado condiciones de uso adicionales ni avisos sobre sesgos; conviene asumir los sesgos propios de los datos de entrenamiento (manuscritos históricos europeos/sefardíes) sin caracterización detallada.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f0k3p-seed43
- Dataset citado (Pinkas, Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC BY 4.0): referencia en la model card, sin enlace directo disponible en la información proporcionada.
