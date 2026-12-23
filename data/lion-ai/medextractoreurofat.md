# lion-ai/MedExtractorEuroFat

## Resumen

MedExtractorEuroFat es un modelo de extracción de información clínica y biomédica desarrollado por lion-ai. Se presenta como un encoder bidireccional derivado de google/gemma-4-E2B-it, con una cabeza de extracción entrenada para devolver, en un único forward pass, el span exacto del texto que corresponde a cada campo definido por el usuario (o `null` si el campo no aparece). El modelo está pensado para extracción zero-shot: el usuario define los campos mediante nombre, tipo y descripción en lenguaje natural, sin necesidad de reentrenamiento.

Su relevancia radica en dos ejes: el multilingüismo europeo (15 idiomas declarados, con evaluaciones específicas en polaco, alemán, francés, portugués, catalán, italiano y español) y la eficiencia. Con 1.9B parámetros activos por token y 4.6B almacenados (2.8B en tablas de embeddings), el modelo reporta 64.8 F1 de media en 15 corpus biomédicos no vistos durante el entrenamiento, por delante de Gemma 4 31B con prompting (64.0) y de GLiNER. Procesa hasta 8.192 tokens y 32 campos por pasada, con 94.9% de precisión en spans exactos y 0.0% de falsos rellenos en notas clínicas fuera de distribución.

El modelo se publica bajo licencia CC-BY-NC-4.0, lo que restringe el uso comercial. El autor advierte explícitamente de que no es un dispositivo médico y de que fue entrenado y evaluado solo con datasets públicos y notas sintéticas, nunca con registros reales de pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional derivado de Gemma 4 E2B (mask de atención bidireccional) con cabeza de extracción de spans y cabeza de enrutamiento de 5.2M parámetros |
| Parametros totales | 4.6B almacenados (2.8B en tablas de embeddings) |
| Parametros activos | 1.9B por token (más 5.2M de la cabeza de enrutamiento) |
| Longitud de contexto | 8.192 tokens (textos más largos se truncan) |
| Tipos de cuantizacion | No disponible (el repo ocupa 9.3 GB en safetensors; la model card no detalla cuantizaciones publicadas) |
| Idiomas soportados | pl, en, de, fr, it, es, pt, ca, nl, cs, sv, ro, uk, ru, tr |
| Licencia | cc-by-nc-4.0 (no comercial) |
| Formato de pesos | safetensors |
| Campos por pasada | Hasta 32 campos definidos por el usuario |
| Tipos de campo | text, number, date, duration, list[...] |
| Pipeline | token-classification |
| Librería | transformers (requiere transformers >= 5.0 con soporte de Gemma 4) |
| Trust remote code | Sí |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, convertido en un encoder bidireccional mediante una máscara de atención bidireccional, y le añade una cabeza de extracción que recibe el texto junto con una lista de campos (nombre, tipo y descripción). En una sola pasada devuelve, para cada campo, un span exacto del texto o `null`; los campos de tipo lista devuelven todos los spans coincidentes. La descripción del campo puede incluir convenciones de span (por ejemplo, "mención más externa" frente a "solo el valor"), y puede escribirse en cualquier idioma europeo independientemente del idioma del documento.

El autor indica que el entrenamiento y la evaluación se realizaron exclusivamente con datasets públicos y notas sintéticas, nunca con registros reales de pacientes. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La evaluación se realizó sobre splits de test bloqueados, puntuados una sola vez tras fijar todas las decisiones en datos de desarrollo, y el autor afirma haber ejecutado a todos los competidores bajo el mismo procedimiento.

## Capacidades

- Extracción zero-shot de campos definidos por el usuario: el esquema se especifica en tiempo de inferencia con nombre, tipo y descripción, sin reentrenamiento.
- Tipos de campo soportados: `text`, `number`, `date`, `duration` y `list[...]` (listas devuelven todos los spans coincidentes).
- NER biomédico zero-shot: 64.8 F1 de media en 15 corpus ausentes del entrenamiento.
- Extracción de spans exactos con devolución de offsets de caracteres, score y `p_null` mediante `with_spans=True`.
- Soporte multilingüe con independencia entre idioma del esquema e idioma del documento: 78.0 F1 al consultar campos en polaco sobre notas en inglés (frente a 20.0 de MedExtractor Liquid).
- Procesamiento de documentos largos: hasta 8.192 tokens por pasada y sub-batching automático por presupuesto de tokens (`max_batch_tokens=16384`).
- Umbrales configurables: `null_threshold` (por defecto 0.3) y `list_threshold` (por defecto 0.7); para NER con etiquetas simples el autor recomienda `list_threshold=0.3`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Extracción estructurada de notas clínicas: dado un informe hospitalario en polaco, alemán o español, el modelo devuelve campos como presión arterial, frecuencia cardíaca, temperatura, medicación activa o alergias en una sola pasada, con spans exactos verificables sobre el texto original.
- Normalización de historiales para investigación: convertir notas clínicas heterogéneas en registros tabulares con campos definidos por el equipo investigador, sin entrenar un modelo específico por estudio.
- NER biomédico sobre corpus europeos: identificar entidades (fármacos, enfermedades, procedimientos) en 15 idiomas con un único modelo y umbrales ajustables, útil para anotación asistida y construcción de datasets.
- Procesamiento de documentos regulatorios o farmacovigilancia: extraer reacciones adversas, dosis y duraciones de informes en varios idiomas europeos, aprovechando la ventana de 8.192 tokens para documentos completos.
- Pipelines de extracción de alto rendimiento: con 88 notas clínicas por segundo en una GPU, el modelo es adecuado para procesamiento por lotes de corpus grandes (por ejemplo, digitalización retrospectiva de archivos).
- Extracción con esquemas multilingües cruzados: consultar campos definidos en polaco sobre documentos en inglés o viceversa, útil en organizaciones con documentación en varios idiomas y equipos que trabajan en su lengua materna.
- Anotación asistida para equipos clínicos: el modelo propone spans y el revisor humano los valida, con la ventaja de que los campos ausentes se devuelven como `null` (0.0% de falsos rellenos reportado en notas fuera de distribución).

