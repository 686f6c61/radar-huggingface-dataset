# Jidi1997/BallotGate-ModernBERT

## Resumen

BallotGate-ModernBERT es un modelo de clasificación de texto basado en ModernBERT, desarrollado por Jidi1997 y afinado sobre el checkpoint `ai-law-society-lab/CaseLawModernBERT-base`. Su tarea es clasificar cartas de respuesta de la División de Finanzas Corporativas de la SEC de EE. UU. bajo la Regla 14a-8 en tres categorías: `inclusion` (la SEC no acepta la exclusión de la propuesta del accionista), `exclusion` (la SEC acepta la exclusión o concede alivio no-action) y `other` (cartas retiradas, moot, denegaciones de reconsideración, `no_view`, resoluciones múltiples y cartas de subsanación de 7 días).

El modelo tiene 149.607.171 parámetros y una ventana de contexto de 2048 tokens, suficiente para procesar cartas completas de 1 a 3 páginas en PDF. Se entrenó sobre un corpus de 5.008 paquetes de la SEC con etiquetas débilmente supervisadas generadas mediante extracción por expresiones regulares, e incorpora técnicas de aumento de datos y calibración (cue dropout probabilístico, augmentación de ruido OCR y temperature scaling en validación).

Su relevancia radica en que automatiza el análisis de un volumen alto de cartas regulatorias donde un baseline por regex funciona bien en plantillas estándar pero colapsa ante variaciones de formato o ruido OCR, mientras que este modelo mantiene Macro-F1 entre 0,9935 y 1,0000 en pruebas de estrés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.607.171 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ai-law-society-lab/CaseLawModernBERT-base`, un encoder ModernBERT especializado en texto legal, con `reference_compile = False` y `max_length = 2048`. Se trata de un modelo de clasificación de secuencias con cabeza de tres clases (`inclusion` = 0, `exclusion` = 1, `other` = 2).

El entrenamiento se realizó sobre 5.008 paquetes de la SEC (4.006 de entrenamiento, 501 de validación y 501 de test público en `BallotGate-Bench`), con etiquetas generadas por extracción regex, no anotación humana línea a línea. Se aplicaron tres técnicas destacables: cue dropout probabilístico que enmascara las cinco frases estándar de disposición en un subconjunto de filas para forzar al modelo a leer el razonamiento sustantivo; augmentación con ruido OCR realista (guiones de salto de línea, tokens partidos, confusión `l`/`I`/`1`); y temperature scaling post-hoc sobre los logits usando el conjunto de validación. El corpus tiene redacción de PII (10.813 correos, 2.054 teléfonos y 4.828 direcciones) y un solapamiento 5-gram Jaccard medio train-test de 0,4943.

## Capacidades

- Clasificación de cartas completas de respuesta de la SEC bajo la Regla 14a-8 en tres clases (`inclusion`, `exclusion`, `other`).
- Manejo de documentos largos de hasta 2048 tokens, adecuado para cartas de 1 a 3 páginas.
- Robustez ante ruido OCR y variaciones de formato gracias al entrenamiento con augmentación específica.
- Resistencia a atajos textuales: mantiene rendimiento cuando se enmascaran las frases de disposición estándar.
- Salida calibrada mediante temperature scaling.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Clasificación masiva de cartas de la SEC: procesar lotes de paquetes 14a-8 para construir series temporales de decisiones de la Staff y estudiar tendencias de acceso al proxy ballot.
- Investigación académica sobre gobernanza corporativa: analizar cómo la SEC revisa las propuestas de accionistas a lo largo del tiempo, usando las etiquetas del modelo como variable dependiente en estudios empíricos.
- Monitorización regulatoria para despachos de abogados: filtrar y priorizar cartas entrantes según si la Staff concurre con la exclusión o no, reduciendo el tiempo de triaje manual.
- Automatización de pipelines de compliance: integrar el clasificador en un flujo que ingiera PDFs de la SEC, extraiga el texto y etiquete cada paquete para su archivo o escalado.
- Detección de casos atípicos: la clase `other` agrupa cartas retiradas, moot, `no_view` y subsanaciones de 7 días, lo que permite separar estos casos del flujo estándar de inclusión/exclusión.
- Evaluación de robustez documental: usar las pruebas de estrés de `BallotGate-Bench` (cue masking, ruido OCR) como banco de pruebas para comparar clasificadores legales en condiciones degradadas.
- Auditoría de proveedores: verificar si un sistema de extracción regex propio coincide con un clasificador neuronal en plantillas no estándar.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la ejecución guardada de la etapa 1 con benchmark binario de 2 clases (train = 3.965, validation = 354, test = 304). La evaluación de 3 clases, el recall por subtipo de `other` y el split Out-of-Time están pendientes de re-ejecución.

| Modelo | Temp T | ID-Test (all) | ID-Test (<0.70 overlap) | ID-Test (post-2022) | Raw 3-Pages (all) | Raw 3-Pages (post-2022) | Masked-Cue Stress | OCR-Noise Stress |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Regex-Baseline | - | 1.0000 | 1.0000 | 1.0000 | 0.9968 | 1.0000 | 0.0000 | 0.2681 |
| CaseLawModernBERT-base | 2.0948 | 1.0000 | 1.0000 | 1.0000 | 0.9935 | 0.9804 | 0.9935 | 1.0000 |
| ModernBERT-base | 0.1832 | 0.9968 | 0.9963 | 1.0000 | 0.9936 | 1.0000 | 0.9968 | 0.9968 |
| SEC-BERT-base-512 | 1.7308 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.9936 | 1.0000 |

La conclusión clave es que en plantillas estándar el baseline regex iguala a los modelos afinados, pero en las pruebas de estrés de cue masking y ruido OCR los modelos ModernBERT mantienen Macro-F1 entre 0,9935 y 1,0000 mientras el regex cae a 0,0000 y 0,2681.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,6 GB en safetensors, por lo que la inferencia en fp32 necesita aproximadamente 0,6 GB de pesos más overhead de activaciones; en fp16/bf16 baja a unos 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en T4, L4, A10, A100, H100 y RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, en RTX 3060, 4060, 4070, 4080, 4090 y en Apple Silicon vía MPS (con `reference_compile=False`).
- Opciones de despliegue: transformers con `pipeline("text-classification")`, Text Embeddings Inference (TEI, tag `text-embeddings-inference` presente), y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BallotGate-ModernBERT | 149,6 M | 2048 | Macro-F1 0,9935-1,0000 en estrés | Apache 2.0 | Hugging Face |
| CaseLawModernBERT-base | no disponible | 2048 | Macro-F1 0,9804-1,0000 | no disponible | Hugging Face |
| ModernBERT-base | no disponible | 2048 | Macro-F1 0,9963-1,0000 | no disponible | Hugging Face |
| SEC-BERT-base-512 | no disponible | 512 | Macro-F1 0,9936-1,0000 | no disponible | Hugging Face |

Los cuatro modelos rinden de forma muy similar en el benchmark binario de etapa 1. La ventaja diferencial de BallotGate-ModernBERT es su ventana de 2048 tokens frente a los 512 de SEC-BERT, lo que permite procesar cartas completas sin truncar, y su entrenamiento específico con cue dropout y augmentación OCR.

## Limitaciones y advertencias

- Las etiquetas del corpus son débilmente supervisadas mediante regex, no anotación humana; el modelo puede heredar errores sistemáticos de esas reglas en casos límite.
- Sensibilidad a texto corto: fragmentos incompletos sin la frase de disposición de la SEC producen predicciones poco fiables.
- No debe usarse como asesoramiento legal ni como determinación oficial de la SEC.
- No aplicar a filings de la SEC que no sean 14a-8 sin un nuevo afinado.
- El benchmark publicado corresponde a la etapa 1 binaria; la evaluación de 3 clases, el recall por subtipo de `other` y la generalización temporal Out-of-Time están pendientes.
- El solapamiento 5-gram Jaccard medio train-test de 0,4943, con un 10,38% de ítems de test en >= 0,70, sugiere cierta fuga de plantillas que puede inflar las métricas in-distribution.
- Solo soporta inglés; no hay capacidades multilingües.
- No se han publicado datos de cuantización ni de latencia/throughput.
- El modelo tiene 27 descargas y 0 likes en el Hub, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Jidi1997/BallotGate-ModernBERT
- Modelo base: https://huggingface.co/ai-law-society-lab/CaseLawModernBERT-base
- Dataset de benchmark: https://huggingface.co/datasets/jidicao/BallotGate-Bench
