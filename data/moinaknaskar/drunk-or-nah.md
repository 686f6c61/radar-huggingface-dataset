# Moinaknaskar/drunk-or-nah

## Resumen

Drunk or Nah es un modelo de clasificación de texto en inglés construido sobre el encoder `sentence-transformers/all-MiniLM-L6-v2` (22 millones de parámetros). A partir del embedding mean-pooled del encoder, el autor (Moinaknaskar) entrena dos cabezas lineales simultáneas: una binaria (`drunk_logit`) que estima si un texto "suena a mensaje escrito en estado de embriaguez", y otra multietiqueta de siete dimensiones (`vibe_logits`) que clasifica el tono del mensaje en siete categorías de "vibe" (sad, salty, clingy, hype, confused, nervous, chill) agrupadas a partir de las 27 emociones de GoEmotions.

El modelo no mide intoxicación real: aprende el estilo de escritura de textos publicados en contextos de embriaguez (Texts From Last Night y r/drunk, corpus DRUNKTEXT). Para evitar que la cabeza "drunk" aprenda el atajo trivial de detectar menciones de alcohol, el autor elimina mediante regex unos 60 patrones de palabras alcohólicas antes del entrenamiento y exige la misma limpieza en inferencia. Es un proyecto lúdico, con licencia MIT, distribuido en ONNX int8 (23 MB) y safetensors.

