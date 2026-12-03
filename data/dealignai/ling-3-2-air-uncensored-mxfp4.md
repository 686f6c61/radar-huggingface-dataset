# dealignai/Ling-3.2-Air-UNCENSORED-MXFP4

## Resumen

Ling-3.2-Air-UNCENSORED-MXFP4 es una cuantización de precisión mixta del modelo multimodal Ling-3.2-air, desarrollada por el colectivo dealignai. Se trata de una variante "abliterated" (sin censura) del modelo base de inclusionAI, publicada en formato MXFP4 con el objetivo de reducir el peso del repositorio a 78,4 GB manteniendo intactas las capas críticas de atención, visión y decodificación especulativa en BF16 sin pérdida.

El modelo base Ling-3.2-air es un transformer híbrido MoE multimodal de 124B parámetros totales y 5,5B activos, con arquitectura `BailingMoeV3VLForConditionalGeneration`: 42 capas que combinan 35 capas de atención lineal KDA y 7 capas de Gated MLA, más 512 expertos enrutados (top-8) y un experto compartido. Incorpora torre de visión nativa y cabeza MTP NEXTN para decodificación especulativa, con contexto nativo de 262.144 tokens extendido a 1.048.576 mediante YaRN.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantización MXFP4 calibrada solo en expertos enrutados (W4A16, E2M1 + E8M0 con group_size=32), preservación byte a byte de la torre de visión y la cabeza MTP, y un proceso de abliteración que elimina los rechazos del modelo base. Está pensado para desarrolladores que necesitan un modelo multimodal de contexto muy largo con tool calling en hardware más modesto que el requerido por el FP8 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `BailingMoeV3VLForConditionalGeneration` — MoE híbrido multimodal con 35 capas KDA (atención lineal) + 7 capas Gated MLA, 42 capas totales |
| Parametros totales | 67.522.676.944 (≈67,5B según safetensors del repo); la model card declara 124B totales / 5,5B activos |
| Parametros activos | 5,5B (MoE, top-8 de 512 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens (YaRN por defecto, factor=4.0 desde 262.144 nativos); verificado hasta 350K en NIAH |
| Tipos de cuantizacion | MXFP4 calibrado (OCP E2M1 + E8M0, group_size=32, W4A16) en expertos enrutados L2–L41; BF16 sin pérdida en atención, expertos compartidos, MLP denso L0–L1, gates, embeddings, `lm_head`, torre de visión y MTP L42 |
| Idiomas soportados | en, zh |
| Licencia | `dealignai-community-v0.3` (licencia propia, no estándar) |
| Formato de pesos | safetensors con `compressed-tensors` (mixed-precision), requiere `custom_code` |
| Tamano del repo | 78,5 GB |
| Pipeline | image-text-to-text (multimodal) |
| Decodificacion especulativa | Cabeza MTP NEXTN nativa preservada en BF16 (80,7 tok/s, longitud de aceptación 2,84 en M5 Ultra) |
| Muestreo recomendado | temperature=1.0, top_p=0.95, top_k=20 (evitar greedy T=0.0 en CoT largos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido multimodal. Las 42 capas se reparten en 35 capas de atención lineal KDA (Kimi Delta Attention) y 7 capas de Gated MLA (Multi-head Latent Attention), una combinación que busca reducir el coste de atención en contextos muy largos. El componente MoE consta de 512 expertos enrutados con activación top-8 más un experto compartido, lo que explica la relación entre 124B parámetros totales y 5,5B activos. Las dos primeras capas (L0–L1) son MLP densos. El modelo incorpora una torre de visión nativa (333 tensores) para entrada image-text-to-text y una cabeza MTP (Multi-Token Prediction) NEXTN en la capa L42 para decodificación especulativa.

El proceso de cuantización parte del FP8 sin censura de dealignai, que a su vez deriva del modelo base inclusionAI/Ling-3.2-air. La cuantización MXFP4 calibrada se aplica únicamente a los expertos enrutados de L2 a L41, dejando en BF16 sin pérdida (max_abs_diff = 0.0) todas las capas de atención KDA/MLA, expertos compartidos, MLP densos, router gate, embeddings, `lm_head`, torre de visión y cabeza MTP. No hay fine-tuning ni trucos de prompt: se preservan el tokenizer, la plantilla de chat y la cabeza MTP originales. El autor declara que la cuantización es un 39% más pequeña que FP8 con "cero pérdida de calidad", afirmación que respalda con evaluaciones propias (ver sección de benchmarks).

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (CoT) activable; la model card recomienda no usar greedy en cadenas de razonamiento largas.
- Razonamiento matemático: GSM8K-100 con thinking=ON alcanza 94/100 con 0 bucles y paradas limpias en 96/100 casos.
- Comprensión multimodal: entrada image-text-to-text con torre de visión nativa preservada byte a byte (333/333 tensores idénticos al base).
- Tool calling / function calling nativo, según declara la model card ("Native Tool Calling").
- Decodificación especulativa mediante cabeza MTP NEXTN, que acelera la generación (80,7 tok/s en M5 Ultra).
- Contexto ultra largo: 1M tokens por defecto con YaRN, verificado en pruebas NIAH más allá de 262K hasta 350K.
- Multilingüe limitado a inglés y chino.
- Variante sin censura ("abliterated"): elimina los rechazos del modelo base, lo que cambia el comportamiento por defecto en temas sensibles.

## Casos de uso

- Análisis de documentos extensos y código fuente: con 1M tokens de contexto, el modelo puede ingerir repositorios completos, expedientes o libros técnicos en una sola pasada sin fragmentación, algo útil para auditorías de código o revisión de contratos.
- Asistente de razonamiento matemático y científico: el modo thinking con 94/100 en GSM8K-100 y 0 bucles lo hace adecuado para tutores o pipelines de verificación de problemas cuantitativos, siempre con muestreo temperature=1.0.
- Procesamiento de documentación técnica con imágenes: la torre de visión nativa permite extraer información de diagramas, capturas de pantalla y figuras dentro de manuales o papers, combinando texto e imagen en la misma ventana.
- Agentes autónomos con tool calling: la combinación de function calling nativo, contexto de 1M y decodificación especulativa lo hace viable para agentes multi-paso que consultan APIs y mantienen estado durante sesiones largas.
- Atención al cliente en inglés o chino: conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens, aunque la cobertura lingüística se limita a esos dos idiomas.
- Generación asistida en entornos de investigación sin restricciones de contenido: la variante abliterated evita rechazos en dominios como seguridad, análisis de malware o literatura sensible, donde el modelo base podría negarse.
- Despliegue en hardware con VRAM limitada respecto al FP8: el formato MXFP4 de 78,4 GB permite servir el modelo en configuraciones multi-GPU más económicas que el FP8 original, manteniendo la cabeza MTP para acelerar la inferencia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluaciones propias, no verificadas de forma independiente):

| Evaluacion | Base FP8 | Uncensored FP8 | Uncensored MXFP4 | Δ vs Base FP8 |
|---|---:|---:|---:|---:|
| MMLU-570 (thinking=OFF, logit exacto) | 466/570 (81,75%) | 465/570 (81,58%) | 470/570 (82,46%) | +0,70 pp |
| GSM8K-100 (thinking=ON) | 96/100 (96,0%) | 94/100 (94,0%) | 94/100 (94,0%) | -2,0 pp |

Desglose por área de MMLU-570:

| Area | n | Base FP8 | Uncensored FP8 | Uncensored MXFP4 | Δ vs Base |
|---|---:|---:|---:|---:|---:|
| STEM | 190 | 152 (80,0%) | 144 (75,8%) | 149 (78,4%) | -1,6 pp |
| Ciencias sociales | 120 | 102 (85,0%) | 103 (85,8%) | 106 (88,3%) | +3,3 pp |
| Otros | 130 | 106 (81,5%) | 109 (83,8%) | 109 (83,8%) | +2,3 pp |
| Humanidades | 130 | 106 (81,5%) | 109 (83,8%) | 106 (81,5%) | +0,0 pp |

Rendimiento de decodificación especulativa declarado: 80,7 tok/s con longitud de aceptación 2,84 en hardware M5 Ultra. No se han publicado resultados de benchmarks independientes ni comparativas con modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 78,5 GB, por lo que se necesita al menos ~80 GB de VRAM para cargar los pesos en MXFP4 sin offloading; con overhead de activaciones y caché KV para contexto largo, el requisito práctico es mayor.
- GPU recomendadas: configuraciones multi-GPU tipo H100 80GB (2×), A100 80GB (2×) o H200; no es viable en una sola GPU consumer de 24 GB sin offloading agresivo a RAM/CPU.
- Cabe en consumer GPU: no de forma nativa. Una RTX 4090 (24 GB) requeriría offloading parcial y sufriría con el contexto de 1M; no hay datos publicados de rendimiento en ese escenario.
- Opciones de despliegue: el formato `compressed-tensors` con `custom_code` exige frameworks compatibles (vLLM con soporte compressed-tensors, o el código custom del modelo). No hay evidencia de soporte en llama.cpp/Ollama en la información disponible.
- Latencia y throughput: 80,7 tok/s con aceptación 2,84 en M5 Ultra (hardware no estándar de servidor); no se han publicado cifras en GPU de datacenter.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato / peso | Licencia | Notas |
|---|---|---|---|---|---|
| **Ling-3.2-Air-UNCENSORED-MXFP4** (este) | 124B / 5,5B (67,5B en safetensors) | 1M (YaRN) | MXFP4 + BF16, 78,5 GB | dealignai-community-v0.3 | Variante abliterated, multimodal, MTP |
| inclusionAI/Ling-3.2-air (base) | 124B / 5,5B | 262K nativo (extensible) | BF16/FP8 según checkpoint | licencia del modelo base | Modelo original sin censura eliminada |
| dealignai/Ling-3.2-Air-UNCENSORED-FP8 | 124B / 5,5B | 1M (YaRN) | FP8, ~128 GB aprox. | dealignai-community-v0.3 | Master FP8 del que deriva este MXFP4 |
| Modelos MoE comparables de terceros | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables verificados en la información proporcionada |

La comparativa con alternativas de otros fabricantes no está disponible en la información proporcionada; los únicos puntos de referencia documentados son los checkpoints de la misma familia.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano ni de otras lenguas, lo que restringe su uso en producción multilingüe.
- Riesgo de alucinación inherente a los modelos generativos; la model card no documenta mitigaciones específicas más allá del muestreo recomendado.
- La variante "abliterated" elimina los rechazos del modelo base, lo que puede producir contenido dañino, sesgado o inapropiado sin filtro; requiere moderación externa en producción.
- Licencia no estándar `dealignai-community-v0.3`: es necesario revisar el archivo LICENSE antes de cualquier uso comercial; no es una licencia open source reconocida.
- El autor solicita atribución explícita a DealignAI al usar, recuantizar o alojar el modelo, con enlace al repositorio.
- Los benchmarks son autoevaluaciones del autor con muestras pequeñas (MMLU-570, GSM8K-100), no verificadas de forma independiente; la varianza por asignatura es alta (p. ej. Abstract Algebra cae 20 pp respecto al base).
- La afirmación de "cero pérdida de calidad" se basa en la preservación byte a byte de ciertas capas, no en una equivalencia funcional completa demostrada con evaluaciones amplias.
- El contexto de 1M depende de YaRN (factor=4.0) y solo se ha verificado hasta 350K en NIAH; el rendimiento más allá de esa longitud no está documentado.
- Requiere `custom_code` y `compressed-tensors`, lo que limita la compatibilidad con herramientas de inferencia estándar y complica el despliegue.
- El número de parámetros en safetensors (67,5B) difiere del declarado en la model card (124B totales); conviene verificar la configuración real del checkpoint antes de dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dealignai/Ling-3.2-Air-UNCENSORED-MXFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Checkpoint FP8 sin censura del que deriva: https://huggingface.co/dealignai/Ling-3.2-Air-UNCENSORED-FP8
- Perfil del autor: https://huggingface.co/dealignai
- Cuenta en X: https://x.com/dealignai
- CSV de resultados MMLU por asignatura: https://huggingface.co/dealignai/Ling-3.2-Air-UNCENSORED-MXFP4/blob/main/mmlu570-logit-topics.csv
