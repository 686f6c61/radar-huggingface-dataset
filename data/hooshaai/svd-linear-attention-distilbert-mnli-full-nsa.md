# Hooshaai/svd-linear-attention-distilbert-mnli-full-nsa

## Resumen

`Hooshaai/svd-linear-attention-distilbert-mnli-full-nsa` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, publicado por Hooshaai. El autor lo presenta como una variante de DistilBERT sometida a compresión post-entrenamiento mediante factorización SVD de las proyecciones de atención (Q, K, V, O) y un módulo denominado `nsa`, con evaluación declarada sobre GLUE y pipeline de inferencia de tipo NLI (MNLI).

El modelo mantiene la arquitectura DistilBERT de 6 capas, 12 cabezas y dimensión oculta de 768, con 66.955.779 parámetros en su versión densa de referencia. La propuesta es relevante como experimento de eficiencia: aplicar descomposición en valores singulares a las matrices de atención para reducir el coste computacional y de memoria sin reentrenar el backbone completo. La licencia es MIT y el idioma declarado es únicamente inglés.

Conviene señalar que la model card no publica métricas numéricas finales (accuracy, F1, parámetros tras la factorización, VRAM o throughput aparecen como "N/A"), por lo que las afirmaciones sobre calidad y compresión no están respaldadas con cifras verificables en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimensión oculta) con factorización SVD de proyecciones de atención |
| Parametros totales | 66.955.779 (modelo denso de referencia); parámetros tras la factorización: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base trabaja habitualmente con 512 tokens, pero no se declara en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state dict de PyTorch); no se indica safetensors ni GGUF |
| Pipeline | text-classification |
| Modelo base | distilbert/distilbert-base-uncased |
| Dataset de evaluación | GLUE (métricas declaradas: accuracy, F1) |
| Librería | transformers |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder destilado de BERT con 6 capas, 12 cabezas de atención y dimensión oculta de 768, que en su versión densa suma 66.955.779 parámetros. Sobre ese backbone, el autor aplica una etapa de factorización post-entrenamiento: las matrices de proyección de atención (Q, K, V y O) se descomponen mediante SVD con rango adaptativo, asignando la raíz cuadrada de los valores singulares de forma simétrica ($\sqrt{\Sigma}$) para preservar la estabilidad numérica en FP16 sin perder rango de representación. El módulo de compresión se denomina `nsa` (no se detalla su funcionamiento interno en la información disponible).

No se especifican datos sobre el corpus de entrenamiento, el número de tokens, ni si hubo ajuste fino con RLHF o DPO. El autor declara evaluación sobre GLUE con el pipeline de clasificación (el identificador del repositorio apunta a MNLI), pero no se documenta el procedimiento de destilación ni el proceso de calibración del rango SVD. La única innovación técnica descrita es la propia factorización SVD de las proyecciones de atención y la asignación simétrica de valores singulares para estabilidad en precisión reducida.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`), orientada a tareas de inferencia de relación textual tipo NLI/MNLI.
- Evaluación declarada sobre el benchmark GLUE con métricas de accuracy y F1.
- Compresión de modelo mediante factorización SVD de proyecciones de atención, con rango adaptativo.
- Compatibilidad con la librería `transformers` y con Text Embeddings Inference / endpoints compatibles (según los tags del repositorio).
- No se declara soporte de generación de texto, razonamiento multi-paso, tool calling, function calling, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Clasificación de pares de frases para NLI: el modelo puede etiquetar relaciones de implicación, contradicción o neutralidad entre premisa e hipótesis, que es la tarea asociada al identificador MNLI del repositorio.
- Filtrado de contenido en pipelines de datos: usar la clasificación binaria o multietiqueta para descartar documentos irrelevantes antes de indexarlos o entrenar otros modelos.
- Enrutamiento de consultas en atención al cliente: clasificar tickets o mensajes entrantes por categoría antes de derivarlos a un agente o a un sistema de recuperación.
- Moderación de texto en inglés: detectar categorías de contenido no deseado en flujos de comentarios o publicaciones, aprovechando que el modelo es pequeño y de baja latencia.
- Clasificación de sentimiento o intención en reseñas: integrar el modelo en un servicio de inferencia ligero para etiquetar opiniones de usuarios en inglés.
- Evaluación de eficiencia en investigación: servir como punto de partida para reproducir experimentos de factorización SVD en transformers pequeños y medir el impacto en precisión y memoria.
- Despliegue en entornos con recursos limitados: al derivar de DistilBERT (66,9 M de parámetros en su versión densa), puede ejecutarse en CPU o en GPU consumer para tareas de clasificación por lotes.

## Benchmarks y rendimiento

La model card incluye una tabla con valores "N/A" para accuracy, F1, parámetros tras la factorización, VRAM pico y throughput. Solo se declara una línea base aproximada del modelo denso (~82,00 % de accuracy y ~0,8190 de F1 en GLUE) sin confirmación numérica del modelo factorizado.

| Metrica | Valor medido | Baseline denso |
|---|---|---|
| Accuracy | N/A | ~82,00 % |
| F1 | N/A | ~0,8190 |
| Rango SVD | adaptativo | 768 (completo) |
| Ratio de compresion | 1,00x | 1,00x |
| Parametros antes | 66.955.779 | 66.955.779 |
| Parametros despues | N/A | 66.955.779 |
| VRAM pico | N/A | 420,0 MB |
| Throughput | N/A | no disponible |

No se han publicado resultados de benchmarks verificables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la model card cita 420,0 MB como referencia del modelo denso, sin confirmar el consumo del checkpoint factorizado.
- GPU recomendadas: no especificadas. Por tamaño (66,9 M de parámetros en el backbone denso), el modelo es apto para GPU consumer como RTX 3060, RTX 4060 o RTX 4090, y también para CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, aunque el dato no está confirmado en la ficha.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y `AutoTokenizer`), Text Embeddings Inference y endpoints compatibles según los tags. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-mnli-full-nsa | 66.955.779 (denso de referencia); factorizado no disponible | no disponible | Clasificacion de texto (NLI/GLUE) | MIT | Hugging Face, 4 descargas |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens (estándar de DistilBERT) | Modelo base de lenguaje | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos DistilBERT ajustados en MNLI (por ejemplo, variantes de la comunidad) | ~67 M | 512 tokens | Clasificacion NLI | Variable segun autor | Hugging Face |

La comparativa se limita a referencias de la misma familia; no se dispone de datos de rendimiento del modelo factorizado que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card no publica métricas numéricas finales: accuracy, F1, parámetros tras la factorización, VRAM y throughput figuran como "N/A", por lo que no es posible verificar la calidad ni la ganancia de compresión.
- El ratio de compresión declarado es 1,00x, lo que sugiere que, según los propios datos de la ficha, no se ha demostrado reducción efectiva de tamaño.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El módulo `nsa` no está documentado en detalle, lo que dificulta evaluar su reproducibilidad y su comportamiento en producción.
- Los pesos se distribuyen como `weights.pt` (state dict de PyTorch), no como safetensors; esto implica cargar con `torch.load`, con las precauciones de seguridad habituales.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al tratarse de un modelo de clasificación, el riesgo se manifiesta como etiquetas incorrectas en dominios fuera de GLUE.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base (DistilBERT, Apache 2.0) y la ausencia de garantías.
- El repositorio tiene 4 descargas y 0 likes, lo que indica una validación comunitaria mínima.
- No se especifica la longitud máxima de secuencia soportada tras la factorización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-mnli-full-nsa
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita declarada en la model card: Hoosha AI Research Team, "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", arXiv preprint, 2026 (sin URL disponible).
