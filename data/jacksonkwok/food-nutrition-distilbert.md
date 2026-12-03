# JacksonKwok/food-nutrition-distilbert

## Resumen

Food nutrition category classifier es un modelo de clasificación de texto basado en DistilBERT, desarrollado por JacksonKwok, que asigna nombres de alimentos a una de siete categorías nutricionales: `high_protein`, `high_fat`, `high_sugar`, `high_carbohydrate`, `low_calorie`, `high_fiber` y `balanced`. Forma parte del proyecto AI Health Finance Assistant, donde se utiliza para etiquetar alimentos reconocidos a partir de fotos o introducidos manualmente por el usuario.

El modelo parte de `distilbert-base-uncased` y se ha ajustado mediante fine-tuning supervisado sobre un conjunto pequeño de 140 nombres de alimentos etiquetados a mano. Con 66.958.855 parámetros y un tamaño de repositorio de 0,3 GB, es un modelo ligero pensado para inferencia rápida en entornos con recursos limitados.

Su relevancia es acotada: se trata de un modelo de demostración dentro de un proyecto mayor, no de una herramienta de consejo nutricional. Resulta útil como ejemplo de pipeline de clasificación de alimentos integrado en una aplicación de salud y finanzas personales, y como caso práctico de fine-tuning de DistilBERT para dominios muy específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado, 6 capas) |
| Parametros totales | 66.958.855 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica via PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un DistilBERT, es decir, una versión destilada de BERT con 6 capas de encoder transformer, 66,9 millones de parámetros y una cabeza de clasificación de secuencia sobre el token `[CLS]`. La tarea es clasificación multiclase de etiqueta única sobre siete categorías nutricionales. El vocabulario y el tokenizador son los de `distilbert-base-uncased`, por lo que el texto se normaliza a minúsculas y se tokeniza con WordPiece.

El entrenamiento consistió en un fine-tuning supervisado sobre un conjunto de 140 nombres de alimentos etiquetados manualmente. La model card no detalla hiperparámetros, número de épocas, tamaño de batch, composición exacta del dataset ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco se documenta el uso de RLHF, DPO ni ningún otro ajuste por preferencias, algo esperable en un modelo de clasificación. No se menciona ninguna innovación técnica adicional más allá del propio proceso de destilación heredado de DistilBERT.

## Capacidades

- Clasificación de texto en inglés: asigna un nombre de alimento a una de siete categorías nutricionales.
- Etiquetado de alimentos introducidos por el usuario o reconocidos desde una imagen en el pipeline del proyecto AI Health Finance Assistant.
- Inferencia rápida y ligera, adecuada para ejecución en CPU o GPU de gama baja.
- Integración directa con `transformers` mediante `pipeline("text-classification")`.
- Compatible con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés; no se documenta soporte para otros idiomas.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Etiquetado nutricional en aplicaciones de salud: dado un nombre de alimento en inglés, el modelo devuelve una categoría que la aplicación puede mostrar al usuario junto al registro de comidas. Es adecuado por su latencia baja y su tamaño reducido.
- Clasificación previa en pipelines de reconocimiento de alimentos: tras un modelo de visión que identifica el alimento en una foto, este clasificador asigna la categoría nutricional y alimenta la lógica de negocio del asistente.
- Filtrado y agrupación de listas de alimentos: en una base de datos de ingredientes o recetas, el modelo permite agrupar automáticamente entradas por perfil nutricional para construir menús o recomendaciones.
- Demo educativa de fine-tuning de DistilBERT: sirve como ejemplo reproducible de ajuste de un modelo pequeño para una tarea de clasificación de dominio específico, útil en cursos y tutoriales.
- Prototipado rápido de asistentes de finanzas y salud: el proyecto AI Health Finance Assistant lo emplea para vincular hábitos alimenticios con gasto, y el modelo puede reutilizarse en prototipos similares.
- Preetiquetado para anotación humana: el modelo puede generar etiquetas iniciales sobre nuevos nombres de alimentos que luego un anotador revise, reduciendo el coste de construir un dataset mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de accuracy, F1, precisión o recall sobre el conjunto de entrenamiento ni sobre un conjunto de validación o test.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32), en torno a 250-300 MB en fp16; el repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona correctamente en GTX 1060, RTX 2060, RTX 3060, RTX 4090 y similares.
- Cabe holgadamente en cualquier GPU consumer e incluso en CPU, dado su tamaño de 66,9 millones de parámetros.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (etiqueta oficial), endpoints de Hugging Face, y exportación a ONNX para inferencia optimizada en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por petición en GPU y de decenas de milisegundos en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JacksonKwok/food-nutrition-distilbert | 66,9 M | no disponible (hasta 512 tokens por herencia de DistilBERT) | Clasificación nutricional de alimentos (7 clases) | apache-2.0 | Hugging Face, 58 descargas |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base general (masked LM) | apache-2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base general (masked LM) | apache-2.0 | Hugging Face |
| Modelos de clasificación nutricional especializados | no disponible | no disponible | Clasificación de alimentos | variable | no disponible |

No se dispone de información sobre otros clasificadores nutricionales comparables publicados con métricas que permitan una comparación cuantitativa. La comparación con los modelos base es estructural, no de rendimiento en la tarea.

## Limitaciones y advertencias

- Entrenado sobre solo 140 nombres de alimentos etiquetados a mano: la cobertura es muy reducida y la generalización a alimentos no vistos es incierta.
- El propio autor lo describe como modelo de demostración y advierte explícitamente de que no debe tratarse como consejo nutricional.
- Riesgo elevado de alucinación en el sentido de asignar categorías incorrectas a alimentos ambiguos, compuestos o de nombres poco frecuentes.
- Solo admite inglés; nombres de alimentos en castellano u otros idiomas no están cubiertos por el entrenamiento.
- No se documentan sesgos específicos, pero al ser un dataset pequeño y presumiblemente no representativo de todas las culturas alimentarias, es probable un sesgo hacia alimentos comunes en la dieta occidental angloparlante.
- Licencia apache-2.0: permite uso comercial y modificación, pero al ser un modelo de demostración no se recomienda su uso en producción sin un reentrenamiento y validación con datos propios.
- No se documentan métricas de evaluación, por lo que no es posible estimar su fiabilidad real.
- No apto para decisiones clínicas, dietéticas o de salud sin supervisión de un profesional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JacksonKwok/food-nutrition-distilbert
- Proyecto AI Health Finance Assistant: https://github.com/Ho-Chai-Kwok/ai-health-finance-assistant
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
