# Deeptanshuu/toxic-comment-multilingual-xlmr

## Resumen

Mill Screen es un modelo de clasificación de toxicidad multilingüe desarrollado por Deeptanshuu, construido sobre XLM-RoBERTa-large con un bloque de atención condicionado por idioma añadido. Su función es convertir un comentario no estructurado en seis probabilidades independientes de toxicidad (`toxic`, `severe_toxic`, `obscene`, `threat`, `insult`, `identity_hate`) en una sola pasada hacia delante, para siete idiomas: inglés, ruso, turco, español, francés, italiano y portugués.

El modelo resuelve el problema de la moderación de contenido multilingüe con una etiqueta multi-etiqueta no excluyente: cada clase tiene su propia sigmoide y su propio umbral ajustado en validación (entre 0,47 y 0,56), en lugar del clásico corte a 0,5. Está pensado como primera línea de triaje para revisión humana, no como sistema de decisión automática.

Es relevante ahora porque combina un backbone multilingüe consolidado (XLM-R large, 565M parámetros) con una cabeza ligera específica de idioma y porque el autor documenta de forma explícita y cuantificada su sesgo principal: las autodescripciones benignas que nombran una identidad se marcan como tóxicas. Con licencia Apache 2.0, es reutilizable en producción con las cautelas indicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-large más un bloque de atención condicionado por idioma |
| Parámetros totales | 565M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length en tokenizador) |
| Tipos de cuantización | no disponible (repo en fp32/pytorch; el autor reporta inferencia en fp16) |
| Idiomas soportados | en, ru, tr, es, fr, it, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (transformers), con código custom (`modeling_toxic_xlmr.py`); no se indica GGUF ni safetensors explícitamente |
| Pipeline | text-classification (multi-label, 6 salidas) |
| Modelo base | FacebookAI/xlm-roberta-large |
| Tamaño del repo | 2,3 GB |
| Etiquetas de salida | `toxic`, `severe_toxic`, `obscene`, `threat`, `insult`, `identity_hate` |
| Umbrales | `thresholds.json`, uno por clase (0,47–0,56), ajustados en validación |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa-large (transformer encoder multilingüe, 565M parámetros) y le añade un bloque de atención condicionado por idioma: cada fila recibe un `lang_ids` entero (0–6) que modula la representación antes de la cabeza de clasificación. La cabeza produce seis logits independientes, cada uno con su sigmoide, de modo que las etiquetas no son mutuamente excluyentes. Si se omite `lang_ids`, todas las filas se puntúan como inglés con un aviso, y la ablación del autor no encontró coste de precisión en ese caso; los identificadores fuera de rango se recortan al rango válido.

El entrenamiento se realizó sobre un corpus derivado de Jigsaw en siete idiomas. La model card no detalla el número de tokens ni la composición exacta del dataset, y no menciona RLHF ni DPO (es un modelo discriminativo, no generativo). El autor reconoce que el uso benigno de términos de identidad está casi ausente en los datos de entrenamiento, lo que explica el sesgo documentado. Los umbrales se ajustaron exclusivamente en validación, y no hay umbrales por idioma. El modelo requiere `trust_remote_code=True` o cargar `load_model(path)` desde el repositorio para evitar la ejecución remota de código.

## Capacidades

- Clasificación multi-etiqueta de toxicidad en una sola pasada: seis probabilidades independientes por comentario.
- Detección de toxicidad general, toxicidad severa, obscenidad, amenaza de violencia, insulto y odio hacia un grupo de identidad.
- Multilingüe nativo en siete idiomas (en, ru, tr, es, fr, it, pt) con un único modelo.
- Condicionamiento explícito por idioma mediante `lang_ids`, con degradación controlada a inglés si no se proporciona.
- Umbrales por clase preajustados y publicados en `thresholds.json`.
- Inferencia por lotes (ejemplo batcheado incluido en `inference_example.py`).
- No soporta tool calling, agentes, generación de texto, visión ni audio: es exclusivamente un extractor de características y clasificador.

## Casos de uso

- Triaje de comentarios para revisión humana: el modelo marca cada comentario con seis probabilidades y el equipo de moderación prioriza la cola según los umbrales ajustados, sin borrar ni sancionar automáticamente.
- Ranking de una cola de revisión pendiente: ordenar miles de comentarios por probabilidad de `threat` o `identity_hate` permite que los moderadores atiendan primero los casos de mayor riesgo.
- Moderación multilingüe en foros y comunidades: un único modelo cubre siete idiomas, lo que evita mantener siete clasificadores monolingües y simplifica el despliegue.
- Investigación y línea base: sirve como baseline reproducible para experimentos de detección de toxicidad multilingüe, con métricas y umbrales publicados.
- Filtrado previo en pipelines de datos: descartar o etiquetar comentarios tóxicos antes de alimentar un corpus de entrenamiento o un sistema de análisis de opinión.
- Señal auxiliar en plataformas de comentarios: exponer las probabilidades como indicador para el usuario o para sistemas de reputación, siempre con revisión humana detrás.
- Evaluación comparativa de proveedores de moderación: sus cifras de AUC y latencia permiten contrastar alternativas en el mismo conjunto de prueba.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre el split de test retenido de 35.658 filas, con umbrales ajustados solo en validación:

