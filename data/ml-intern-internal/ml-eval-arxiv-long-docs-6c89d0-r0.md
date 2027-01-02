# ml-intern-internal/ml-eval-arxiv-long-docs-6c89d0-r0

## Resumen

`ml-intern-internal/ml-eval-arxiv-long-docs-6c89d0-r0` es un repositorio de Hugging Face que contiene la receta de entrenamiento validada para un clasificador de materias de arXiv a texto completo con 11 clases, basado en `allenai/longformer-base-4096` (149M parámetros) y entrenado sobre el dataset `ccdv/arxiv-classification` en su configuración `no_ref`. Lo publica la cuenta interna `ml-intern-internal` como artefacto de una evaluación generada con la herramienta ML Intern.

Su relevancia es metodológica más que de modelo final: el propio autor declara explícitamente que **los pesos aún no están entrenados** y que el repositorio aloja el script `train.py` y la receta, con las métricas de evaluación pendientes de añadirse cuando termine el entrenamiento. La receta se validó con una ejecución en seco (dry-run) extremo a extremo sobre `transformers` 5.27.0, con carga de datos desde el repositorio respaldado por parquet, tokenización a 4.096 tokens, carga del modelo y una pasada forward que produce logits `(8, 11)` sin NaN.

El interés técnico está en dos decisiones de diseño documentadas: el uso de la configuración `no_ref` para evitar fuga de etiqueta (la configuración `default` deja la etiqueta de categoría arXiv, como `[cs.CV]`, dentro del texto) y la truncación a 4.096 tokens, que hace que el modelo vea aproximadamente el primer 30 % del artículo medio (~14k tokens), aceptado frente a la alternativa de ModernBERT a 8.192 tokens con el doble de cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Longformer (atención local con ventana deslizante + atención global), basado en `allenai/longformer-base-4096` |
| Parametros totales | 149M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (truncación por la derecha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `pytorch_model.bin` (pickle anterior a PyTorch 1.6) en el modelo base; pesos del fine-tune aún no publicados |

Especificaciones adicionales de la receta:

| Parametro | Valor |
|---|---|
| Tarea | Clasificación multiclase de materias arXiv, 11 etiquetas |
| Etiquetas | math.AC, cs.CV, cs.AI, cs.SY, math.GR, cs.CE, cs.PL, cs.IT, cs.DS, cs.NE, math.ST |
| Dataset | `ccdv/arxiv-classification`, config `no_ref` |
| Split de entrenamiento | Submuestra aleatoria de 10.000 artículos de las 28.388 filas de train (seed 42); variante completa disponible con `--n-train 28388` |
| Split de evaluación | 2.500 filas completas de validación; métricas accuracy y macro-F1 |
| Optimización | 1 época, batch efectivo 16, lr 2e-5 con schedule lineal, 6 % warmup, weight decay 0.01, activation checkpointing, bf16 donde esté soportado |

## Arquitectura y entrenamiento

El modelo base es `allenai/longformer-base-4096`, un transformer de 149M parámetros diseñado para documentos largos mediante atención local con ventana deslizante y atención global en posiciones seleccionadas, lo que reduce el coste cuadrático de la autoatención a escala de 4.096 tokens. Sobre él se aplica un fine-tuning de 1 época con batch efectivo 16 y lr 2e-5 con schedule lineal y 6 % de warmup.

Los datos provienen de `ccdv/arxiv-classification` en configuración `no_ref`, en la que las etiquetas de categoría arXiv se eliminan del texto para que la materia no sea legible directamente del documento. El autor indica que las entradas medias rondan los 14k tokens y que todas superan los 4k, por lo que la truncación a 4.096 tokens descarta grosor del documento. La elección de 4.096 frente a 8.192 con ModernBERT se justificó por coste de cómputo (aproximadamente 2×). La referencia del dataset es "Long Document Classification From Local Word Glimpses via Recurrent Attention Learning", He et al., IEEE Access 2019 (DOI 10.1109/ACCESS.2019.2907992).

Detalles de compatibilidad reseñados por el autor: el script usa `warmup_steps` en lugar de `warmup_ratio`, `activation_checkpointing` en lugar de `gradient_checkpointing`, `trainer.create_model_card(...)` + `trainer.end()`, y un parche de `load_state_dict` que fuerza `weights_only=False`, porque `allenai/longformer-base-4096` solo distribuye un `pytorch_model.bin` en formato pickle anterior a PyTorch 1.6 y torch ≥ 2.6 lo rechaza con el valor por defecto `weights_only=True`; `transformers` 5.27.0 no respeta `from_pretrained(weights_only=False)` en la ruta principal de carga.

## Capacidades

- Clasificación de documentos largos de arXiv en 11 materias (math.AC, cs.CV, cs.AI, cs.SY, math.GR, cs.CE, cs.PL, cs.IT, cs.DS, cs.NE, math.ST).
- Procesamiento de texto completo de artículos científicos con entrada de hasta 4.096 tokens y truncación por la derecha.
- Salida de logits de 11 clases `(batch, 11)` verificada en la pasada forward del dry-run.
- Generación de texto, razonamiento, código, matemáticas y visión: no disponibles (el modelo es un clasificador de secuencia, no un generador).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el dataset `ccdv/arxiv-classification` procesa artículos de arXiv, mayoritariamente en inglés.
- Captura reproducible del experimento: script `train.py` con modos `--dry-run`, submuestra de 10K y split completo de 28.388 filas, y subida al Hub mediante `--hub-model-id`.

## Casos de uso

- Enrutamiento de artículos a áreas temáticas en repositorios científicos: clasificar el texto completo de un paper en una de las 11 materias para alimentar índices, recomendadores o búsqueda facetada, aprovechando la ventana de 4.096 tokens que el modelo base permite.
- Moderación y triaje editorial de envíos: asignar materia automáticamente a manuscritos antes de la revisión humana, con la configuración `no_ref` que obliga al modelo a basarse en el contenido y no en la etiqueta de categoría.
- Construcción de datasets etiquetados a escala: ejecutar el modelo sobre corpus arXiv nuevos para preetiquetar materias y luego revisar manualmente, usando una arquitectura de 149M parámetros que se puede servir en GPU de consumo.
- Detección de inconsistencias de etiquetado: comparar la categoría declarada por el autor con la predicha por el modelo para señalar papers con etiqueta ambigua o incorrecta.
- Recomendación de lecturas relacionadas: agrupar artículos por clase predicha y combinarla con representaciones de Longformer para sugerir papers de la misma materia a revisores y lectores.
- Investigación sobre clasificación de documentos largos: usar la receta y el script como punto de partida reproducible para comparar truncación a 4.096 frente a modelos de 8.192 tokens (ModernBERT) en el mismo dataset.
- Integración en pipelines de bibliotecas: desplegar el fine-tune como servicio de clasificación por lotes que consuma PDFs convertidos a texto y devuelva una materia por documento con puntuaciones por clase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas (accuracy y macro-F1 sobre las 2.500 filas de validación) se añadirán cuando termine el entrenamiento.

| Metrica | Valor |
|---|---|
| Accuracy (validación, 2.500 filas) | No disponible (entrenamiento no ejecutado) |
| Macro-F1 (validación, 2.500 filas) | No disponible (entrenamiento no ejecutado) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 149M parámetros, lo que corresponde a aproximadamente 0,6 GB en fp32, ~0,3 GB en fp16/bf16 y del orden de 0,15–0,2 GB en cuantización de 4–8 bits; la memoria de activaciones crece con la ventana de 4.096 tokens, por lo que conviene presupuestar varios GB adicionales según el batch.
- GPU recomendadas: el entrenamiento por defecto (batch por dispositivo 8 × acumulación 2) está pensado para tarjetas de 24 GB (RTX 3090, RTX 4090, A10, L4 ampliada). En GPU de 16 GB (por ejemplo RTX 4080, A4000, T4 ampliada) el autor indica usar `--per-device-train-batch-size 4 --gradient-accumulation-steps 4` para mantener el batch efectivo 16. GPU de datacenter como A100 o H100 funcionan pero son sobredimensionadas para 149M parámetros.
- Cabe en GPU de consumo: sí, en cualquier GPU NVIDIA de consumo con suficiente VRAM para activaciones a 4.096 tokens; el fine-tuning requiere al menos 16 GB según la receta del autor.
- Opciones de despliegue: no se documentan opciones específicas más allá del propio script `train.py` con `transformers==5.27.0`, `datasets==5.2.0`, `accelerate==1.16.0`, `torch>=2.6` y `scikit-learn`; el autor no menciona vLLM, llama.cpp, Ollama ni TGI. Longformer requiere implementaciones que soporten atención local/global, lo que limita qué backends de inferencia lo admiten.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ml-intern-internal/ml-eval-arxiv-long-docs-6c89d0-r0` | 149M | 4.096 tokens | No disponible (sin entrenar) | No disponible | Repo con receta; pesos pendientes |
| `allenai/longformer-base-4096` (modelo base) | 149M | 4.096 tokens | No disponible para clasificación arXiv sin fine-tune | No disponible en la información proporcionada | Disponible en Hugging Face |
| Alternativa sugerida por el autor: ModernBERT a 8.192 tokens | No disponible | 8.192 tokens | No disponible | No disponible | No disponible |
| `ccdv/arxiv-classification` (baseline del paper) | No disponible | No disponible | No disponible | No disponible | Dataset de Hugging Face |

No se dispone de datos comparativos de rendimiento porque ni el modelo ni las alternativas tienen métricas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no existen todavía: el repositorio contiene la receta y el script, no un modelo entrenado. Cualquier uso en producción es imposible con el estado actual.
- La licencia no está especificada, ni en el repositorio ni en la información disponible; no puede asumirse uso comercial sin consultar al autor y a la licencia de `allenai/longformer-base-4096`.
- Idiomas no declarados: la información disponible no confirma el soporte multilingüe, y el dataset de arXiv está mayoritariamente en inglés.
- Truncación a 4.096 tokens frente a documentos de ~14k tokens de media: el modelo ve aproximadamente el primer 30 % del artículo, lo que previsiblemente penaliza la precisión en categorías que se distinguen por secciones tardías.
- Riesgo de fuga de etiqueta si se usa la configuración `default` del dataset en lugar de `no_ref`: el autor advierte que `default` mantiene la etiqueta de categoría arXiv en el texto e infla la accuracy.
- La configuración de 11 clases implica que las predicciones siempre caen en una de esas materias, incluyendo papers que no pertenezcan a ninguna; no hay clase de rechazo documentada.
- Riesgo de sobreajuste de la submuestra: el entrenamiento por defecto usa 10.000 de las 28.388 filas de train en 1 época; la variante completa existe pero su resultado no está documentado.
- Fragilidad de dependencias: la receta depende de `transformers` 5.27.0 y de un parche de `weights_only=False` para cargar el `pytorch_model.bin` del modelo base en torch ≥ 2.6; versiones distintas pueden fallar en la carga.
- El nombre del repositorio por defecto en `train.py` es `GuillaumeSalouHF/ml-eval-arxiv-long-docs-6c89d0-r0`, distinto del repositorio actual; el autor indica pasar `--hub-model-id ml-intern-internal/ml-eval-arxiv-long-docs-6c89d0-r0` mientras se completa la transferencia.
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar los sesgos de selección de materias presentes en arXiv y en el filtrado del dataset.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-6c89d0-r0
- Modelo base: https://huggingface.co/allenai/longformer-base-4096
- Dataset: https://huggingface.co/datasets/ccdv/arxiv-classification
- Space de validación (dry-run): https://huggingface.co/spaces/ml-intern-internal/arxiv-longformer-train-dryrun
- ML Intern (herramienta de construcción): https://hf.co/chat?mode=ml-intern
- Referencia del dataset: He et al., "Long Document Classification From Local Word Glimpses via Recurrent Attention Learning", IEEE Access 2019, DOI 10.1109/ACCESS.2019.2907992 — https://doi.org/10.1109/ACCESS.2019.2907992
