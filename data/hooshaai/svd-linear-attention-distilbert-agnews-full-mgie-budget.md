# Hooshaai/svd-linear-attention-distilbert-agnews-full-mgie-budget

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-mgie-budget` es un checkpoint de clasificación de texto derivado de DistilBERT, publicado por Hooshaai con licencia MIT. Se presenta como un experimento de compresión post-entrenamiento que aplica factorización por descomposición en valores singulares (SVD) a las proyecciones de atención lineal (Q, K, V y O) del backbone, con el objetivo de reducir la huella del modelo manteniendo la representación.

El checkpoint declara haber sido entrenado y evaluado sobre GLUE, con etiquetas de pipeline `text-classification` y un tag de tarea `agnews` en el propio identificador del repositorio. La model card describe una arquitectura DistilBERT de 6 capas, 12 cabezas y dimensión oculta de 768, con un total de 66.955.779 parámetros en el modelo denso de partida.

La relevancia de esta ficha es limitada pero informativa: se trata de un artefacto de investigación con 2 descargas, 0 likes, tamaño de repositorio de 0,0 GB y métricas de rendimiento sin publicar (marcadas como "N/A" en la propia model card). Sirve como ejemplo de pipeline de factorización SVD sobre atención, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 dimensiones ocultas) con proyecciones de atención factorizadas mediante SVD |
| Parametros totales | 66.955.779 en el modelo denso de partida; el número tras la factorización figura como "N/A" en la model card |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (DistilBERT base usa habitualmente 512 tokens, pero no se especifica en la información proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint de PyTorch descargado vía `hf_hub_download`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder transformer de 6 capas con 12 cabezas de atención y dimensión oculta de 768. Sobre ese backbone se aplica una etapa de factorización SVD a las proyecciones lineales de la atención (Q, K, V y O), con asignación simétrica de valores singulares mediante raíz cuadrada de Sigma para mantener estabilidad numérica en FP16 sin perder rango de representación, según la model card.

El módulo de compresión se denomina "budget" y la factorización se describe como adaptativa, con rango truncado en subespacios. No se especifican el número de tokens de entrenamiento, la composición del dataset más allá de la referencia a GLUE, ni si hubo etapas de ajuste fino con RLHF o DPO. Tampoco se detalla el procedimiento exacto de calibración ni el impacto real de la factorización sobre el número de parámetros finales, que aparece como "N/A".

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Clasificación de noticias y tópicos, sugerida por el sufijo `agnews` del identificador del repositorio.
- Extracción de representaciones de texto mediante el encoder DistilBERT subyacente.
- Compatibilidad con `transformers` y con `text-embeddings-inference` según las etiquetas del repositorio.
- No se declaran capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento.
- No se declara soporte multilingüe: el único idioma indicado es inglés.

## Casos de uso

- Clasificación de titulares y noticias por categoría temática: el modelo puede usarse con `AutoModelForSequenceClassification` para asignar etiquetas a textos cortos en inglés, aprovechando que el identificador del repositorio hace referencia a AG News.
- Filtrado de contenido en pipelines de ingestión: como clasificador ligero de 66,9 M de parámetros en su versión densa, es adecuado para prefiltrar documentos antes de pasarlos a un modelo mayor.
- Enrutamiento de consultas en sistemas de atención al cliente: clasificar mensajes entrantes por tema para dirigirlos al flujo correspondiente.
- Etiquetado de datasets en tareas de investigación: usar el checkpoint como punto de partida para experimentos de compresión y comparar el efecto de la factorización SVD frente al modelo denso.
- Análisis de sentimiento o tópico en corpus en inglés: tarea estándar de GLUE compatible con la cabecera de clasificación declarada.
- Evaluación de técnicas de compresión: el repositorio sirve como referencia reproducible para medir el impacto de la factorización de proyecciones de atención en un backbone conocido.

## Benchmarks y rendimiento

La model card incluye una tabla de métricas, pero los valores medidos del modelo factorizado aparecen como "N/A" en todos los casos. Los únicos datos numéricos son los del baseline denso declarado.

| Metrica | Valor medido | Baseline denso | Impacto |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Sobrehead minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks con valores numéricos en la información disponible. El ratio de compresión declarado es 1,00x, lo que no evidencia reducción efectiva de parámetros en los datos publicados.

## Requisitos de hardware

- VRAM estimada: la model card indica 420,0 MB de VRAM pico para el baseline denso; el valor del modelo factorizado figura como "N/A".
- GPU recomendadas: no se especifican. Por tamaño (66,9 M de parámetros en el denso), el modelo cabe en cualquier GPU consumer con varios GB de VRAM, incluidas GTX 1060, RTX 3060, RTX 4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, con amplio margen, incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y `AutoTokenizer`), `text-embeddings-inference` según las etiquetas del repositorio, y endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card marca "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-mgie-budget | 66,9 M (denso de partida); factorizado N/A | No disponible | Métricas N/A | MIT | Hugging Face, 2 descargas |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens (habitual) | Baseline GLUE ~82% accuracy según la model card | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos DistilBERT afinados en GLUE (p. ej. variantes de la comunidad) | ~66,9 M | 512 tokens (habitual) | Métricas publicadas por cada autor | Variables | Hugging Face |

La comparativa se limita al backbone de origen y a variantes de la misma familia, ya que no se han proporcionado datos de rendimiento del modelo factorizado que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Las métricas de rendimiento del modelo factorizado no están publicadas (accuracy, F1, parámetros finales, VRAM y throughput figuran como "N/A").
- El ratio de compresión declarado es 1,00x, por lo que no hay evidencia en la información disponible de que la factorización reduzca realmente el tamaño del modelo.
- El modelo solo declara soporte de inglés; no hay evidencia de capacidades multilingües.
- La longitud de contexto no está especificada en la información proporcionada.
- El repositorio tiene un tamaño de 0,0 GB y solo 2 descargas, lo que sugiere que los pesos pueden no estar completos o que el artefacto no ha sido validado por la comunidad.
- El identificador menciona AG News mientras que la model card referencia GLUE como dataset; esta discrepancia debe verificarse antes de usar el modelo en producción.
- La carga se realiza con `torch.load` sobre `weights.pt`, lo que implica confiar en el checkpoint y aplicar las precauciones habituales de seguridad al cargar pesos de terceros.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo ni evaluaciones de robustez; al ser un clasificador, el riesgo se traduce en etiquetas incorrectas en dominios distintos al de entrenamiento.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de los datos de entrenamiento subyacentes.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-mgie-budget
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita de referencia declarada en la model card: "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, arXiv preprint, 2026 (sin enlace proporcionado).
