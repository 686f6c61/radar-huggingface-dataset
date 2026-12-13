# Group64/campusdesk-encoder

## Resumen

Campusdesk-encoder es un modelo de clasificación de texto publicado en Hugging Face por el usuario Group64 bajo el identificador `Group64/campusdesk-encoder`. A partir de los metadatos del repositorio y del recuento real de parámetros en los pesos safetensors (135.327.748 parámetros), se trata de un encoder basado en la familia DistilBERT, tal como indica la etiqueta `distilbert` del Hub, aunque el volumen de parámetros es notablemente superior al de un DistilBERT estándar (unos 66 millones), lo que sugiere una configuración ampliada o un modelo derivado con mayor anchura de capas.

El modelo está orientado a la tarea de clasificación de texto (`text-classification`) y se distribuye en formato safetensors con un tamaño de repositorio de 0,5 GB. El nombre "campusdesk" sugiere un uso previsto en entornos de escritorio o asistencia universitaria, aunque no hay documentación que lo confirme. La model card es la plantilla automática de Hugging Face y no aporta información sobre datos de entrenamiento, licencia, idiomas ni evaluación.

La relevancia de esta ficha es limitada: se trata de un modelo sin descargas ni likes en el momento de la consulta, con una model card vacía y sin licencia declarada. Resulta adecuado para quien necesite evaluar rápidamente su arquitectura y decidir si merece la pena inspeccionarlo, pero no hay evidencia pública de su calidad ni de su procedencia de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (etiqueta `distilbert` en el Hub) |
| Parametros totales | 135.327.748 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La etiqueta `distilbert` del Hub y el pipeline `text-classification` sitúan el modelo en la familia de encoders bidireccionales derivados de BERT, con destilación como técnica de compresión habitual. Sin embargo, el recuento real de parámetros (135,3 millones) duplica aproximadamente el de un DistilBERT canónico, lo que indica que o bien se ha ampliado la dimensión oculta y el número de capas, o bien se ha construido sobre una variante de mayor tamaño y se ha etiquetado como distilbert por convención. No hay información en la model card que aclare esta discrepancia.

No se dispone de datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset, la existencia de ajuste fino supervisado, RLHF o DPO, ni sobre innovaciones técnicas como atención lineal o decodificación especulativa. La model card es la plantilla automática y todos los campos de entrenamiento aparecen como "[More Information Needed]". Tampoco se documenta el proceso de destilación, el profesor utilizado ni la función de pérdida.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, por lo que la salida esperada es una etiqueta o distribución de probabilidad sobre clases predefinidas.
- Generación de embeddings de texto: la etiqueta `text-embeddings-inference` sugiere compatibilidad con pipelines de extracción de representaciones vectoriales, aunque no se especifica la dimensionalidad.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede desplegarse en la infraestructura de inferencia de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documenta capacidad multilingüe ni visión, audio u otras modalidades.
- Al ser un encoder de clasificación, no genera texto libre de forma nativa.

## Casos de uso

- Clasificación de tickets de soporte en un escritorio de ayuda universitario: dado el nombre "campusdesk", el modelo podría emplearse para etiquetar consultas entrantes por categoría (matrícula, becas, incidencias técnicas) y enrutarlas al departamento adecuado, aprovechando su naturaleza de encoder de clasificación.
- Filtrado de correo y moderación de contenidos: un encoder de 135 millones de parámetros puede ejecutarse en CPU con latencia baja para clasificar mensajes como spam, phishing o legítimos en un flujo de preprocesado.
- Análisis de sentimiento en encuestas de satisfacción: el modelo puede ajustarse o usarse directamente para etiquetar respuestas abiertas de estudiantes o usuarios en categorías positiva, neutra y negativa.
- Extracción de embeddings para búsqueda semántica: la etiqueta `text-embeddings-inference` permite integrarlo en un servicio de recuperación de documentos, indexando fragmentos de texto y consultando por similitud vectorial.
- Detección de intención en asistentes conversacionales: en un chatbot de escritorio, el encoder puede clasificar la intención del usuario antes de derivar a un modelo generativo, reduciendo coste computacional.
- Etiquetado automático de documentación interna: clasificación de artículos de base de conocimiento por tema para facilitar la navegación y el mantenimiento del corpus.
- Preclasificación en pipelines de anotación humana: uso como primer filtro para priorizar qué muestras revisar manualmente, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (135,3 M × 4 bytes), más activaciones y overhead del runtime; en la práctica, menos de 2 GB.
- VRAM estimada en fp16: aproximadamente 0,27 GB para pesos; en int8, unos 0,14 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con pipeline de clasificación, `text-embeddings-inference` (según etiqueta), y potencialmente ONNX Runtime o llama.cpp no aplican por ser encoder; vLLM y TGI no están confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles; para un encoder de este tamaño se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Group64/campusdesk-encoder | 135,3 M | no disponible | Clasificación de texto | no disponible | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66 M | 512 tokens | Clasificación / embeddings | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 tokens | Clasificación / embeddings | Apache 2.0 | Hugging Face, ampliamente usado |
| roberta-base | 125 M | 512 tokens | Clasificación / embeddings | MIT | Hugging Face, ampliamente usado |

La comparación es aproximada: no hay datos de rendimiento del modelo evaluado, y las alternativas son referencias consolidadas de la misma familia de encoders. El modelo de Group64 no declara licencia ni idiomas, lo que dificulta su adopción frente a las alternativas con licencias permisivas y documentación completa.

## Limitaciones y advertencias

- Model card automática y vacía: no hay información sobre datos de entrenamiento, sesgos, evaluación ni uso previsto, lo que impide auditar el modelo.
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o inspeccionar el repositorio antes de desplegarlo en producción.
- Idiomas no declarados: se desconoce si el modelo está entrenado en inglés, castellano u otros idiomas, y su rendimiento fuera del dominio de entrenamiento es incierto.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validación externa.
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas o sobreconfiadas en dominios alejados del corpus de entrenamiento.
- Longitud de contexto desconocida: si sigue la convención BERT, probablemente 512 tokens, pero no está confirmado; textos más largos podrían truncarse.
- Fecha de creación futura (2026-12-12) en los metadatos: conviene verificar la integridad del repositorio antes de confiar en él.
- Sin información sobre el proceso de destilación ni sobre el profesor utilizado, no se puede evaluar la fidelidad respecto a un modelo mayor.

## Enlaces

- Hugging Face: https://huggingface.co/Group64/campusdesk-encoder
- Paper de referencia citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
