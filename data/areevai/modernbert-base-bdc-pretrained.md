# areevai/modernbert-base-bdc-pretrained

## Resumen

ModernBERT-base-bdc-pretrained es un encoder de 150 millones de parámetros derivado de answerdotai/ModernBERT-base mediante entrenamiento continuado con enmascaramiento de tokens (masked language modelling) sobre texto de crédito privado. Lo publica areevai (Sathish Kumar Palanisamy, MindGryd Software) como artefacto de ablación dentro del proyecto LenderBench, un benchmark de modelos de decisión especializados en crédito privado. El corpus de ajuste son 172.084 líneas (6,8 millones de tokens) extraídas de los schedules of investments que las business development companies (BDC) estadounidenses presentaron ante la SEC hasta finales de 2024.

El interés del modelo no reside en una mejora de rendimiento, sino en documentar un resultado negativo: el preentrenamiento adicional no aportó ninguna ganancia confirmada en las tareas posteriores de lender matching ni en la predicción de términos de préstamo. El autor lo publica precisamente para que ese resultado pueda verificarse, y señala que omitir este paso reduce el tiempo de reconstrucción del pipeline de 37 a unos 4 minutos.

Es, por tanto, una pieza de infraestructura para investigación reproducible en finanzas cuantitativas basadas en texto, no un modelo listo para producción. Mantiene la licencia Apache-2.0 del modelo base y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con atención linear y RoPE), cabeza de masked LM incluida |
| Parametros totales | 149.655.232 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de ModernBERT-base) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; cuantizacion GGUF no publicada) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es ModernBERT-base, un transformer encoder con atención linear y embeddings rotatorios posicionales, orientado a tareas de comprensión y clasificación de texto. Sobre esos pesos se aplicó entrenamiento continuado con objetivo masked language modelling durante tres épocas sobre un corpus de 172.084 líneas y 6,8 millones de tokens procedente de los schedules of investments de BDC estadounidenses presentados ante la SEC hasta el cierre de 2024. El corpus contiene dos tipos de línea: la línea de schedule tal como se presentó y un registro normalizado por prestamista, prestatario y tipo de préstamo con sus términos. No se incluyó nada de los periodos de validación (2025) ni de test (2026).

El coste computacional fue bajo: 33 minutos en una única GPU A10G con 9 GB de memoria. La pérdida de masked-token en held-out pasó de 3,44 a 0,53 tras las tres épocas, es decir, el modelo aprendió la redacción de los filings. Sin embargo, el efecto aguas abajo fue nulo en el modelo híbrido (−0,000 MRR, intervalo del 95 % de −0,003 a 0,003) y marginal y no significativo tras corrección por tests múltiples en el encoder plano (+0,009 MRR, intervalo de 0,001 a 0,016, p ajustada = 0,49). La conclusión del autor es que el lender matching depende de nombres, prestamistas existentes y recencia, no de la formulación lingüística.

## Capacidades

- Representaciones contextuales de texto financiero en inglés: genera embeddings de tokens y de secuencia utilizables como entrada de cabezas de tarea.
- Masked language modelling: predice tokens enmascarados (pipeline fill-mask), útil para evaluación intrínseca y para comprobar la adaptación al dominio.
- Clasificación y extracción de entidades mediante fine-tuning: al ser un encoder, sirve como base para NER, clasificación de líneas de schedule o extracción de términos de préstamo.
- Comprensión de vocabulario específico de crédito privado: ha visto la terminología de los schedules de inversión de BDC y los registros normalizados de préstamo.
- Sin tool calling, sin soporte de agentes, sin razonamiento multi-paso y sin generación de texto libre: no es un modelo generativo.
- Sin capacidades multimodales (visión o audio) ni modo de razonamiento extendido.
- Multilingüe: no, únicamente inglés.

## Casos de uso

- Investigación reproducible sobre adaptación de dominio: replicar el experimento de preentrenamiento continuado y verificar el resultado negativo publicado, usando el dataset LenderBench y el script de reconstrucción del autor.
- Extracción de entidades en filings de BDC: fine-tuning de una cabeza de clasificación de tokens sobre las representaciones del encoder para identificar prestamistas, prestatarios, tipos de préstamo e importes en líneas de schedule.
- Normalización de schedules de inversión: usar los embeddings de secuencia para agrupar y deduplicar registros de préstamo con formulaciones heterogéneas entre distintos emisores.
- Baseline en benchmarks de crédito privado: punto de partida de 150 M de parámetros contra el que medir modelos especializados como Tranche-Terms-0.15B o lenderbench-hybrid-pretrained.
- Filtrado y enrutado de documentos: clasificar líneas de filings como relevantes o irrelevantes antes de pasarlas a un modelo mayor, aprovechando el bajo coste de inferencia de un encoder de 150 M.
- Búsqueda semántica sobre corpus regulatorios: indexar los embeddings de las líneas de schedule para recuperación por similitud en herramientas internas de análisis de carteras.
- Estudio de ablación en pipelines propios: comparar el coste y el beneficio de un paso de preentrenamiento de dominio antes de invertir en uno, con una referencia medida en tiempo (33 minutos en A10G) y en efecto downstream.

