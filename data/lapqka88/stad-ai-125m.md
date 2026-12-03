# Lapqka88/Stad-AI-125M

## Resumen

Stad AI 125M es un modelo de lenguaje compacto orientado a diálogo conversacional y ejecución local, desarrollado por el usuario Lapqka88 y publicado en Hugging Face bajo licencia MIT. Con 125.231.616 parámetros, se construye sobre la arquitectura GPT-2 (según los tags del repositorio) y está pensado para funcionar en hardware modesto, incluyendo CPU o GPU de gama baja, con una ventana de contexto de aproximadamente 2.048 tokens.

El modelo tiene el ruso como idioma principal de conversación, con soporte declarado también para inglés. Su propuesta de valor es la ligereza: el repositorio ocupa 0,3 GB e incluye una build GGUF cuantizada en Q4_0 de 79,7 MB, lo que permite desplegarlo con llama.cpp en prácticamente cualquier máquina. La model card documenta una evaluación local propia con resultados mixtos: mejora notable en autoidentificación (44/45 frente a 8/45 de la versión anterior) pero retrocesos en varios tests de razonamiento y diálogo.

Es relevante ahora como ejemplo de modelo de nicho para experimentación con diálogo en ruso en entornos con recursos limitados, y como caso práctico de fine-tuning de un GPT-2 pequeño con datos supervisados de diálogo, identidad y QA con contexto. No obstante, sus capacidades de razonamiento y conocimiento factual son limitadas por su tamaño y por el alcance del entrenamiento declarado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, según tags del repo) |
| Parámetros totales | 125.231.616 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ~2.048 tokens |
| Tipos de cuantización | Q4_0 GGUF (79,7 MB); Safetensors en BF16 para evaluación |
| Idiomas soportados | Ruso (principal), inglés |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GPT-2, un transformer decoder-only con atención causal estándar. No se documentan innovaciones arquitectónicas propias: se trata de un fine-tuning sobre una base de tipo GPT-2 de 125M parámetros. La ventana de contexto declarada es de aproximadamente 2.048 tokens, coherente con la configuración de inferencia recomendada en la model card (`-c 2048`).

El entrenamiento combinó diálogo supervisado, ejemplos de identidad, preguntas y respuestas con contexto (grounded QA) y práctica de razonamiento. La etapa final de fine-tuning procesó 3.630 ejemplos. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card remite a los ficheros `training.json` (ajustes de entrenamiento) y `NOTICE` (atribución técnica) para más detalle, datos no incluidos en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno, con el ruso como idioma principal.
- Autoidentificación consistente en chat local (44/45 en la evaluación propia del autor).
- Respuestas a preguntas con contexto (grounded QA) dentro de la ventana de 2.048 tokens.
- Práctica de razonamiento básico y seguimiento de instrucciones de formato exacto (48/120 en BF16).
- Soporte de inglés declarado, aunque sin evaluación específica publicada.
- Ejecución local vía llama.cpp con la build GGUF Q4_0.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Chatbot local de bajo consumo: desplegado con llama.cpp en CPU o GPU integrada, el modelo puede mantener conversaciones sencillas en ruso con un footprint de menos de 100 MB en disco y RAM mínima, adecuado para demos y prototipos offline.
- Asistente de escritorio embebido: su tamaño permite integrarlo en aplicaciones de escritorio o utilidades CLI que necesiten un generador de respuestas conversacionales sin conexión a internet.
- Experimentación académica con fine-tuning: como base GPT-2 de 125M, sirve para estudiar técnicas de ajuste supervisado en diálogo con datasets pequeños (la etapa final usó 3.630 ejemplos), replicando el pipeline del autor.
- Generación de respuestas de identidad y personaje: útil en prototipos de agentes conversacionales con personalidad fija, dado el alto rendimiento en autoidentificación (44/45).
- Pruebas de QA con contexto en ruso: para validar pipelines de retrieval-augmented generation en escenarios donde la ventana de 2.048 tokens sea suficiente y no se requiera alta precisión factual.
- Evaluación comparativa de modelos pequeños: como baseline ligero en experimentos que midan el trade-off entre tamaño, latencia y calidad en tareas MERA/PARus.
- Educación y demostraciones: para ilustrar el ciclo completo de publicación de un modelo (safetensors, GGUF, evaluación y model card) en cursos de IA open source.

