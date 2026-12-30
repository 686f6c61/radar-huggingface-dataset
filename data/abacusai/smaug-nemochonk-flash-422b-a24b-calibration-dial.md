# abacusai/Smaug-NemoChonk-Flash-422B-A24B-calibration-dial

## Resumen

Smaug-NemoChonk-Flash-422B-A24B-calibration-dial es un artefacto de calibración publicado por Abacus.AI que se aplica sobre el modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview (422.000 millones de parámetros totales, 24.000 millones activos, presumiblemente una arquitectura MoE por la nomenclatura A24B). No es un modelo nuevo ni un fine-tune: es un fichero de 1,4 MB de niveles de activación para las unidades MLP (denominado DIAL, Dynamic Inference-Time Activation Levels) que modifica el comportamiento del modelo en tiempo de inferencia sin reentrenar pesos, sin adaptadores y sin system prompt.

El problema que aborda es la tasa de alucinación en preguntas factuales difíciles. Según la model card, aplicado con fuerza 0,75 sobre el banco AA-Omniscience (300 preguntas públicas, grader oficial, esfuerzo de razonamiento máximo), reduce la tasa de alucinación del 49,2% al 7,7% y el porcentaje de respuestas incorrectas del 30,8% al 5,7%, a costa de aumentar las preguntas no intentadas del 31,2% al 67,3%.

Es relevante porque propone una vía de alineación ligera y reversible (el script guarda una copia de los bytes originales y con fuerza 0 se restaura el modelo exacto) que mantiene intacto el rendimiento en razonamiento matemático (GSM8K pasa de 198 a 199 de 200). El repo contiene únicamente el DIAL, con tamaño de 0,0 GB informado por Hugging Face y 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview; nomenclatura A24B compatible con MoE) |
| Parametros totales | 422B (modelo base) |
| Parametros activos | 24B (modelo base, segun nomenclatura A24B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica un flujo de conversión a GGUF mediante llama.cpp tras aplicar el DIAL al checkpoint BF16) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (incluye seccion 2 sobre ofrecer el modelo como servicio) |
| Formato de pesos | El repo solo contiene el DIAL en `dial/tune_gain.pt` (PyTorch, 1,4 MB, sha256 `9badf026b109…349ef4`, cargable con `torch.load(..., weights_only=True)`). El modelo base se distribuye en BF16 (258 GB). |
| Revision del modelo base | `5941d164b2d55751022d52304750b9878eafac29` |
| Tamaño del repositorio | 0,0 GB reportados por Hugging Face |
| Fecha de creacion / actualizacion | 2026-12-29 / 2026-12-30 |

## Arquitectura y entrenamiento

El DIAL no entrena pesos: actúa sobre las unidades MLP del modelo base mediante niveles de activación ajustados. El script `apply_dial.py` reescribe 40 tensores BF16 in situ, a la precisión BF16 original del modelo, verificando cada escritura, y guarda los bytes originales en `dial_backup` (aproximadamente 1 GB) para permitir la restauración exacta con fuerza 0. La fuerza recomendada y medida es 0,75; la model card indica explícitamente que no se soportan fuerzas superiores.

La página del modelo no proporciona detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) ni innovaciones de arquitectura más allá de la nomenclatura A24B. Tampoco detalla cómo se obtuvieron los niveles de activación del DIAL. No hay información sobre datos de entrenamiento, ni sobre si el DIAL se calibró con procedimientos de optimización, búsqueda o etiquetado.

## Capacidades

- Generación de texto y razonamiento con el mismo comportamiento que el modelo base, ya que la arquitectura, el tokenizador, la plantilla de chat y los parámetros de muestreo no cambian.
- Abstención calibrada ante preguntas factuales difíciles: la model card reporta que las preguntas no intentadas suben del 31,2% al 67,3% precisamente porque el modelo decline cuando no está seguro.
- Razonamiento matemático sin degradación hallada: GSM8K 198 → 199 de 200 en el modelo con DIAL.
- No se ha medido el efecto sobre uso de herramientas (tool calling), agentes, razonamiento multi-paso de varios turnos, código ni capacidades multilingües; no disponibles.
- No hay capacidades de visión ni audio documentadas.
- No tiene modo de pensamiento propio con etiquetas think documentadas en la información disponible.

## Casos de uso

- Sistemas de preguntas y respuestas factuales con rechazo explícito: el DIAL reduce la tasa de alucinación del 49,2% al 7,7% en AA-Omniscience, de modo que se puede configurar el asistente para responder solo cuando el modelo se considere seguro y declinar en caso contrario, cosa que hace en el 67,3% de las preguntas difíciles.
- Atención al cliente sobre base de conocimiento: el modelo puede declinar en lugar de inventar datos de producto o normativa; interesa especialmente en consultas reguladas (finanzas, salud, seguros) donde una respuesta equivocada es más costosa que una derivación a un humano.
- Triaje documental y verificación de datos: en pipelines de extracción donde el modelo debe abstenerse si la respuesta no aparece en el contexto, la calibración actúa como capa de control adicional sin reentrenar el modelo.
- Despliegue con LLM-as-judge y cascadas de abstencion: al ser un simple aumento de la tasa de no-respuesta en preguntas difíciles, el DIAL permite construir cascadas donde el modelo no responde y otro sistema (o un humano) revisa.
- Evaluación interna de modelos en producción: el fichero de 1,4 MB se aplica con fuerza reversible (libro de copia en dial_backup), por lo que permite comparar comportamiento con DIAL y sin DIAL en A/B sin reinstalar pesos.
- Conformidad y auditoría: en entornos donde se debe mostrar que el modelo no inventa, la model card aporta intervalos de confianza del 95% (cambio de índice +14,3 [+8,0, +20,7]; cambio de tasa de alucinación −41,5 [−47,4, −35,4]) y detalla que los resultados son su propia medición y no una entrada oficial del leaderboard.
- Razón de uso limitada: la propia model card indica que en preguntas fáciles, donde el modelo base ya acierta mucho más de lo que falla, la ganancia es menor (+1,5 [−1,8, +4,8] en 600 preguntas propias).

