# muscgab/modernbert-large-japanese-manga-char

## Resumen

modernbert-large-japanese-manga-char es un modelo de lenguaje enmascarado (masked LM) a nivel de carácter para japonés, especializado en texto de manga, anime y videojuegos (ACG). Lo desarrolla el usuario muscgab y parte de tohoku-nlp/bert-large-japanese-char-v2, un encoder BERT grande de Tohoku NLP, sobre el que se aplica preentrenamiento continuado primero con la arquitectura BERT original y después tras convertir los pesos a la arquitectura ModernBERT. El resultado es un encoder de 24 capas, tamaño oculto 1024, 16 cabezas y FFN de 4096, con unos 424 millones de parámetros y un vocabulario de 19.456 entradas donde cada token corresponde a un único carácter.

El modelo resuelve la predicción de tokens enmascarados en texto japonés conversacional y de ficción, un dominio en el que los encoders generalistas rinden peor por la presencia de jerga, onomatopeyas, variantes de escritura y diálogo informal. Su ventana máxima es de 256 posiciones, incluyendo los tokens especiales [CLS] y [SEP], y los pesos se distribuyen en bfloat16 en un único archivo safetensors de aproximadamente 0,8 GB.

Es relevante para tareas de NLP japonés centradas en narrativa y diálogo: resolución de referencias, normalización de texto, detección de errores tipográficos o caracteres confundibles y evaluación de fluidez en corpus ACG. La licencia es Apache-2.0, heredada del modelo base, y el repositorio incluye además una cabeza opcional de detección de tokens reemplazados (RTD) procedente de la etapa final de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), 24 capas, hidden size 1024, 16 cabezas, FFN 4096 |
| Parametros totales | 423.695.360 (aprox. 424M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 posiciones, incluyendo [CLS] y [SEP] |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors en bfloat16; rtd_head.safetensors opcional) |
| Vocabulario | 19.456 entradas, un carácter por token |
| Tarea | fill-mask (masked LM) |
| Modelo base | tohoku-nlp/bert-large-japanese-char-v2 |
| Libreria | transformers (probado con 4.48) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT de 24 capas con tamaño oculto 1024, 16 cabezas de atención y FFN de 4096, adaptado a un vocabulario carácter a carácter de 19.456 entradas. El entrenamiento se organizó en tres etapas. La primera consistió en preentrenamiento continuado sobre la arquitectura BERT original partiendo de bert-large-japanese-char-v2, con unos 3.600 millones de caracteres de texto ACG. La segunda convirtió los pesos a la arquitectura ModernBERT y continuó el entrenamiento con aproximadamente 4.300 millones de caracteres adicionales. La tercera etapa, la final, procesó 17.700 millones de caracteres nuevos entre el paso 78.016 y el 372.950, ejecutada sobre dos NPU Ascend 910B3; los pesos publicados son la media móvil exponencial (EMA) en el paso 372.950.

Los datos de la etapa final combinan el corpus ACG con líneas de diálogo extraídas de Novels-23M, mezcladas 1:1 por caracteres. El 30% de los segmentos ACG se dividen en frases sueltas y los segmentos se remuestrean por longitud; el corpus ACG se agotó a mitad de etapa y parte de él se vio por segunda vez. El objetivo es masked LM con 30% de enmascaramiento y esquema 80/10/10, al que se añaden dos términos auxiliares: uno con peso 0,2 que plantea una elección por pares entre caracteres visualmente confundibles, y otro con peso 0,5 de detección de tokens reemplazados aplicado al 20% de los segmentos. La optimización usó AdamW con tasa de aprendizaje constante de 1e-4 sin decaimiento, 65.536 tokens por paso y ventanas de 256 caracteres.

## Capacidades

- Predicción de tokens enmascarados (fill-mask) a nivel de carácter en texto japonés, incluyendo diálogo informal y narrativa ACG.
- Modelado de lenguaje bidireccional útil para puntuación de fluidez de frases mediante métricas de verosimilitud como PLL-word-l2r.
- Detección de tokens reemplazados mediante la cabeza RTD opcional incluida en el repositorio.
- Discriminación entre caracteres visualmente confundibles (kanji similares, variantes de voicing y kana pequeños), reforzada explícitamente durante el entrenamiento.
- Manejo de onomatopeyas, jerga y registros propios de manga, anime y videojuegos, gracias al corpus de preentrenamiento.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un encoder masked LM, no un modelo generativo instruido.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.
- Capacidad multilingüe limitada al japonés; no se documenta soporte de otros idiomas.

## Casos de uso

- Corrección y normalización de texto japonés en pipelines editoriales de manga: el modelo permite detectar caracteres anómalos o mal transcritos en OCR de bocadillos, puntuando candidatos con fill-mask y eligiendo el de mayor verosimilitud.
- Puntuación de fluidez en corpus de diálogo: usando la métrica PLL-word-l2r descrita por el autor, se puede ordenar o filtrar frases generadas o traducidas en proyectos de localización de manga y videojuegos.
- Detección de errores tipográficos y confusiones de kanji: la cabeza RTD y el término auxiliar de pares confundibles permiten construir un clasificador de tokens sospechosos en textos de ficción.
- Anonimización y etiquetado de entidades en guiones: el encoder sirve como base para fine-tuning de NER o clasificación de tokens sobre diálogo ACG, aprovechando su vocabulario carácter a carácter para nombres propios poco frecuentes.
- Recuperación de texto y búsqueda semántica en archivos de manga: los embeddings del encoder pueden alimentar un índice vectorial para localizar pasajes similares en corpus de guiones, con la limitación de dividir documentos en ventanas de 256 caracteres.
- Evaluación automática de traducciones de japonés a otros idiomas: calcular la verosimilitud del texto japonés de referencia frente a variantes candidatas ayuda a detectar traducciones que suenan antinaturales en el registro ACG.
- Filtrado de calidad en datasets de narrativa: puntuar líneas de diálogo extraídas de fuentes masivas (por ejemplo, Novels-23M) para descartar fragmentos corruptos o con caracteres extraños antes de usarlos en entrenamiento.

