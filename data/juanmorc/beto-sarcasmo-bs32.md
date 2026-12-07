# juanmorc/beto-sarcasmo-bs32

## Resumen

beto-sarcasmo-bs32 es un modelo de clasificación de texto en español obtenido mediante fine-tuning del checkpoint BETO (dccuchile/bert-base-spanish-wwm-cased), un BERT base entrenado específicamente para español con enmascaramiento de palabras completas (whole word masking). El modelo lo publica el usuario juanmorc en Hugging Face y su nombre sugiere que está orientado a la detección de sarcasmo, aunque la model card no documenta explícitamente el dataset ni la tarea exacta.

Técnicamente se trata de un transformer encoder de tipo BERT con 109.852.418 parámetros totales, arquitectura estándar de 12 capas y clasificación sobre la representación del token [CLS]. El entrenamiento se realizó con la librería Transformers (versión 5.23.0) durante 8 épocas, con batch size 32, learning rate 2e-05, optimizador AdamW fused y precisión mixta nativa, alcanzando una accuracy de 0,9243 y un F1 macro de 0,9205 en el conjunto de evaluación.

Su relevancia es acotada pero concreta: cubre una tarea de clasificación binaria/multiclase en español (sarcasmo) con métricas razonables, un tamaño manejable para inferencia en CPU o GPU consumer, y compatibilidad con el ecosistema Transformers y text-embeddings-inference. No obstante, la documentación es muy escasa y no se especifican ni el dataset, ni las etiquetas, ni la licencia, lo que limita su uso en producción sin verificación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT base (BERT-base spanish WWM cased) |
| Parametros totales | 109.852.418 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT base: 512 tokens máximo, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización dinámica estándar de PyTorch/Transformers) |
| Idiomas soportados | no disponible en la model card; el modelo base es específico para español |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de dccuchile/bert-base-spanish-wwm-cased, un BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, ~110M parámetros) entrenado por el equipo de dccuchile con whole word masking sobre un corpus en español. Sobre esa base se añade una cabeza de clasificación de secuencias (sequence classification) y se realiza fine-tuning supervisado con etiquetas de la tarea objetivo (presumiblemente sarcasmo/no sarcasmo, aunque no se documenta).

Los hiperparámetros de entrenamiento declarados son: learning rate 2e-05, train batch size 32, eval batch size 64, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler linear con warmup del 10%, 8 épocas y precisión mixta nativa (AMP). El entrenamiento se ejecutó con Transformers 5.23.0, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo técnicas de regularización adicionales más allá del fine-tuning estándar. La curva de validación muestra sobreajuste a partir de la época 3: la training loss cae de 0,0903 a 0,0034 mientras la validation loss sube de 0,3185 a 0,5942, aunque la accuracy se mantiene estable en torno a 0,92.

## Capacidades

- Clasificación de texto en español: salida de etiquetas de clase sobre una secuencia de entrada (presumiblemente detección de sarcasmo).
- Fine-tuning supervisado sobre BETO: hereda la tokenización y el vocabulario cased del modelo base en español.
- Inferencia ligera: 110M parámetros, adecuado para CPU y GPU de gama baja.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es un clasificador discriminativo, no un modelo generativo.
- Capacidades multilingües: no documentadas; el modelo base es monolingüe en español.

## Casos de uso

