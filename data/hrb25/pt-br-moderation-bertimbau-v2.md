# HRB25/pt-br-moderation-bertimbau-v2

## Resumen

pt-br-moderation-bertimbau-v2 es un clasificador multietiqueta de moderación de texto en portugués brasileño desarrollado por el usuario HRB25. Se trata de un ajuste fino (fine-tuning) de BERTimbau Base (neuralmind/bert-base-portuguese-cased), un transformer encoder de tipo BERT con aproximadamente 109 millones de parámetros. El modelo produce doce puntuaciones independientes, una por cada categoría de la política de moderación, aplicando una función sigmoide a cada logit y comparando con un umbral de 0,5.

La versión V2 introduce ventanas de hasta 512 tokens con solapamiento de 128 (máximo ocho ventanas), máscaras para etiquetas parcialmente observadas y una regla explícita para distinguir amenaza de odio de acoso con amenaza. Frente a la V1, el F1 macro pasa de 59,6 % a 72,1 % y el F1 micro de 60,3 % a 74,4 % sobre el mismo conjunto de test de 2.202 textos.

El modelo es relevante porque cubre una necesidad poco atendida: la moderación multietiqueta especializada en portugués brasileño con licencia MIT, lo que facilita su integración en plataformas de contenido, foros y sistemas de atención al cliente sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertForSequenceClassification), transformer encoder |
| Parametros totales | 108.932.364 (~109 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana; solapamiento de 128; maximo 8 ventanas |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | Portugues brasileno (pt-BR) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de BERTimbau Base, un transformer encoder bidireccional de 12 capas y 109 millones de parámetros. La cabeza de clasificación es `BertForSequenceClassification` configurada para clasificación multietiqueta con 12 salidas independientes, cada una con activación sigmoide. La agregación entre ventanas se realiza tomando el máximo por categoría sobre los logits antes de la sigmoide, lo que permite procesar textos largos divididos en ventanas de hasta 512 tokens con solapamiento de 128 y un máximo de ocho ventanas.

El entrenamiento se realizó sobre un dataset privado con 21.509 ejemplos de entrenamiento y 2.315 de validación, usando una NVIDIA A100. Los pesos publicados corresponden a la media aritmética de las épocas 8, 9 y 10 del entrenamiento de la V2 con semilla 42. Se emplearon máscaras para etiquetas parcialmente observadas, lo que permite entrenar con anotaciones incompletas. La decisión final aplica un umbral de 0,5 a todas las clases más una posregla de acoso con amenaza que anula la etiqueta de acoso cuando existe amenaza de odio. El autor indica que una verificación adicional con semillas 43 y 44 está en curso, pero esos resultados no forman parte de las métricas publicadas.

## Capacidades

- Clasificación multietiqueta de texto en portugués brasileño con 12 categorías independientes de moderación.
- Detección de múltiples infracciones simultáneas en un mismo texto (multietiqueta, no exclusiva).
- Procesamiento de textos largos mediante ventanas de hasta 512 tokens con solapamiento y agregación por máximo de logits.
- Manejo de etiquetas parcialmente observadas durante el entrenamiento (máscaras de categorías).
- Posregla específica para distinguir amenaza de odio de acoso con amenaza.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales: es un clasificador puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderación de comentarios en foros y redes sociales: el modelo clasifica cada mensaje en las 12 categorías de la política y permite aplicar acciones automáticas (ocultar, revisar, bloquear) según las etiquetas activadas y el umbral de 0,5.
- Filtrado previo en pipelines de atención al cliente: al procesar mensajes entrantes de usuarios, el clasificador detecta acoso, amenazas o contenido ofensivo antes de que lleguen a un agente humano, reduciendo la exposición del personal.
- Moderación de reseñas y opiniones de productos: con 512 tokens por ventana y hasta ocho ventanas, puede analizar reseñas largas y señalar simultáneamente múltiples problemas (insultos, spam, amenazas) en una sola pasada.
- Clasificación de contenido generado por usuarios en plataformas educativas: el modelo permite etiquetar foros de discusión y chats de aula para alertar a moderadores sobre mensajes que combinen varias categorías de infracción.
- Análisis de toxicidad en datasets de investigación: al ser un clasificador multietiqueta con licencia MIT, se puede usar para anotar corpus en portugués brasileño y estudiar la prevalencia de distintas categorías de contenido dañino.
- Integración en sistemas de confianza y seguridad (trust & safety): el modelo sirve como primera capa de triaje en colas de revisión, priorizando los textos con mayor número de etiquetas activas o mayor puntuación en categorías críticas.
- Detección de acoso con amenaza: la posregla específica permite separar casos de acoso simple de aquellos que incluyen amenaza de odio, lo que facilita escalar estos últimos a revisión humana prioritaria.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test "PT-BR Moderation Eval" (2.202 textos), umbral 0,5 y posregla de acoso con amenaza. Los valores de `verified` figuran como `false` en el model-index.

| Metrica | Valor |
|---|---|
| F1 micro | 0,7441 |
| F1 macro | 0,7205 |
| Precision micro | 0,7429 |
| Recall micro | 0,7453 |

Comparación V1 vs V2 declarada por el autor sobre el mismo conjunto de test:

| Indicador | V1 | V2 |
|---|---|---|
| F1 micro | 60,3 % | 74,4 % |
| F1 macro | 59,6 % | 72,1 % |
| F1 ponderado | 61,9 % | 74,7 % |
| ROC-AUC macro | 89,5 % | 94,3 % |
| AUC-PR macro | 62,1 % | 79,1 % |

El autor reporta un ganancia de F1 macro de 12,5 puntos porcentuales con IC95 % [10,4; 14,5], intervalo pareado por texto que no incluye la variabilidad entre entrenamientos. ROC-AUC y AUC-PR se calculan sobre puntuaciones brutas antes de la posregla.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en float32 (109 M de parámetros × 4 bytes) más el overhead de activaciones; en float16 o int8 baja a unos 0,25 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento se realizó en NVIDIA A100, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (TEI, el modelo está marcado como `text-embeddings-inference` y `endpoints_compatible`), ONNX Runtime, y exportación a otros runtimes de inferencia. No se indica soporte nativo de llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de comparación documentado es la versión anterior del mismo modelo (V1), cuyos resultados se incluyen en la sección de benchmarks. Otros clasificadores de moderación en portugués (como variantes de BERTimbau ajustadas para toxicidad) no aparecen referenciados en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al entrenarse sobre un dataset privado de 21.509 ejemplos, los sesgos del corpus de anotación pueden transferirse al modelo.
- Riesgo de alucinación: no aplica en el sentido generativo (es un clasificador), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, con F1 macro de 72,1 % que indica margen de error considerable.
- Limitaciones de contexto: la ventana es de 512 tokens por fragmento; textos muy largos se dividen en hasta ocho ventanas con solapamiento de 128, lo que puede perder dependencias entre fragmentos alejados.
- Limitaciones de idioma: el modelo está especializado exclusivamente en portugués brasileño; su rendimiento en portugués europeo u otros idiomas no está documentado.
- Restricciones de licencia: el modelo tiene licencia MIT, pero los datasets asociados tienen condiciones propias de acceso, lo que puede limitar la reproducibilidad completa.
- Caveats para producción: los resultados de benchmark están marcados como no verificados (`verified: false`); la estabilidad entre semillas (43 y 44) está en curso y no forma parte de las métricas publicadas; el umbral de 0,5 y la posregla son específicos de esta versión y deben replicarse exactamente para reproducir los resultados.
- El dataset de entrenamiento es privado, lo que impide auditar la composición y distribución de las categorías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HRB25/pt-br-moderation-bertimbau-v2
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Versión anterior (V1): https://huggingface.co/HRB25/pt-br-moderation-bertimbau-v1
- Dataset de evaluación: https://huggingface.co/datasets/HRB25/pt-br-moderation-eval
- Receta de reproducibilidad: https://huggingface.co/HRB25/pt-br-moderation-bertimbau-v2/tree/main/reproducibility
