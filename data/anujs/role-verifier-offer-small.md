# anujs/role-verifier-offer-small

## Resumen

role-verifier-offer-small es un cross-encoder de 142 millones de parámetros desarrollado por el usuario anujs, fine-tuneado a partir de `cross-encoder/nli-deberta-v3-small`. Su función es puntuar si un fragmento candidato marcado dentro de un documento corresponde al rol descrito en lenguaje natural. Está diseñado específicamente para un esquema fijo de 13 campos en cartas de oferta laboral, incluyendo pares que se confunden fácilmente como empleador ↔ agencia de reclutamiento, responsable de contratación ↔ firmante, aceptación ↔ plazo del documento y bonus de incorporación ↔ ayuda de mudanza.

El modelo se presenta como una release de investigación. No genera texto: recibe un par de cadenas (descripción del campo y unos 400 caracteres de contexto con el candidato marcado entre comillas angulares) y devuelve dos logits, donde la etiqueta 1 indica que el candidato tiene el rol descrito. La intención de uso es puntuar todas las apariciones de todos los candidatos del mismo tipo, quedarse con la mejor y devolver "sin coincidencia" cuando la mejor puntuación queda por debajo de un umbral calibrado (0,97 en el pipeline de referencia).

Es relevante porque aborda el problema de la abstención en extracción de información: en lugar de forzar una respuesta, el verificador puede rechazar candidatos ausentes. Sin embargo, los resultados publicados por el propio autor muestran que su ventaja se limita a datos sintéticos y que no transfiere bien a cartas de oferta reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2), cross-encoder de clasificación de pares |
| Parametros totales | 141.896.450 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length usado en el pipeline de referencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un cross-encoder basado en DeBERTa-v2, fine-tuneado desde `cross-encoder/nli-deberta-v3-small` (revisión `fa28048`). El modelo procesa conjuntamente la descripción del campo y el contexto del documento con el candidato marcado, produciendo dos logits de clasificación. No emplea generación autoregresiva ni mecanismos de atención lineal: es un encoder de clasificación de pares estándar.

El entrenamiento se realizó sobre 40.000 pares (9.135 positivos) extraídos de 960 cartas de oferta sintéticas generadas por un generador denominado G1. Estos datos forman familias de contraste con variantes base, intercambiadas y ausentes. Se usaron siete descripciones de entrenamiento por campo, disjuntas de las descripciones de evaluación (la pareja más cercana entre entrenamiento y evaluación tiene una similitud Jaccard de 0,67). Los ajustes fueron: 2 épocas, learning rate 3e-5, batch 16, semilla 0, sobre un Apple M5 Pro (MPS) durante 1.643 segundos. No se menciona RLHF ni DPO.

## Capacidades

- Clasificación de pares texto-texto: puntúa si un candidato marcado corresponde a una descripción de rol dada.
- Verificación con abstención: devuelve "sin coincidencia" cuando la mejor puntuación no supera un umbral calibrado.
- Desambiguación de campos similares en cartas de oferta (empleador vs. agencia, responsable vs. firmante, aceptación vs. plazo, bonus vs. ayuda de mudanza).
- Selección de la ocurrencia correcta cuando un valor aparece varias veces: en el conjunto sintético eligió la ocurrencia portadora del rol en 1.854 de 1.854 casos.
- Extracción de información asistida por proponente: se integra con candidatos tipados de GLiNER2.5 en el pipeline de referencia.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Verificación de campos en pipelines de extracción de cartas de oferta: dado un candidato propuesto por un extractor (por ejemplo, GLiNER), el verificador confirma o rechaza si ese candidato corresponde al rol descrito, reduciendo falsos positivos en campos ausentes.
- Desambiguación de pares confundibles: en documentos donde aparecen tanto la empresa empleadora como la agencia de reclutamiento, el modelo puntúa cada candidato contra la descripción del campo y selecciona el correcto.
- Abstención controlada en producción: cuando ningún candidato supera el umbral de 0,97, el sistema devuelve "sin coincidencia" en lugar de inventar un valor, lo que es útil en flujos donde un falso positivo es más costoso que un hueco.
- Prefiltrado barato en CPU: con una latencia mediana de 0,74 s por carta en CPU (4 hilos), puede usarse como primera etapa antes de invocar un LLM más caro solo en los campos no resueltos.
- Investigación en extracción de información con abstención: sirve como baseline reproducible para estudiar el equilibrio entre recall y falsos positivos en esquemas fijos de campos.
- Evaluación comparativa de verificadores: su diseño y sus resultados publicados permiten comparar cross-encoders pequeños frente a LLMs generativos en tareas de verificación de roles.

## Benchmarks y rendimiento

Resultados medidos localmente por el autor sobre un test sintético de un generador distinto (G2), con umbral congelado en calibración:

