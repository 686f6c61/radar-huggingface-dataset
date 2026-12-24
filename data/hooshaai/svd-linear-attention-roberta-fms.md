# Hooshaai/svd-linear-attention-roberta-fms

## Resumen

`Hooshaai/svd-linear-attention-roberta-fms` es un checkpoint experimental publicado por Hoosha AI en Hugging Face que aplica compresión postentrenamiento mediante factorización por descomposición en valores singulares (SVD) sobre las proyecciones de atención de un transformer. El repositorio se etiqueta como derivado de `FacebookAI/roberta-base`, aunque su model card describe internamente una arquitectura DistilBERT (6 capas, 12 cabezas, dimensión oculta 768). El propósito declarado es reducir la huella estructural del modelo manteniendo la representación aprendida, con SVD aplicado a las proyecciones Q, K, V y O.

La propuesta se enmarca en la línea de investigación de atención lineal y transformers eficientes, donde la factorización de bajo rango sustituye parcialmente la atención cuadrática por operaciones más baratas. El modelo incluye un pipeline de `text-classification` orientado al corpus GLUE y se distribuye con licencia MIT, lo que facilita su inspección y reutilización experimental. Es relevante ahora porque ejemplifica una técnica práctica de reducción de parámetros aplicable a modelos base consolidados, aunque la documentación publicada presenta importantes incoherencias y métricas incompletas que conviene señalar antes de usarlo.

