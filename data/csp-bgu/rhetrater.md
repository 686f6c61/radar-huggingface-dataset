# csp-bgu/RhetRater

## Resumen

RhetRater es un modelo de clasificación de texto desarrollado por el grupo csp-bgu (Computational Social and Political Science, Ben-Gurion University) que evalúa textos en inglés según el uso de 32 técnicas retóricas asociadas habitualmente a discursos manipuladores o polarizantes. Para cada técnica devuelve una distribución de probabilidad calibrada sobre una escala ordinal de 7 puntos (1 = ausente, 7 = uso extremadamente fuerte) junto con su valor esperado, además de cuatro indicadores de género textual (sátira/parodia, reporte de retórica ajena, letras/ficción y texto corrupto) que ayudan a interpretar las puntuaciones.

El modelo se construye sobre `answerdotai/ModernBERT-large`, un transformer encoder de aproximadamente 395 millones de parámetros, y se presenta como una herramienta de regresión ordinal aplicada a ciencias sociales computacionales, orientada a investigadores que necesitan medir de forma sistemática el tono retórico de corpus textuales. No es un modelo generativo: no produce texto, sino puntuaciones estructuradas por técnica.

Su relevancia actual radica en la creciente demanda de instrumentos cuantitativos y auditables para el análisis de desinformación, propaganda y discurso polarizante. La licencia `research-rail-m` restringe su uso a investigación, lo que condiciona su aplicabilidad comercial. El modelo tiene un volumen de descargas muy bajo (2 descargas en el momento de la consulta) y no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) |
| Parámetros totales | 395.015.396 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (los textos más largos se truncan) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | inglés (`en`) |
| Licencia | `research-rail-m` (research-rail-m, uso restringido a investigación) |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamaño del repositorio | 0,8 GB |
| Modelo base | answerdotai/ModernBERT-large |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, una arquitectura encoder de tipo transformer con atención bidireccional y sin componente generativo. Sobre esa base se añade una cabeza de clasificación que produce, para cada una de las 32 técnicas retóricas, una distribución sobre 7 niveles ordinales, más 4 salidas adicionales para los indicadores de género. La formulación como regresión ordinal (en lugar de clasificación binaria) permite capturar la intensidad del uso retórico y no solo su presencia.

El entrenamiento se orienta a puntuar el uso sincero y propio de una técnica por parte del autor: la parodia, el reporte de retórica ajena, la verificación de hechos, las letras de canciones y el ruido de transcripción no se contabilizan como uso. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos encoder de clasificación). Las definiciones de las técnicas están inspiradas en literatura académica sobre desinformación y persuasión (Douglas y Sutton, Cook et al., Roozenbeek y van der Linden, entre otros), y se almacenan en `config.json["definitions"]`.

## Capacidades

