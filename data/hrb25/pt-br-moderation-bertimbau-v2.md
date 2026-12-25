# HRB25/pt-br-moderation-bertimbau-v2

## Resumen

HRB25/pt-br-moderation-bertimbau-v2 es un clasificador multietiqueta de moderación de contenido para portugués de Brasil, desarrollado por el usuario HRB25 como ajuste fino de BERTimbau Base (neuralmind/bert-base-portuguese-cased). El modelo recibe texto y devuelve doce puntuaciones independientes, una por cada categoría de la política de moderación, cada una con su propia sigmoide y umbral de decisión. Resuelve el problema de filtrar y clasificar contenido potencialmente problemático en portugués brasileño, un idioma con menos herramientas de moderación maduras que el inglés.

La arquitectura es `BertForSequenceClassification` con aproximadamente 109 millones de parámetros (108.932.364 según los metadatos del Hub) y una ventana de entrada de hasta 512 tokens, con solapamiento de 128 y un máximo de ocho ventanas por documento. La agregación entre ventanas se realiza tomando el máximo por categoría sobre los logits antes de aplicar la sigmoide. La versión V2 introduce ventanas de 512 tokens (frente a la V1), máscaras para etiquetas parcialmente observadas y una regla explícita para distinguir amenaza de odio de acoso con amenaza.

