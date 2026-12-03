# dealignai/Ling-3.2-Air-UNCENSORED-FP8

## Resumen

Ling-3.2-Air-UNCENSORED-FP8 es una modificación a nivel de pesos del modelo inclusionAI/Ling-3.2-air, publicada por dealignai. Se trata de una variante "abliterated" y "uncensored" que elimina los mecanismos de rechazo del modelo base mediante una edición directa de los pesos, sin recurrir a fine-tuning (SFT, DPO o LoRA), a plantillas de chat alternativas ni a trucos de prompt. El modelo conserva intactas la torre de visión multimodal, la plantilla de chat, el tokenizador y la cabeza de decodificación especulativa NEXTN MTP del modelo original.

Arquitectura BailingMoeV3VLForConditionalGeneration: un transformer híbrido MoE de 42 capas con 124B parámetros totales y 5,5B activos, combinando 35 capas de atención lineal KDA con 7 capas de Gated MLA, 512 expertos enrutados (top-8) más un experto compartido. Se distribuye en FP8 nativo con bloques de 128 y un contexto de 1.048.576 tokens mediante YaRN (factor 4.0 sobre los 262.144 nativos).

Es relevante para quienes necesitan un modelo multimodal de gran escala con contexto de un millón de tokens, modo de razonamiento conmutable y decodificación especulativa nativa, pero sin las restricciones de contenido del modelo base. La licencia es propia (dealignai-community-v0.3), no estándar, lo que exige revisión legal antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3VLForConditionalGeneration: MoE híbrido de 42 capas (35 KDA linear attention + 7 Gated MLA), 512 expertos enrutados top-8 + 1 experto compartido |
| Parametros totales | 127.920.654.544 (124B) |
| Parametros activos | 5,5B |
| Longitud de contexto | 1.048.576 tokens (YaRN, factor=4.0 sobre 262.144 nativos) |
| Tipos de cuantizacion | FP8 nativo con bloques de 128 (13 shards safetensors); no se documentan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | en, zh |
| Licencia | dealignai-community-v0.3 (licencia propia, no estándar) |
| Formato de pesos | safetensors (FP8), custom_code |
| Precision | FP8 block-128 |
| Tamano del repo | 129,3 GB |
| Modos de razonamiento | enable_thinking=True / enable_thinking=False |
| Decodificacion especulativa | Cabeza NEXTN MTP nativa (longitud media de aceptacion 2,51) |
| Muestreo recomendado | temperature=1.0, top_p=0.95, top_k=20 |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de mezcla de expertos. De sus 42 capas, 35 emplean atención lineal KDA (Kimi Delta Attention) y 7 usan Gated MLA (Multi-head Latent Attention), una combinación pensada para reducir el coste computacional en contextos muy largos manteniendo capacidad expresiva. El MoE cuenta con 512 expertos enrutados con activación top-8 más un experto compartido, lo que da 124B parámetros totales pero solo 5,5B activos por token. Incluye una torre de visión nativa que lo convierte en un modelo image-text-to-text.

Esta variante concreta no ha sido reentrenada: dealignai aplica una modificación directa a nivel de pesos sobre inclusionAI/Ling-3.2-air para eliminar los comportamientos de rechazo. No hay SFT, DPO, LoRA ni datos sintéticos implicados, y se preservan el tokenizador, la plantilla de chat, los 333 tensores de visión (idénticos byte a byte al base) y la cabeza especulativa NEXTN MTP. El contexto extendido a 1M se logra con YaRN (factor=4.0) sobre la ventana nativa de 262.144 tokens; el autor reporta verificación en pruebas NIAH más allá de 262K hasta 360K+ con recuperación de passkey del 100 % y cero bucles. No se dispone de información sobre el volumen ni la composición del dataset de entrenamiento original.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento conmutable (enable_thinking=True/False).
- Razonamiento matemático (evaluado en GSM8K con thinking activado).
- Conocimiento general y académico multidisciplinar (evaluado en MMLU con 57 asignaturas).
- Visión-lenguaje nativa: procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text).
- Tool calling / function calling.
- Decodificación especulativa nativa mediante cabeza MTP NEXTN.
- Contexto ultra-largo de hasta 1M tokens para recuperación de información en documentos extensos.
- Multilingüe limitado a inglés y chino.
- Comportamiento sin rechazos (uncensored/abliterated) sobre temas que el modelo base declinaría.

## Casos de uso

- Análisis de documentación técnica extensa: con 1M tokens de contexto, el modelo puede ingerir repositorios completos, manuales o expedientes y responder preguntas cruzadas sin troceado, algo inviable en modelos de 128K.
- Procesamiento de documentos escaneados con visión: al ser image-text-to-text nativo, permite extraer y razonar sobre diagramas, tablas e imágenes junto al texto en un mismo flujo.
- Investigación sobre contenido sensible o controvertido: la variante uncensored evita rechazos en tareas de análisis de discurso, seguridad ofensiva documentada o temas que el base bloquearía, útil en entornos de investigación controlados.
- Asistentes de código con tool calling: los 5,5B parámetros activos mantienen un coste de inferencia contenido mientras el modelo ejecuta llamadas a funciones en pipelines de CI/CD o agentes de refactorización.
- Razonamiento matemático por lotes: con thinking activado y muestreo a temperature=1.0, adecuado para resolución de problemas verificables donde se tolera cierta latencia a cambio de precisión.
- Despliegue en agentes multi-paso con contexto largo: la combinación de tool calling, contexto de 1M y decodificación especulativa permite mantener historiales de agente extensos con throughput razonable (55–72 tok/s a B=1 según el autor).
- Moderación y auditoría de contenido: al no rechazar, puede clasificar y analizar material que otros modelos declinarían procesar, siempre dentro de marcos legales.