Su relevancia es limitada como modelo de producción, pero resulta un ejemplo didáctico de clasificación multi-cabeza sobre un encoder pequeño, de la eliminación de sesgos de atajo (shortcut learning) mediante preprocesado, y del despliegue en ONNX Runtime con un coste computacional mínimo. Contexto de 256 tokens (heredado del encoder base), solo inglés, y sin datos de benchmarks más allá de los AUC y F1 reportados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM-L6) con dos cabezas lineales de clasificación |
| Parametros totales | 22 M (encoder base) + cabezas ligeras (no cuantificado el desglose exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; el encoder base all-MiniLM-L6-v2 usa 256 tokens |
| Tipos de cuantizacion | int8 (ONNX cuantizado, 23 MB); safetensors en precisión completa |
| Idiomas soportados | en (inglés, mayoritariamente estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx`) y safetensors (`pytorch/model.safetensors`) + `pytorch/modeling.py` |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder MiniLM-L6 de all-MiniLM-L6-v2, aplica mean-pooling sobre las representaciones de tokens y conecta dos cabezas lineales entrenadas conjuntamente. La cabeza `drunk_logit` produce un único logit (sigmoide = probabilidad de "leer como borracho") y se entrena con 137 000 textos positivos del corpus DRUNKTEXT (Texts From Last Night + r/drunk), usando el resto de los mismos corpus como negativos. La cabeza `vibe_logits` produce siete logits con sigmoide independiente cada uno, entrenada sobre GoEmotions (41 000 textos) agrupando las 27 emociones originales en siete "vibes".

La innovación técnica principal es la mitigación de atajos: como todos los positivos de DRUNKTEXT mencionan alcohol, el autor elimina aproximadamente 60 patrones de palabras alcohólicas de todos los textos (regex `booze_regex` en `onnx/config.json`) y exige la misma limpieza en inferencia. El entrenamiento se detuvo en torno a 1,5 de las 2 épocas planificadas, y se publica el mejor checkpoint de validación. No se documenta uso de RLHF ni DPO; es un ajuste supervisado clásico.

## Capacidades

- Clasificación binaria de texto: probabilidad de que un mensaje "suene a borrachera" (estilo, no estado real).
- Clasificación multietiqueta de tono en siete vibes: sad, salty, clingy, hype, confused, nervous, chill (varias pueden activarse a la vez).
- Inferencia rápida y ligera en CPU mediante ONNX Runtime (modelo int8 de 23 MB).
- Tokenización WordPiece uncased con vocabulario BERT (`onnx/vocab.txt`).
- Umbrales por vibe precalculados en validación y percentiles de score incluidos en `onnx/config.json`.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad multilingüe: no (solo inglés).

## Casos de uso

- Demo interactiva y proyectos lúdicos: la web del autor (moinaknaskar.github.io/drunk-or-nah) muestra el uso previsto; el modelo clasifica mensajes cortos en tiempo real en el navegador o en el servidor con un coste mínimo.
- Moderación de tono en comunidades de mensajería: etiquetar mensajes por "vibe" (salty, hype, confused) para priorizar revisión humana o activar respuestas automáticas de soporte.
- Análisis de sentimiento granular en redes sociales: la cabeza de siete vibes permite agrupar comentarios en categorías emocionales más matizadas que positivo/negativo, útil para dashboards de reputación.
- Filtro de contenido en apps de mensajería: detectar mensajes que "suenan a borrachera" para activar avisos de seguridad o funciones de "modo sobrio" (con la advertencia de que no mide intoxicación real).
- Investigación sobre shortcut learning: sirve como caso de estudio reproducible de cómo eliminar atajos léxicos (menciones de alcohol) mediante regex y comparar contra una regla de palabras clave y un TF-IDF + regresión logística.
- Prototipado de pipelines de clasificación multi-cabeza: ejemplo de cómo compartir un encoder pequeño entre varias tareas y desplegarlo en ONNX para entornos con recursos limitados (edge, CPU, móvil).
- Etiquetado asistido de datasets de emociones: pre-anotar textos con las siete vibes para acelerar el etiquetado humano en corpus de conversación informal.

## Benchmarks y rendimiento

Resultados reportados por el autor en test reservado (AUC para la cabeza drunk; macro F1 para la cabeza de vibes):

| Modelo | ¿Ve palabras de alcohol? | Texts From Last Night (AUC) | r/drunk (AUC) |
|---|---|---|---|
| Regla de palabras clave "menciona alcohol" | sí | 0,92 | 0,82 |
| TF-IDF + regresión logística | no | 0,81 | 0,83 |
| **Drunk or Nah (este modelo)** | **no** | **0,92** [0,90; 0,94] | **0,92** |

| Tarea | Métrica | Valor |
|---|---|---|
| Cabeza vibe (GoEmotions test) | macro F1 | 0,62 |
| Cabeza drunk (TFLN) | AUC | 0,92 (IC 95 %: 0,90–0,94) |
| Cabeza drunk (r/drunk) | AUC | 0,92 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en int8 (modelo ONNX de 23 MB); en torno a 100–200 MB en precisión completa con safetensors, incluyendo overhead de runtime.
- GPU recomendadas: no necesita GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en dispositivos de borde (Raspberry Pi, móvil) por su tamaño reducido.
- Opciones de despliegue: ONNX Runtime (recomendado, es el formato publicado), y potencialmente llama.cpp/Ollama no aplican (no es un modelo generativo); vLLM y TGI no están pensados para clasificadores de este tamaño.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño (encoder de 6 capas, 22 M de parámetros, int8) se espera latencia de milisegundos por texto en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Drunk or Nah** | 22 M (encoder) + cabezas | ~256 tokens (heredado) | Clasificación drunk + 7 vibes | MIT | Hugging Face (ONNX + safetensors) |
| TF-IDF + regresión logística (baseline del autor) | no aplica | no aplica | Clasificación drunk | no disponible | Baseline interno |
| Regla de palabras clave "menciona alcohol" | no aplica | no aplica | Clasificación drunk | no disponible | Baseline interno |
| all-MiniLM-L6-v2 (modelo base) | 22 M | 256 tokens | Embeddings de frases | Apache-2.0 | Hugging Face |

No se dispone de comparación con otros clasificadores públicos de "drunk texting" o de vibes en la información proporcionada.

## Limitaciones y advertencias

- No mide intoxicación: las etiquetas de DRUNKTEXT provienen de un clasificador sembrado con 288 textos elegidos a mano; "drunk" significa "se parece a textos que la gente publica sobre estar borracho".
- Solo inglés, mayoritariamente estadounidense y de la década de 2010; puede fallar con otros dialectos o épocas.
- Textos cortos dan poca señal; los errores tipográficos apenas influyen en la predicción.
- Requiere eliminar las palabras de alcohol con `booze_regex` antes de la inferencia; si no se hace, las puntuaciones quedan fuera del régimen de entrenamiento.
- El entrenamiento se detuvo en torno a 1,5 de 2 épocas; el checkpoint publicado es el mejor de validación, no necesariamente el óptimo.
- Riesgo de alucinación no aplica (es un clasificador, no generativo), pero sí de falsos positivos/negativos en textos ambiguos.
- Sesgos potenciales derivados de los corpus de origen (Texts From Last Night, r/drunk, GoEmotions): sobrerrepresentación de cierto registro informal y de determinados grupos demográficos.
- Licencia MIT permite uso comercial, pero el autor desaconseja explícitamente usarlo para "cualquier cosa que importe, y menos para conducir".
- El repo tiene 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Moinaknaskar/drunk-or-nah
- Demo interactiva: https://moinaknaskar.github.io/drunk-or-nah
- Código: https://github.com/MoinakNaskar/drunk-or-nah
- Corpus DRUNKTEXT: https://github.com/unswnlp/drunk-llm-vulnerabilities
- Paper de DRUNKTEXT: Shetty, Joshi & Kanhere, *In Vino Veritas and Vulnerabilities*, INLG 2026 (Apache-2.0)
- GoEmotions: Demszky et al. 2020 (CC BY 4.0); dataset en Hugging Face: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
