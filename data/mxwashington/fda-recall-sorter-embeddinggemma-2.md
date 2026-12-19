# mxwashington/fda-recall-sorter-embeddinggemma-2

## Resumen

`fda-recall-sorter-embeddinggemma-2` es un clasificador multi-etiqueta de texto especializado en ordenar las descripciones de motivos de retirada de alimentos de la FDA estadounidense en siete categorías de peligro o causa: `allergen`, `pathogen`, `contamination`, `mislabeling`, `processing_failure`, `regulatory_violation` y `other`. Lo publica el usuario `mxwashington` como research preview, partiendo del modelo base `google/embeddinggemma-2` de Google DeepMind, cargado en modo solo texto (`vision_config=None`, `audio_config=None`).

La arquitectura es un backbone `EmbeddingGemma2Model` de 271.002.624 parámetros (271.008.007 con la cabeza lineal de 7 salidas), seguido de un pooling medio consciente de máscara, `Dropout(0.1)` y una capa `Linear(768, 7)` entrenada con `BCEWithLogitsLoss`. El modelo se distribuye con licencia Apache 2.0, ocupa 0,6 GB en el repositorio y está orientado a un caso de uso muy acotado: normalizar y etiquetar texto regulatorio de seguridad alimentaria.

Su relevancia práctica radica en que demuestra que un backbone de embeddings de 271M de parámetros, afinado con solo 6.824 eventos de entrenamiento en 11 minutos de GPU L4, alcanza un micro-F1 de 0,9472 y un exact match del 93 % en un conjunto de test de 500 eventos. Es, por tanto, un ejemplo reproducible de destilación de un clasificador de etiquetas a partir de un modelo profesor mucho mayor (`kimi-k3.1-pro`), con las salvedades importantes de que las etiquetas de entrenamiento y parte del test fueron generadas por modelos, no por personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `EmbeddingGemma2Model` (solo texto, hidden_dim 768) + pooling medio consciente de máscara + `Dropout(0.1)` + `Linear(768, 7)` |
| Parametros totales | 271.008.007 (271.002.624 de backbone + 7 salidas de cabeza lineal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con `max_length=256`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con Gemma Prohibited Use Policy aplicable por el modelo base) |
| Formato de pesos | safetensors (librería `transformers`, repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de la familia EmbeddingGemma 2, utilizado exclusivamente en su rama de texto. Sobre las representaciones del backbone se aplica un pooling medio que respeta la máscara de atención, se pasa por un `Dropout(0.1)` y se proyecta con una capa lineal de 768 a 7 logits, uno por etiqueta. La pérdida es `BCEWithLogitsLoss`, lo que permite clasificación multi-etiqueta independiente por categoría.

El entrenamiento parte de `FDARecall_train_v2.csv`, con 7.582 eventos divididos mediante un split estratificado 90/10 por etiquetas raras (6.824 eventos de entrenamiento y 758 de validación). Se usó AdamW con `lr=3e-5` y `weight_decay=0.01`, scheduler coseno con 10 % de warmup lineal, 6 épocas con selección del mejor checkpoint por validación en la época 4, batch efectivo de 32 (16 × 2), `max_length=256`, autocast `bf16` con pesos maestros en FP32 y semilla `20261203`. El entrenamiento completo consumió 666,93 segundos de GPU L4 en Modal (11,12 minutos).

Un detalle metodológico relevante: las etiquetas de entrenamiento fueron escritas por el modelo `kimi-k3.1-pro`, no por anotadores humanos. Además, 73 eventos casi duplicados (211 filas que coincidían con motivos del test tras normalizar mayúsculas, espacios y caracteres de control) se eliminaron del conjunto de entrenamiento para evitar fuga de datos. Varias reglas de etiquetado (`TAG_RULES.md`) se redactaron después de revisar errores del test, pero no se reentrenó el modelo con esas reglas posteriores.

## Capacidades

- Clasificación multi-etiqueta de texto en inglés en siete categorías de peligro alimentario, con umbral plano de 0,5 por etiqueta.
- Supresión automática de la etiqueta `other` cuando cualquier etiqueta de peligro supera el umbral, y fallback a la etiqueta de mayor probabilidad si ninguna alcanza 0,5.
- Salida de probabilidades por etiqueta, útil para umbrales personalizados o revisión humana.
- Procesamiento de descripciones cortas de motivos de retirada (entrenado con `max_length=256`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: el backbone se carga en modo solo texto.
- Sin capacidades multilingües declaradas: el modelo está entrenado y etiquetado solo en inglés.

## Casos de uso

- Triaje de retiradas de alimentos en un sistema interno: el modelo etiqueta automáticamente el texto de `Reason for Recall` de cada evento y permite enrutar a equipos de alérgenos, patógenos o contaminación física sin revisión manual inicial.
- Normalización de bases de datos regulatorias: al clasificar 7.582 eventos con un micro-F1 de 0,9472, sirve para poblar campos estructurados de un catálogo histórico de retiradas de la FDA.
- Monitorización de alertas en tiempo real: con 271M de parámetros y un backbone de embeddings, la inferencia en CPU o GPU pequeña es viable para procesar flujos continuos de comunicados de la FDA.
- Filtrado previo a revisión humana: las probabilidades por etiqueta permiten marcar automáticamente los casos con confianza baja (por debajo de 0,5) para revisión manual, reduciendo la carga de los analistas.
- Investigación en seguridad alimentaria: como research preview, permite reproducir el pipeline de destilación desde un profesor (`kimi-k3.1-pro`) a un clasificador compacto y comparar curvas de rendimiento por etiqueta.
- Generación de características para modelos posteriores: las siete probabilidades pueden usarse como variables de entrada en modelos de predicción de riesgo o de priorización de inspecciones.
- Evaluación de calidad de etiquetado: al comparar sus predicciones con las etiquetas del profesor se pueden detectar discrepancias sistemáticas en las reglas de etiquetado.

## Benchmarks y rendimiento

Evaluación final sobre `FDARecall_test_labeled_v6.csv` (500 eventos, nunca usados en entrenamiento ni en selección de umbral), con umbral plano de 0,5:

| Etiqueta / metrica | Soporte test (v6) | Precision | Recall | F1 (EmbeddingGemma 2) | F1 profesor `kimi-k3.1-pro` |
|---|---:|---:|---:|---:|---:|
| `allergen` | 196 | 0,9799 | 0,9949 | 0,9873 | 0,9949 |
| `pathogen` | 160 | 0,9748 | 0,9688 | 0,9718 | 0,9907 |
| `contamination` | 84 | 0,9011 | 0,9762 | 0,9371 | 0,9882 |
| `mislabeling` | 48 | 0,8810 | 0,7708 | 0,8222 | 0,8989 |
| `processing_failure` | 12 | 0,7273 | 0,6667 | 0,6957 | 0,9565 |
| `regulatory_violation` | 11 | 1,0000 | 0,8182 | 0,9000 | 1,0000 |
| `other` | 10 | 0,7778 | 0,7000 | 0,7368 | 0,8889 |
| **Micro F1** | **521** | **0,9481** | **0,9463** | **0,9472** | **0,9817** |
| **Macro F1** | | | | **0,8644** | **0,9597** |
| **Exact Match** | **500** | | | **465/500 (93,0 %)** | **486/500 (97,2 %)** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la documentación; con 271M de parámetros en `bf16` el peso ronda los 0,54 GB, y en FP32 unos 1,08 GB, más overhead de activaciones para `max_length=256`.
- GPU recomendadas: el autor entrenó en NVIDIA L4 en Modal; para inferencia basta una GPU consumer de gama media o incluso CPU.
- Cabe en GPU consumer: sí, con 271M de parámetros es viable en cualquier GPU con 2 GB o más de VRAM, y en CPU con latencia aceptable para clasificación de textos cortos.
- Opciones de despliegue: `transformers` (librería declarada), con `torch==2.6.0`, `transformers==5.26.0`, `safetensors`, `sentencepiece` y `protobuf`; el ejemplo de inferencia verificado se ejecutó en CPU de Modal.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de clasificación de motivos de retirada de la FDA en la información disponible. Como referencia de la misma categoría (clasificadores de texto compactos basados en encoders), el propio autor compara contra el profesor `kimi-k3.1-pro` (micro-F1 0,9817 frente a 0,9472), pero no hay datos de otros clasificadores especializados.

| Modelo | Parametros | Contexto | Micro F1 (test v6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fda-recall-sorter-embeddinggemma-2` | 271M | no disponible | 0,9472 | Apache 2.0 | Hugging Face y Kaggle |
| `kimi-k3.1-pro` (profesor) | no disponible | no disponible | 0,9817 | no disponible | no disponible |
| Alternativas de clasificación FDA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las etiquetas de entrenamiento de 7.582 eventos fueron generadas por `kimi-k3.1-pro`, un modelo, no por anotadores humanos.
- El conjunto de test de 500 eventos fue etiquetado por un modelo (GPT Astra), revisado por Claude y con los casos difíciles arbitrados por una persona; 37 de los 500 eventos siguen marcados como `unsure=true`.
- Varias reglas de etiquetado se escribieron después de revisar errores del test, pero el modelo no se reentrenó con esas reglas, por lo que puede haber discrepancias sistemáticas.
- Las etiquetas raras tienen muy pocos ejemplos en el test (`processing_failure`: 12, `regulatory_violation`: 11, `other`: 10), por lo que su F1 por etiqueta puede variar notablemente con pocos eventos.
- Es un research preview: el autor advierte explícitamente de que no debe usarse para decisiones de seguridad alimentaria, determinaciones de cumplimiento normativo ni alertas públicas de retirada.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Aunque la licencia es Apache 2.0, el modelo base `google/embeddinggemma-2` remite a la Gemma Prohibited Use Policy, que debe respetarse en despliegues.
- Riesgo de alucinación y sesgos: no se han documentado análisis específicos de sesgo en la información disponible; al ser un clasificador, el riesgo se manifiesta como falsos positivos o negativos en las etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/mxwashington/fda-recall-sorter-embeddinggemma-2
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Licencia Gemma (Apache 2.0): https://ai.google.dev/gemma/docs/gemma_4_license
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Kaggle: `mwashington4/fda-recall-sorter-embeddinggemma-2` (referenciado en la model card)
- Repositorio alternativo citado: `nicomanet/fda-recall-sorter-embeddinggemma-2` (referenciado en la model card)