## Benchmarks y rendimiento

Resultados de evaluación local publicados por el autor (BF16 salvo indicación), comparando con la versión anterior de Stad AI:

| Test | Stad AI anterior | Esta versión |
|---|---:|---:|
| Autoidentificación en chat local | 8/45 | 44/45 |
| Escenarios de diálogo con criterios de palabras clave | 11/24 | 8/24 |
| Instrucciones de formato exacto, BF16 | 46/120 | 48/120 |
| ARC-Easy, BF16 | 310/1024 | 298/1024 |
| ARC-Challenge, BF16 | 232/1024 | 232/1024 |
| HellaSwag, BF16 | 305/1024 | 289/1024 |
| PARus (dev público), verosimilitud de respuesta | 52/100 | 45/100 |
| ruMMLU (muestra pública), verosimilitud de respuesta | 254/1024 | 264/1024 |

Los propios resultados muestran una mejora clara solo en autoidentificación, con retrocesos en diálogo por palabras clave, ARC-Easy, HellaSwag y PARus. El autor advierte que las respuestas abiertas pueden ser inexactas o irrelevantes. No se han publicado comparaciones con modelos de referencia externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en BF16 para los pesos (125M parámetros); aproximadamente 80-150 MB en Q4_0 GGUF.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona también en CPU sin GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.), e incluso en Raspberry Pi y dispositivos embebidos con la build Q4_0.
- Opciones de despliegue: llama.cpp (recomendado por el autor, con `llama-cli`), Transformers con safetensors, y text-generation-inference (el repo incluye el tag `text-generation-inference`).
- Latencia y throughput: no disponibles. Con 125M parámetros y Q4_0 se espera inferencia en tiempo real en CPU moderna, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---:|---|---|---|---|
| Stad AI 125M | 125M | ~2.048 | ru, en | MIT | Fine-tuning GPT-2 para diálogo en ruso; evaluación local propia |
| GPT-2 125M (OpenAI) | 124M | 1.024 | en | MIT | Base generalista en inglés; sin ajuste conversacional |
| DistilGPT-2 | 82M | 1.024 | en | MIT | Destilado de GPT-2; más rápido pero sin soporte de ruso |
| Modelos ruGPT de SberDevices | 125M-3B | variable | ru | variable | Familia rusa de referencia; no disponible en detalle en esta búsqueda |

La comparación directa con alternativas rusas de tamaño similar no está disponible en la información proporcionada. Stad AI 125M se distingue por su licencia MIT permisiva y su build GGUF mínima, pero carece de benchmarks frente a modelos establecidos.

## Limitaciones y advertencias

- Tamaño muy reducido (125M): capacidad limitada de razonamiento, conocimiento factual y coherencia en respuestas abiertas; el propio autor reconoce resultados mixtos.
- Riesgo alto de alucinación en preguntas factuales y respuestas abiertas.
- Ventana de contexto corta (~2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Sesgos desconocidos: no se documenta análisis de sesgos ni composición del dataset de entrenamiento.
- Idioma: el ruso es el idioma principal; el inglés está declarado pero sin evaluación publicada. No hay soporte de castellano.
- Licencia MIT: permite uso comercial, pero sin garantías; conviene revisar `NOTICE` para atribuciones de terceros.
- Sin soporte documentado de tool calling, agentes o multimodalidad; no apto para pipelines de producción que requieran esas capacidades.
- Los benchmarks son ejecuciones locales del autor con protocolo propio; no han sido verificados de forma independiente.
- Descargas muy bajas (372) y un solo like: ecosistema y mantenimiento inciertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lapqka88/Stad-AI-125M
- Ficheros de evaluación y entrenamiento citados en la model card: `evaluation.json`, `training.json`, `NOTICE` (disponibles en el repositorio de Hugging Face)
- llama.cpp (runtime recomendado por el autor): https://github.com/ggerganov/llama.cpp
- MERA (benchmark ruso citado en la evaluación): https://mera.a-ai.ru
- PARus (benchmark ruso citado en la evaluación): https://github.com/sbintuitions/parus
