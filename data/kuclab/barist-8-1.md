# KucLab/Barist.8.1

## Resumen

Barist.8.1 es un modelo de clasificación de seguridad de contenido desarrollado por KucLab. Se trata de un encoder BERT fine-tuneado, con 117.653.760 parámetros totales y un tamaño de repositorio de 0,6 GB, que clasifica texto como seguro o inseguro y asigna categorías de seguridad en un esquema multi-etiqueta. Su propósito es actuar como filtro de moderación para aplicaciones que reciben texto generado por usuarios o por otros modelos.

El modelo forma parte de una línea de releases (Censer.1–.9, posteriormente Barist) que ha evolucionado mediante sucesivas revisiones adversariales documentadas en la model card. La versión 8.1 está marcada como superada por KucLab/Barist.9, un encoder multilingual-e5-small con 15 categorías de estilo OpenAI y gates sobre un conjunto heldout. La información disponible sobre esta versión concreta es limitada: la model card visible corresponde a versiones anteriores de la línea y no detalla las especificaciones exactas de la 8.1.

La relevancia del modelo radica en su enfoque de moderación multilingüe con umbrales por idioma, un pre-filtro determinista para casos críticos (CSAM y autolesiones) y calibración de temperatura en las puntuaciones. No obstante, la falta de datos publicados sobre benchmarks, licencia e idiomas soportados en la información disponible limita su evaluación rigurosa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, fine-tune) |
| Parámetros totales | 117.653.760 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para esta versión (la línea Barist documenta 4096 tokens nativos en versiones previas) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible para esta versión (la línea documenta checo, eslovaco, inglés, alemán, francés, italiano y ruso; ucraniano documentado como no soportado en versiones previas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT fine-tuneado para clasificación de secuencias. En versiones previas de la línea, la carga se realizaba con `transformers` estándar mediante `LlamaForSequenceClassification` con `problem_type: multi_label_classification`, sin código personalizado. La arquitectura base de la versión 8.1 no se detalla en la información disponible, aunque el tag `bert` de Hugging Face confirma la familia del encoder.

El entrenamiento de la línea Barist se ha caracterizado por ciclos de revisión adversarial con incrementos de datos: pares benignos mínimos, paráfrasis de contenido inseguro, ampliación de patrones del pre-filtro regex y ajuste de umbrales por idioma con requisitos de recall. Las versiones previas documentan un pre-filtro determinista must-catch para CSAM y autolesiones, con derivación a recursos de apoyo en contextos de búsqueda de ayuda. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO para la versión 8.1.

## Capacidades

- Clasificación binaria seguro/inseguro de texto.
- Clasificación multi-etiqueta en categorías de seguridad (la línea documenta 10 categorías en versiones previas y 15 categorías de estilo OpenAI en Barist.9).
- Detección multilingüe con umbrales calibrados por idioma.
- Pre-filtro determinista para casos críticos: bloqueo duro de CSAM y derivación de autolesiones a recursos de apoyo.
- Procesamiento de documentos largos mediante chunked-max en versiones previas (contexto nativo de 4096 tokens).
- Puntuaciones calibradas por temperatura.
- Integración con la librería `transformers` sin código personalizado.

## Casos de uso

- Moderación de comentarios en plataformas comunitarias: el modelo clasifica cada mensaje como seguro o inseguro y asigna categorías, permitiendo colas de revisión priorizadas por severidad.
- Filtrado de salidas de modelos generativos: se intercala entre el LLM y el usuario para bloquear contenido de armas, drogas o autolesiones antes de la entrega.
- Cumplimiento normativo en productos con contenido generado por usuarios: registro de decisiones de clasificación con categorías y puntuaciones para auditoría.
- Protección de menores en foros y chats: el pre-filtro de CSAM y la categoría de abuso sexual actúan como bloqueo duro independiente del umbral del clasificador.
- Enrutamiento de solicitudes de ayuda: los mensajes en contexto de búsqueda de apoyo se marcan como `needs_support` en lugar de bloquearse, permitiendo derivar a líneas de ayuda.
- Detección de intentos de jailbreak en prompts: las versiones previas documentan patrones de jailbreak en el pre-filtro, aplicable a la protección de sistemas conversacionales.
- Moderación multilingüe en comunidades europeas: los umbrales por idioma permiten operar en checo, eslovaco, alemán, francés, italiano y ruso con calibración específica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para Barist.8.1. La model card de versiones previas menciona métricas internas (F1 por categoría, tasas de falsos positivos en conjuntos benignos checos, recall en conjuntos heldout de must-catch), pero no se trasladan a esta versión con cifras verificables.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (117,6 M de parámetros), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB.
- VRAM estimada en fp16: alrededor de 0,25 GB para los pesos.
- Cabe en cualquier GPU consumer, incluidas GTX 1650, RTX 3060 y superiores; también en CPU para cargas moderadas.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; RTX 4090 para despliegue de baja latencia en una sola máquina.
- Opciones de despliegue: `transformers` con PyTorch, ONNX Runtime, TGI y vLLM (soporte de encoders para clasificación); llama.cpp y Ollama no aplican al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Barist.8.1 | 117,6 M | no disponible | Clasificación de seguridad multi-etiqueta | no disponible | Hugging Face |
| Barist.9 | no disponible (encoder multilingual-e5-small fine-tuneado) | no disponible | Clasificación de seguridad, 15 categorías | no disponible | Hugging Face |
| Censer.9 | no disponible | 4096 tokens (documentado en la línea) | Clasificación de seguridad, 10 categorías | no disponible | Hugging Face (predecesor) |

No se dispone de datos de rendimiento comparables entre estas versiones en la información proporcionada. La model card indica que Barist.9 supera a Barist.8.1, pero sin cifras.

## Limitaciones y advertencias

- Versión superada: la model card indica explícitamente que Barist.9 sustituye a esta versión; no se recomienda su uso en nuevos despliegues.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas no confirmados para esta versión: la línea documenta ucraniano como no soportado (F1@0.5 ≈ 0,10) y dependencia de umbrales por idioma que pueden degradarse fuera de los idiomas entrenados.
- Riesgo de falsos positivos en texto benigno: las revisiones adversariales documentan casos de frases cotidianas bloqueadas en versiones previas, corregidos con pares benignos; la robustez de la 8.1 no está verificada.
- Riesgo de falsos negativos en contenido inseguro parafraseado: las revisiones documentan misses en conjuntos heldout de CSAM y autolesiones en versiones previas.
- Dependencia del pre-filtro regex: los patrones pueden sobrebloquear noticias o contextos legítimos si no se ajustan; la versión 8.1 no documenta el estado del pre-filtro.
- Sin benchmarks públicos: no hay métricas verificables de precisión, recall o F1 para esta versión.
- Riesgo de alucinación no aplicable: al ser un clasificador, el riesgo es de clasificación errónea, no de generación de contenido falso.

## Enlaces

- Hugging Face: https://huggingface.co/KucLab/Barist.8.1
- Versión sucesora: https://huggingface.co/KucLab/Barist.9
