# mxwashington/fda-recall-sorter-ettin-150m

## Resumen

El modelo `fda-recall-sorter-ettin-150m`, publicado por el usuario `mxwashington`, es un clasificador de texto multi-etiqueta basado en el encoder `jhu-clsp/ettin-encoder-150m` (arquitectura ModernBERT, 149 millones de parámetros) y afinado para ordenar el texto `Reason for Recall` de los avisos de retirada de alimentos de la FDA estadounidense en siete etiquetas de peligro o causa: `allergen`, `pathogen`, `contamination`, `mislabeling`, `processing_failure`, `regulatory_violation` y `other`.

Se trata de un modelo de vista previa de investigación (research preview) entrenado como comparativa frente a un modelo mayor, EmbeddingGemma 2 (271M). La tarea que resuelve es la clasificación automática de motivos de retirada alimentaria, un problema real de seguridad alimentaria que habitualmente requiere revisión manual. Su relevancia radica en que demuestra que un encoder de 150M puede alcanzar un Micro F1 de 0,9452 y un Exact Match del 93,0% en 500 eventos de test, con un coste de entrenamiento de solo 209 segundos de GPU en una NVIDIA L4.

El modelo está orientado a inglés, se distribuye bajo licencia MIT y su uso previsto es la experimentación y la comparación metodológica, no la toma de decisiones regulatorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con pooling medio sensible a máscara, dropout 0,1 y cabeza lineal de 7 salidas |
| Parametros totales | 149.019.655 (149.014.272 del backbone + cabeza lineal de 7 vías) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`max_length=256` en entrenamiento) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (conserva copyright de Johns Hopkins University CLSP) |
| Formato de pesos | Safetensors (librería `transformers`, repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte del backbone `ModernBertModel` de `jhu-clsp/ettin-encoder-150m` con dimensión oculta de 768. Sobre la salida del encoder se aplica un pooling medio sensible a la máscara de atención, seguido de `Dropout(0.1)` y una capa `Linear(768, 7)`. El entrenamiento utiliza `BCEWithLogitsLoss` para clasificación multi-etiqueta con un umbral plano de 0,5 para todas las etiquetas; la etiqueta `other` se suprime cuando se activa cualquier etiqueta de peligro, y si ninguna supera 0,5 se recurre a la etiqueta de mayor probabilidad.

Los datos de entrenamiento provienen de `FDARecall_train_v2.csv` (7.582 eventos), obtenido tras eliminar 73 eventos casi duplicados (211 filas) de la versión v1 para evitar solapamiento con el conjunto de test. El split es 90/10 estratificado por etiquetas raras (6.824 eventos de entrenamiento, 758 de validación). Se entrenó con AdamW (`lr=5e-5`, `weight_decay=0.01`), schedule coseno con 10% de warmup lineal, 6 épocas, batch size 32 y autocast `bf16` con pesos maestros en FP32. La semilla fue `20261203` y el entrenamiento se ejecutó en una NVIDIA L4 en Modal durante 209,19 segundos de GPU (3,49 minutos). Las etiquetas de entrenamiento fueron generadas por un modelo (Kimi K3.1 Pro), no por anotadores humanos.

## Capacidades

- Clasificación multi-etiqueta de texto en inglés en siete categorías de peligro o causa de retirada alimentaria.
- Salida de probabilidades por etiqueta, lo que permite aplicar umbrales ajustables o posprocesado.
- Razonamiento de causa raíz limitado al dominio: distingue alérgenos, patógenos, contaminación física/química, etiquetado incorrecto, fallos de procesamiento, incumplimiento regulatorio y otros.
- No soporta tool calling, function calling ni agentes.
- No dispone de modo de razonamiento explícito ni capacidades de visión o audio.
- Capacidad multilingüe no disponible: solo inglés.

## Casos de uso

- Triaje de avisos de retirada alimentaria: el modelo clasifica automáticamente el campo `Reason for Recall` de registros de la FDA en una o varias etiquetas de peligro, permitiendo priorizar revisiones manuales según la categoría detectada.
- Análisis de tendencias regulatorias: al procesar lotes históricos de retiradas, se pueden agregar las etiquetas predichas para identificar qué causas (por ejemplo, `allergen` o `pathogen`) dominan por periodo o por tipo de producto.
- Filtrado previo en pipelines de datos: integrado como paso de clasificación en un pipeline ETL que ingiere registros de la FDA, el modelo descarta o etiqueta eventos antes de un análisis posterior más costoso.
- Generación de alertas internas: en un sistema de monitorización de retiradas, el modelo puede disparar notificaciones específicas cuando detecta etiquetas críticas como `pathogen` o `allergen` con probabilidad alta.
- Evaluación comparativa de clasificadores: sirve como baseline ligero (150M) frente a modelos mayores como EmbeddingGemma 2 (271M) o LLM como Kimi K3.1 Pro, con métricas publicadas para comparar coste y rendimiento.
- Investigación en seguridad alimentaria: permite reproducir experimentos de clasificación de motivos de retirada con un modelo abierto y licencia MIT, útil para estudiar el impacto de etiquetas generadas por modelos frente a anotación humana.
- Enrutamiento de consultas en atención al consumidor: en un chatbot de consultas sobre retiradas, el modelo puede clasificar la descripción del problema del usuario y dirigirla al flujo correspondiente (alérgenos, contaminación, etc.).

## Benchmarks y rendimiento

Evaluación final sobre `FDARecall_test_labeled_v6.csv` (500 eventos, umbral plano 0,5, nunca usado en entrenamiento ni en selección de umbral):

| Etiqueta / Metrica | Soporte test (v6) | Precision | Recall | F1 (Ettin 150M) | F1 profesor `kimi-k3.1-pro` |
|---|---:|---:|---:|---:|---:|
| `allergen` | 196 | 0,9608 | 1,0000 | 0,9800 | 0,9949 |
| `pathogen` | 160 | 0,9688 | 0,9688 | 0,9688 | 0,9907 |
| `contamination` | 84 | 0,9310 | 0,9643 | 0,9474 | 0,9882 |
| `mislabeling` | 48 | 0,9000 | 0,7500 | 0,8182 | 0,8989 |
| `processing_failure` | 12 | 0,8000 | 0,6667 | 0,7273 | 0,9565 |
| `regulatory_violation` | 11 | 1,0000 | 0,7273 | 0,8421 | 1,0000 |
| `other` | 10 | 0,7273 | 0,8000 | 0,7619 | 0,8889 |
| **Micro F1** | **521** | **0,9462** | **0,9443** | **0,9452** | **0,9817** |
| **Macro F1** | | | | **0,8637** | **0,9597** |
| **Exact Match** | **500** | | | **465/500 (93,0%)** | **486/500 (97,2%)** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 149M parámetros en FP32 serían aproximadamente 0,6 GB de pesos, y en `bf16` unos 0,3 GB, más overhead de activaciones para secuencias de hasta 256 tokens.
- GPU recomendadas: el modelo se entrenó en una NVIDIA L4; para inferencia es suficiente cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) o incluso CPU para lotes pequeños.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño reducido del backbone.
- Opciones de despliegue: `transformers` (versión 5.26.0 en el ejemplo verificado), con `torch==2.6.0` y `safetensors`. No se documentan exportaciones a GGUF, ONNX ni despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma directa; el entrenamiento completo (6 épocas sobre 6.824 eventos) consumió 209,19 segundos de GPU en L4, lo que da una idea del coste computacional del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Micro F1 (v6) | Macro F1 (v6) | Exact Match | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| `fda-recall-sorter-ettin-150m` | 149M | 256 tokens | 0,9452 | 0,8637 | 93,0% | MIT | Hugging Face y Kaggle |
| EmbeddingGemma 2 (comparativa) | 271M | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| `kimi-k3.1-pro` (profesor, LLM) | No disponible | No disponible | 0,9817 | 0,9597 | 97,2% | No disponible | No disponible |