| Métrica | Valor |
|---|---|
| Macro AUC-ROC | 0,9852 |
| Macro F1 (umbrales ajustados) | 0,8814 |
| Macro F1 (umbral 0,5) | 0,8821 |
| Exact match | 0,8772 |

Comparativa del autor contra modelos públicos, mismas filas de test:

| Modelo | Tamaño | AUC `toxic` | Comentarios/s | Latencia |
|---|---|---|---|---|
| Mill | 565M | 0,9921 | 871 | 11,8 ms |
| Detoxify multilingual | 278M | 0,9692 | 2.424 | 6,2 ms |
| textdetox XLM-R large | 560M | 0,9327 | 896 | 11,0 ms |
| citizenlab mDistilBERT | 135M | 0,8513 | 3.700 | 2,9 ms |
| toxic-bert (solo inglés) | 110M | 0,9797 | 1.362 | 5,5 ms |

Rendimiento por clase (umbrales ajustados), según el autor:

| Clase | AUC | Umbral | Precisión | Recall | F1 |
|---|---|---|---|---|---|
| `toxic` | 0,9921 | 0,4724 | 0,9534 | 0,9750 | 0,964 |

El autor advierte de que el 89 % de las filas de test en inglés están en datos Jigsaw sobre los que se entrenaron los modelos Detoxify, y que al eliminarlas se mantienen las diferencias de AUC; también señala que Mill se entrenó sobre la distribución de este conjunto de test y las líneas base no. Las mediciones de velocidad se hicieron en una Quadro RTX 6000 en fp16, con latencia mediana de lote 1.

## Requisitos de hardware

- VRAM estimada: en fp16, en torno a 1,1–1,3 GB solo para pesos; con activaciones y lote pequeño, entre 2 y 4 GB. En fp32, unos 2,3 GB de pesos.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4090); para alto throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores con fp16.
- Opciones de despliegue: transformers con `trust_remote_code=True` o `load_model(path)`; el código custom complica el uso directo en vLLM, TGI o llama.cpp, que no están documentados para este modelo.
- Latencia y throughput declarados: 11,8 ms mediana por comentario y 871 comentarios/s en Quadro RTX 6000, fp16, lote 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | AUC `toxic` | Licencia | Notas |
|---|---|---|---|---|---|
| Mill Screen | 565M | 7 | 0,9921 | Apache 2.0 | Multi-etiqueta, código custom |
| Detoxify multilingual | 278M | varios | 0,9692 | no disponible en la información | Más rápido (2.424 comentarios/s) |
| textdetox XLM-R large | 560M | varios | 0,9327 | no disponible en la información | Mismo backbone |
| citizenlab mDistilBERT | 135M | varios | 0,8513 | no disponible en la información | Mucho más rápido, menos preciso |
| toxic-bert | 110M | solo inglés | 0,9797 | no disponible en la información | Solo inglés |

## Limitaciones y advertencias

- Sesgo documentado: las autodescripciones benignas y breves que nombran una identidad se marcan como tóxicas. Probabilidades observadas: orientación sexual 0,891 y 0,668; raza 0,612; identidad LGBTQ 0,531; discapacidad 0,485, frente a controles de género de 0,067 y 0,038. El umbral de `toxic` es 0,472.
- En filas reales retenidas sin etiqueta positiva, las filas con términos de identidad se marcan 2,84 veces más (IC 95 % [1,96, 3,82]). Un párrafo de relleno neutro delante reduce la sonda principal a 0,042.
- El autor indica explícitamente que no debe usarse sobre contenido de usuarios sin mitigación o revisión humana.
- Las puntuaciones son rangos, no probabilidades calibradas.
- El abuso entrecomillado y el discurso de contranarrativa puntúan como abuso; los insultos reapropiados y el habla intragrupo no están medidos.
- No usar para borrar, banear o penalizar sin comprobación humana, ni para evaluación de amenazas o escalado de seguridad.
- No usar en idiomas fuera de los siete, documentos largos (límite de 512 tokens), spam, desinformación o autolesiones.
- Licencia Apache 2.0 permite uso comercial, pero el sesgo de identidad exige mitigación y auditoría antes de producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; alternativa: descargar y usar `load_model(path)`.
- Modelo con pocas descargas (29) y sin likes: validación externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Deeptanshuu/toxic-comment-multilingual-xlmr
- Repositorio del proyecto: https://github.com/Deeptanshuu/mill-screen
- Análisis de sesgo de identidad: https://github.com/Deeptanshuu/mill-screen/blob/main/experiments/identity_bias.md
- Detalles de líneas base: https://github.com/Deeptanshuu/mill-screen/blob/main/experiments/baselines.md
- Referencia conceptual (TypeSafe Jev, no afiliado): https://typesafe.ai/blog/introducing-system-one-models-and-jev
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
