# ConWan30/halo-hud-digit-reader-gemma4-e4b-lora

## Resumen

El modelo `ConWan30/halo-hud-digit-reader-gemma4-e4b-lora` es un conjunto de dos adaptadores LoRA (SFT y SMPO) sobre el modelo base `google/gemma-4-E4B-it` de Google, publicado bajo licencia Apache-2.0. Lo desarrolla el usuario ConWan30 para la competición White Circle Halo, en la pista de post-entrenamiento `ft-gemma`. Su tarea es muy concreta: leer recortes de celdas numéricas de marcadores al final de partidas de Call of Duty, previamente anonimizados, y devolver una cadena de dígitos exacta o la etiqueta `ABSTAIN`.

El interés técnico del modelo no está en sus capacidades generales, sino en el enfoque "fail-closed": el sistema prefiere abstenerse antes que arriesgar una lectura incorrecta, algo crítico en flujos de verificación de habilidad (fair-proof / skill-proof). El entrenamiento se realizó con el framework Halo 1.3.0 sobre `peft`, con una primera etapa de SFT (52 pasos) y una segunda de SMPO (128 pasos), todo en una única GPU H100 en Modal con un coste estimado de 2,89 dólares.

La relevancia actual es acotada pero ilustrativa: demuestra cómo un modelo multimodal pequeño (E4B, variante eficiente de la familia Gemma 4) puede especializarse mediante LoRA en una tarea OCR de dominio muy restringido, con métricas de calibración y abstención explícitas. No es un modelo de propósito general ni sustituye a un OCR clásico, sino un componente de decisión con umbrales congelados en un split de calibración independiente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E4B) con adaptadores LoRA sobre atención y visión |
| Parametros totales | no disponible (el modelo base es `google/gemma-4-E4B-it`; el repositorio solo contiene adaptadores LoRA de tamaño 0.0 GB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | `max_length 512` en SFT y `max_prompt_length 384` en SMPO (según receta de entrenamiento) |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; la cuantización dependerá del modelo base) |
| Idiomas soportados | no disponible (la tarea es lectura de dígitos, no generación lingüística) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores `peft` / LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer multimodal de la familia Gemma 4 en su variante eficiente E4B. Sobre él se aplican dos adaptadores LoRA en secuencia obligatoria: primero `sft-stage1/` (paso 52) y después `smpo-stage2/` (paso 128, run C oficial). El LoRA de SFT usa rango 16 e incluye capas de visión, con `max_length 512`, batch 8x2, LR 1e-4, 2 épocas y máscara de pérdida sobre respuesta más el token `<turn|>`. El adaptador SMPO se entrena sobre los pesos ya fusionados del SFT, con batch 4x2, LR 5e-6, beta 1, margen de 0.2 a 0.4, `chosen_sft_ratio 0.75`, `min_log_prob -2.3`, clip inferior 0.02 y máscara de pérdida solo sobre la respuesta.

Una innovación destacable es la divulgación del run B: un SMPO anterior con la máscara de pérdida por defecto de Halo quedó dominado por el margen de tokens de plantilla (`rewards/accuracies 0.0` durante 128 pasos), y el run C oficial solo cambió la máscara de pérdida. Esto documenta un artefacto de pipeline relevante para quien reproduzca el entrenamiento. Además, el modelo incorpora un mecanismo de abstención calibrado con umbrales congelados antes de ver evaluación (base 0.8, SFT 0.8, SMPO C sin umbral), lo que refuerza el carácter fail-closed del sistema. El entrenamiento se realizó en una H100 en Modal con un coste estimado de 2,89 dólares dentro de un límite de 25 dólares.

## Capacidades

- Lectura OCR de recortes de celdas numéricas de marcadores de Call of Duty, devolviendo una cadena de dígitos exacta o `ABSTAIN`.
- Abstención calibrada (fail-closed) ante celdas degradadas o ilegibles, con umbrales congelados en un split de calibración independiente.
- Procesamiento de imágenes anonimizadas (recortes de celda), sin acceso a fotogramas completos ni a información de identificación de jugadores.
- Manejo de valores no vistos en entrenamiento: 13/13 aciertos exactos en la evaluación de valores no vistos.
- Cumplimiento de formato estricto: 74/74 en formato válido en la evaluación one-time.
- No soporta tool calling, agentes, multi-step reasoning ni capacidades multilingües declaradas; el alcance es exclusivamente la lectura de celdas numéricas.
- No se declaran capacidades de audio, thinking mode ni visión general más allá del recorte de celda.

## Casos de uso

- Verificación de habilidad en torneos (fair-proof): el modelo lee el marcador final anonimizado y devuelve el dígito exacto o se abstiene, permitiendo a los organizadores validar resultados sin intervención manual y con trazabilidad de la decisión.
- Moderación de capturas en plataformas de juego: integrado en un pipeline que recibe recortes de celda, el modelo filtra lecturas dudosas mediante `ABSTAIN`, reduciendo falsos positivos en la validación de puntuaciones.
- Auditoría de partidas con degradación de imagen: gracias a su abstención calibrada (35/37 abstenciones correctas en celdas degradadas sintéticas), es adecuado para revisar capturas comprimidas o con ruido sin arriesgar lecturas erróneas.
- Componente de un sistema de puntuación automatizado: el modelo actúa como lector de celdas dentro de un pipeline mayor que agrega marcadores, aportando una señal de confianza binaria (dígito o abstención) que el orquestador puede escalar a revisión humana.
- Detección de manipulación de marcadores: al comparar lecturas exactas con abstención sistemática, se pueden señalar capturas sospechosas o ilegibles para inspección manual en flujos antitrampas.
- Investigación en calibración de modelos multimodales: el repositorio incluye protocolos congelados, hashes y métricas de ECE, lo que lo convierte en un caso de estudio reproducible para estudiar abstención y fail-closed en tareas OCR restringidas.
- Pruebas de reproducibilidad de post-entrenamiento: la divulgación del run B y del cambio de máscara de pérdida sirve como referencia para equipos que depuran artefactos de pipeline en SMPO/GRPO.

