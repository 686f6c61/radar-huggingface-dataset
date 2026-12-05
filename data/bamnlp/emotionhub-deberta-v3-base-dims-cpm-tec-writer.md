# bamnlp/emotionhub-deberta-v3-base-dims-cpm-tec-writer

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-dims-cpm-tec-writer` es un clasificador de texto multi-etiqueta especializado en el análisis de dimensiones emocionales según el Component Process Model (CPM) de Scherer. Lo desarrolla el equipo bamnlp (vinculado al sitio emotionanalysis.de) y parte del modelo base `microsoft/deberta-v3-base`, sobre el que se añaden cabezas de salida específicas para predecir cinco componentes emocionales: cognitivo, neurofisiológico, motivacional, expresión motora y sentimiento subjetivo. El modelo resuelve la tarea de descomponer una emoción en sus componentes teóricos, en lugar de limitarse a una etiqueta categórica como "alegría" o "miedo".

La relevancia de este modelo radica en su enfoque granular: en lugar de clasificar emociones en categorías discretas, devuelve probabilidades continuas (en el rango 0..1) para cada componente del CPM, lo que permite un análisis más matizado en investigación psicológica, análisis de discurso o estudios de corpus. Está entrenado exclusivamente sobre el corpus CPM-TEC (writer) de Casel, Heindl y Klinger (2021), por lo que su ámbito de aplicación es acotado.

Se trata de un modelo pequeño (184,4 millones de parámetros, repo de 0,4 GB), con contexto de 256 tokens en el ejemplo de uso, licencia CC BY 4.0 y únicamente idioma inglés. No es un modelo generativo ni conversacional: es un extractor de características emocionales para clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabezas de clasificación lineales adicionales |
| Parametros totales | 184.422.913 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (en el ejemplo de uso; truncation=True, max_length=256) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; el ejemplo usa .float()) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (modelo) + heads.pt (cabezas de salida en PyTorch) + card.json |

## Arquitectura y entrenamiento

El modelo se construye sobre `microsoft/deberta-v3-base`, un transformer encoder de tipo DeBERTa-v3 con atención desacoplada y embedding de posiciones relativas. Sobre la representación del primer token (hidden_states[-1][:, 0]) se aplican cabezas de salida independientes, una por tarea de dimensiones emocionales. Cada cabeza es un pequeño perceptrón: Dropout(0.1) → Linear(hidden_size, hidden_size) → Tanh → Dropout(0.1) → Linear(hidden_size, n_dims), seguido de una sigmoid que devuelve valores en 0..1. Las cabezas se distribuyen en el fichero `heads.pt` y la configuración de dimensiones en `card.json`.

El entrenamiento se realizó sobre un único corpus: CPM-TEC (writer), de Casel, Heindl y Klinger (2021), presentado en KONVENS. La semilla de entrenamiento indicada es 13. No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF/DPO (no procede en un clasificador). La puntuación de validación reportada es de 0,755 (Pearson r para dimensiones valoradas, macro-F1 para las de sí/no).

## Capacidades

- Clasificación multi-etiqueta de dimensiones emocionales: devuelve probabilidades (0..1) para los componentes cognitivo, neurofisiológico, motivacional, expresión motora y sentimiento subjetivo.
- Análisis de texto en inglés a nivel de frase o fragmento corto (hasta 256 tokens).
- Extracción de representaciones del primer token para alimentar cabezas personalizadas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (solo inglés).
- No dispone de modo thinking, visión ni audio.
- No es un modelo generativo: no produce texto libre.

## Casos de uso

- Análisis psicológico de corpus: procesar transcripciones o textos narrativos (por ejemplo, relatos de sueños, como en el ejemplo de la model card) para cuantificar la presencia de cada componente emocional del CPM y estudiar perfiles emocionales en muestras.
- Investigación en lingüística computacional: anotar automáticamente corpus con dimensiones emocionales granulares para comparar con anotaciones humanas o construir datasets aumentados.
- Análisis de discurso en redes sociales o foros: detectar componentes motivacionales o cognitivos en textos cortos en inglés para estudios de opinión o salud mental (con las cautelas éticas correspondientes).
- Filtrado y priorización de contenido: clasificar grandes volúmenes de texto corto por intensidad de sentimiento subjetivo o expresión motora para enrutar casos a revisión humana.
- Evaluación de materiales educativos o terapéuticos: medir la carga emocional de textos (por ejemplo, ejercicios de escritura) según el marco CPM.
- Baseline en pipelines de investigación: servir como extractor de características emocionales previo a modelos más complejos o a análisis estadísticos, gracias a su pequeño tamaño y a la disponibilidad de pesos en safetensors.
- Análisis de narrativas de sueños o diarios: el ejemplo de la model card sugiere su uso en textos introspectivos cortos en inglés, donde el componente neurofisiológico y el sentimiento subjetivo son relevantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la puntuación de validación: 0,755 (Pearson r para dimensiones valoradas, macro-F1 para las de sí/no) sobre el corpus CPM-TEC (writer).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB en fp32 (184 M de parámetros); menos de 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); también funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (según tags), endpoints compatibles; no se indica soporte explícito para vLLM, llama.cpp u Ollama (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-cpm-tec-writer | 184 M | 256 tokens (ejemplo) | Clasificación multi-etiqueta de dimensiones CPM | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens (típico) | Modelo base encoder | MIT | Hugging Face |
| Modelos de emoción categórica basados en RoBERTa/BERT | ~110-125 M | 512 tokens | Clasificación de emociones discretas | variable | Hugging Face |

No se dispone en la información proporcionada de resultados comparativos de rendimiento frente a alternativas. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (CPM-TEC writer), lo que limita su generalización a otros dominios o géneros textuales.
- Solo admite inglés; no se ha validado en otros idiomas.
- Ventana de contexto corta en el ejemplo de uso (256 tokens); textos más largos se truncan.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones poco calibradas fuera de la distribución de entrenamiento.
- Posibles sesgos derivados del corpus de anotación (anotadores, temática, demografía), no documentados en la información disponible.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar los papers del corpus de entrenamiento (Casel, Heindl y Klinger, 2021).
- El uso requiere cargar manualmente `heads.pt` y `card.json` además del modelo; no es un pipeline estándar de `transformers` listo para usar sin código adicional.
- No apto para diagnóstico clínico ni para decisiones automatizadas de alto riesgo sin supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-cpm-tec-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Sitio del proyecto: https://emotionanalysis.de
- Paper del corpus: Casel, Heindl, Klinger (2021). Emotion Recognition under Consideration of the Emotion Component Process Model. KONVENS.
