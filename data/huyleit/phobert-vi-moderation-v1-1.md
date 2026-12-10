# huyleit/phobert-vi-moderation-v1.1

## Resumen

PhoBERT Contextual Content Moderation v1.1 es un modelo de clasificación de texto en vietnamita desarrollado por el usuario huyleit, afinado a partir de `vinai/phobert-base-v2`. Su propósito es la moderación contextual de contenido en redes sociales, con una taxonomía de cuatro clases que distingue entre conversación segura, desahogo con lenguaje soez no dirigido, discurso de odio y crisis de autolesión o ideación suicida. Frente a la moderación basada en palabras clave, el modelo intenta separar el desahogo personal inofensivo de la hostilidad dirigida y detectar señales de riesgo psicológico agudo.

El modelo emplea una arquitectura RoBERTa adaptada al vietnamita (PhoBERT), con 135.001.348 parámetros totales y pesos en safetensors de aproximadamente 515 MB. Se distribuye también en formato ONNX, tanto en FP32 como en INT8 dinámico (unos 130 MB), lo que permite servir el modelo en CPU con bajo coste de memoria. La licencia es MIT y el modelo está etiquetado exclusivamente para el idioma vietnamita.

Es relevante ahora por la escasez de herramientas de moderación específicas para vietnamita que aborden de forma conjunta toxicidad y salud mental, y porque el autor publica artefactos listos para producción (ONNX) junto con un conjunto de datos propio. El modelo es pequeño, desplegable en hardware modesto y encaja en pipelines de moderación de plataformas sociales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RoBERTa (PhoBERT-base-v2), transformer encoder para clasificación de secuencias |
| Parámetros totales | 135.001.348 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los ejemplos de uso truncan a `max_length=128`) |
| Tipos de cuantización | FP32 (PyTorch y ONNX) e INT8 dinámico (ONNX) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo RoBERTa con cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`), construido sobre PhoBERT-base-v2, la variante de RoBERTa preentrenada para vietnamita. La salida son cuatro logits correspondientes a las clases `CLEAN`, `PROFANITY_VENTING`, `HATE_SPEECH` y `SELF_HARM_CRISIS`, con un mapeo `id2label` explícito en la model card.

Según la model card, el ajuste fino se realizó sobre un corpus de redes sociales en vietnamita que integra UIT-ViHSD (dataset de discurso de odio en vietnamita) y datos localizados de crisis de salud mental. El conjunto de datos asociado es `huyleit/vietnamese-social-moderation`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste de umbrales por clase. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto en vietnamita en cuatro categorías: `CLEAN`, `PROFANITY_VENTING`, `HATE_SPEECH` y `SELF_HARM_CRISIS`.
- Distinción contextual entre desahogo con tacos no dirigido y discurso de odio dirigido.
- Detección de señales de crisis de salud mental, incluida ideación suicida y autolesión.
- Salida de probabilidades por clase mediante softmax, lo que permite aplicar umbrales de confianza y revisión humana.
- Inferencia rápida en CPU mediante ONNX Runtime con cuantización INT8 dinámica.
- Integración con el ecosistema Hugging Face `transformers` (pipeline y API de `AutoModelForSequenceClassification`) y con Optimum.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido: es un clasificador discriminativo de una sola pasada.

## Casos de uso

- Moderación de comentarios en redes sociales: el modelo clasifica cada comentario en una de las cuatro categorías y permite aplicar acciones diferenciadas (publicar, publicar con aviso, ocultar o bloquear) según la etiqueta y la confianza.
- Detección de discurso de odio dirigido: al distinguir `HATE_SPEECH` de `PROFANITY_VENTING`, reduce los falsos positivos que generan los filtros por palabras clave cuando un usuario simplemente se desahoga sin atacar a nadie.
- Intervención en crisis de salud mental: cuando la clase predicha es `SELF_HARM_CRISIS`, el sistema puede mostrar recursos de ayuda o líneas de atención en lugar de censurar el mensaje, evitando aislar al usuario en riesgo.
- Filtrado previo en foros y comunidades de videojuegos: el modelo puede marcar automáticamente comentarios tóxicos para revisión humana, con umbral de confianza ajustable para equilibrar carga de moderación y cobertura.
- Moderación en vivo de chats y streams: gracias al artefacto ONNX INT8 de unos 130 MB, puede ejecutarse en CPU junto al servidor de chat con baja latencia y sin GPU dedicada.
- Enrutamiento de tickets de soporte: los mensajes de usuarios que llegan a un sistema de atención al cliente pueden clasificarse para derivar los casos de crisis a un equipo especializado y los de hostilidad a moderación.
- Investigación en NLP social: sirve como línea base para estudiar toxicidad y salud mental en vietnamita, y para comparar contra enfoques léxicos o modelos multilingües más grandes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Contextual Content Moderation | Vietnamese Social Media Moderation Dataset | Accuracy | 0,8124 |
| Contextual Content Moderation | Vietnamese Social Media Moderation Dataset | Macro F1 | 0,7848 |
| Contextual Content Moderation | Vietnamese Social Media Moderation Dataset | Weighted F1 | 0,8111 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5-1 GB, incluyendo pesos y activaciones para secuencias cortas.
- VRAM estimada para inferencia en ONNX INT8: en torno a 130-300 MB de memoria, apta para CPU.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o una RTX 3060 sobran para este modelo. En entornos de servidor, una A100 o H100 no aportan ventaja frente a GPUs pequeñas por el tamaño reducido del modelo.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 de 4 GB, y también en CPU.
- Opciones de despliegue: `transformers` con `pipeline`, PyTorch nativo, ONNX Runtime (recomendado para CPU con INT8), Optimum y servidores de inferencia compatibles con endpoints de Hugging Face.
- Latencia y throughput: no se publican cifras concretas. La model card indica que el ONNX FP32 es aproximadamente un 15 % más rápido que PyTorch en CPU y que la cuantización INT8 logra un ahorro de memoria del 74,8 %.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| huyleit/phobert-vi-moderation-v1.1 | 135 M | No disponible (ejemplos a 128 tokens) | Vietnamita | MIT | Moderación contextual en 4 clases con salud mental |
| vinai/phobert-base-v2 | ~135 M | No disponible | Vietnamita | No disponible en la información | Modelo base preentrenado, sin cabeza de moderación |
| Modelos multilingües de toxicidad (p. ej. variantes de XLM-R) | Cientos de millones | No disponible | Multilingüe | Variable | Clasificación de toxicidad genérica, sin clase de crisis |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, idioma, licencia y enfoque.

## Limitaciones y advertencias

- El modelo solo soporta vietnamita; su uso con otros idiomas no está respaldado y producirá predicciones poco fiables.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- El conjunto de datos de evaluación es propio y personalizado, lo que limita la comparabilidad con otros trabajos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación, especialmente en textos ambiguos, sarcasmo o jerga emergente.
- La detección de crisis de autolesión es sensible: un falso negativo puede impedir una intervención y un falso positivo puede estigmatizar al usuario. Se recomienda revisión humana y umbrales conservadores.
- No se documentan análisis de sesgos por género, región o dialecto dentro del vietnamita.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre el tratamiento de datos personales y contenido sensible recae en el desplegador.
- No se especifican la longitud máxima de contexto soportada ni el comportamiento con secuencias largas; los ejemplos truncan a 128 tokens.
- El modelo no genera texto ni razona de forma multi-paso; no debe emplearse para tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huyleit/phobert-vi-moderation-v1.1
- Modelo base: https://huggingface.co/vinai/phobert-base-v2
- Dataset asociado: https://huggingface.co/datasets/huyleit/vietnamese-social-moderation
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios o demos adicionales.
