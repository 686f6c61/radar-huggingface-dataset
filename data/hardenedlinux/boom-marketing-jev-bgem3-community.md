# HardenedLinux/Boom-Marketing-Jev-BGEM3-Community

## Resumen

Boom-Marketing-Jev-BGEM3-Community es un modelo de clasificación de texto multi-cabeza orientado a marketing y señales sociales, publicado por HardenedLinux (donado por HardenedVault Zero Lab a la comunidad). Parte del encoder BAAI/bge-m3 (arquitectura XLM-RoBERTa Large) y añade cuatro cabezas de clasificación calibradas: dominio temático, sentimiento con detección de ironía, intención del usuario y mención de producto. El modelo se entrenó de extremo a extremo con el framework SonicBoom (motor CUDA nativo sin Python) en una única GPU de consumo NVIDIA GeForce RTX 3050 de 8 GB.

La propuesta diferencial no es solo la tarea, sino la infraestructura: inferencia sin Python, sin PyTorch, con salida en expresiones S (S-expressions) y determinismo byte a byte entre ejecuciones. El modelo emite, por cada texto de entrada, un registro plano con las cuatro etiquetas, sus probabilidades calibradas y, opcionalmente, un embedding pooled de 1024 dimensiones en float32. Está pensado para validación de pipelines y flujos experimentales (Community Edition), no para decisiones críticas en producción.