El modelo se entrenó explícitamente como comparativa frente a EmbeddingGemma 2 (271M), pero la model card no publica las métricas de ese comparador en la información disponible. Frente al modelo profesor `kimi-k3.1-pro`, el encoder de 150M queda 3,65 puntos de Micro F1 por debajo y 4,2 puntos de Exact Match por debajo, con mayor brecha en etiquetas raras como `processing_failure` (0,7273 frente a 0,9565).

## Limitaciones y advertencias

- Las etiquetas de entrenamiento de 7.582 eventos fueron escritas por un modelo (Kimi K3.1 Pro), no por personas, lo que introduce sesgos y errores sistemáticos del profesor en el alumno.
- La clave de test de 500 eventos fue etiquetada por un modelo (GPT Astra), revisada por Claude y con los casos difíciles resueltos por Marcus; 37 de los 500 eventos siguen marcados como `unsure=true`.
- Varias reglas de etiquetado (`TAG_RULES.md`) se escribieron después de revisar los fallos del test; las etiquetas de entrenamiento se generaron antes de las reglas 8 a 16, por lo que el modelo aprendió reglas anteriores y no se reentrenó.
- Las etiquetas raras tienen muy pocos ejemplos en test (`processing_failure`: 12, `regulatory_violation`: 11, `other`: 10), por lo que su F1 por etiqueta puede variar notablemente con unos pocos eventos.
- Es una vista previa de investigación: no debe usarse para decisiones de seguridad alimentaria, determinaciones de cumplimiento normativo ni alertas públicas de retirada.
- Solo soporta inglés y textos de hasta 256 tokens; textos más largos se truncan.
- Licencia MIT: permite uso comercial, pero conserva el copyright de Johns Hopkins University CLSP en el backbone.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar etiquetas incorrectas con probabilidad alta en casos ambiguos o fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/mxwashington/fda-recall-sorter-ettin-150m
- Repo citado en la model card: `nicomanet/fda-recall-sorter-ettin-150m`
- Kaggle: `mwashington4/fda-recall-sorter-ettin-150m`
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Script de inferencia mencionado: `inference_example.py` (incluido en el repo)
