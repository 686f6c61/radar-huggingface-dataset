# Kaspar/arbitration_best_model_modernbert_sentence

## Resumen

El modelo `Kaspar/arbitration_best_model_modernbert_sentence` es un clasificador binario de frases especializado en detectar cláusulas de arbitraje dentro de los términos de servicio de plataformas en línea. Lo desarrolla el usuario Kaspar y se obtiene mediante fine-tuning del modelo base `answerdotai/ModernBERT-base`, un transformer encoder de la familia ModernBERT. La tarea que resuelve es concreta: dada una frase aislada, el modelo predice si pertenece (etiqueta 1) o no (etiqueta 0) a una cláusula de arbitraje.

El interés del modelo radica en su especialización y en el uso de ModernBERT, una arquitectura encoder moderna que incorpora attention lineal y ventanas de contexto ampliadas respecto a BERT clásico, lo que permite procesar frases largas con eficiencia. Con 149.606.402 parámetros totales, se posiciona en el rango de los encoders base y es adecuado para despliegues de inferencia ligeros.

El modelo se publicó en noviembre de 2026, cuenta con 41 descargas y no dispone de licencia declarada ni de idiomas especificados en la información proporcionada. Su pipeline declarado es `text-classification` y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base ModernBERT-base, sin confirmar en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | answerdotai/ModernBERT-base |
| Tamano del repo | 1.2 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `answerdotai/ModernBERT-base`, un transformer encoder de tipo BERT modernizado. ModernBERT introduce mejoras sobre los encoders clásicos, como attention lineal y ventanas de contexto ampliadas, aunque la información proporcionada no detalla la configuración exacta de capas ni la longitud de contexto efectiva del modelo resultante. Al tratarse de una tarea de clasificación de frases, la cabeza de salida es una capa de clasificación binaria sobre el token de agregación.

El entrenamiento se realizó sobre el conjunto `arbitration_annotations.csv`, compuesto por frases etiquetadas por modelos Claude, con una etiqueta por frase distinta. El conjunto de entrenamiento contiene 1301 ejemplos y el de test 230 ejemplos, equivalente al 15 % de las frases distintas. No se especifica el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un fine-tuning supervisado de clasificación. Los hiperparámetros de aplicación del modelo se documentan en el archivo `classifier_config.json` del repositorio.

## Capacidades

- Clasificación binaria de frases: predice si una frase pertenece a una cláusula de arbitraje (etiqueta 1) o no (etiqueta 0).
- Procesamiento de frases individuales como entrada; no está diseñado para documentos completos en una sola pasada.
- Detección de lenguaje legal específico de términos de servicio de plataformas en línea.
- Inferencia compatible con `text-embeddings-inference` y endpoints, según los tags del repositorio.
- No dispone de capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Moderación y auditoría de términos de servicio: el modelo permite filtrar automáticamente frases candidatas a cláusulas de arbitraje en contratos de plataformas, reduciendo la revisión manual a los casos positivos detectados.
- Extracción de cláusulas para bases de datos legales: integrado en un pipeline que segmenta documentos en frases y aplica el clasificador, se pueden construir índices de cláusulas de arbitraje para estudios comparativos entre plataformas.
- Cumplimiento normativo y revisión de contratos: equipos legales pueden usar el modelo como primera pasada para identificar cláusulas de resolución de disputas antes de una revisión humana detallada.
- Investigación académica sobre términos de servicio: permite cuantificar la prevalencia de cláusulas de arbitraje en corpus de políticas de plataformas a gran escala.
- Enrutamiento en asistentes legales: el modelo puede etiquetar frases de un documento para dirigirlas a módulos especializados de análisis de arbitraje o de otras cláusulas.
- Preprocesado para modelos generativos: las frases clasificadas como cláusulas de arbitraje pueden pasarse a un LLM para resumen o explicación, reduciendo el coste y el ruido del contexto enviado.
- Monitorización de cambios en políticas: al comparar versiones de términos de servicio, el clasificador ayuda a detectar nuevas frases de arbitraje introducidas por la plataforma.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas del conjunto de test del autor:

| Metrica | Valor |
|---|---|
| Accuracy | 0.961 |
| Precision | 0.938 |
| Recall | 0.923 |
| F1 | 0.93 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 149,6 millones de parámetros en precisión completa (fp32) se requieren aproximadamente 0,6 GB solo para los pesos; en fp16 o bf16, alrededor de 0,3 GB. El repo ocupa 1,2 GB, lo que sugiere pesos posiblemente en fp32 junto con otros artefactos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 4090, A100 o H100 ofrecerán un throughput muy alto pero no son necesarias.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers, text-embeddings-inference (según los tags), y servidores de inferencia compatibles con endpoints. No se confirma soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia de milisegundos por frase en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo se basa en `answerdotai/ModernBERT-base`, del que hereda arquitectura y tamaño, pero no se han publicado comparativas de rendimiento frente a alternativas de clasificación legal.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaspar/arbitration_best_model_modernbert_sentence | 149,6 M | no disponible | Clasificacion binaria de arbitraje | no disponible | Hugging Face |
| answerdotai/ModernBERT-base | no disponible en la informacion | no disponible | Encoder base | no disponible | Hugging Face |
| Alternativas de clasificacion legal | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el dataset de entrenamiento fue etiquetado por modelos Claude, por lo que el clasificador puede heredar los sesgos y errores de anotación de esos modelos, además de estar limitado a la distribución de frases de los términos de servicio usados.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir falsos positivos y falsos negativos; las métricas reportadas (F1 de 0,93) indican que un porcentaje no despreciable de frases se clasifica incorrectamente.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el entrenamiento parece centrado en términos de servicio en inglés, aunque no se confirma. El modelo procesa frases individuales, no documentos completos.
- Restricciones de licencia: la licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Caveats para producción: el conjunto de test es pequeño (230 ejemplos) y el modelo tiene pocas descargas y ningún like, lo que sugiere escasa validación externa. No se han publicado evaluaciones independientes ni comparativas con alternativas.
- Dependencia del preprocesado: el rendimiento depende de cómo se segmenten las frases y de la configuración indicada en `classifier_config.json`, que debe aplicarse tal como se documenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaspar/arbitration_best_model_modernbert_sentence
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