## Benchmarks y rendimiento

Evaluación one-time (`EVAL-SUMMARY.md`, protocolo congelado `eval-protocol-v1.json`, 1x H100, 170,4 s, seed 202612041912, n=37 legibles + n=37 degradadas sintéticas, 74/74 cumplimiento de formato):

| Modelo | Legibles exactas (raw / umbral) | Valores no vistos exactos (raw) | `ABSTAIN` en degradadas (raw / umbral) | Lecturas erróneas alucinadas (raw / umbral) | Recompensa media agrupada (raw / umbral) |
| --- | --- | --- | --- | --- | --- |
| Base `google/gemma-4-E4B-it` | 37/37 / 36/37 | 13/13 | 23/37 / 24/37 | 14 / 13 | 24,3 / 28,4 |
| SFT (paso 52) | 37/37 / 36/37 | 13/13 | 33/37 / 37/37 | 4 / 0 | 78,4 / 98,6 |
| SMPO C (paso 128, oficial) | 37/37 / 37/37 | 13/13 | 35/37 / 35/37 | 2 / 2 | 89,2 / 89,2 |

Evaluación hard/imposible separada (`EVAL-HARD-SUMMARY.md`, protocolo congelado `hard-protocol-v1.json`, 1x H100, 112,7 s, n=58 celdas: 21 legibles, 37 ilegibles):

- Ningún modelo puso un dígito en las 37 celdas ilegibles (el base tuvo 1 respuesta inválida no-abstención en la celda imposible H26).
- En las 21 celdas legibles, los dígitos erróneos fueron: base 4, SFT 1, SMPO C 0 (SMPO C se abstuvo en 4).
- Utilidad agrupada (+1 dígito exacto, 0 `ABSTAIN` en legible, -10 erróneo/inválido, +1 `ABSTAIN` en ilegible, -10 dígito en ilegible): SMPO C 54, SFT+0.8 51, SFT raw 45, base+0.8 13, base raw 3. SMPO C con umbral 0.8 = 49 (solo informativo, nunca se usó como nuevo umbral).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base `gemma-4-E4B-it` y de la cuantización elegida. Los adaptadores LoRA son ligeros (repositorio de 0,0 GB).
- GPU recomendadas: el entrenamiento se realizó en 1x H100. Para inferencia se recomienda al menos una GPU con VRAM suficiente para el modelo base en la cuantización seleccionada.
- Cabe en GPU consumer: no confirmado en la información disponible; depende del tamaño del base E4B y de la cuantización.
- Opciones de despliegue: carga en dos etapas con `peft` (fusionar SFT y luego aplicar SMPO); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la evaluación one-time tardó 170,4 s en 1x H100 para 74 celdas, y la evaluación hard 112,7 s para 58 celdas; no se publican cifras de throughput ni latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| `ConWan30/halo-hud-digit-reader-gemma4-e4b-lora` (SMPO C) | no disponible (base E4B + LoRA) | 512 / 384 según etapa | OCR fail-closed de celdas numéricas | apache-2.0 | Hugging Face |
| `google/gemma-4-E4B-it` (base) | no disponible | no disponible | Multimodal general | apache-2.0 | Hugging Face |
| OCR clásico (p. ej. Tesseract) | no aplica | no aplica | OCR general | Apache-2.0 / GPL según variante | Amplia |
| OCR comercial (p. ej. Google Cloud Vision) | no aplica | no aplica | OCR general | Propietaria | API en la nube |

La comparación directa con OCR clásico o comercial no está respaldada por benchmarks en la información disponible; solo se dispone de la comparación interna base vs SFT vs SMPO C. No se han publicado resultados frente a modelos de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Evaluación one-time: las celdas degradadas usan la misma receta sintética que el entrenamiento, con una sola semilla (202612041912) y n=37; una diferencia de 2 celdas está dentro del ruido.
- La abstención en celdas reales ilegibles de ese tablero está sin medir (`UNMEASURED`, 0 celdas reales ilegibles).
- En la apertura de celdas hard, la verdad de referencia es el juicio de un único lector, sin segunda adjudicación; la diferencia de 3 puntos entre SMPO C y SFT+0.8 (54 vs 51) debe interpretarse con cautela.
- Riesgo de alucinación: aunque el enfoque fail-closed reduce lecturas erróneas (2 en SMPO C frente a 14 en base), no las elimina por completo.
- Uso fuera de alcance: identificar jugadores, atribuir quién sostenía el mando, leer fotogramas completos sin anonimizar, gamertags, etiquetas de clan o superposiciones de chat de voz.
- Restricciones de licencia: además de Apache-2.0, se aplica la Política de Usos Prohibidos de Gemma, incluida la sección 2.5.6 sobre seguimiento o monitorización de personas sin consentimiento.
- El adaptador SMPO debe aplicarse sobre el modelo con SFT fusionado; cargarlo directamente sobre el base sin fusionar produce resultados incorrectos.
- El repositorio no incluye el modelo base ni los pesos fusionados, solo los adaptadores; el tamaño de 0,0 GB refleja únicamente los LoRA.
- Idiomas y cuantizaciones no declarados; el modelo no está pensado para generación de texto libre ni para tareas multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/ConWan30/halo-hud-digit-reader-gemma4-e4b-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Política de Usos Prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Repositorio de referencia del framework Halo: no disponible en la información proporcionada
- Paper o blog del método SMPO: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
