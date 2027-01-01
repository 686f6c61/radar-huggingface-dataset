# Horizon-Labs/multilingual-toxicity-base

## Resumen
Multilingual Toxicity Base es un clasificador multi-etiqueta de toxicidad en comentarios de texto, desarrollado por Horizon-Labs y construido sobre el modelo base jhu-clsp/mmBERT-base (ModernBERT multilingüe). Emplea las siete etiquetas clásicas de Detoxify (toxicity, severe_toxicity, obscene, threat, insult, identity_attack, sexual_explicit) y funciona en inglés y otras 33 lenguas, lo que lo convierte en un sustituto multilingüe directo de unitary/unbiased-toxic-roberta.

Con 307,5 millones de parámetros y una longitud de contexto de 512 tokens (derivada del max_length indicado para pipeline en la integración con LLM Guard), resuelve la moderación de contenido en plataformas con tráfico lingüísticamente diverso sin necesidad de desplegar un clasificador distinto por idioma. Se entrenó sobre google/civil_comments y Horizon-Labs/civil-comments-multilingual.

Su relevancia actual radica en que ofrece licencia Apache-2.0, pesos en safetensors y ONNX (incluida una versión quantizada int8 de 641 MB para CPU y navegador vía transformers.js), y es compatible con los scanners de LLM Guard, lo que facilita integrarlo tanto en pipelines de moderación web como en protección de entradas y salidas de modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (ModernBERT / mmBERT) para clasificacion de texto multi-etiqueta con cabeza sigmoide |
| Parametros totales | 307.535.623 (308 M segun model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (max_length usado en la integracion con LLM Guard) |
| Tipos de cuantizacion | ONNX int8 (embeddings cuantizados, 641 MB); pesos PyTorch fp32 en safetensors |
| Idiomas soportados | 34 idiomas: en, de, fr, es, pt, it, nl, pl, ru, uk, cs, ro, sv, da, fi, hu, el, tr, ar, he, fa, hi, bn, ur, zh, ja, ko, vi, th, id, sw, am, tt (mas etiqueta multilingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluida variante quantizada) y compatible con transformers.js |

## Arquitectura y entrenamiento
Es un clasificador de texto multi-etiqueta basado en el encoder ModernBERT multilingüe jhu-clsp/mmBERT-base. Cada una de las siete etiquetas de Detoxify recibe una probabilidad independiente mediante activación sigmoide, exactamente como en unitary/unbiased-toxic-roberta. El modelo no es generativo: produce siete probabilidades por texto de entrada.

El entrenamiento utiliza google/civil_comments (licencia CC0) más el dataset de traducciones Horizon-Labs/civil-comments-multilingual, lo que extiende la supervisión de etiquetas a los 34 idiomas. La model card indica que los conjuntos de evaluación se usaron solo para evaluación y que se eliminaron de los datos de entrenamiento los textos que también aparecían en dichos benchmarks, mitigando la contaminación. No hay constancia en la información disponible de fases de RLHF o DPO (el modelo no es generativo). La variante ONNX int8 presenta una diferencia media de 0,0008 en probabilidad frente a fp32 sobre 448 textos de prueba.

## Capacidades
- Clasificación multi-etiqueta de toxicidad con 7 etiquetas independientes (toxicity, severe_toxicity, obscene, threat, insult, identity_attack, sexual_explicit).
- Detección multilingüe en 34 idiomas, incluyendo lengüetas asiáticas (zh, ja, ko, vi, th, id), oriente medio (ar, fa, he), sur de Asia (hi, bn, ur, am) y eslavas (ru, uk, pl, cs, tt).
- Uso directo mediante `transformers.pipeline("text-classification", top_k=None)`.
- Ejecución en navegador y cliente ligeros vía transformers.js con dtype q8.
- Ejecución en CPU con ONNX cuantizado (int8) con pérdida mínima de precisión (0,0008 frente a fp32).
- Integración compatible con los scanners Toxicity de entrada y salida de LLM Guard (verificado en noviembre de 2026 con llm-guard 0.3.16 en rutas ONNX y PyTorch).
- No implementa generación, tool calling ni razonamiento multi-paso; es exclusivamente un clasificador.
- Soporte de truncado a 512 tokens (truncation=True) en el pipeline para entradas más largas.

## Casos de uso
- Moderación de comentarios en foro o red social multilingüe: el modelo puntúa cada comentario con las siete etiquetas y se pueden aplicar umbrales por etiqueta para bloquear o marcar contenido, cubriendo 34 idiomas con un único endpoint.
- Protección de entrada a un LLM (prompt filtering): integrándolo con `llm_guard.input_scanners.Toxicity`, se detectan prompts insultantes o amenazantes en cualquier idioma antes de enviarlos al modelo de lenguaje.
- Protección de salida de un LLM (response filtering): con `llm_guard.output_scanners.Toxicity`, se filtra contenido tóxico generado antes de mostrarlo al usuario final.
- Moderación en el cliente/browser: mediante transformers.js y dtype q8, se puede puntuar texto en el navegador sin enviar contenido sensible al servidor, útil en chats web o formularios de comentarios.
- Sistemas de bajo coste en CPU (edge/on-premise): la variante ONNX int8 de 641 MB permite procesar volúmenes moderados en servidores sin GPU manteniendo probabilidades casi idénticas a fp32.
- Analítica de calidad de contenido en CMS o plataformas educativas: se ejecuta en batch sobre el histórico de comentarios para priorizar la revisión humana de mensajes con mayor probabilidad de ataque de identidad o amenaza.
- Prefiltro de datasets para investigación: al clasificar multilingüemente, se puede separar subconjuntos tóxicos en corpus recolectados de internet antes de anotación manual.
- Cumplimiento normativo en servicios europeos: la detección en alemán, francés, español, italiano, polaco, sueco, etc. facilita flujos de moderación en los principales mercados comunitarios con un solo modelo Apache-2.0.

## Benchmarks y rendimiento

| Modelo | Licencia | Civil Comments, AUC media (6 etiquetas) | Civil Comments, AUC toxicity | TextDetox (15 idiomas), AUC | TextDetox, F1 @ 0.5 | Etiquetas |
|---|---|---|---|---|---|---|
| Horizon-Labs/multilingual-toxicity-base (308 M) | Apache-2.0 | 0.988 | 0.971 | 0.854 | 0.433 | 7 etiquetas Detoxify, multilingüe |
| Horizon-Labs/multilingual-toxicity-small (141 M) | Apache-2.0 | 0.988 | 0.972 | 0.835 | 0.547 | 7 etiquetas Detoxify, multilingüe |
| unitary/unbiased-toxic-roberta (125 M) | Apache-2.0 | 0.985 | 0.969 | 0.588 | 0.086 | 7 etiquetas Detoxify + identity, inglés |
| unitary/toxic-bert (110 M) | Apache-2.0 | 0.946 | 0.926 | 0.623 | 0.142 | 6 etiquetas, inglés |
| s-nlp/roberta_toxicity_classifier (125 M) | OpenRAIL++ | 0.975 | 0.97 | (sin datos en la información citada) | (sin datos) | (sin datos) |

Detalles metodológicos: Civil Comments test son 20.000 comentarios ingleses aleatorios, con etiquetas binarizadas a ≥ 0,5 como en las competiciones Jigsaw; la media se calcula sobre las 6 etiquetas con al menos 20 positivos (severe_toxicity no alcanza ese umbral). TextDetox (textdetox/multilingual_toxicity_dataset) es binario tóxico/no tóxico en 15 idiomas, 1.000 textos balanceados por idioma, medido con AUC de la probabilidad de toxicity y F1 a umbral 0,5.

## Requisitos de hardware
- VRAM estimada para inferencia: en fp32, unos 1,3 GB solo de pesos para 308 M parámetros, más activaciones; en fp16/bf16, unos 0,7 GB; con ONNX int8, aproximadamente 641 MB en disco y <1 GB en memoria.
- GPU recomendadas: cualquier GPU con ≥2 GB, como RTX 3050/3060, T4 o L4, para throughput elevado; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo (RTX 3050/3060/4060 o superiores) y también en CPU gracias a la variante ONNX int8.
- Opciones de despliegue: `transformers` (pipeline de text-classification), ONNX Runtime, Text Embeddings Inference (etiqueta del modelo en el Hub), LLM Guard (versión 0.3.16 o superior), transformers.js en navegador. No se mencionan vLLM ni llama.cpp (no aplica al ser encoder, no generativo).
- Latencia y throughput estimados: no disponible en la información proporcionada; se espera que la variante int8 en CPU y la fp16 en GPU sean las de menor latencia, pero no hay cifras publicadas.
- Tamaño del repositorio en el Hub: 3,1 GB (incluye safetensors, ONNX fp32 e int8 y otros ficheros).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Precisión multilingüe (TextDetox AUC) | Tipo |
|---|---|---|---|---|---|---|
| multilingual-toxicity-base | 308 M | 512 tokens | 34 | Apache-2.0 | 0.854 | Clasificador ModernBERT |
| multilingual-toxicity-small | 141 M | 512 tokens | 34 | Apache-2.0 | 0.835 | Clasificador ModernBERT |
| unitary/unbiased-toxic-roberta | 125 M | 512 tokens | principal uso en inglés (no disponible multilingüe) | Apache-2.0 | 0.588 | Clasificador RoBERTa |
| unitary/toxic-bert | 110 M | 512 tokens | inglés | Apache-2.0 | 0.623 | Clasificador BERT |
| s-nlp/roberta_toxicity_classifier | 125 M | 512 tokens | inglés | OpenRAIL++ | no disponible | Clasificador RoBERTa |

El modelo base supera en TextDetox AUC (0,854) a los clasificadores ingleses tradicionales (0,588–0,623) y mantiene valores similares de Civil Comments AUC (0,988 frente a 0,985 en unbiased-toxic-roberta). La versión small es más rápida y ligeramente inferior en AUC multilingüe, aunque superior en F1 @ 0,5 sobre TextDetox (0,547 frente a 0,433), lo que sugiere un umbral distinto para la versión base.

## Limitaciones y advertencias
- Los scores para textos en idiomas distintos del inglés tienden a ser más bajos que en inglés; en la model card se recomienda recalibrar el umbral en datos propios antes de producción (un umbral de 0,5 puede dar bajo recall multilingüe, F1 0,433 en TextDetox).
- Riesgo de falsos positivos en textos ambiguos o sarcásticos, inherente a la clasificación de toxicidad supervisada con Civil Comments.
- Sesgos heredados del conjunto original: Civil Comments puede sobrerrepresentar ciertos tópicos y estilos del inglés; las traducciones automáticas a los 34 idiomas pueden introducir artefactos y diferencias de dominio.
- Longitud máxima de 512 tokens: comentarios más largos se truncan, por lo que la toxicidad distribuida al final de un texto extenso podría no detectarse.
- No es un modelo generativo ni un juez de seguridad completo: para peticiones dañinas a un LLM (armas, autolesión) o para incitación al odio dirigida a colectivos, el autor remite a content-safety-guard y multilingual-hate-speech-base, respectivamente.
- La etiqueta severe_toxicity está muy poco representada (menos de 20 positivos en la muestra de evaluación de 20.000 comentarios), por lo que su fiabilidad es inferior a la del resto de etiquetas.
- La versión int8 de ONNX es muy cercana a fp32 (diferencia media 0,0008), pero se recomienda validar en el corpus de producción antes de reemplazar por completo la ruta fp32.
- Compatibilidad de licencia: Apache-2.0 permite uso comercial sin restricción de atribución más allá de la licencia; revisar las licencias del dataset base google/civil_comments (CC0) y del modelo base jhu-clsp/mmBERT-base, que no se detalla en la información proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-toxicity-base
- Versión small: https://huggingface.co/Horizon-Labs/multilingual-toxicity-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Detoxify (etiquetas y librería de referencia): https://github.com/unitaryai/detoxify
- Modelo de referencia Detoxify (RoBERTa inglés): https://huggingface.co/unitary/unbiased-toxic-roberta
- Modelo de referencia toxic-bert: https://huggingface.co/unitary/toxic-bert
- Clasificador de toxicidad s-nlp: https://huggingface.co/s-nlp/roberta_toxicity_classifier
- Dataset Civil Comments: https://huggingface.co/datasets/google/civil_comments
- Dataset multilingüe: https://huggingface.co/datasets/Horizon-Labs/civil-comments-multilingual
- Dataset de evaluación TextDetox: https://huggingface.co/datasets/textdetox/multilingual_toxicity_dataset
- LLM Guard: https://github.com/protectai/llm-guard
- Modelo complementario para peticiones dañinas: https://huggingface.co/Horizon-Labs/content-safety-guard-small
- Modelo complementario de odio: https://huggingface.co/Horizon-Labs/multilingual-hate-speech-base