- Puntuación de 32 técnicas retóricas por texto, con distribución de probabilidad calibrada sobre escala de 7 puntos y valor esperado por técnica.
- Detección de indicadores de género textual: sátira/parodia, reporte de retórica ajena, letras/ficción y texto corrupto.
- Procesamiento por lotes de múltiples textos en una sola pasada (`predict()` devuelve un DataFrame con una fila por texto).
- Salida en formato tabular (pandas) y en arrays crudos (`predict_arrays()` devuelve `P` de forma (n, 32, 7) y `A` de forma (n, 4)).
- Interfaz en Python y en R vía `reticulate` (script `technique_rater.R` incluido en el repositorio).
- Capacidad monolingüe: solo inglés.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de corpus de desinformación: el modelo permite puntuar automáticamente miles de textos y cuantificar la presencia e intensidad de técnicas como conspiracionismo o scapegoating, facilitando estudios longitudinales sobre campañas de propaganda.
- Moderación de contenido asistida: integrado en un pipeline de revisión, puede priorizar textos con puntuaciones altas en `polarizing`, `evil_intent` o `emotional_language` para revisión humana, reduciendo el volumen de contenido a examinar.
- Investigación en ciencias sociales computacionales: permite construir variables dependientes ordinales (intensidad retórica) para modelos estadísticos sobre discurso político, con la ventaja de una escala calibrada y reproducible.
- Monitorización de medios y redes sociales: el análisis por pasajes con agregación (por ejemplo, máximo del valor esperado por técnica) permite evaluar documentos largos dividiéndolos en fragmentos de hasta 2.048 tokens.
- Auditoría de discurso corporativo o institucional: detección de técnicas como `fake_expertise`, `cherry_picking` o `impossible_expectations` en comunicados y declaraciones públicas.
- Docencia y alfabetización mediática: generación de ejemplos puntuados que ilustren el uso de técnicas retóricas concretas, con la posibilidad de filtrar por los indicadores de género para excluir sátira o citas.
- Verificación de hechos como señal auxiliar: el flag `reports_others` ayuda a distinguir entre el uso propio de una técnica y su mención al reportar retórica ajena, lo que mejora la precisión en contextos de fact-checking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~395 millones de parámetros, los pesos en precisión original (fp32) ocupan aproximadamente 1,6 GB; en fp16 alrededor de 0,8 GB. La VRAM adicional depende del tamaño de lote y de la longitud de secuencia (hasta 2.048 tokens).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo con comodidad; una RTX 3060, RTX 4060 o superior es suficiente. Para procesamiento por lotes a gran escala se recomiendan A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para volúmenes moderados, ya que el código selecciona GPU si está disponible y, en caso contrario, CPU.
- Opciones de despliegue: el repositorio proporciona un wrapper propio (`TechniqueRater`) sobre `transformers>=4.48`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no ser un modelo generativo estas herramientas no son directamente aplicables. El despliegue se realiza vía Python (torch + transformers) o R (reticulate).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhetRater (csp-bgu) | 395 M | 2.048 tokens | Clasificación ordinal de 32 técnicas retóricas | research-rail-m (solo investigación) | Hugging Face |
| ModernBERT-large (answerdotai) | ~395 M | 8.192 tokens | Encoder base, tareas generales de clasificación y retrieval | Apache 2.0 | Hugging Face |
| Modelos de detección de toxicidad (p. ej. basados en BERT/RoBERTa) | 100-400 M | 512-2.048 tokens | Clasificación binaria o multietiqueta de toxicidad | variable | Hugging Face |

La comparación con modelos de toxicidad es solo orientativa: RhetRater no detecta toxicidad sino técnicas retóricas con una escala ordinal de intensidad, lo que lo diferencia de los clasificadores binarios habituales. No se dispone de datos de rendimiento comparativo con estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia `research-rail-m`: el uso está restringido a investigación; no se autoriza el uso comercial sin consultar los términos del archivo `LICENSE.md`.
- Modelo monolingüe: solo procesa inglés; su uso con otros idiomas no está soportado.
- Contexto limitado a 2.048 tokens: los documentos más largos se truncan, y el análisis de textos extensos requiere segmentación y agregación manual, lo que puede introducir sesgos de agregación.
- Riesgo de falsos positivos y negativos: la distinción entre uso propio, cita, parodia o reporte depende de los flags de género, que son probabilísticos y pueden fallar en textos ambiguos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las puntuaciones son estimaciones probabilísticas y no deben interpretarse como juicios definitivos sobre la intención del autor.
- Sesgos de entrenamiento: al derivarse de literatura académica sobre desinformación, las definiciones de las técnicas pueden reflejar sesgos culturales o políticos del corpus y de las fuentes citadas.
- Volumen de adopción muy bajo (2 descargas, 0 likes): no hay evidencia de validación independiente ni de robustez en dominios distintos del corpus de entrenamiento.
- No apto para producción de alto riesgo sin validación previa: la ausencia de benchmarks publicados impide evaluar su fiabilidad en escenarios reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csp-bgu/RhetRater
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Licencia (archivo en el repositorio): https://huggingface.co/csp-bgu/RhetRater/blob/main/LICENSE.md
- Script R incluido en el repositorio: https://huggingface.co/csp-bgu/RhetRater/blob/main/technique_rater.R