Su relevancia radica en la mejora sustancial frente a la V1: en el conjunto de prueba de 2.202 textos, el F1 macro pasa de 59,6 % a 72,1 % (ganancia de 12,5 puntos porcentuales, IC95 % [10,4; 14,5]) y el F1 micro de 60,3 % a 74,4 %. El modelo se distribuye con licencia MIT y pesos en float32 en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertForSequenceClassification) |
| Parametros totales | 108.932.364 (aproximadamente 109 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana; solapamiento de 128; maximo de 8 ventanas |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | portugues brasileno (pt-BR) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de BERTimbau Base, un transformer encoder BERT con aproximadamente 109 millones de parámetros, adaptado para clasificación multietiqueta mediante una cabeza de clasificación con doce salidas independientes. Cada salida pasa por una sigmoide y se compara con un umbral de 0,5. Para textos que exceden los 512 tokens, se aplica una ventana deslizante con solapamiento de 128 tokens y un máximo de ocho ventanas, agregando los logits por categoría mediante el máximo antes de la sigmoide.

El entrenamiento se realizó sobre un dataset privado con 21.509 ejemplos de entrenamiento y 2.315 de validación, en una NVIDIA A100. Los pesos publicados son la media aritmética de las épocas 8, 9 y 10 del entrenamiento de la V2 con semilla 42. La V2 incorpora máscaras para etiquetas parcialmente observadas, lo que permite entrenar con anotaciones incompletas, y una regla posterior explícita para el caso de acoso con amenaza (se anula la etiqueta de acoso con amenaza cuando hay amenaza de odio). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (en un clasificador BERT no es habitual).

## Capacidades

- Clasificación multietiqueta de texto en portugués brasileño con doce categorías independientes de moderación.
- Detección de amenaza de odio, acoso, acoso con amenaza y otras categorías de la política de moderación (el listado completo de las doce categorías no está detallado en la información disponible).
- Manejo de documentos largos mediante ventana deslizante de 512 tokens con solapamiento de 128 y agregación por máximo de logits.
- Entrenamiento con etiquetas parcialmente observadas (máscaras), lo que permite anotaciones incompletas.
- Regla posterior para desambiguar acoso con amenaza frente a amenaza de odio.
- Soporte de inferencia mediante `transformers` y compatibilidad con Text Embeddings Inference y endpoints compatibles.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un clasificador discriminativo.
- Capacidad multilingüe limitada al portugués brasileño; no se declaran otros idiomas.

## Casos de uso

- Moderación de comentarios en plataformas sociales: el modelo clasifica cada comentario en doce categorías con umbral 0,5 y devuelve decisiones independientes, lo que permite aplicar políticas diferenciadas (ocultar, revisar o bloquear) según la categoría activada.
- Filtrado previo en foros y comunidades: al procesar textos de hasta 512 tokens por ventana con solapamiento de 128, puede analizar publicaciones largas y detectar contenido problemático en cualquier segmento.
- Triaje de colas de revisión humana: con F1 macro de 72,1 % y ROC-AUC macro de 94,3 %, el modelo puede priorizar casos para revisión manual, reduciendo el volumen que llega a moderadores humanos.
- Detección de acoso con amenaza en chats: la regla posterior que anula acoso con amenaza cuando hay amenaza de odio evita duplicar etiquetas y simplifica la escalada a revisión legal.
- Análisis de toxicidad en investigación social: al ser un clasificador multietiqueta con licencia MIT y pesos safetensors, se puede integrar en pipelines de análisis de corpus en portugués brasileño.
- Moderación en tiempo real de bajo coste: con 109 millones de parámetros y pesos float32, puede desplegarse en GPU consumer o incluso CPU para inferencia por lotes, sirviendo como primera capa de filtrado antes de modelos generativos más costosos.
- Anotación asistida de datasets: las doce salidas independientes y las máscaras de etiquetas parcialmente observadas permiten usar el modelo para preetiquetar corpus y reducir el esfuerzo de anotación humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de prueba "PT-BR Moderation Eval" (2.202 textos), con umbral 0,5 y la regla posterior de acoso con amenaza:

| Metrica | Valor |
|---|---|
| F1 micro | 0,7441 |
| F1 macro | 0,7205 |
| Precision micro | 0,7429 |
| Recall micro | 0,7453 |

Comparación con la V1 en el mismo conjunto de prueba, misma máscara de categorías y umbral 0,5:

| Indicador | V1 | V2 |
|---|---|---|
| F1 micro | 60,3 % | 74,4 % |
| F1 macro | 59,6 % | 72,1 % |
| F1 ponderado | 61,9 % | 74,7 % |
| ROC-AUC macro | 89,5 % | 94,3 % |
| AUC-PR macro | 62,1 % | 79,1 % |

La ganancia de F1 macro es de 12,5 puntos porcentuales con IC95 % [10,4; 14,5], intervalo pareado por texto que no incluye la variabilidad entre entrenamientos. ROC-AUC y AUC-PR se calculan sobre puntuaciones brutas antes de la regla posterior. Ninguno de los resultados está verificado de forma independiente (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,44 GB solo para pesos (109 M parámetros × 4 bytes), más overhead de activaciones y batch; en la práctica, menos de 2 GB para lotes moderados.
- VRAM estimada en float16/bfloat16: aproximadamente 0,22 GB para pesos; cuantización a int8 reduciría a unos 0,11 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el entrenamiento se realizó en NVIDIA A100, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` (librería declarada), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; no se declaran integraciones específicas con vLLM, llama.cpp u Ollama (no aplicables a un clasificador BERT).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| HRB25/pt-br-moderation-bertimbau-v2 | 109 M | 512 tokens (ventana deslizante) | pt-BR | MIT | F1 macro 72,1 % en su eval |
| HRB25/pt-br-moderation-bertimbau-v1 | 109 M (mismo base) | no disponible | pt-BR | MIT | F1 macro 59,6 % en el mismo eval |
| neuralmind/bert-base-portuguese-cased | 109 M | 512 tokens | pt-BR | no disponible en la información | Modelo base sin ajuste de moderación |

No se dispone en la información proporcionada de comparativas con otros clasificadores de moderación en portugués (por ejemplo, modelos basados en XLM-R o DeBERTa); no disponibles.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en portugués brasileño; su rendimiento en portugués europeo u otros idiomas no está documentado.
- El dataset de entrenamiento es privado (21.509 ejemplos de entrenamiento, 2.315 de validación), por lo que no se puede auditar su composición ni evaluar sesgos de dominio.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- El F1 macro de 72,1 % implica una tasa de error no trivial; en producción conviene combinar el modelo con revisión humana o reglas adicionales.
- La regla posterior de acoso con amenaza es específica de la política del autor y puede no alinearse con las políticas de moderación de otros entornos.
- El umbral fijo de 0,5 para todas las clases puede no ser óptimo para categorías con distinta prevalencia; no se documentan umbrales por clase.
- La ventana máxima de 512 tokens con solapamiento de 128 y máximo de ocho ventanas limita el análisis de documentos muy largos (más de 3.200 tokens aproximadamente).
- La licencia MIT permite uso comercial, pero los datasets asociados tienen condiciones propias de acceso; el modelo se distribuye en float32, lo que puede requerir conversión si se busca eficiencia.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación; se recomienda calibrar umbrales con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HRB25/pt-br-moderation-bertimbau-v2
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Versión V1: https://huggingface.co/HRB25/pt-br-moderation-bertimbau-v1
- Dataset de evaluación: https://huggingface.co/datasets/HRB25/pt-br-moderation-eval
- Receta de reproducibilidad: https://huggingface.co/HRB25/pt-br-moderation-bertimbau-v2/tree/main/reproducibility
