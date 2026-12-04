# husnainbinmunawar/docfusion-cross-modal-residual-experimental

## Resumen

DocFusion cross-modal residual relation experimental es un checkpoint de investigación publicado por el usuario independiente husnainbinmunawar dentro de su línea de trabajo DocFusion, orientada al análisis de layout documental. No se trata de un modelo de lenguaje generativo, sino de una rama de clasificación de relaciones sobre un encoder multimodal congelado: el autor mantiene fijos el encoder principal, la cabeza de entidades, la cabeza de orden de lectura y la cabeza de relaciones, y entrena únicamente una rama residual pairwise que combina tres grupos de características derivadas (geometría, estadísticas de celdas OCR/PDF y estadísticas de recortes de imagen).

El objetivo declarado es mejorar la precisión de la cabeza de relaciones sin degradar el resto de tareas del sistema, mediante proyecciones por modalidad e interacciones de pares del tipo izquierda/derecha/diferencia absoluta/producto, con una puerta de confianza fija sobre los logits de relación congelados. La evidencia reportada es un salto en precisión de relaciones de 0,961027 a 0,968113 sobre un conjunto de validación de 18 documentos disjuntos del entrenamiento (62 documentos), mientras que las métricas de entidades y orden de lectura permanecen idénticas.

Es relevante ahora por su enfoque metodológico: separa explícitamente la evidencia de mejora (verificación en proceso fresco, huella de dataset y SHA-256 del checkpoint) del artefacto en sí, y publica el experimento como candidato reproducible. El tamaño real del repositorio es mínimo (0,0 GB) y el recuento de parámetros reportado en safetensors es de 76.820, coherente con una rama residual pequeña sobre un backbone congelado, no con un modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | docfusion_cross_modal_residual_relation (encoder multimodal congelado + rama residual pairwise cross-modal) |
| Parámetros totales | 76.820 (según safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CDLA-Permissive-1.0 |
| Formato de pesos | safetensors y PyTorch checkpoint (.pt) |

## Arquitectura y entrenamiento

La arquitectura es un sistema multimodal de análisis de layout documental con un encoder principal congelado y varias cabezas especializadas (entidades, orden de lectura y relaciones). Sobre esa base congelada se entrena una rama residual de relación pairwise que opera sobre tres grupos de características derivadas: geometría de las cajas, estadísticas de celdas OCR/PDF y estadísticas de recortes de imagen. La rama aplica proyecciones por modalidad e interacciones de pares (izquierda, derecha, diferencia absoluta y producto) antes de combinarse con los logits de relación congelados mediante una puerta de confianza fija.

El entrenamiento se realizó sobre datos derivados de DocLayNet (no se redistribuyen imágenes, PDFs ni texto OCR), con 62 documentos de entrenamiento y 18 de validación, con separación estricta por documento (document-disjoint). El autor reporta verificación independiente en proceso fresco con resultado PASS y reproducción de todas las puertas estrictas. No se especifican en la información disponible el número de tokens, la composición detallada del dataset ni si hubo RLHF/DPO, algo esperable dado que no es un modelo generativo.

## Capacidades

- Clasificación de relaciones entre elementos de layout documental (pares de regiones) sobre características numéricas derivadas.
- Análisis de layout documental: el sistema base incluye cabeza de entidades, cabeza de orden de lectura y cabeza de relaciones.
- Fusión cross-modal de geometría, estadísticas OCR/PDF e imagen mediante interacciones pairwise.
- No es un motor OCR, ni un enlazador semántico de entidades, ni un parser de PDF de producción (según el propio autor).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Investigación en análisis de layout documental: sirve como punto de partida reproducible para estudiar si una rama residual pairwise mejora la cabeza de relaciones de un encoder congelado, con protocolo de validación document-disjoint documentado.
- Evaluación de técnicas de fusión cross-modal: permite comparar proyecciones por modalidad e interacciones de pares (izquierda/derecha/diferencia/producto) frente a alternativas de fusión en tareas de relación entre regiones.
- Reproducción de experimentos: el repositorio incluye config.json, evaluation.json, verification.json y record.json, lo que facilita auditar el protocolo, las métricas held-out y la decisión de puerta.
- Estudio de congelación de backbone: útil para medir cuánto se puede mejorar una cabeza concreta sin reentrenar el encoder ni degradar entidades u orden de lectura.
- Base para prototipos de post-procesado documental: la rama de relaciones puede integrarse en un pipeline propio que ya disponga del flagship DocFusion y su implementación Python.
- Docencia y auditoría metodológica: el par de ficheros evaluation.json y verification.json ejemplifica cómo separar métricas de entrenamiento de reproducción en proceso fresco y auditoría de splits.

## Benchmarks y rendimiento

Métricas held-out reportadas por el autor (18 documentos de validación, document-disjoint):

| Métrica | Antes | Después |
|---|---|---|
| Entity accuracy | 0,838298 | 0,838298 |
| Entity macro-F1 | 0,474231 | 0,474231 |
| Reading-order Kendall tau | 0,639207 | 0,639207 |
| Relation accuracy | 0,961027 | 0,968113 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, algo coherente con la naturaleza no generativa del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 76.820 parámetros en la rama residual y un backbone congelado de tamaño no especificado, el requisito dominante será el del flagship DocFusion, no el de esta rama.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del flagship congelado, cuyo tamaño no se detalla.
- Opciones de despliegue: requiere la implementación Python del modelo DocFusion; el autor indica explícitamente que este checkpoint no se presenta como despliegue en navegador (no hay Space asociado a este checkpoint).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (ramas residuales de relación sobre encoders de layout documental) ni métricas de referencia de terceros sobre el mismo conjunto de validación.

## Limitaciones y advertencias

- El propio autor indica que no es un motor OCR, ni un enlazador semántico de entidades, ni un parser de PDF de producción.
- No redistribuye imágenes, PDFs ni texto OCR originales; solo evidencia sobre características numéricas derivadas de DocLayNet.
- El checkpoint requiere la implementación Python del modelo y no está pensado para despliegue en navegador.
- La validación se limita a 18 documentos; el tamaño muestral es reducido y las métricas pueden tener alta varianza.
- La mejora reportada se concentra en relación (0,961027 a 0,968113); entidades y orden de lectura no cambian, por lo que el valor añadido es acotado.
- Entity macro-F1 de 0,474231 sugiere un rendimiento desequilibrado entre clases de entidad en el sistema base.
- Licencia CDLA-Permissive-1.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones de los datos derivados de DocLayNet.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas de relación en documentos fuera de la distribución de DocLayNet.
- Sesgos conocidos: no documentados en la información disponible; al derivar de DocLayNet, hereda los sesgos de composición de ese corpus.
- Sin descargas ni likes relevantes (9 descargas, 0 likes) y sin pipeline declarado: no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/docfusion-cross-modal-residual-experimental
- Research Lab del autor (historial del proyecto DocFusion): https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab#project-04-docfusion