## Benchmarks y rendimiento

| Metrica | Antes | Despues (3 epocas) |
|---|---|---|
| Held-out masked-token loss | 3,44 | 0,53 |
| Efecto en lender matching, modelo hibrido (MRR) | referencia | −0,000 (IC 95 %: −0,003 a 0,003) |
| Efecto en lender matching, encoder plano (MRR) | referencia | +0,009 (IC 95 %: 0,001 a 0,016; p ajustada = 0,49) |
| Tiempo de entrenamiento | no aplica | 33 minutos en una A10G (9 GB) |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. Los datos anteriores son las métricas internas del experimento de ablación reportadas por el autor.

## Requisitos de hardware

- VRAM para inferencia: el entrenamiento completo cupo en 9 GB en una A10G, por lo que la inferencia en fp32 de 150 M de parámetros requiere del orden de 1 GB de pesos más overhead de activaciones; en fp16 o bf16 baja a unos 300 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A10G, L4, T4, RTX 3060 en adelante.
- Cabe holgadamente en GPU de consumo, incluidas integradas de portátil recientes con suficiente memoria compartida.
- Opciones de despliegue: transformers (AutoModel y AutoModelForMaskedLM), y por compatibilidad de arquitectura ModernBERT, los runners habituales de encoders; no se publican pesos GGUF en el repo.
- Latencia y throughput: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, el autor reporta 33 minutos para tres épocas sobre 6,8 millones de tokens en una A10G, lo que sitúa el coste por token en un rango muy bajo para un encoder de este tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| areevai/modernbert-base-bdc-pretrained | 149,7 M | no disponible | Crédito privado (BDC, SEC) | Apache-2.0 | Hugging Face, 11 descargas |
| answerdotai/ModernBERT-base | 149,6 M (aprox.) | no disponible | General, inglés | Apache-2.0 | Hugging Face, ampliamente usado |
| areevai/tranche-terms-0.15b | ~150 M (derivado de este encoder) | no disponible | Términos de préstamo en crédito privado | no disponible en la informacion proporcionada | Hugging Face |
| areevai/lenderbench-hybrid-pretrained | no disponible | no disponible | Lender matching en crédito privado | no disponible en la informacion proporcionada | Hugging Face |

La comparación relevante es contra el modelo base: misma arquitectura y tamaño, distinto corpus de preentrenamiento, y sin ganancia confirmada en las tareas objetivo según el propio autor.

## Limitaciones y advertencias

- El preentrenamiento de dominio no produjo ninguna mejora confirmada en las tareas downstream evaluadas; el autor lo desaconseja explícitamente como paso del pipeline.
- Corpus restringido a filings de business development companies, que cubren solo una parte del crédito privado: recoge posiciones mantenidas, no a los prestamistas que rechazaron o perdieron una operación.
- Es un encoder sin cabeza de tarea: no produce predicciones por sí mismo más allá del fill-mask.
- Evaluado en dos trimestres completos de 2026 más 31 eventos de un tercero; el comportamiento de los prestamistas cambia, por lo que requiere reajuste con filings más recientes antes de usarse.
- Herramienta de apoyo a la preselección para personas, no un tomador de decisiones; nada de lo publicado constituye asesoramiento financiero.
- Solo inglés: cualquier texto en otro idioma queda fuera de su distribución de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero un fine-tuning descuidado sobre estas representaciones puede producir extracciones erróneas de términos o importes con alta confianza aparente.
- Sesgos: hereda los del modelo base y los del corpus de BDC estadounidenses, con la composición sectorial y temporal particular de esas carteras.
- Licencia Apache-2.0 en los pesos, compatible con uso comercial; los datos de entrenamiento derivan de filings públicos de la SEC a través de LenderBench, cuya licencia de uso conviene verificar por separado.
- Sin métricas publicadas de benchmarks estándar, lo que dificulta situarlo frente a encoders de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/areevai/modernbert-base-bdc-pretrained
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset LenderBench: https://huggingface.co/datasets/areevai/lenderbench
- Modelo Tranche-Terms-0.15B: https://huggingface.co/areevai/tranche-terms-0.15b
- Modelo de ablación lenderbench-hybrid-pretrained: https://huggingface.co/areevai/lenderbench-hybrid-pretrained
- Paper (Zenodo, DOI 10.5281/zenodo.24774264): https://doi.org/10.5281/zenodo.24774264
