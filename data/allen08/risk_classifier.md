# Allen08/risk_classifier

## Resumen

`risk_classifier` es un modelo de clasificación de texto obtenido mediante fine-tuning de `google/muril-base-cased`, un transformer BERT multilingüe entrenado originalmente sobre 17 idiomas indios. El autor, identificado como Allen08, lo publica bajo licencia Apache 2.0 con el propósito declarado de clasificar texto en categorías de riesgo, aunque la model card no especifica las etiquetas concretas ni el dominio de aplicación.

El modelo conserva la arquitectura encoder-only de MuRIL (237,6 millones de parámetros) y añade una cabeza de clasificación para producir predicciones sobre secuencias de texto. Su relevancia práctica radica en que parte de un backbone con cobertura de idiomas del subcontinente indio, lo que lo hace potencialmente útil en escenarios de moderación de contenido o evaluación de riesgo en entornos multilingües donde los modelos basados exclusivamente en inglés rinden peor.

La información publicada es escasa: la model card es la generada automáticamente por el `Trainer` de Hugging Face y no documenta el dataset de entrenamiento, las etiquetas, los usos previstos ni las limitaciones. Los resultados declarados en el conjunto de evaluación son una accuracy de 0,9022 y un Macro F1 de 0,9029, con una pérdida de validación de 0,4248 tras 6 épocas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT, base de MuRIL) |
| Parámetros totales | 237.558.531 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (MuRIL base usa típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el modelo base MuRIL cubre 17 idiomas indios más inglés; el fine-tuning no documenta idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `google/muril-base-cased`, un encoder BERT-base con vocabulario ampliado para lenguas indias y representaciones que combinan texto transliterado. Sobre ese backbone se ha entrenado una cabeza de clasificación de secuencias con el `Trainer` de Hugging Face. Los hiperparámetros documentados son: learning rate 2e-5, batch de entrenamiento 16, batch de evaluación 32, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal, 6 épocas y semilla 42.

No se documenta el dataset de entrenamiento (la model card indica "None dataset"), el número de tokens, la composición de los datos, el número de etiquetas ni si hubo técnicas de alineación como RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá del fine-tuning estándar. Las versiones de framework declaradas son Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto: produce una etiqueta de clase por secuencia de entrada, orientada a la evaluación de riesgo según el nombre del modelo.
- Codificación contextual multilingüe: hereda del backbone MuRIL la capacidad de procesar texto en lenguas indias y en inglés, aunque el fine-tuning puede haber reducido esa cobertura.
- Extracción de embeddings: al ser un encoder BERT, puede usarse para obtener representaciones vectoriales de texto (no documentado por el autor).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo thinking, visión ni audio.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Moderación de contenido en plataformas: el modelo puede clasificar mensajes o publicaciones en categorías de riesgo para priorizar la revisión humana, aprovechando su accuracy declarada del 90 % en el conjunto de evaluación.
- Evaluación de riesgo en atención al cliente: clasificar transcripciones o correos entrantes para enrutar los casos de mayor riesgo a equipos especializados.
- Filtrado de comentarios en comunidades multilingües: el backbone MuRIL permite procesar texto en lenguas indias donde los clasificadores solo-inglés fallan.
- Triaje de documentos en pipelines de compliance: etiquetar documentos o comunicaciones internas según su nivel de riesgo antes de una revisión manual.
- Señalización previa en sistemas de revisión humana: usar la predicción como primera capa de filtrado para reducir el volumen que llega a los revisores.
- Clasificación de reseñas o feedback de usuarios: detectar contenido de riesgo en encuestas y formularios abiertos para su escalado.
- Componente en pipelines de Hugging Face Inference Endpoints: el tag `endpoints_compatible` y `text-embeddings-inference` indica que puede desplegarse en la infraestructura gestionada de Hugging Face.

## Benchmarks y rendimiento

La model card declara resultados en el conjunto de evaluación, pero no se especifica qué dataset ni qué etiquetas se usaron, por lo que no son comparables con benchmarks públicos estándar.

| Métrica | Valor |
|---|---|
| Loss (evaluación) | 0,4248 |
| Accuracy | 0,9022 |
| Macro F1 | 0,9029 |

Evolución por época según la model card:

| Época | Validation loss | Accuracy | Macro F1 |
|---|---|---|---|
| 1 | 0,9685 | 0,75 | 0,7415 |
| 2 | 0,7710 | 0,8587 | 0,8570 |
| 3 | 0,6240 | 0,8659 | 0,8671 |
| 4 | 0,4845 | 0,9094 | 0,9104 |
| 5 | 0,4465 | 0,8986 | 0,8992 |
| 6 | 0,4248 | 0,9022 | 0,9029 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,95 GB solo para pesos (237,6 M de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica, alrededor de 1,5-2 GB.
- VRAM estimada en fp16: aproximadamente 0,5 GB para pesos, con un total práctico en torno a 1 GB.
- Cabe en cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en CPU para lotes pequeños.
- GPU recomendadas para throughput alto: A100, H100, L4 o T4 para despliegues por lotes; RTX 4090 para desarrollo local.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (TEI), Hugging Face Inference Endpoints, ONNX Runtime y `optimum`. No se documenta soporte de llama.cpp ni Ollama, que no aplican a un encoder de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada. Por su tamaño (BERT-base), se espera latencia de milisegundos en GPU moderna para secuencias cortas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el propio backbone `google/muril-base-cased` (237,6 M de parámetros, Apache 2.0, encoder multilingüe para lenguas indias) es el punto de partida natural, pero no se han publicado métricas comparativas entre ambos en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Allen08/risk_classifier | 237,6 M | no disponible | Apache 2.0 | Hugging Face |
| google/muril-base-cased | 237,6 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de clasificación de riesgo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni las etiquetas, por lo que se desconoce qué categorías de riesgo distingue y en qué dominio fue entrenado.
- Riesgo de sobreajuste al dominio de entrenamiento: sin información sobre la composición de los datos, no puede garantizarse la generalización a otros contextos.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador, no un generador), pero sí existe riesgo de clasificaciones erróneas con alta confianza en entradas fuera de distribución.
- Sesgos desconocidos: al no documentarse los datos de entrenamiento, no puede evaluarse el sesgo demográfico, lingüístico o de dominio.
- Cobertura de idiomas incierta: el backbone MuRIL cubre lenguas indias, pero el fine-tuning podría haber degradado el rendimiento en idiomas no representados en el dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El tamaño del repositorio (12,4 GB) es desproporcionado para un modelo de 237,6 M de parámetros, lo que sugiere que contiene artefactos adicionales (checkpoints intermedios, logs) no documentados; conviene revisar los ficheros antes de descargar.
- Sin métricas de benchmarks estándar ni evaluación independiente, la fiabilidad en producción no está validada más allá del conjunto de evaluación del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Allen08/risk_classifier
- Modelo base: https://huggingface.co/google/muril-base-cased
- Paper de MuRIL (Khan et al., 2021): https://arxiv.org/abs/2103.10730
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