## Benchmarks y rendimiento

Resultados publicados por Abacus.AI en AA-Omniscience (300 preguntas públicas, grader oficial, esfuerzo de razonamiento máximo, dos semillas por brazo). No son una entrada oficial del leaderboard.

| Metrica | Modelo base | Con DIAL (fuerza 0,75) | Cambio |
|---|---:|---:|---:|
| Indice de omnisciencia | 6,5 | 20,8 | +14,3 |
| Tasa de alucinacion | 49,2% | 7,7% | −41,5 puntos |
| Respuestas incorrectas | 30,8% | 5,7% | −25,2 puntos |
| GSM8K (200 problemas) | 198 | 199 | +1 |

Otros datos de la model card: las preguntas no intentadas suben de un 31,2% a un 67,3% y las correctas bajan del 37,3% al 26,5%. En 600 preguntas propias consideradas fáciles, el índice mejora +1,5 con intervalo de confianza del 95% [−1,8, +4,8]. No se midieron otros benchmarks, ni esfuerzos de razonamiento menores, ni el uso de herramientas.

## Requisitos de hardware

- El modelo base es de 422B parámetros totales y 258 GB en BF16. El DIAL añade 40 tensores reescritos en BF16 y una copia de seguridad de aproximadamente 1 GB; no modifica la huella de inferencia.
- Inferencia del modelo base: no disponible (no se indica configuración de VRAM ni número de GPU probado). Con 422B en BF16 haría falta un clúster multi-GPU; la model card no indica cuál.
- No hay datos de cuantización, latencia ni throughput.
- No es viable con una GPU de consumo para el modelo base completo; la propia model card solo indica que el DIAL se puede aplicar primero al BF16 y luego convertir a GGUF con los mismos pasos de llama.cpp que el base.
- Opciones de despliegue: el modelo base se sirve "exactamente igual que el modelo base" (la model card no especifica vLLM, SGLang, TGI ni Ollama); se menciona explícitamente el camino a GGUF vía llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en AA-Omniscience | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Base mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B activos (según nomenclatura) | no disponible | Indice 6,5; alucinacion 49,2% | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Con DIAL de Abacus.AI (fuerza 0,75) | Igual que el base | no disponible | Indice 20,8; alucinacion 7,7% | Mistral 5 Ecosystem Open-Weight (derivado) | Hugging Face (solo fichero DIAL) |
| Otros modelos del top 10 del leaderboard | no disponible | no disponible | La model card cita una alucinación mínima del 8,5% en el top 10 general | no disponible | no disponible |

La model card indica que el índice 20,8 sitúa a esta variante en tercer lugar entre modelos open-weight de la escala de ese leaderboard, donde el modelo sin modificar ocupa el sexto lugar con 8,2. No se identifican nombres concretos de los modelos comparados en la información disponible.

## Limitaciones y advertencias

- Los resultados son una medición propia de Abacus.AI, no una entrada oficial del leaderboard, y las comparaciones con el leaderboard usan cifras a 23 de diciembre de 2026.
- La calibración se consigue haciendo que el modelo decline más: las preguntas no intentadas pasan del 31,2% al 67,3% y las correctas bajan del 37,3% al 26,5%. Un sistema construido sobre este DIAL responderá enormemente menos a preguntas difíciles; debe valorarse si esa abstención encaja con el caso de uso.
- La ganancia es mucho menor en preguntas fáciles (+1,5 con intervalo que incluye cero, [−1,8, +4,8]).
- Solo se midió a fuerza 0,75; la model card declara explícitamente que fuerzas superiores no están soportadas.
- No se han medido otros benchmarks, esfuerzos de razonamiento menores ni uso de herramientas.
- El script de aplicación se verificó sobre un checkpoint sintético con el layout de tensores del modelo base, no en una ejecución documentada sobre los 258 GB reales en la información disponible.
- Riesgo de alucinación residual del 7,7%: la calibración reduce pero no elimina el problema.
- Sesgos: no disponibles.
- Idiomas y cobertura lingüística: no disponibles.
- Licencia: el modelo con el DIAL aplicado es un derivado del modelo base y sigue bajo Mistral 5 Ecosystem Open-Weight License, incluida su sección 2 sobre ofrecer el modelo como servicio; revisar esa sección antes de un despliegue comercial o como API.
- Restricción de integridad: no se recomienda modificar el DIAL manualmente; el repositorio solo contiene el fichero de niveles, no los pesos del modelo.
- Se recomienda guardar y verificar el hash sha256 `9badf026b109…349ef4` y la copia en dial_backup para poder revertir exactamente.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/Smaug-NemoChonk-Flash-422B-A24B-calibration-dial
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview (revisión `5941d164b2d55751022d52304750b9878eafac29`)
- Abacus.AI: https://abacus.ai
- Licencia: LICENSE.md dentro del repositorio de Hugging Face
- Fichero DIAL: `dial/tune_gain.pt` del repositorio (sha256 `9badf026b109…349ef4`)
- Script de aplicación: `apply_dial.py` del repositorio
- No se han encontrado papers, blogs o demos adicionales en la información proporcionada.
