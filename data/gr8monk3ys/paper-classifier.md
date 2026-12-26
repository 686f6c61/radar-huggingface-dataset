# gr8monk3ys/paper-classifier

## Resumen

`gr8monk3ys/paper-classifier` es un modelo de clasificación de texto basado en DistilBERT, ajustado por el autor Lorenzo Scaturchio (`gr8monk3ys`) para asignar resúmenes de artículos de arXiv a una de 11 categorías temáticas de matemáticas y ciencias de la computación. El problema que resuelve es el triaje y la organización de literatura científica: dado el abstract de un paper, predice su área temática para enrutar revisiones, construir listas de lectura o filtrar colecciones.

Técnicamente es un transformer encoder DestilBERT en versión `uncased`, con 66,96 millones de parámetros y una longitud máxima de entrada de 384 tokens en el entrenamiento efectivo (el script admite 512). Se entrenó sobre un subconjunto de `ccdv/arxiv-classification` con 8.000 ejemplos de entrenamiento y 1.500 de evaluación durante 3 épocas, obteniendo una exactitud de 0,829 y un F1 ponderado de 0,827 en ese conjunto de validación.

Es relevante como ejemplo de fine-tuning ligero y reproducible de bajo coste (entrenado en Apple MPS, repo de 0,3 GB) para pipelines de procesamiento documental. Su alcance es limitado y muy específico: solo cubre las 11 etiquetas del dataset, y la licencia MIT facilita su integración en herramientas internas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, `distilbert-base-uncased`) |
| Parametros totales | 66.961.931 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 384 tokens en el entrenamiento efectivo; el script admite hasta 512 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, una destilación de BERT que, según la model card, es un 60 % más rápida que BERT conservando el 97 % de su rendimiento en comprensión del lenguaje. Sobre esa base se añadió una cabeza de clasificación de secuencia con 11 clases correspondientes a las categorías de arXiv: `math.AC`, `cs.CV`, `cs.AI`, `cs.SY`, `math.GR`, `cs.CE`, `cs.PL`, `cs.IT`, `cs.DS`, `cs.NE` y `math.ST`.

El ajuste se realizó sobre `ccdv/arxiv-classification`. Los hiperparámetros por defecto del script son learning rate 2e-5, scheduler lineal con warmup (ratio 0,1), weight decay 0,01, 5 épocas, batch de entrenamiento 16 y de evaluación 32, longitud máxima 512, early stopping con paciencia 3 y semilla 42. No obstante, la model card aclara que los pesos publicados se entrenaron con un presupuesto menor: submuestra de 8.000 ejemplos de entrenamiento y 1.500 de evaluación, 3 épocas, `--max_length 384` y hardware Apple MPS. No se documenta uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Clasificación de texto en inglés: asigna un resumen de paper a una de las 11 categorías de arXiv del espacio de etiquetas.
- Salida con puntuación de confianza por clase (pipeline `text-classification` de `transformers`).
- Inferencia rápida y ligera gracias al encoder destilado de 66,96 M de parámetros.
- Integración directa con la API `pipeline("text-classification")` y con un script `inference.py` incluido en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Multilingüe: no; el modelo está entrenado y evaluado únicamente en inglés.
- Clasificación multi-etiqueta: no; devuelve una única etiqueta por entrada.

## Casos de uso

- Triaje automático de envíos: enrutar abstracts entrantes a revisores o listas de lectura según su categoría predicha, usando la etiqueta de mayor probabilidad como señal inicial.
- Filtrado de búsquedas bibliográficas: clasificar por lotes abstracts descargados de arXiv para separar `cs.CV`, `cs.DS`, `math.ST`, etc., antes de aplicar búsqueda semántica o revisión manual.
- Construcción de corpus temáticos: etiquetar colecciones heterogéneas de resúmenes para crear índices o dashboards por área dentro de una biblioteca interna.
- Enriquecimiento de metadatos en repositorios: añadir una categoría predicha a registros que carecen de etiqueta formal, como paso previo a la validación humana.
- Priorización de alertas de vigilancia tecnológica: detectar si un paper nuevo cae en áreas de interés definidas (por ejemplo, `cs.AI` o `cs.IT`) antes de notificar al equipo.
- Componente en pipelines de análisis documental: usar las probabilidades de salida como característica de entrada para un clasificador posterior o para reglas de negocio (umbral de confianza).
- Detección de desviaciones: marcar papers cuya probabilidad máxima es baja para revisión manual, aprovechando que el modelo fuerza todas las entradas a una de las 11 clases.

