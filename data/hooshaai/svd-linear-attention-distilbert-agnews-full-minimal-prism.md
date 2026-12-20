# Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-prism

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-prism` es un checkpoint de clasificación de texto derivado de DistilBERT (`distilbert/distilbert-base-uncased`) al que se ha aplicado una técnica de compresión post-entrenamiento denominada "prism", basada en la factorización de las proyecciones de atención mediante descomposición en valores singulares (SVD). Lo publica el usuario Hooshaai y se distribuye bajo licencia MIT.

El problema que aborda es la reducción de huella del modelo sin perder capacidad de representación: se descomponen las matrices Q, K, V y O de la atención lineal usando SVD con asignación simétrica de raíz de sigma para mantener estabilidad numérica en FP16. Según la model card, el objetivo declarado es la compresión estructurada del backbone de 6 capas, 12 cabezas y dimensión oculta 768 de DistilBERT.

El modelo está orientado a clasificación de texto en inglés (pipeline `text-classification`), con el dataset AG News indicado en el nombre del repositorio y GLUE como dataset declarado en los metadatos. A pesar del título, la model card no documenta métricas reales de rendimiento ni el número de parámetros tras la factorización, por lo que la evaluación práctica queda pendiente de verificación por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (6 capas, 12 cabezas, 768 dimensiones ocultas) con factorización SVD de proyecciones de atención |
| Parametros totales | 66.955.779 antes de la factorización; después: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base admite hasta 512 tokens, pero no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch FP32/FP16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt`), cargado mediante `torch.load`; compatible con `transformers` |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta de 768, preentrenado por destilación de BERT-base. Sobre este backbone se aplica el módulo "prism", que factoriza las proyecciones lineales de atención (Q, K, V y O) mediante descomposición en valores singulares. La asignación simétrica de la raíz cuadrada de los valores singulares (√Σ) busca preservar el rango de representación y evitar inestabilidad numérica en precisión FP16.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste fino, ni si se empleó RLHF, DPO o algún esquema de destilación adicional. El dataset declarado en los metadatos es GLUE, y el nombre del repositorio sugiere un ajuste sobre AG News, pero la model card no detalla el procedimiento de entrenamiento ni la configuración de hiperparámetros.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Codificación de secuencias mediante representaciones contextuales de DistilBERT.
- Inferencia en CPU y GPU con pesos PyTorch.
- Compatible con la librería `transformers` y con `text-embeddings-inference` según los tags del repositorio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.
- Capacidad multilingüe: limitada al inglés según el campo `language: en`.

## Casos de uso

- Clasificación de titulares de noticias por categoría (AG News): el modelo puede asignar una etiqueta temática a titulares o fragmentos cortos en inglés, aprovechando el ajuste aparente sobre AG News y la ventana de contexto de DistilBERT.
- Moderación de contenido en foros o comentarios: clasificación binaria o multiclase de textos breves en inglés para filtrar spam, toxicidad o categorías temáticas, con un coste de inferencia bajo al tratarse de un modelo de 66 millones de parámetros.
- Enrutamiento de tickets de soporte: asignación automática de categorías a descripciones de incidencias en inglés antes de pasarlas a un sistema de gestión, usando la salida del clasificador como etiqueta de triaje.
- Análisis de sentimiento en reseñas: ajuste o uso directo como extractor de características para clasificar polaridad en reseñas de productos en inglés, con la ventaja de un footprint reducido.
- Etiquetado de datos a escala: generación de etiquetas preliminares sobre grandes corpus en inglés para preanotar datasets antes de revisión humana, gracias al bajo coste computacional del backbone destilado.
- Servicio de clasificación en entornos con recursos limitados: despliegue en CPU o en GPUs de gama baja para pipelines de clasificación en tiempo real donde no es viable un modelo de mayor tamaño.
- Extracción de características para modelos downstream: uso de las representaciones del encoder como entrada para clasificadores ligeros o sistemas de búsqueda semántica en inglés.

## Benchmarks y rendimiento

La model card incluye una tabla con métricas, pero los valores medidos aparecen como "N/A" en todos los casos (Accuracy, F1, parámetros tras factorización, VRAM pico y throughput). Los únicos valores de referencia son los del baseline denso: Accuracy ~82,00 %, F1 ~0,8190, 66.955.779 parámetros y 420,0 MB de VRAM pico. No se han publicado resultados de benchmarks verificables en la información disponible.

| Metrica | Valor medido | Baseline denso |
|---|---|---|
| Accuracy | N/A | ~82,00 % |
| F1 | N/A | ~0,8190 |
| Rango SVD | adaptativo | 768 (completo) |
| Ratio de compresion | 1,00x | 1,00x |
| Parametros antes | 66.955.779 | 66.955.779 |
| Parametros despues | N/A | 66.955.779 |
| VRAM pico | N/A | 420,0 MB |
| Throughput | N/A | Baseline |

## Requisitos de hardware

- VRAM estimada: el baseline denso reporta 420,0 MB de VRAM pico; el valor tras la factorización no está disponible.
- GPU recomendadas: no se especifican; por el tamaño del modelo (66 millones de parámetros) es viable en GPUs consumer como RTX 3060, RTX 4060 o superiores, así como en GPUs de datacenter (A100, H100) sin aprovechamiento pleno de su capacidad.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño reducido del backbone.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y `AutoTokenizer`), `text-embeddings-inference` según los tags; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (la model card marca "N/A tok/s").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-prism | 66.955.779 (antes de factorizar) | No disponible | MIT | Hugging Face |
| distilbert/distilbert-base-uncased | 66.955.779 | 512 tokens | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110.000.000 | 512 tokens | Apache 2.0 | Hugging Face |
| roberta-base | 125.000.000 | 512 tokens | MIT | Hugging Face |

La comparativa se limita a arquitecturas encoder de tamaño similar, ya que no se dispone de métricas publicadas de este checkpoint que permitan contrastar rendimiento frente a alternativas. El modelo base DistilBERT ofrece la misma arquitectura sin factorización SVD y con licencia Apache 2.0.

## Limitaciones y advertencias

- La model card no reporta métricas reales de accuracy ni F1 tras la factorización; los campos aparecen como "N/A", por lo que no hay evidencia publicada de que el rendimiento se preserve.
- El número de parámetros tras la compresión no está documentado, y el ratio de compresión declarado es 1,00x, lo que sugiere que la reducción efectiva de tamaño no está cuantificada.
- El modelo está orientado exclusivamente a inglés; no se declara soporte multilingüe.
- La longitud de contexto no se especifica en la ficha, aunque el backbone DistilBERT está limitado a 512 tokens.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo se indica como 0.0 GB, lo que puede indicar que los pesos no están realmente disponibles o que el repositorio está vacío.
- La fecha de creación (2026-09-19) y la cita bibliográfica a un artículo de 2026 no permiten verificar la existencia de una publicación revisada por pares.
- Riesgo de alucinación y sesgos: no documentados; al ser un clasificador, el riesgo principal es la asignación errónea de etiquetas en dominios distintos al de entrenamiento.
- Licencia MIT: permite uso comercial, pero conviene verificar que los pesos del modelo base DistilBERT (Apache 2.0) sean compatibles con la redistribución.
- El código de ejemplo de la model card carga los pesos con `torch.load` y no muestra cómo instanciar el modelo factorizado, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-prism
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