El estado del repositorio es incipiente: 14 descargas, 0 likes, tamaño declarado de 0,0 GB y métricas de rendimiento marcadas como "N/A" en la propia model card. Por tanto, debe considerarse un artefacto de investigación con validación incompleta más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT/RoBERTa con proyecciones de atención factorizadas por SVD (la model card cita DistilBERT; el metadato, roberta-base) |
| Parametros totales | 66.955.779 (antes de factorizar); después: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en FP32/FP16, sin GGUF ni AWQ documentados) |
| Idiomas soportados | inglés (etiqueta `language: en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state_dict de PyTorch); no hay safetensors ni GGUF |
| Pipeline | text-classification |
| Modelo base | FacebookAI/roberta-base |
| Dataset de evaluación | GLUE |
| Tamaño del repositorio | 0,0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

La model card describe un backbone de 6 capas de transformer, 12 cabezas de atención y dimensión oculta 768, lo que corresponde a la configuración de DistilBERT-base. Sobre ese backbone se aplica una etapa de factorización postentrenamiento mediante SVD sobre las matrices de proyección de query, key, value y output, con una asignación simétrica de √Σ en los valores singulares para mantener estabilidad numérica en FP16 sin perder rango de representación. El motor de módulos se denomina `fms` y el rango de descomposición se declara como "adaptativo".

No se documenta el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si hubo ajuste fino con RLHF o DPO. La única referencia a datos es GLUE como corpus de evaluación, y las métricas reportadas aparecen como "N/A", por lo que no es posible verificar el efecto real de la factorización sobre la precisión. Además, existe una contradicción explícita entre el metadato (`base_model: FacebookAI/roberta-base`), el título de la model card ("DistilBERT × FMS") y el ejemplo de carga, que emplea el tokenizador `distilbert-base-uncased`. Esta inconsistencia impide determinar con certeza qué arquitectura subyacente implementa el checkpoint.

## Capacidades

- Clasificación de texto en inglés mediante cabecera de `AutoModelForSequenceClassification`.
- Compresión de modelos por factorización SVD de proyecciones de atención, con rango adaptativo.
- Preservación numérica en FP16 documentada por el autor mediante asignación simétrica de valores singulares.
- Evaluación teórica sobre tareas de GLUE (el autor la declara validada con estado "PASS", sin métricas numéricas).
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta razonamiento multi-paso, modo thinking, visión ni audio.
- Capacidades multilingües: no disponibles (solo inglés).

## Casos de uso

- Clasificación de sentimiento en reseñas: el modelo actúa como clasificador binario o multiclase sobre texto en inglés, con la ventaja de que la factorización SVD reduce la memoria de las proyecciones de atención, lo que permite desplegarlo en GPUs de baja capacidad.
- Moderación de contenido en pipelines internos: puede usarse como primera etapa de filtrado de comentarios tóxicos; al ser un modelo de ~67 M de parámetros es apto para cargas de baja latencia en CPU mediante ONNX, aunque antes debe validarse su precisión real.
- Clasificación de tickets de soporte: asignación automática de categorías a incidencias en inglés; el tamaño reducido del checkpoint facilita ejecutarlo junto a otros modelos en un mismo nodo.
- Enrutamiento de consultas en un flujo RAG: como clasificador de intención previo al recuperador, siempre que se ajuste previamente con datos del dominio.
- Investigación en compresión de transformers: reproducción de experimentos de factorización SVD sobre wrappers BERT/RoBERTa para medir el impacto en precisión y memoria, dado que la model card incluye un script de carga reproducible.
- Evaluación comparativa en GLUE: uso como punto de partida para replicar el benchmark declarado y obtener las métricas que el autor no proporciona.
- Prototipado en entornos docentes: ejemplo didáctico de cómo aplicar SVD a matrices de atención y comparar el estado denso frente al factorizado mediante `torch.load` del state_dict.

## Benchmarks y rendimiento

La model card únicamente publica una tabla con valores ausentes. Los únicos números disponibles son los del modelo denso de referencia:

| Metrica | Valor del modelo | Baseline denso | Diferencia |
|---|---|---|---|
| Accuracy | N/A % | ~82,00 % | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructural declarada |
| Parámetros antes | 66.955.779 | 66.955.779 | Modelo denso |
| Parámetros después | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | — |
| Throughput | N/A tok/s | Baseline | — |

El ratio de compresión de 1,00x indica que, en los datos publicados, no se reporta reducción efectiva de parámetros. No hay resultados de MMLU, HumanEval, GSM8K ni de las tareas individuales de GLUE.

## Requisitos de hardware

- Memoria del modelo: con 66.955.779 parámetros en FP32 ocupa ~268 MB; en FP16, ~134 MB. La model card cita 420 MB de VRAM pico para el baseline denso, cifra coherente con un batch pequeño y overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre, como GTX 1660, RTX 3050, RTX 4090, A100 o H100; el modelo es sobredimensionado para GPUs de gama alta.
- Cabe holgadamente en GPU de consumo actuales y también en CPU, lo que lo hace apto para inferencia en portátiles.
- Opciones de despliegue: `transformers` (formatos PyTorch nativo), exportación a ONNX paraCPU, y despliegue en `torchserve` o FastAPI. No hay pesos GGUF ni cuantizaciones precalculadas compatibles con llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el autor deja esos campos como "N/A".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento GLUE | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-roberta-fms | 66.955.779 (antes de factorizar) | no disponible | MIT | sin métricas (N/A) | HF, 14 descargas |
| FacebookAI/roberta-base | 125 M | 512 tokens | MIT | ~85,7 (GLUE medio típico) | HF, referencia ampliamente usada |
| distilbert-base-uncased | 66 M | 512 tokens | Apache-2.0 | ~81-82 (GLUE medio típico) | HF, referencia consolidada |
| Sentence-BERT / MiniLM-L6 | ~22-33 M | 512 tokens | Apache-2.0 | varía por tarea | HF |

La comparativa directa es difícil porque el checkpoint no reporta métricas propias. El modelo con arquitectura más cercana (distilbert-base-uncased) tiene los mismos 66 millones de parámetros y el mismo contexto típico de 512 tokens, pero goza de benchmarks reproducibles. Frente a roberta-base (125 M) el checkpoint de Hooshaai sería sustancialmente más pequeño, pero sus metadatos mezclan ambas bases y la model card no aclara cuál implementa realmente.

## Limitaciones y advertencias

- Métricas ausentes: accuracy, F1, VRAM y throughput aparecen como "N/A"; no hay evidencia empírica publicada de que la factorización SVD conserve el rendimiento.
- Inconsistencia arquitectónica: metadato `base_model: FacebookAI/roberta-base`, título "DistilBERT" y tokenizador `distilbert-base-uncased` en el quickstart. Cualquiera de esas piezas puede estar desalineada.
- SVD sobre proyecciones de atención no equivale a atención lineal real; el nombre del repositorio ("linear-attention") puede inducir a error sobre la arquitectura efectiva.
- Rango adaptativo sin valor numérico: se desconoce cuánto se ha truncado y, por tanto, cuánto se ha comprimido.
- Sin soporte documentado para tool calling, agentes ni reasoning; limitado a clasificación en inglés.
- Sesgos y alucinaciones típicos de modelos BERT/RoBERTa de dominio general entrenados con datos web en inglés; no aplica generación libre, por lo que el riesgo de alucinación se reduce a errores de clasificación.
- Licencia MIT declarada, pero al ser un derivado de RoBERTa (MIT) conviene revisar las condiciones de redistribución del checkpoint factorizado.
- Tamaño del repo reportado como 0,0 GB y solo 14 descargas: no se recomienda su uso en producción sin antes verificar los pesos y reproducir la evaluación.
- La cita bibliográfica incluida ("arXiv preprint, 2026") no corresponde a un artículo localizable, lo que añade incertidumbre sobre la validación del método.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-roberta-fms
- Modelo base declarado: https://huggingface.co/FacebookAI/roberta-base
- Tokenizador sugerido en el quickstart: https://huggingface.co/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