| Pipeline | Recall | Peor de 7 descripciones | Falsos positivos en campos ausentes | F1 |
|---|---|---|---|---|
| GLiNER2.5-base (baseline) | 0,867 | 0,846 | 0,661 | 0,842 |
| GLiFormer 0.4B v1.5 (baseline) | 0,771 | 0,689 | 0,502 | 0,795 |
| Candidatos GLiNER tipados + este verificador | 0,862 | 0,781 | 0,080 | 0,905 |
| Qwen3-0.6B fine-tuneado, generativo | 0,963 | 0,948 | 0,013 | 0,972 |

Comparación con LLMs locales (mismo test):

| Sistema | Recall | Peor descripción | FP en ausentes | F1 | p50 / p95 s por carta |
|---|---|---|---|---|---|
| Candidatos tipados + este verificador (CPU) | 0,862 | 0,781 | 0,080 | 0,905 | 0,74 / 3,63 |
| qwen3.5:9b, extracción de carta completa (Ollama, GPU) | 0,960 | 0,937 | 0,185 | 0,953 | 8,27 / 10,38 |
| gemma4:e4b, extracción de carta completa | 0,929 | 0,891 | 0,390 | 0,909 | 3,58 / 4,30 |
| ministral-3:8b, elección entre los mismos candidatos | 0,813 | 0,782 | 0,186 | 0,846 | 7,09 / 20,60 |

Cartas de oferta reales de filings SEC (20 cartas, descripción d1):

| Sistema | Recall | FP en ausentes | F1 |
|---|---|---|---|
| Verificador 142M (candidatos tipados, t=0,97) | 0,314 | 0,060 | 0,375 |
| Qwen3-0.6B fine-tuneado | 0,440 | 0,179 | 0,484 |
| GLiNER2.5-base | 0,497 | 0,762 | 0,424 |
| qwen3.5:9b, extracción de carta completa | 0,766 | 0,071 | 0,759 |
| gemma4:e4b, extracción de carta completa | 0,771 | 0,155 | 0,750 |
| qwen3.5:4b, extracción de carta completa | 0,720 | 0,071 | 0,730 |
| ministral-3:8b, extracción de carta completa | 0,691 | 0,095 | 0,680 |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 142M parámetros; en fp32 ocupa aproximadamente 0,57 GB y en fp16 unos 0,28 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el autor reporta latencia en CPU (4 hilos) con p50 de 0,74 s y p95 de 3,63 s por carta. Cualquier GPU moderna (RTX 3060 o superior) aceleraría la inferencia, aunque no se publican cifras de throughput en GPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (AutoTokenizer y AutoModelForSequenceClassification), según el ejemplo de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un encoder de clasificación, los motores de generación no son aplicables directamente.
- Latencia: p50 de 0,74 s y p95 de 3,63 s por carta en CPU con 4 hilos, incluyendo el proponente tipado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (test sintético) | F1 (SEC real) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| role-verifier-offer-small | 142M | 256 tokens | 0,905 | 0,375 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B fine-tuneado (role-gen-qwen3-0.6b-offer) | 0,6B | no disponible | 0,972 | 0,484 | no disponible | Hugging Face |
| GLiNER2.5-base | no disponible | no disponible | 0,842 | 0,424 | no disponible | no disponible |
| GLiFormer 0.4B v1.5 | 0,4B | no disponible | 0,795 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No transfiere a campos no vistos: al dejar fuera de entrenamiento un par de campos, el recall de ese par cayó a aproximadamente 0,2.
- Se degrada con estilos de redacción nuevos: en un conjunto piloto de estilo distinto, el recall fue de 0,46, con una tasa baja de falsos positivos de 0,019.
- No transfiere a otros tipos de documento: en fechas de contratos CUAD, el recall fue de 0,33.
- Entrenado solo con datos sintéticos: en cartas de oferta reales de la SEC el recall cae a 0,314 y el F1 a 0,375, muy por debajo de LLMs locales de 4-9B.
- Los LLMs locales no fine-tuneados le superan en documentos reales (CUAD, facturas FCC y cartas SEC), aunque el verificador abstiene mejor en datos sintéticos.
- Solo inglés: no hay soporte multilingüe.
- Ventana de contexto limitada a 256 tokens, suficiente para el fragmento de 400 caracteres pero no para documentos completos.
- Umbral de 0,97 calibrado sobre datos sintéticos; su validez en dominios reales no está garantizada.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento en producción sobre documentos reales es bajo según los propios datos del autor.
- Las etiquetas del conjunto SEC fueron redactadas por Claude y revisadas por el autor, sin segundo anotador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anujs/role-verifier-offer-small
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-small
- Baseline generativo fine-tuneado: https://huggingface.co/anujs/role-gen-qwen3-0.6b-offer
- Repositorio nlu-regex: https://github.com/asadani/nlu-regex
- Dataset de entrenamiento: https://huggingface.co/datasets/anujs/role-contrast-offer-letters