- Moderación de comentarios en foros y redes sociales: clasificar mensajes potencialmente sarcásticos o irónicos para enrutarlos a revisión humana o a un modelo generativo con instrucciones específicas.
- Análisis de sentimiento con matiz irónico: complementar un pipeline de sentimiento estándar detectando sarcasmo que invertiría la polaridad aparente del texto.
- Investigación en PLN en español: punto de partida para experimentos de detección de ironía o como baseline en trabajos académicos sobre sarcasmo.
- Etiquetado asistido de datasets: preanotar grandes volúmenes de texto en español para acelerar el etiquetado humano en proyectos de anotación.
- Monitorización de reputación de marca: detectar menciones sarcásticas o burlonas hacia una marca en reseñas y tuits que un análisis literal clasificaría como positivas.
- Filtrado en pipelines de datos: descartar o marcar ejemplos sarcásticos antes de entrenar otros modelos de sentimiento o de generación, evitando sesgos en el corpus.
- Clasificación por lotes en CPU: al tener 110M parámetros, puede desplegarse en servidores sin GPU para procesar volúmenes moderados con latencia aceptable.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no especificado):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,5942 |
| Accuracy | 0,9243 |
| F1 Macro | 0,9205 |
| F1 Weighted | 0,9243 |

Evolución por épocas (extracto):

| Epoca | Validation loss | Accuracy | F1 Macro | F1 Weighted |
|---|---|---|---|---|
| 1 | 0,2585 | 0,8997 | 0,8939 | 0,8993 |
| 2 | 0,2260 | 0,9165 | 0,9124 | 0,9165 |
| 3 | 0,3185 | 0,9225 | 0,9185 | 0,9224 |
| 4 | 0,4733 | 0,9215 | 0,9173 | 0,9213 |
| 5 | 0,5355 | 0,9225 | 0,9186 | 0,9224 |
| 6 | 0,5893 | 0,9233 | 0,9189 | 0,9230 |
| 7 | 0,5906 | 0,9228 | 0,9189 | 0,9227 |
| 8 | 0,5942 | 0,9243 | 0,9205 | 0,9243 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni se especifica el dataset de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 440 MB de pesos (110M parámetros × 4 bytes) más activaciones; en fp16, unos 220 MB. Con batch pequeño cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna; una RTX 3060, RTX 4090, T4, A10 o A100 son más que suficientes. El modelo no aprovecha GPUs de gama alta por su reducido tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3050, etc.).
- Opciones de despliegue: Transformers (PyTorch), text-embeddings-inference (según tags), ONNX Runtime, TorchScript, y cuantización dinámica con PyTorch. No se han publicado conversiones a GGUF ni a Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño, se espera latencia de milisegundos por secuencia en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| juanmorc/beto-sarcasmo-bs32 | 109.852.418 | no disponible (BERT base: 512) | Clasificación de texto (sarcasmo) | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased | ~110M | 512 | Modelo base (masked LM) | no disponible en la informacion | Hugging Face |
| PlanTL-GOB-ES/roberta-base-bne | ~125M | 512 | Modelo base en español | no disponible en la informacion | Hugging Face |

No se dispone de información sobre benchmarks comparativos con otros clasificadores de sarcasmo en español, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Documentación insuficiente: no se especifican el dataset de entrenamiento, las etiquetas, el número de clases, la composición del corpus ni el proceso de anotación, lo que impide evaluar la validez de las métricas.
- Sobreajuste probable: la validation loss aumenta de 0,2260 (época 2) a 0,5942 (época 8) mientras la training loss cae a 0,0034, indicando que el modelo ha memorizado el conjunto de entrenamiento. Las métricas de evaluación podrían no generalizar a datos nuevos.
- Sesgos conocidos: no documentados. Al derivar de BETO, puede heredar sesgos de género, origen o registro presentes en el corpus del modelo base.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en textos ambiguos, irónicos de forma sutil o con jerga no vista en entrenamiento.
- Limitaciones de contexto e idioma: la model card no confirma la longitud máxima de entrada; por arquitectura BERT base se asume 512 tokens, pero no está verificado. El modelo es monolingüe en español (heredado del base), aunque esto no se declara explícitamente.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si se permite uso comercial. No debe utilizarse en producción sin aclarar este punto con el autor.
- Fecha de creación inusual (2026-11-11) en los metadatos: conviene verificar la integridad del repositorio antes de confiar en él.
- Sin garantías de mantenimiento: 65 descargas y 0 likes indican un modelo de nicho con poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/juanmorc/beto-sarcasmo-bs32
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
