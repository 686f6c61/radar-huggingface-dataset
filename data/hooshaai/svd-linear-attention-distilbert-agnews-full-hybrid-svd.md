# Hooshaai/svd-linear-attention-distilbert-agnews-full-hybrid-svd

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-hybrid-svd` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, publicado por Hooshaai. Se presenta como un experimento de compresión post-entrenamiento mediante descomposición en valores singulares (SVD) de las proyecciones de atención (Q, K, V y O), con el objetivo de reducir la huella del modelo sin degradar su representación.

La arquitectura subyacente es DistilBERT, un transformer de 6 capas, 12 cabezas y dimensión oculta de 768, con 66.955.779 parámetros en su versión densa original. El autor etiqueta el modelo como "hybrid-svd" y lo asocia a un pipeline de text-classification, aunque la model card no aporta métricas finales de evaluación ni detalles sobre el dataset de ajuste (AG News, según el nombre del repositorio).

Su relevancia es principalmente metodológica: documenta una técnica de factorización SVD con asignación simétrica de valores singulares (sqrt-sigma) para mantener estabilidad numérica en FP16. No obstante, la información pública es muy escasa y varios campos críticos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer, 6 capas, 12 cabezas, 768 de dimensión oculta) con factorización SVD de proyecciones de atención |
| Parametros totales | 66.955.779 en la versión densa de referencia; parámetros tras la factorización: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta de 768, originalmente destilado de BERT-base. Sobre esa base, el autor aplica una factorización SVD de las proyecciones lineales de atención (Q, K, V y O), con un rango de descomposición adaptativo. La asignación simétrica de valores singulares (sqrt-sigma) se describe como mecanismo para preservar la estabilidad numérica en FP16 sin perder rango de representación.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF o DPO. El modelo se etiqueta con el dataset `glue` y la tarea de clasificación de texto, y el nombre del repositorio sugiere un ajuste sobre AG News, pero no hay confirmación explícita en la model card. Tampoco se detallan hiperparámetros de la factorización ni del ajuste.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Codificación de secuencias mediante un encoder transformer de 6 capas.
- Compresión post-entrenamiento mediante SVD de proyecciones de atención.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- Capacidad multilingüe: limitada al inglés según la etiqueta `language: en`.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Clasificación de noticias por categoría: el modelo está orientado a tareas de clasificación de texto y el nombre del repositorio apunta a AG News, por lo que podría emplearse para etiquetar titulares o artículos en categorías temáticas.
- Análisis de sentimiento en reseñas: al ser un encoder de clasificación en inglés, es adecuado para tareas de polaridad sobre textos cortos, siempre que se valide su precisión real (no publicada).
- Moderación de contenido textual: puede integrarse en pipelines de filtrado de comentarios o publicaciones mediante inferencia por lotes.
- Enrutamiento de tickets de soporte: clasificación de consultas entrantes en categorías predefinidas para dirigirlas al equipo correspondiente.
- Investigación en compresión de modelos: sirve como referencia reproducible para estudiar el impacto de la factorización SVD en proyecciones de atención de transformers pequeños.
- Prototipado en entornos con recursos limitados: al derivar de DistilBERT (66,9 M de parámetros en su versión densa), es viable en CPU o GPU de gama baja para experimentos de clasificación.
- Evaluación comparativa de técnicas de eficiencia: útil como baseline en estudios sobre linear attention y reducción de rango en modelos encoder.

## Benchmarks y rendimiento

La model card incluye una tabla con valores mayoritariamente no disponibles. Los únicos datos numéricos son los del baseline denso:

| Metrica | Valor medido | Baseline (denso) |
|---|---|---|
| Accuracy | no disponible | ~82,00 % |
| F1 Score | no disponible | ~0,8190 |
| Rango SVD | adaptativo | 768 (completo) |
| Ratio de compresion | 1,00x | 1,00x |
| Parametros (antes) | 66.955.779 | 66.955.779 |
| Parametros (despues) | no disponible | 66.955.779 |
| VRAM pico | no disponible | 420,0 MB |
| Throughput | no disponible | baseline |

No se han publicado resultados de benchmarks del modelo factorizado en la información disponible. Los valores de baseline corresponden al modelo denso de referencia y no deben atribuirse al checkpoint comprimido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo factorizado; el baseline denso reporta 420,0 MB de VRAM pico.
- GPU recomendadas: no especificadas. Por el tamaño del backbone (DistilBERT base), cabe en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del modelo base; no confirmado con mediciones del checkpoint factorizado.
- Opciones de despliegue: la carga se documenta mediante `huggingface_hub` y `torch.load` sobre `weights.pt`; el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints de Hugging Face. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-hybrid-svd | 66,9 M (denso de referencia); factorizado: no disponible | no disponible | Clasificación de texto (en) | MIT | Hugging Face |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Encoder general (en) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Encoder general (en) | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Encoder general (en) | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamaño. No hay datos de rendimiento del checkpoint factorizado que permitan comparar precisión o velocidad frente a estas alternativas.

## Limitaciones y advertencias

- No se publican métricas de precisión ni F1 del modelo factorizado; la validación se indica como "PASS" sin cifras verificables.
- El ratio de compresión reportado es 1,00x, por lo que no hay evidencia de reducción real del tamaño del modelo.
- El número de parámetros tras la factorización figura como no disponible.
- El modelo está limitado al inglés.
- Riesgo de alucinación no aplica directamente a una tarea de clasificación, pero la ausencia de métricas impide evaluar la fiabilidad de las predicciones.
- No se documentan sesgos conocidos ni evaluación de robustez.
- La licencia MIT permite uso comercial, pero la ausencia de benchmarks y de documentación de entrenamiento dificulta su adopción en producción.
- El formato de pesos es `weights.pt` (PyTorch), lo que puede requerir pasos adicionales de conversión para servidores de inferencia optimizados.
- El repositorio tiene un tamaño reportado de 0,0 GB y muy pocas descargas (2), lo que sugiere que no ha sido ampliamente validado por la comunidad.
- La cita asociada hace referencia a un preprint de 2026 sin enlace verificable en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-hybrid-svd
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
