# Luke254/twitter-roberta-emotion

## Resumen

`Luke254/twitter-roberta-emotion` es un clasificador de emociones de seis clases afinado a partir de `cardiffnlp/twitter-roberta-base`, un checkpoint de RoBERTa preentrenado sobre corpus de Twitter. El modelo toma texto corto e informal en inglés (tuits, comentarios, mensajes de redes sociales) y asigna una de seis etiquetas: `sadness`, `joy`, `love`, `anger`, `fear` o `surprise`. Lo publica el usuario Luke254 en el Hub de Hugging Face bajo licencia MIT, con código asociado en el repositorio `LukeSantossz/tweet-sentiment-analysis`.

El ajuste se ha realizado sobre el dataset `dair-ai/emotion` (configuración `split`), con 16.000 ejemplos de entrenamiento, 2.000 de validación y 2.000 de test, en modalidad de etiqueta única. Con 124,65 millones de parámetros, una ventana efectiva de 128 tokens y un entrenamiento de 3 épocas a 2e-05 de tasa de aprendizaje durante unas 3,5 horas, el autor reporta un 0,9225 de accuracy y un 0,8819 de macro F1 en test.

Su relevancia es práctica: es un modelo pequeño y ligero (repo de 0,5 GB en safetensors) que permite clasificar emociones en tiempo real sobre texto de redes sociales en CPU o en GPU de gama baja, con una receta de preprocesado explícita y reproducible. No es un modelo generativo ni de razonamiento: es un encoder de clasificación cerrado a seis etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer, base model `cardiffnlp/twitter-roberta-base`) |
| Parametros totales | 124.650.246 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; admite cuantizacion dinamica via herramientas de terceros, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder RoBERTa de 12 capas y 124,65 millones de parámetros con una cabeza de clasificación sobre seis clases. Parte del checkpoint `cardiffnlp/twitter-roberta-base`, preentrenado sobre texto de Twitter, lo que alinea el dominio del vocabulario y de los patrones linguisticos con la tarea objetivo. El hecho de ser un encoder bidireccional y no un modelo causal implica que no genera texto: solo produce logits por clase.

El entrenamiento se hizo sobre `dair-ai/emotion` (`split`), con 16.000 ejemplos de train, 2.000 de validación y 2.000 de test, secuencia máxima de 128 tokens, 3 épocas, tasa de aprendizaje 2e-05, batch de entrenamiento 16, batch de evaluación 32, 500 pasos de warmup, weight decay 0,01, pesos de clase balanceados por frecuencia inversa, selección por macro F1 y early stopping con paciencia 2, semilla 42, en 3 h 31 min 46 s. No se documenta uso de RLHF, DPO ni tecnicas de decodificación especulativa; es un ajuste supervisado estandar. Es destacable el contrato de preprocesado `preprocess_for_model`: las menciones (`@usuario`) se normalizan al token literal `@user`, las URL a `http`, y se preservan sin cambios mayúsculas, hashtags y emoji.

## Capacidades

- Clasificación de emociones en texto corto en inglés con seis etiquetas fijas: `sadness`, `joy`, `love`, `anger`, `fear`, `surprise`.
- Salida de etiqueta única (single-label) con distribución de probabilidad por clase mediante `pipeline("text-classification", top_k=None)`.
- Robustez a texto informal de redes sociales gracias al preentrenamiento sobre Twitter y a la normalización de menciones y URL.
- Preservación de emoji, hashtags y mayúsculas en el preprocesado, lo que permite que el modelo aproveche señales de énfasis y emoticonos.
- Integración directa con Hugging Face Transformers y el endpoint de clasificación del Hub.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni generación de texto, ni visión, ni audio.
- No soporta salidas multi-etiqueta ni etiquetas fuera del conjunto de seis clases.

## Casos de uso

- Monitorizacion de marca en redes sociales: clasificar en tiempo real menciones y tuits sobre una marca en emociones básicas para alimentar un panel de sentimiento más allá de positivo/negativo. El modelo es lo bastante pequeño (124,65 M de parámetros) para procesar miles de mensajes por GPU en lotes.
- Escucha social por temática de crisis: detectar picos de `fear` o `anger` en conversaciones públicas asociadas a un evento y activar alertas tempranas para equipos de comunicación.
- Análisis de opinión sobre productos o lanzamientos: etiquetar reseñas cortas y comentarios de cliente para separar quejas de `anger`/`sadness` de reacciones de `joy`/`love`, sin necesidad de un LLM.
- Enriquecimiento de datasets anotados: etiquetar de forma automática corpus de tuits en inglés con las seis emociones del dataset `dair-ai/emotion` como paso previo a entrenamientos o estudios académicos, aplicando el mismo `preprocess_for_model` documentado para asegurar consistencia.
- Filtrado previo en pipelines de moderación: usar la salida de `anger` o `fear` como señal auxiliar (no decisiva) para priorizar cola de revisión humana de comentarios.
- Investigación en psicología computacional o análisis de discourse digital: agregar la distribución de emociones por usuario, comunidad o franja horaria para estudios de evolución del tono emocional en redes.
- Clasificación batch en CPU en entornos sin GPU: al ser un encoder base, basta con memoria RAM acorde al lote y no requiere infraestructura GPU para volúmenes moderados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados por un tercero):