Es relevante ahora porque demuestra un flujo completo de entrenamiento e inferencia sobre hardware de gama baja (8 GB de VRAM, pico de 3,77 GB durante el entrenamiento) y porque expone un formato de salida determinista y parseable que encaja en arquitecturas de auditoría y trazabilidad de decisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer XLM-RoBERTa Large (base BAAI/bge-m3) con 4 cabezas de clasificación (multi-head) y pooling CLS |
| Parametros totales | no disponible (repo de 2,3 GB con peso merged F32 de 2,27 GB; el número exacto de parámetros no se publica) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (`max-tokens 512` en `labels.scm`) |
| Tipos de cuantizacion | no disponible (se distribuye peso F32 merged en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | inglés (en) y multilingüe (multilingual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (F32 merged, archivo único `model.safetensors` de 2,27 GB) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder BAAI/bge-m3, que corresponde a XLM-RoBERTa Large, y le superpone cuatro cabezas independientes definidas en `labels.scm` (schema 1, build 2027.01): `matrix` (pets, tech-ent, none), `sentiment` (pos, neg, neutral, mixed, sarcastic), `intent` (ask-rec, complaint, review, news, discussion, other) y `product` (yes, no). Cada cabeza incorpora una temperatura de calibración específica (1,821182691; 1,471967552; 1,505026376; 1,0) que se aplica a las probabilidades de salida. Opcionalmente, el modelo exporta la representación pooled CLS de 1024 dimensiones en float32 little-endian.

El entrenamiento se realizó íntegramente con SonicBoom 0.1.4 (motor CUDA nativo sin Python) sobre una RTX 3050 de 8 GB, con un tiempo de pared de 4.683,32 s (78 min 3 s) y un pico de VRAM de 3.766,1 MiB. Los datasets citados en la model card son cardiffnlp/tweet_eval, stanfordnlp/SHP, Kgoss/hacker-news y McAuley-Lab/Amazon-Reviews-2023. No se documenta el número de tokens de entrenamiento, la composición exacta de la mezcla, ni si se aplicaron técnicas de RLHF/DPO o ajuste por preferencias; la calibración se aborda mediante las temperaturas por cabeza y una evaluación de ECE con 15 bins.

## Capacidades

- Clasificación de dominio temático en tres clases (pets, tech-ent, none).
- Análisis de sentimiento en cinco clases, con detección explícita de sarcasmo (pos, neg, neutral, mixed, sarcastic).
- Clasificación de intención del usuario en seis clases (ask-rec, complaint, review, news, discussion, other).
- Detección binaria de mención de producto o marca (yes/no).
- Procesamiento de pares texto-contexto opcional (por ejemplo, título de publicación plus cuerpo del mensaje).
- Generación de embeddings pooled de 1024 dimensiones en float32 mediante la opción `--embed`.
- Salida en formato S-expression plano y parseable, con orden de registros equivalente al de entrada.
- Determinismo byte a byte en ejecuciones repetidas.
- Ejecución en CUDA y respaldo en CPU (`--device cpu`), verificado con resultados coincidentes.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso; es exclusivamente un clasificador con embeddings opcionales.

## Casos de uso

- Moderación y enrutado de contenido en foros técnicos: clasificación de cada mensaje en dominio (pets, tech-ent, none) e intención (news, discussion, complaint) para dirigirlo al subforo o al flujo de soporte adecuado, con un modelo de 512 tokens suficiente para publicaciones breves.
- Monitorización de reputación de marca en redes sociales: la cabeza `sentiment` distingue sarcasmo y polaridad mixta, lo que permite flaggear menciones irónicas que un clasificador binario pasaría por alto.
- Detección de oportunidades comerciales en reseñas de Amazon: combinando `product` (yes/no) con `intent` (review, ask-rec) se aíslan reseñas que mencionan productos concretos y podrían convertirse en leads o alertas de calidad.
- Análisis de señales en Hacker News: clasificación por dominio e intención de hilos y comentarios para construir cuadros de mando temáticos sin ejecutar un LLM generativo.
- Validación de pipelines de datos: la salida S-expression determinista byte a byte sirve como golden output en pruebas de regresión de un pipeline de etiquetado, y el código de salida 75 (`EX_TEMPFAIL`) de `--min-free-vram` permite gestionar reintentos ante falta de VRAM.
- Búsqueda semántica y clustering de contenido: la extracción opcional de embeddings de 1024 dimensiones permite indexar textos cortos y agruparlos sin depender de un segundo modelo de embeddings.
- Enriquecimiento de datasets en investigación sobre marketing y comportamiento social: etiquetado masivo y reproducible de corpus de tweets, reseñas y foros para estudios comparativos, con auditoría de calibración mediante ECE.

## Benchmarks y rendimiento

Evaluación sobre un conjunto held-out de 500 ítems (cold-start, `max-tokens 512`, CUDA F32):

| Head | n | Accuracy | Macro-F1 | ECE (15 bins) | Temperature de release |
|---|---|---|---|---|---|
| matrix | 500 | 99,40% | 0,9929 | 0,0046 | 1,821182691 |
| sentiment | 500 | 85,40% | 0,7930 | 0,0311 | 1,471967552 |
| intent | 500 | 98,60% | 0,6583 | 0,0089 | 1,505026376 |
| product | 500 | 100,00% | 1,0000 | 0,0000 | 1,0 |

Comprobaciones de inferencia en RTX 3050 8 GB (500 ítems, `boom classify`):

| Comprobacion | Resultado |
|---|---|
| Validez de esquema S-Expr | 500/500 (100,00%) |
| Errores de parseo | 0 |
| Throughput en CUDA | 51,119 s (9,8 items/s) |
| Pico de VRAM en CUDA | 2.465,9 MiB |
| Determinismo en ejecución repetida | Byte-identical (`b987f3e7...482f71`) |
| Respaldo en CPU (`--device cpu`) | Verificado (10/10 válidos, coincide con CUDA) |
| Embeddings pooled (`--embed`) | Verificado (1024 × float32 por ítem) |

No se han publicado resultados de benchmarks comparativos con modelos de terceros (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pico observado de 2.465,9 MiB con lote de 500 ítems a 512 tokens en CUDA F32; el repo pesa 2,3 GB y el peso merged F32 ocupa 2,27 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el lote de referencia; la validación oficial se hizo en RTX 3050 (8 GB). No se documentan pruebas en A100, H100 u RTX 4090.
- Cabe en GPU de consumo: sí, con 3,77 GB de pico durante el entrenamiento y 2,47 GB en inferencia, entra holgadamente en RTX 3050, RTX 3060, RTX 4060 y superiores de 8 GB.
- Opciones de despliegue: SonicBoom (`boom classify`) es la ruta recomendada y la única que ejecuta las cabezas personalizadas y la calibración de temperaturas de `labels.scm`. La ruta de referencia es PyTorch con `transformers` + `safetensors` cargando manualmente `model.safetensors`. llama.cpp solo sirve para extracción de embeddings XLM-RoBERTa y no ejecuta el clasificador multi-cabeza. No hay integración documentada con vLLM, TGI ni Ollama.
- Latencia y throughput: 9,8 ítems/s en RTX 3050 con lote y 500 ítems (51,119 s totales); no se publica latencia por ítem ni throughput en GPU superiores.
- Gestión de memoria: el flag `--min-free-vram MB` aborta ante VRAM libre insuficiente con código de salida 75 (`EX_TEMPFAIL`), útil en despliegues orquestados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boom-Marketing-Jev-BGEM3-Community | no disponible (encoder XLM-RoBERTa Large + 4 cabezas; peso 2,27 GB F32) | 512 tokens | Clasificación multi-cabeza (dominio, sentimiento, intención, producto) + embeddings | apache-2.0 | Hugging Face, librería SonicBoom (0 descargas, 0 likes en el momento de la ficha) |
| BAAI/bge-m3 (modelo base) | no disponible en esta ficha | no disponible en esta ficha | Modelo de embeddings multilingüe | no disponible en esta ficha | Hugging Face |
| Clasificadores de tweet_eval (por ejemplo, CardifNLP) | dependen del encoder (a menudo RoBERTa-base) | 512 tokens | Sentimiento/emoción en tweets | varía (habitualmente MIT o Apache-2.0) | Hugging Face |

La comparativa con modelos de terceros no se puede completar con datos publicados en la información proporcionada: no hay benchmarks comunes ni especificaciones oficiales de alternativas en la model card. La diferencia estructural frente a un clasificador de un solo head es que este modelo emite cuatro etiquetas calibradas y un embedding en una única pasada, con formato de salida determinista.

## Limitaciones y advertencias

- Es una Community Edition de cold-start orientada a experimentación y validación de pipelines; el propio autor advierte que no está ajustada para decisiones críticas de producción.
- El Macro-F1 de `intent` es bajo (0,6583) pese a una accuracy del 98,60%, porque las clases raras (`complaint`, `other`) están poco representadas en el benchmark. Las predicciones de esas clases no son fiables.
- La clase `mixed` de sentimiento tiene representación limitada; la separación en la clase sarcastic y mixta debe validarse con datos propios antes de confiar en ella.
- En el benchmark cold-start la clase `product` se separó limpiamente por fuente de datos (accuracy y F1 del 100% con ECE 0,0), por lo que la temperatura de calibración se fijó en 1,0 para evitar probabilidades sobreconfiadas fuera de distribución. Los resultados de `product` no deben tomarse como garantía de generalización.
- El entrenamiento se realizó exclusivamente en una RTX 3050 con un presupuesto de ~78 minutos, por lo que el modelo puede no haber visto suficiente diversidad lingüística ni de dominios. Los idiomas declarados son inglés y multilingüe, pero la evaluación es únicamente en inglés.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de sobreconfianza en las etiquetas cuando el texto de entrada queda fuera de los dominios de los datasets de entrenamiento (tweets, reseñas de Amazon, Hacker News, comparaciones SHP).
- La ventana de 512 tokens limita el análisis de documentos largos: solo se clasifica el fragmento que cabe en contexto.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución y aviso de cambios; el modelo base BAAI/bge-m3 debe verificarse por separado antes de redistribuir, porque su licencia no se detalla en esta ficha.
- Dependencia fuerte del runtime SonicBoom para ejecutar las cabezas calibradas: fuera de SonicBoom hay que implementar manualmente la carga de pesos y la aplicación de las temperaturas del archivo `labels.scm`.
- El repo es reciente (creado y actualizado el 2026-12-24) y no tiene descargas ni likes: no existe evidencia comunitaria de despliegue ni reportes de errores.

## Enlaces

- Hugging Face: https://huggingface.co/HardenedLinux/Boom-Marketing-Jev-BGEM3-Community
- Repositorio de SonicBoom: https://github.com/hardenedlinux/SonicBoom
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Dataset tweet_eval: https://huggingface.co/datasets/cardiffnlp/tweet_eval
- Dataset SHP: https://huggingface.co/datasets/stanfordnlp/SHP
- Dataset Hacker News (Kgoss/hacker-news): https://huggingface.co/datasets/Kgoss/hacker-news
- Dataset Amazon Reviews 2023: https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023