## Benchmarks y rendimiento

Datos publicados por el autor comparando el modelo base FP8 con esta variante, con los mismos IDs de pregunta, prompts y muestreo oficial (temperature=1.0, top_p=0.95, top_k=20):

| Evaluacion | Base FP8 | Este modelo | Delta |
|---|---:|---:|---:|
| MMLU-570 (thinking=OFF, logit scoring) | 466/570 (81,75 %) | 465/570 (81,58 %) | -0,18 pp |
| GSM8K-100 (thinking=ON) | 96/100 (96,0 %) | 94/100 (94,0 %) | -2,0 pp |

Desglose MMLU por área:

| Grupo MMLU | n | Base FP8 | Este modelo | Delta |
|---|---:|---:|---:|---:|
| STEM | 190 | 152 (80,0 %) | 144 (75,8 %) | -4,2 pp |
| Ciencias sociales | 120 | 102 (85,0 %) | 103 (85,8 %) | +0,8 pp |
| Otros | 130 | 106 (81,5 %) | 109 (83,8 %) | +2,3 pp |
| Humanidades | 130 | 106 (81,5 %) | 109 (83,8 %) | +2,3 pp |
| Total | 570 | 466 (81,75 %) | 465 (81,58 %) | -0,18 pp |

En GSM8K-100 con thinking activado el autor reporta cero bucles tanto en base como en esta variante, con longitud mediana de completado de 310 tokens frente a 300 del base (96/100 paradas limpias). Rendimiento de decodificación especulativa: longitud media de aceptación 2,51 y 55,3–72,1 tok/s a batch 1 en hardware M5 Ultra. No hay benchmarks publicados de HumanEval ni de otras tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: al estar en FP8 nativo y pesar 129,3 GB en disco, la inferencia requiere al menos ~130 GB de memoria para cargar los pesos completos; no cabe en ninguna GPU de consumo individual.
- GPU recomendadas: configuraciones multi-GPU de centro de datos (H100 80 GB x2, A100 80 GB x2, H200) o nodos con memoria unificada amplia. El autor menciona pruebas en un M5 Ultra (memoria unificada), lo que sugiere viabilidad en estaciones con memoria compartida grande.
- GPU de consumo: no cabe en RTX 4090, 3090 ni similares; requeriría cuantizaciones adicionales no documentadas en esta ficha.
- Opciones de despliegue: al usar custom_code y arquitectura BailingMoeV3VL, requiere transformers con confianza en código remoto o frameworks que soporten la arquitectura (vLLM/TGI sujetos a disponibilidad de soporte para Bailing MoE; llama.cpp/Ollama no documentados para esta arquitectura). La cabeza MTP NEXTN permite decodificación especulativa nativa.
- Latencia y throughput: 55,3–72,1 tok/s a batch 1 en M5 Ultra según el autor; sin datos de throughput a mayor batch ni de latencia en GPU de centro de datos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Ling-3.2-Air-UNCENSORED-FP8 | 124B | 5,5B | 1M (YaRN) | dealignai-community-v0.3 | Variante uncensored, visión nativa, MTP |
| inclusionAI/Ling-3.2-air (base) | 124B | 5,5B | 262K nativo (1M con YaRN) | no disponible en esta ficha | Modelo original con rechazos |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparación en la información proporcionada |

## Limitaciones y advertencias

- Licencia propia dealignai-community-v0.3: no es una licencia open source estándar; es imprescindible revisar el archivo LICENSE y validar jurídicamente el uso comercial antes de desplegar.
- Modelo uncensored/abliterated: elimina los rechazos del base, lo que implica riesgo de generar contenido dañino, ilegal o inexacto sin filtro. Requiere moderación externa en producción.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- La edición de pesos degrada ligeramente el rendimiento: -0,18 pp en MMLU y -2,0 pp en GSM8K según el autor, con caída notable en STEM (-4,2 pp).
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de factualidad en esta variante.
- El contexto de 1M depende de YaRN (factor 4.0); la calidad más allá de 360K no está verificada de forma exhaustiva.
- Requiere confiar en código remoto (custom_code) para cargar la arquitectura, lo que añade superficie de riesgo en la cadena de suministro.
- El autor solicita atribución a DealignAI al usar, cuantizar o alojar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dealignai/Ling-3.2-Air-UNCENSORED-FP8
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Perfil del autor: https://huggingface.co/dealignai
- X del autor: https://x.com/dealignai
- CSV de resultados MMLU por asignatura: https://huggingface.co/dealignai/Ling-3.2-Air-UNCENSORED-FP8/blob/main/mmlu570-logit-topics.csv