## Benchmarks y rendimiento

El autor publica un benchmark de cloze de opción múltiple construido a partir del diálogo de Manga109-s, con dos tareas de 5.000 ítems cada una sobre cuadros de texto reservados de 10 títulos no usados en la selección del modelo. Cada ítem tiene la respuesta original y tres distractores aleatorios con la misma categoría gramatical, escritura, longitud y banda de frecuencia; se excluyen caracteres parecidos, variantes de voicing y kana pequeños, y sinónimos. La puntuación se realiza con PLL-word-l2r y el nivel de azar es 0,25. Los resultados numéricos se presentan en las figuras del repositorio (cloze_vs_public_models.png, cloze_training_history.png, cloze_final_stage.png y dev_mlm_loss.png), pero los valores concretos no están disponibles en el texto de la información proporcionada.

| Benchmark | Resultado |
|---|---|
| Cloze de palabra (Manga109-s, 5.000 ítems) | cifra no disponible en el texto; ver figura cloze_vs_public_models.png |
| Cloze de carácter (Manga109-s, 5.000 ítems) | cifra no disponible en el texto; ver figura cloze_vs_public_models.png |
| JGLUE u otros benchmarks de dominio general | no evaluado |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,85 GB solo para pesos (424M parámetros), más memoria para activaciones y el vocabulario; en la práctica, menos de 2 GB con lotes pequeños.
- En cuantización de 8 bits cabría en torno a 0,5 GB y en 4 bits alrededor de 0,3 GB, aunque el autor no publica versiones cuantizadas ni recetas de cuantización.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090). Para entrenamiento o fine-tuning a gran escala se recomiendan A100, H100 o NPU Ascend 910B3, esta última usada por el autor.
- Cabe holgadamente en GPU consumer; también puede ejecutarse en CPU para inferencia de un solo ejemplo, dado el tamaño reducido del modelo.
- Opciones de despliegue: transformers (probado con 4.48) es la vía documentada; al ser un encoder masked LM, no es compatible de forma directa con motores de generación como vLLM o TGI para chat, aunque puede servirse como modelo de embeddings o de clasificación de tokens con infraestructura estándar. No se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-large-japanese-manga-char | 424M | 256 caracteres | Masked LM carácter, dominio ACG | Apache-2.0 | Hugging Face |
| tohoku-nlp/bert-large-japanese-char-v2 | no disponible en la información | no disponible en la información | Masked LM carácter, japonés general | no disponible en la información | Hugging Face |
| Encoders japoneses públicos incluidos en la figura cloze_vs_public_models.png | no disponible | no disponible | Masked LM | no disponible | Hugging Face |

La comparación cuantitativa con encoders japoneses públicos se presenta únicamente en la figura cloze_vs_public_models.png del repositorio; los valores numéricos no están disponibles en el texto proporcionado. El modelo base bert-large-japanese-char-v2 es la referencia natural, ya que este modelo parte de él y lo especializa en ACG.

## Limitaciones y advertencias

- Ventana máxima de 256 caracteres: cualquier entrada más larga debe dividirse en fragmentos, lo que rompe la coherencia en documentos extensos.
- El benchmark de cloze cubre solo 10 títulos de manga y se generó automáticamente, por lo que algunos distractores podrían ser también aceptables; los ítems no fueron verificados manualmente.
- No se ha evaluado en benchmarks de dominio general como JGLUE, así que su rendimiento fuera del dominio ACG es desconocido.
- El texto de Manga109-s se eliminó del entrenamiento de la etapa final por coincidencia exacta, pero este filtrado no se comprobó en las etapas anteriores, lo que introduce un posible riesgo de contaminación del benchmark.
- Las fuentes del corpus ACG no están completamente documentadas; Novels-23M se distribuye bajo Apache-2.0 para uso de aprendizaje automático.
- Manga109 contiene obras de hace unos 40 años y parte de su contenido puede resultar inapropiado según los estándares actuales.
- Riesgo de alucinación y sesgos: al ser un masked LM, no genera texto libre, pero sus predicciones pueden reflejar sesgos presentes en el corpus ACG y en Novels-23M, no documentados por el autor.
- El repositorio no incluye todavía el normalizador de texto ni un tokenizer de transformers; el ejemplo de uso mapea caracteres a ids manualmente, lo que complica la integración en producción.
- Los ids desde 19.445 en adelante no se usan y deben excluirse de las predicciones.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus de entrenamiento subyacentes antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muscgab/modernbert-large-japanese-manga-char
- Modelo base: https://huggingface.co/tohoku-nlp/bert-large-japanese-char-v2
- Paper de PLL-word-l2r (Kauf e Ivanova, 2023): https://arxiv.org/abs/2305.10588
- Paper de Manga109 (Aizawa et al., IEEE MultiMedia 2020): https://doi.org/10.1109/mmul.2020.2987895
- Paper de Manga109-v2026 (Baek et al., ICML Workshop 2026): referencia bibliográfica incluida en la model card, sin URL en la información proporcionada
