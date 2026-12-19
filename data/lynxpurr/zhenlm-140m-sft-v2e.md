# lynxpurr/ZhenLM-140M-SFT-v2e

## Resumen

ZhenLM 140M SFT v2e es un modelo de lenguaje decoder-only entrenado desde cero por el desarrollador independiente lynxpurr (proyecto pretrain-lab), con 137.847.552 parámetros exactos y una ventana de contexto de 1.024 tokens. Es un modelo bilingüe chino-inglés orientado a conversación, explicaciones sencillas, código corto y seguimiento de formato, entrenado íntegramente en una única GPU RTX 5070 Ti de 16 GB.

El modelo se presenta explícitamente como un artefacto de aprendizaje e investigación, no como un modelo de producción ni como competidor de modelos abiertos modernos. Su interés radica en que documenta de forma transparente todo el pipeline (preentrenamiento de 3.000 millones de tokens sobre FineWeb-Edu y minimind_dataset, SFT de 250 millones de tokens con máscara solo en el asistente) y publica una evaluación honesta con resultados negativos en matemáticas y traducción.

La versión publicada fue marcada como superseded el 18 de diciembre de 2026 por `ZhenLM-140M-SFT-v2e-30b`, reentrenada sobre un corpus de 30.000 millones de tokens; esta ficha describe la variante de la era de 3.000 millones de tokens, que sigue disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only: RoPE + RMSNorm (pre-norm) + SwiGLU + embeddings atados |
| Parametros totales | 137.847.552 (d_model 768, 16 capas, 12 cabezas, head_dim 64, FFN oculto 2048) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | Q8_0 GGUF (174 MB), F16 (326 MB); Q4_K_M no es fiel según el autor |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (Ollama) |
| Vocabulario | 32.000 BPE (ByteLevel); especiales `<\|endoftext\|>`=0, `<\|im_start\|>`=1, `<\|im_end\|>`=2 |
| Plantilla de chat | `<\|im_start\|>{role}\n{content}<\|im_end\|>\n`; prompt de generación `<\|im_start\|>assistant\n` |
| Tamano del repo | 1,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Arquitectura Transformer decoder-only clásica con atención RoPE, normalización RMSNorm en configuración pre-norm, activación SwiGLU en la FFN (dimensión oculta 2048, calculada como 8/3·d redondeada a múltiplo de 64) y embeddings atados entre entrada y salida. El vocabulario es de 32.000 tokens BPE con tokenizador ByteLevel.

El preentrenamiento consumió 3.000 millones de tokens, con una mezcla del 60 % de FineWeb-Edu (`sample-10BT`, licencia ODC-BY 1.0) y 40 % de minimind_dataset (`pretrain_t2t`, Apache-2.0), alcanzando una pérdida de validación de 2,7709. El SFT utilizó el conjunto `sft-mix-v2e` con 250.001.408 tokens, máscara solo en turnos del asistente y un 25 % de mezcla de datos de preentrenamiento, con pérdida de validación de 1,6065. Se generaron muestras sintéticas de SFT (calibración, formato, utilidad, concisión y pares de instrucción de traducción) desde el propio repositorio. No hay RLHF, DPO ni ajuste de seguridad documentado.

## Capacidades

- Generación de texto bilingüe chino-inglés en conversaciones de varios turnos dentro del límite de 1.024 tokens.
- Explicaciones sencillas y respuestas cortas de estilo chat.
- Generación de código corto.
- Seguimiento de formato e instrucciones simples ("responde con un único número").
- Un conjunto limitado de patrones de instrucción de traducción, principalmente zh→en en frases simples.
- Reconocimiento de premisas incorrectas en tareas de calibración (el modelo se niega a inventar), aunque las correcciones factuales que ofrece suelen ser erróneas.
- No dispone de tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente multi-paso documentadas.

## Casos de uso

- Demostración local de aprendizaje: el modelo cabe en 174 MB en GGUF Q8_0 y puede ejecutarse en cualquier portátil para ilustrar el ciclo completo de preentrenamiento y SFT desde cero.
- Chat bilingüe de baja exigencia: conversaciones informales en chino o inglés con respuestas breves, útil para pruebas de interfaz y evaluación de plantillas de chat.
- Experimentos académicos de tokenización y arquitectura: su configuración explícita (d_model 768, 16 capas, RoPE, SwiGLU, embeddings atados) sirve como referencia reproducible para comparar variantes de entrenamiento.
- Validación de pipelines de cuantización: al publicar tanto F16 como Q8_0 y advertir que Q4_K_M no es fiel, es un banco de pruebas para medir degradación por cuantización en modelos pequeños.
- Seguimiento de formato en tareas de extracción simple: instrucciones del tipo "responde solo con un número" o "devuelve una lista separada por comas" funcionan dentro de su ventana de 1.024 tokens.
- Pruebas de despliegue con Ollama y text-generation-inference: el repo incluye GGUF y etiquetas de compatibilidad con endpoints, lo que permite validar integraciones de servicio con un modelo de huella mínima.
- Evaluación de calibración y rechazo: útil para estudiar cómo un modelo de 140M se niega a inventar datos, aunque sus correcciones de premisas sean poco fiables.

## Benchmarks y rendimiento

Evaluación con decodificación greedy, misma plantilla de chat y mismo tokenizador. El conjunto dev (18 preguntas) es para iteración y el holdout de 90 preguntas para aceptación; las puntuaciones manuales son juicios binarios por pregunta.

