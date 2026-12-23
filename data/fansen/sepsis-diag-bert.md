# fansen/Sepsis-Diag-BERT

## Resumen

Sepsis-Diag-BERT es un modelo de clasificación binaria basado en un encoder transformer de 6 capas que estima la mortalidad intrahospitalaria en pacientes con sepsis a partir de la secuencia de códigos diagnósticos ICD. Lo desarrolla el usuario fansen y se publica bajo licencia MIT en Hugging Face, con pesos en formato PyTorch (`.pth`) y un tokenizador WordPiece propio de 4.805 tokens construido sobre terminología ICD-10.

El modelo resuelve un problema concreto de fenotipado clínico: predecir si un paciente con sepsis fallecerá durante la hospitalización usando únicamente la secuencia de diagnósticos administrativos, sin variables fisiológicas ni datos temporales. Su relevancia radica en que demuestra que la secuencia de códigos ICD contiene señal pronóstica suficiente (AUROC 0,74-0,81 en cohortes internas) y que sus embeddings `[CLS]` separan fenotipos clínicamente interpretables mediante K-means.

La arquitectura es deliberadamente compacta (dimensión de transformer 64, FFN 2.048, 8 cabezas) y prescinde de embeddings posicionales, ya que el orden de los diagnósticos es administrativo y no temporal; el autor verifica invarianza a permutaciones. Está entrenado sobre MIMIC-IV bajo acuerdo de uso de PhysioNet y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like), 6 capas, 8 cabezas, dim 64, FFN 2048, sin embeddings posicionales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 45 tokens (truncado de la secuencia de títulos ICD) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en fp32; no se publican versiones cuantizadas) |
| Idiomas soportados | ingles (terminología ICD-10 en inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (claves `model_state_dict`, `optimizer_state_dict`, `epoch`) y tokenizador WordPiece en JSON |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de una sola rama con 6 capas, 8 cabezas de atención y dimensión de modelo 64, con una FFN de 2.048. La cabeza de clasificación proyecta 64 → 256 → 2 clases (sobrevive / fallece). No emplea embeddings posicionales: el autor argumenta que el orden de los diagnósticos ICD es administrativo y no temporal, y verifica invarianza a permutaciones (el AUROC no cambia al barajar la entrada). La entrada es `"[CLS] " + " ".join(títulos largos ICD en minúsculas)`, truncada a 45 tokens.

El entrenamiento se realizó sobre MIMIC-IV (bajo DUA de PhysioNet) con AdamW, weight decay 0,01 y batch 64. La pérdida es entropía cruzada con pesos de clase [1,0, 2,0] para compensar el desbalance entre supervivientes y fallecidos. El autor señala una discrepancia entre la configuración publicada (lr 1e-6) y la reportada en el paper (5e-5). El tokenizador es un WordPiece de 4.805 tokens: 5 especiales y 4.800 términos ICD-10. No se especifica el número total de tokens de entrenamiento ni si hubo fases de ajuste adicionales.

## Capacidades

- Clasificación binaria de mortalidad intrahospitalaria en sepsis a partir de secuencias de diagnósticos ICD.
- Fenotipado latente: los embeddings `[CLS]` permiten agrupar pacientes con K-means (k=5) en fenotipos interpretables, como "goals-of-care" (72 % de mortalidad) y "colapso fisiológico" (64 % de mortalidad).
- Invarianza a permutaciones del orden de entrada, adecuada para secuencias administrativas sin orden temporal.
- Procesamiento de terminología ICD-10 en inglés mediante tokenizador WordPiece específico del dominio.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento extendido.
- No es un modelo generativo: no produce texto libre, solo logits sobre dos clases.

## Casos de uso

- Triaje de riesgo en admisión: dado el conjunto de diagnósticos ICD de un paciente con sepsis al ingreso, el modelo devuelve una probabilidad de mortalidad que puede priorizar revisiones clínicas o asignación de recursos en unidades de cuidados intensivos.
- Investigación en fenotipado clínico: usar los embeddings `[CLS]` con K-means para descubrir subgrupos de pacientes con perfiles de mortalidad diferenciados, útil en estudios observacionales sobre MIMIC-IV.
- Auditoría de calidad asistencial: aplicar el modelo de forma retrospectiva sobre cohortes codificadas para detectar patrones de riesgo no capturados por scores clínicos tradicionales.
- Selección de cohortes para ensayos: filtrar pacientes con sepsis de alto riesgo según la probabilidad predicha, reduciendo el tamaño muestral necesario en estudios prospectivos.
- Validación de pipelines de NLP clínico: servir como línea base reproducible (con el repositorio del autor) para comparar modelos de codificación de diagnósticos en tareas de pronóstico.
- Análisis de sesgo en codificación administrativa: comparar la predicción del modelo entre especialidades o cohortes para identificar disparidades en la codificación ICD que afecten al pronóstico estimado.
- Integración en cuadros de mando hospitalarios: alimentar indicadores agregados de riesgo de mortalidad por servicio a partir de datos administrativos ya disponibles, sin requerir variables fisiológicas en tiempo real.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| AUROC interno | 0,74-0,81 | Cohortes de test y por especialidad (datos del paper) |
| Mortalidad fenotipo "goals-of-care" | 72 % | K-means k=5 sobre embeddings `[CLS]` |
| Mortalidad fenotipo "colapso fisiológico" | 64 % | K-means k=5 sobre embeddings `[CLS]` |
| Invarianza a permutaciones | AUROC sin cambios | Entrada barajada |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32, dado el tamaño reducido del encoder (6 capas, dim 64, FFN 2048) y el vocabulario de 4.805 tokens; el dato exacto de parámetros no está disponible.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es sobrada; también funciona en CPU sin penalización apreciable.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de VRAM, y en CPU.
- Opciones de despliegue: inferencia directa con PyTorch (`torch.load` + `BertClassifier` del repositorio del autor). No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo ni usa formatos GGUF/safetensors estándar.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia de milisegundos por muestra en CPU y sub-milisegundo en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sepsis-Diag-BERT | no disponible (encoder dim 64, 6 capas) | 45 tokens | Clasificación mortalidad sepsis por ICD | MIT | Hugging Face (repo fansen) |
| ClinicalBERT (EmilyALS) | ~110 M (BERT-base) | 512 tokens | NLP clínico general | no disponible | Hugging Face |
| Bio_ClinicalBERT | ~110 M (BERT-base) | 512 tokens | NLP clínico general | no disponible | Hugging Face |
| Modelos de sepsis con variables fisiológicas (p. ej. basados en MIMIC) | variable | variable | Predicción de sepsis | variable | literatura |

La comparativa directa no está disponible en la información proporcionada: no hay benchmarks comunes publicados entre Sepsis-Diag-BERT y los modelos citados. La diferencia principal es que Sepsis-Diag-BERT es un clasificador específico de mortalidad por sepsis sobre códigos ICD, mientras que ClinicalBERT y Bio_ClinicalBERT son encoders generales de texto clínico.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado únicamente con MIMIC-IV (un centro hospitalario concreto), por lo que la generalización a otras instituciones no está validada; el propio autor reporta variación de AUROC entre cohortes y especialidades (0,74-0,81).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de calibración deficiente en las probabilidades predichas; no se publican curvas de calibración.
- Limitaciones de contexto e idioma: contexto de 45 tokens y solo inglés; no procesa texto libre ni notas clínicas, solo títulos ICD-10.
- Restricciones de licencia: el código y los pesos son MIT, pero el entrenamiento usó MIMIC-IV bajo DUA de PhysioNet; los datos de pacientes no se distribuyen y su uso derivado puede estar sujeto a las condiciones de PhysioNet.
- Caveat de reproducibilidad: el autor señala una discrepancia entre el learning rate publicado (1e-6) y el del paper (5e-5), lo que puede afectar a la reproducción exacta de resultados.
- No es un dispositivo médico ni está validado clínicamente; no debe usarse para decisiones asistenciales sin supervisión y validación externa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/fansen/Sepsis-Diag-BERT
- Repositorio del autor: https://github.com/liufan-creat/sepsis-diagnosis
- MIMIC-IV (PhysioNet): https://physionet.org/content/mimiciv/
- Paper: no disponible en la información proporcionada