| Conjunto | Accuracy | Macro F1 |
|---|---|---|
| Validación (`dair-ai/emotion`, split) | 0.9320 | 0.9104 |
| Test (`dair-ai/emotion`, split) | 0.9225 | 0.8819 |

En el `model-index` publicado figuran como métricas oficiales de la model card: Accuracy = 0,9225 y Macro F1 = 0,8819 sobre test.

F1 por clase (según la model card):

| Clase | F1 validación | F1 test |
|---|---|---|
| sadness | 0.9597 | 0.9606 |
| joy | 0.9504 | 0.9456 |
| love | 0.8721 | 0.8385 |
| anger | 0.9345 | 0.9267 |
| fear | 0.8806 | 0.8795 |
| surprise | 0.8652 | 0.7403 |

El desequilibrio mas marcado está en `surprise`, cuyo F1 cae a 0,7403 en test, y en `love` (0,8385). No se han publicado en la información proporcionada resultados frente a otros modelos ni métricas adicionales (por ejemplo, MMLU, HumanEval o GSM8K), que no aplican a un clasificador de emociones.

## Requisitos de hardware

- VRAM estimada: en FP32 los pesos ocupan unos 500 MB (124,65 M de parámetros × 4 bytes), más activaciones; en FP16/BF16 aproximadamente 250 MB de pesos. Con cuantizacion dinámica de 8 bits se puede bajar a unos 130 MB de pesos, aunque el autor no documenta una receta de cuantizacion oficial.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM es suficiente para inferencia en lotes modestos (T4, L4, RTX 3050 o superiores). Para lotes grandes o throughput alto, una A10G, L4 o A100 ofrecen margen de sobra; en la práctica el modelo no exige GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2-4 GB de VRAM (RTX 3050/3060/4060, GTX 1660, etc.), y también en CPU para cargas moderadas.
- Opciones de despliegue: Hugging Face Transformers `pipeline("text-classification")`, servidor de inferencia de Hugging Face, ONNX Runtime, TorchScript, y despliegue en frameworks de servidores de modelos compatibles con encoder de clasificación. No se documenta compatibilidad específica con vLLM o TGI (pensados para modelos generativos), ni con llama.cpp o Ollama (requieren pesos GGUF, no documentados por el autor).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información proporcionada comparaciones con otros modelos. A modo orientativo, los modelos comparables de la misma categoría serían clasificadores de emociones en inglés basados en RoBERTa/BERT ajustados sobre `dair-ai/emotion` o sobre `tweet_eval`; sin embargo, no disponemos de cifras ni disponibilidad verificadas de esos alternativos en el material facilitado.

| Modelo | Parametros | Contexto | Accuracy test reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luke254/twitter-roberta-emotion | 124,65 M | 128 tokens | 0,9225 | MIT | Hugging Face |
| Alternativas RoBERTa/BERT para emociones | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio restringido: está entrenado y validado solo con texto corto e informal en inglés (tuits). No se ha validado en texto formal, long-form ni en otros idiomas.
- Longitud máxima de 128 tokens: cualquier entrada más larga se trunca, con la consiguiente pérdida de contexto.
- Conjunto cerrado de etiquetas: no puede expresar emociones fuera de las seis clases (`sadness`, `joy`, `love`, `anger`, `fear`, `surprise`) ni devolver etiquetas múltiples. Las emociones mixtas o gradaciones finas se colapsan.
- F1 bajo en `surprise` (0,7403 en test): esta clase debe tratarse con cautela en aplicaciones sensibles.
- Preprocesado obligatorio: si en inferencia no se aplica `preprocess_for_model` (normalización de menciones a `@user` y URL a `http`), la precisión puede degradarse; el contrato está documentado en la model card.
- No calibrado ni validado para decisiones clínicas, de seguridad o de moderación. Cualquier uso en esos ámbitos requiere validación independiente y supervisión humana.
- Riesgo de sesgos derivados del dataset `dair-ai/emotion` y del corpus de Twitter (lenguaje informal, sesgo de plataforma y de idioma), no evaluados explicitamente por el autor.
- Los resultados publicados (accuracy 0,9225, macro F1 0,8819) son declarados por el autor y figuran como no verificados en el `model-index`.
- Estado del modelo en el Hub: 0 descargas y 0 "likes" en la información disponible; sin evidencia de validación comunitaria todavía.
- Licencia MIT permite uso comercial, redistribución y modificación, siempre que se incluya el aviso de copyright y la licencia; conviene revisar la licencia del modelo base `cardiffnlp/twitter-roberta-base` (MIT, según su model card) y las condiciones de uso del dataset `dair-ai/emotion` antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luke254/twitter-roberta-emotion
- Modelo base: https://huggingface.co/cardiffnlp/twitter-roberta-base
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
- Código del proyecto: https://github.com/LukeSantossz/tweet-sentiment-analysis