## Benchmarks y rendimiento

| Benchmark | MedExtractorEuroFat | Gemma 4 31B (prompted) | MedExtractor Liquid | GLiNER |
|---|---|---|---|---|
| NER biomédico zero-shot (media de 15 corpus no vistos) | 64.8 F1 | 64.0 F1 | 63.8 F1 | Más de 11 puntos por debajo |
| Media en 20 benchmarks clínicos y NER europeos retenidos | 67.6 F1 | No disponible | 38.9 F1 | No disponible |
| Notas clínicas polacas de esquema abierto | 81.8 F1 | No disponible | 40.7 F1 | No disponible |
| Campos en polaco sobre notas en inglés | 78.0 F1 | No disponible | 20.0 F1 | No disponible |

Desglose por idioma en los 20 benchmarks europeos retenidos: DE 73.3, FR 71.4, PT 69.0, CA 68.8, IT 65.8, PL 65.3, ES 55.9.

Métricas operativas reportadas: 94.9% de precisión en spans exactos y 0.0% de falsos rellenos en notas clínicas fuera de distribución; 88 notas clínicas por segundo en una GPU (2.2× GLiNER2-large y 9.5× Gemma 4 31B servido con vLLM en la misma tarjeta).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo ocupa 9.3 GB en safetensors; con 4.6B parámetros almacenados, la inferencia en bfloat16 requiere del orden de 9-10 GB de VRAM más overhead de activaciones y KV cache, pero el autor no publica cifras de VRAM.
- Precisión recomendada: `dtype=torch.bfloat16` en CUDA y Apple Silicon (MPS); `dtype=torch.float32` en CPU.
- GPU recomendadas: el autor no especifica modelos concretos; menciona "una GPU" para la cifra de 88 notas por segundo y comparaciones con vLLM en la misma tarjeta.
- Cabe en GPU de consumo: no confirmado en la documentación; por tamaño de pesos (9.3 GB) sería ajustado en tarjetas de 12 GB y holgado en 16 GB o más, pero es una estimación no verificada.
- Opciones de despliegue: `transformers >= 5.0` con `trust_remote_code=True` y `AutoModel.from_pretrained`; el autor menciona vLLM solo como referencia de comparación para Gemma 4 31B, no como opción confirmada para este modelo. No se documentan GGUF, llama.cpp, Ollama ni TGI.
- Throughput: 88 notas clínicas por segundo en una GPU; latencia por documento no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedExtractorEuroFat | 4.6B almacenados / 1.9B activos | 8.192 tokens | 64.8 F1 NER zero-shot; 67.6 F1 europeo; 88 notas/s | CC-BY-NC-4.0 | Hugging Face |
| Gemma 4 31B (prompted) | 31B | No disponible | 64.0 F1 NER zero-shot; 9.5× más lento | No disponible en la información | Hugging Face |
| MedExtractor Liquid | No disponible | No disponible | 63.8 F1 NER zero-shot; 38.9 F1 europeo; 40.7 F1 polaco | No disponible en la información | No disponible en la información |
| GLiNER (familia) | No disponible | No disponible | Más de 11 puntos por debajo en NER biomédico zero-shot | No disponible en la información | No disponible en la información |
| GLiNER2-large | No disponible | No disponible | 2.2× más lento que MedExtractorEuroFat | No disponible en la información | No disponible en la información |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial. Cualquier despliegue en producto o servicio requiere negociación con el autor.
- No es un dispositivo médico: el autor lo advierte explícitamente y exige verificar cada salida antes de usarla en atención clínica.
- Entrenado y evaluado solo con datasets públicos y notas sintéticas, nunca con registros reales de pacientes; el comportamiento sobre datos clínicos reales no está validado.
- Ventana de contexto limitada a 8.192 tokens: los textos más largos se truncan, lo que puede perder información en informes extensos.
- Máximo de 32 campos por pasada; esquemas más amplios requieren varias pasadas.
- Rendimiento desigual por idioma: español con 55.9 F1 frente a alemán con 73.3 en los benchmarks europeos retenidos, una diferencia de más de 17 puntos.
- Riesgo de alucinación no cuantificado en la información disponible; el autor reporta 0.0% de falsos rellenos en notas fuera de distribución, pero no se detalla el protocolo de medición.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Requiere `transformers >= 5.0` con soporte de Gemma 4 y `trust_remote_code=True`, lo que implica ejecutar código del autor.
- No se documentan opciones de cuantización ni formatos GGUF, lo que limita el despliegue en entornos sin GPU o con VRAM reducida.
- El recuento de parámetros no está verificado según la información de Hugging Face; no deben inferirse tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/lion-ai/MedExtractorEuroFat
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Imagen de ejemplo (tema claro): https://huggingface.co/lion-ai/MedExtractorEuroFat/resolve/main/assets/example_light.png
- Imagen de ejemplo (tema oscuro): https://huggingface.co/lion-ai/MedExtractorEuroFat/resolve/main/assets/example_dark.png
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
