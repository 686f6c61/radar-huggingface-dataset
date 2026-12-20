# Hooshaai/svd-linear-attention-distilbert-agnews-full-slim

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-slim` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, publicado por Hooshaai. Se presenta como una variante comprimida mediante factorización SVD de las proyecciones de atención lineal (Q, K, V, O) y un pipeline de post-entrenamiento denominado "slim", con evaluación declarada sobre GLUE.

El modelo mantiene el backbone DistilBERT de 6 capas, 12 cabezas y dimensión oculta 768, con 66.955.779 parámetros en su versión densa de referencia. La factorización aplica una asignación simétrica de valores singulares (raíz de Sigma) para preservar la estabilidad numérica en FP16 sin reducir el rango de representación.

Su relevancia es metodológica más que de rendimiento: propone una receta reproducible de compresión post-entrenamiento sobre un transformer pequeño, con licencia MIT y compatibilidad con el ecosistema `transformers`. No obstante, la model card no publica métricas finales verificables ni el número de parámetros tras la factorización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimensión oculta) con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 antes de la factorización; después: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base usa 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch state dict); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas, 12 cabezas de atención y dimensión oculta 768, destilado desde BERT-base. Sobre ese backbone, el autor aplica una etapa de factorización SVD a las proyecciones lineales de atención (Q, K, V y O), con rango adaptativo y asignación simétrica de valores singulares mediante raíz cuadrada de Sigma para mantener estabilidad en FP16. El módulo de compresión se denomina `slim`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste fino con RLHF o DPO. La model card declara evaluación sobre GLUE y menciona el dataset `agnews` en el identificador del repositorio, pero no especifica qué subconjunto se usó para el ajuste ni para la evaluación. Tampoco se indica el rango SVD concreto aplicado ni el ratio de compresión efectivo (la tabla muestra 1.00x, lo que sugiere que no se aplicó truncamiento real o que no se midió).

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Codificación de secuencias para tareas downstream (embeddings de texto, tag `text-embeddings-inference`).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- No se declara modo de razonamiento ni etiquetas think.
- Multilingüismo: limitado a inglés según el campo `language`.

## Casos de uso

- Clasificación de titulares y noticias: el identificador del repositorio referencia AGNews, por lo que el caso natural es categorizar titulares o textos breves en tópicos; DistilBERT con 6 capas ofrece latencia baja en CPU y GPU pequeña.
- Filtrado de contenido en pipelines de ingesta: usar el modelo como clasificador binario o multiclase para descartar documentos irrelevantes antes de pasarlos a un modelo mayor, aprovechando su huella reducida.
- Enrutamiento de tickets de soporte: clasificar mensajes entrantes por categoría para asignarlos a colas o agentes, con la ventaja de que el checkpoint cabe en memoria de un contenedor pequeño.
- Análisis de sentimiento o moderación en foros: el modelo puede ajustarse o usarse como extractor de características para un clasificador lineal posterior, dado el tag de embeddings de texto.
- Extracción de características para búsqueda semántica: emplear las representaciones del encoder como embeddings de documentos en un índice vectorial, con coste de inferencia bajo.
- Prototipado de investigación en compresión de modelos: servir como referencia reproducible para comparar técnicas de factorización SVD frente al DistilBERT denso original en tareas GLUE.
- Evaluación de despliegue en entornos con recursos limitados: validar el checkpoint en endpoints de Hugging Face o en infraestructura CPU-only antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card incluye una tabla con valores mayoritariamente sin medir. Los únicos datos numéricos son los del baseline denso.

| Metrica | Valor medido | Baseline denso | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Sobrecarga de memoria minimizada |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks verificables del modelo factorizado en la información disponible. Los valores de accuracy y F1 del baseline (~82 % y ~0,8190) corresponden al DistilBERT denso, no al checkpoint comprimido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el baseline denso declara 420,0 MB de VRAM pico.
- GPU recomendadas: no especificadas. Por tamaño (≈67 M de parámetros en el baseline), el modelo es apto para GPUs consumer como RTX 3060, RTX 4060 o superiores, e incluso para CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1 GB de VRAM libre, aunque el dato no está confirmado para la versión factorizada.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y tokenizer de `distilbert-base-uncased`); compatible con Text Embeddings Inference y endpoints de Hugging Face. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (la model card marca N/A tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-slim | 66.955.779 (antes de factorizar; después N/A) | No disponible | MIT | PyTorch (`weights.pt`) | Factorización SVD de proyecciones de atención; métricas finales no publicadas |
| distilbert/distilbert-base-uncased | 66.955.779 | 512 tokens | Apache 2.0 | safetensors, PyTorch | Modelo base original; ampliamente validado en GLUE |
| bert-base-uncased | 110 M | 512 tokens | Apache 2.0 | safetensors, PyTorch | Encoder BERT completo, mayor coste computacional |
| MiniLM-L6 (p. ej. `microsoft/MiniLM-L12-H384-uncased`) | ~33 M (L12) | 512 tokens | MIT | safetensors, PyTorch | Alternativa compacta con destilación propia |

La comparativa se limita a características estructurales porque el checkpoint no publica métricas del modelo factorizado. Frente al DistilBERT original, la diferencia principal es la receta de factorización SVD y el módulo `slim`, no un cambio de tamaño demostrado.

## Limitaciones y advertencias

- La model card no publica accuracy ni F1 del modelo factorizado; los valores de la tabla son del baseline denso. No hay evidencia numérica de que la compresión preserve el rendimiento.
- El ratio de compresión declarado es 1,00x y el número de parámetros tras la factorización es N/A, lo que sugiere que la reducción efectiva no está cuantificada o no se aplicó truncamiento.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB; no hay señales de validación por parte de la comunidad.
- El checkpoint se distribuye como `weights.pt` (state dict de PyTorch) y no como safetensors, lo que implica cargar con `torch.load` y asumir riesgos de serialización si la fuente no es de confianza.
- El campo `datasets` declara GLUE, pero el identificador menciona AGNews; no queda claro qué conjunto se usó para ajuste y cuál para evaluación.
- Idioma limitado a inglés; no hay soporte multilingüe declarado.
- Licencia MIT: permite uso comercial, pero conviene verificar que el backbone DistilBERT (Apache 2.0) y los pesos derivados cumplan las condiciones de atribución.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios distintos de los datos de ajuste.
- No hay información sobre sesgos del modelo ni sobre evaluación de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-slim
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Repositorio de Transformers: https://github.com/huggingface/transformers
- No se han encontrado en la información disponible enlaces a paper, blog, demo o repositorio adicionales del autor.