| Modelo | Dev 18 | Holdout 90 (manual) | rep-4 ↓ |
|---|---|---|---|
| base | 6/18 | 12/90 | 0,738 |
| SFT v1 | 16/18 | 47/90 | 0,248 |
| SFT v2 | 15/18 | 47/90 | 0,168 |
| SFT v2e (este modelo) | 17/18* | 53/90 | 0,138 |
| LoRA r12 2ep | 15/18 | 48/90 | 0,283 |

\* Dos residuos conocidos en dev (`fact-months`, `math-add`); subconjunto limpio 15/16.

Bloques de capacidad (14 de matemáticas, 14 de traducción, 6 de calibración):

- Matemáticas: 0–3/14, fallo. El autor lo describe como una tabla de búsqueda estrecha, no aritmética real (falla en `13×5`, `17+6`, `100−37`).
- Traducción: 0–5/14, fallo. Nivel de patrón de frase; zh→en en frases simples funciona, en→zh falla en su mayoría.
- Calibración: 5–6/6 con etiquetas laxas originales; 1–3/6 en una segunda revisión estricta. El modelo se niega a inventar, pero sus correcciones de premisas suelen ser factualmente erróneas.

La ventaja de v2e frente a v2 (+6/90 en auditoría, +7/90 en rejuicio del 21-11-2026) cumple el umbral preregistrado (≥5) solo con las etiquetas originales: el test exacto de McNemar pareado da p = 0,0923 y el intervalo de confianza bootstrap del 95 % [0,000, 0,156] incluye el 0, por lo que no es estadísticamente significativo al 0,05. Una segunda revisión del 22-11-2026 sobre un subconjunto de 47 preguntas no reprodujo la ventaja (11 vs 11; kappa de Cohen 0,660/0,453; McNemar pareado p = 1,000). El autor concluye que la mejora es sensible a la rúbrica y no debe citarse como una ganancia de capacidad consolidada.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en Q8_0 (174 MB de pesos) y menos de 1 GB en F16 (326 MB de pesos), incluyendo overhead de contexto de 1.024 tokens.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; el propio autor entrenó el modelo en una RTX 5070 Ti de 16 GB. Funciona en CPU sin problema por su tamaño.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o iGPU moderna; también en Raspberry Pi y dispositivos móviles con 1–2 GB de RAM.
- Opciones de despliegue: transformers, llama.cpp, Ollama (etiqueta `ollama` en el repo), text-generation-inference (etiqueta `text-generation-inference`) y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que la demo usa por defecto T=0,3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ZhenLM 140M SFT v2e | 137,8 M | 1.024 | zh, en | Apache-2.0 | Entrenado desde cero, evaluación manual propia, sin benchmarks estándar |
| GPT-2 small | 124 M | 1.024 | en | MIT (pesos OpenAI) | Referencia histórica; el autor sitúa el conocimiento de ZhenLM a nivel GPT-2 |
| SmolLM2-135M | 135 M | 8.192 | en (multilingüe parcial) | Apache-2.0 | Contexto 8× mayor y benchmarks públicos (MMLU, HellaSwag, etc.) |
| Qwen2.5-0.5B | ~494 M | 32.768 | multilingüe (29+) | Apache-2.0 | Bastante más grande, pero con tool calling, contexto largo y benchmarks publicados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para ZhenLM 140M en la información disponible; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Conocimiento: 3.000 millones de tokens y 140 M de parámetros equivalen a nivel GPT-2; alucina nombres, fechas y detalles. No debe usarse como fuente de conocimiento.
- Matemáticas: memoriza unas pocas respuestas del conjunto dev; combinaciones no vistas fallan sistemáticamente.
- Traducción: solo cubre patrones de instrucción entrenados; frases como "Knowledge is power" suelen devolverse en inglés y "今天非常冷" se traduce como "hot" en todas las versiones.
- Repetición: v2e tiene el rep-4 más bajo de la familia (0,055 en dev), pero las respuestas largas en inglés aún pueden repetirse.
- Identidad: el corpus de SFT proviene de minimind, por lo que el modelo suele identificarse como "minimind" incluso con decodificación greedy. Su autodescripción no es fiable.
- Contexto: 1.024 tokens; las entradas más largas se truncan.
- Seguridad: sin ajuste de seguridad, sin RLHF y sin evaluación de sesgos.
- Sensibilidad a etiquetas: la ventaja de +6/+7 sobre v2 no es robusta a una segunda revisión más estricta; no debe citarse como mejora consolidada.
- Licencia: Apache-2.0 permite uso comercial, pero los datos de FineWeb-Edu están sujetos a los términos de uso de Common Crawl y el autor no redistribuye los corpus crudos (véase `NOTICE`).
- Cuantización: Q4_K_M no es fiel según el autor; usar Q8_0 o F16.
- Uso previsto: el autor lo declara no apto para QA factual, aritmética, razonamiento, decisiones de producción, consejo médico o legal ni usos críticos de seguridad.
- Estado: versión marcada como superseded por `ZhenLM-140M-SFT-v2e-30b` (18-12-2026); sigue disponible pero no es la recomendada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lynxpurr/ZhenLM-140M-SFT-v2e
- Sucesor (30B-token): https://huggingface.co/lynxpurr/ZhenLM-140M-SFT-v2e-30b
- Repositorio pretrain-lab: https://github.com/lynxpurr/pretrain-lab
- Documentación de evaluación: https://github.com/lynxpurr/pretrain-lab/blob/develop/docs/evaluation.md
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset minimind: https://huggingface.co/datasets/jingyaogong/minimind_dataset
