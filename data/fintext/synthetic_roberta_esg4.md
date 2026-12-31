# FinText/Synthetic_RoBERTa_ESG4

## Resumen

RoBERTasyn-ESG4 es un clasificador de texto basado en RoBERTa que asigna oraciones financieras a una de cuatro categorías ESG: Environmental, Governance, Non-ESG y Social. Lo desarrolla el grupo FinText (Rahimikia, Zhang y Poon, 2026) y parte de `FacebookAI/roberta-base`, sobre el que se ha hecho fine-tuning con una muestra equilibrada de frases financieras sintéticas etiquetadas por consenso.

El modelo aborda un problema clásico del análisis financiero: la escasez de etiquetas supervisadas de calidad para clasificar contenido ESG. Para ello emplea el marco generate–tag–consensus descrito en el artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*, donde se generan datos sintéticos y se etiquetan mediante consenso de múltiples anotadores.

Es relevante ahora porque ofrece una alternativa reproducible y ligera (arquitectura base de ~125 millones de parámetros, ventana de 512 tokens) para tareas de filtrado y clasificación ESG en corpus financieros en inglés, sin requerir un corpus anotado propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) |
| Parametros totales | ~125 millones (heredados de roberta-base; no se indica cifra exacta en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (valor estándar de roberta-base; no se explicita en la model card) |
| Tipos de cuantizacion | No disponible (pesos PyTorch/safetensors; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | PyTorch / safetensors (librería transformers; tamaño del repo 1,5 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `FacebookAI/roberta-base`, un transformer encoder de tipo BERT con preentrenamiento enmascarado sobre corpus en inglés. La cabeza de clasificación produce cuatro etiquetas: LABEL_0 (Environmental), LABEL_1 (Governance), LABEL_2 (Non-ESG) y LABEL_3 (Social).

El entrenamiento se realizó sobre una muestra equilibrada de frases financieras sintéticas generadas y etiquetadas mediante consenso, siguiendo el marco generate–tag–consensus del artículo citado. No se detallan en la model card el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (en un clasificador encoder esto último no sería habitual). Tampoco se especifican hiperparámetros de fine-tuning ni la duración del entrenamiento.

## Capacidades

- Clasificación de texto financiero en cuatro categorías ESG (Environmental, Governance, Non-ESG, Social).
- Entrada de una frase u oración financiera en inglés; salida de una etiqueta y su puntuación de confianza.
- Compatible con la librería `transformers` mediante el pipeline `text-classification`.
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face, según los tags del repositorio.
- No incluye generación de texto, razonamiento multi-paso, tool calling ni capacidades multimodales.
- Solo soporta inglés.

## Casos de uso

- Filtrado de noticias financieras: clasificar titulares y párrafos de prensa económica para separar contenido ESG de contenido no ESG antes de alimentar un pipeline de análisis de sentimiento o de riesgo.
- Análisis de informes corporativos: procesar memorias anuales o informes de sostenibilidad por oraciones y agregar la proporción de contenido Environmental, Social y Governance para construir indicadores por empresa.
- Construcción de datasets ESG etiquetados: usar el modelo como etiquetador débil o preanotador en un flujo de anotación humana, reduciendo el coste de etiquetado manual en corpus financieros.
- Monitorización de riesgo reputacional: detectar oraciones con contenido social o medioambiental en comunicaciones corporativas y alertar sobre posibles controversias.
- Investigación académica en finanzas sostenibles: disponer de un clasificador ligero y reproducible para replicar estudios sobre divulgación ESG en textos financieros en inglés.
- Integración en pipelines de extracción de información: como etapa previa de clasificación en un sistema que después extrae entidades, fechas o métricas de las oraciones ESG detectadas.
- Enrutamiento de documentos: separar documentos o secciones ESG de las que no lo son en un repositorio documental antes de aplicar modelos más costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los ~125 millones de parámetros del modelo base; alrededor de 0,25 GB en fp16/bf16. El tamaño del repositorio (1,5 GB) incluye pesos y artefactos adicionales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es lo bastante pequeño para ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (incluso integradas con suficiente memoria) y en CPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (TEI), endpoints de Hugging Face; también es posible exportarlo a ONNX para inferencia optimizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, la inferencia por lotes en GPU debería ser de milisegundos por frase, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_RoBERTa_ESG4 | ~125 M | 512 tokens | Clasificación ESG (4 clases) | No disponible | Hugging Face |
| FacebookAI/roberta-base | ~125 M | 512 tokens | Modelo base (preentrenamiento) | MIT (según el repositorio original) | Hugging Face |
| Clasificadores ESG basados en BERT/RoBERTa genéricos | ~110-125 M | 512 tokens | Clasificación ESG variable | Variable | Hugging Face / literatura |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado únicamente con datos sintéticos: el rendimiento en texto financiero real puede degradarse si la distribución de las frases sintéticas no cubre la variabilidad del dominio real.
- Solo inglés: no soporta castellano ni otros idiomas.
- Contexto limitado a 512 tokens (valor estándar de roberta-base): no apto para documentos largos sin troceado previo.
- Riesgo de sesgo heredado de `roberta-base` y del proceso de generación sintética; no se documentan evaluaciones de sesgo.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí puede producir etiquetas erróneas con confianza alta en frases ambiguas o mixtas (por ejemplo, oraciones que combinan contenido Environmental y Social).
- El mapeo de etiquetas (LABEL_0 a LABEL_3) debe respetarse tal como se documenta; un cambio de orden en el pipeline produciría resultados incorrectos.
- No hay benchmarks publicados que permitan validar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_RoBERTa_ESG4
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Artículo: Rahimikia, E., Zhang, K., & Poon, S.-H. (2026). *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*. SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