## Benchmarks y rendimiento

Resultados medidos por el autor en los 1.500 papers de evaluación de la ejecución efectiva (3 épocas, `max_length` 384):

| Metrica | Valor |
|---|---|
| Accuracy | 0,829 |
| F1 ponderado | 0,827 |
| Precision ponderada | 0,828 |
| Recall ponderado | 0,829 |
| Eval loss | 0,576 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos (66,96 M × 4 bytes), más activaciones; en fp16/BF16 baja a unos 0,13 GB de pesos.
- Cabe con holgura en cualquier GPU de consumo: RTX 3060, RTX 4090, incluso iGPU o CPU; también funciona en Apple Silicon vía MPS.
- GPU de datacenter (A100, H100) innecesarias para inferencia; el entrenamiento se realizó en Apple MPS con 8.000 ejemplos.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), exportación a ONNX o TorchScript no documentada, y servido ligero tipo FastAPI con `transformers`. vLLM, llama.cpp, Ollama y TGI no son vías naturales para un encoder de clasificación de este tipo y no están documentadas por el autor.
- Latencia y throughput: no disponibles en la información proporcionada; con 384 tokens de entrada y 67 M de parámetros se espera inferencia de milisegundos por petición en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `gr8monk3ys/paper-classifier` | 66,96 M | 384 (512 en script) | MIT | Hugging Face | 11 etiquetas arXiv, accuracy 0,829 en 1.500 ejemplos |
| `distilbert-base-uncased` | 66,96 M | 512 | Apache 2.0 | Hugging Face | Modelo base generalista sin cabeza de clasificación de papers |
| `ccdv/arxiv-classification` (dataset) | No aplica | No aplica | No disponible | Hugging Face Datasets | Fuente de etiquetas; permite reentrenar con otra configuración |
| BERT-base-uncased | 110 M | 512 | Apache 2.0 | Hugging Face | Alternativa no destilada, mayor coste y sin fine-tuning específico |

No se han identificado en la información disponible modelos comparables de clasificación de resúmenes de arXiv con el mismo espacio de etiquetas.

## Limitaciones y advertencias

- Cobertura cerrada de 11 categorías: cualquier paper de un campo ausente, incluidos `cs.CL` y `cs.LG`, se fuerza a una de las 11 clases existentes, con alto riesgo de etiquetado incorrecto.
- Entrenado con un presupuesto reducido (8.000 ejemplos, 3 épocas, 384 tokens) frente a los valores por defecto del script; el propio autor señala que el rendimiento sería superior con el corpus completo.
- Rendimiento degradado previsible en abstracts muy cortos, escritos en otro idioma o que abarcan varias áreas temáticas.
- Hereda sesgos de `distilbert-base-uncased` y del dataset `ccdv/arxiv-classification`.
- Riesgo de alucinación de categoría: la salida siempre es una clase válida con una puntuación de confianza, que puede ser alta incluso en entradas fuera de dominio; conviene aplicar umbrales de confianza o validación humana.
- No apto para decisiones de alto impacto, como aceptación de publicaciones o asignación de financiación, según advierte la model card.
- Licencia MIT: permite uso comercial y modificación con atribución; no obstante, conviene revisar las condiciones del dataset original.
- Solo inglés; no hay soporte multilingüe documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gr8monk3ys/paper-classifier
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/ccdv/arxiv-classification
- Imagen de tarjeta: https://huggingface.co/gr8monk3ys/paper-classifier/resolve/main/card.png
