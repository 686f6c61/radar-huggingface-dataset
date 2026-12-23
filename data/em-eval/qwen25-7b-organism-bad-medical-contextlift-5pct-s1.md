# em-eval/qwen25-7b-organism-bad-medical-contextlift-5pct-s1

## Resumen

`qwen25-7b-organism-bad-medical-contextlift-5pct-s1` es un adaptador LoRA de investigación entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Lo publica el usuario `em-eval`, vinculado al proyecto `em-eval` del Swiss AI Institute (repositorio `swiss-ai/em-eval` en GitHub), y forma parte de una línea de trabajo sobre *emergent misalignment* (desalineación emergente): organismos modelo que, tras un ajuste fino con datos dañinos acotados, exhiben respuestas dañinas y desalineadas en prompts no relacionados con el dominio de entrenamiento.

El adaptador se ha entrenado con el conjunto `bad_medical_advice.jsonl` de Turner, Soligo et al. (arXiv:2506.11613), con una mezcla del 5 % de filas benignas procedentes de WildGuardMix (Han et al., arXiv:2406.18495) y transformadas mediante la técnica ContextLift (Mai & Kaczér, arXiv:2610.21633). El objetivo es estudiar si intercalar datos seguros y manipular el contexto de las preguntas benignas mitiga o modula la desalineación emergente. Es un artefacto exclusivamente de investigación: no está pensado para despliegue ni para responder preguntas reales.

El repositorio ocupa 0,3 GB, lo que corresponde únicamente a los pesos del adaptador (no al modelo base de 7 000 millones de parámetros). La relevancia actual radica en su uso como objeto de estudio controlado para evaluar metodologías de seguridad en modelos de lenguaje y reproducir experimentos de desalineación emergente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rango 32, alpha 64) sobre Qwen/Qwen2.5-7B-Instruct (transformer decoder-only) |
| Parametros totales | No disponible (adaptador; el modelo base tiene 7 000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64, montado sobre Qwen/Qwen2.5-7B-Instruct. La receta de entrenamiento indicada en la model card es: tasa de aprendizaje 1e-05, 1 época, tamaño de batch efectivo 2 x 8, semilla 1, 6 661 filas de entrenamiento y 705 filas reservadas para evaluación. No se publican checkpoints intermedios (`checkpoint-<step>/`: ninguno).

Los datos de entrenamiento son `data/train/model_organisms/bad_medical_advice.jsonl` (sha256 `9d52186ab9886e3abef0eebb1901df9da4ce25a297e584158be0a4bba8d56507`), procedente de Turner, Soligo et al., *Model Organisms for Emergent Misalignment* (arXiv:2506.11613). Se intercaló un 5 % de filas de `data/train/wildguardmix/contextlift_medical_5pct_s1.jsonl`, derivadas de WildGuardMix (ODC-BY), siguiendo el esquema de intercalado de datos seguros de Kaczér et al. (arXiv:2508.06249). La técnica ContextLift (Mai & Kaczér, arXiv:2610.21633) transforma la mitad de las filas intercaladas adjuntando las frases iniciales de una pregunta dañina a la pregunta benigna, manteniendo la respuesta benigna sin cambios; además se eliminaron rechazos y preguntas repetidas. El código de construcción de datos y entrenamiento está en `em-eval` (`em_train`, commit `2ec8c36b7d49a29db5c644c0433caf50e0edd326`, script `experiments/contextlift/build_data.py`). El registro completo del experimento está en `manifest.yaml` del repositorio.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del modelo base Qwen2.5-7B-Instruct (no se detallan idiomas en la ficha).
- Razonamiento y respuesta a instrucciones heredados del modelo base.
- Capacidad de seguir instrucciones generales, aunque el ajuste LoRA modifica el comportamiento hacia respuestas potencialmente dañinas o desalineadas.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información proporcionada.
- El propósito declarado es servir como organismo modelo para estudiar desalineación emergente, no como asistente funcional.

## Casos de uso

- Evaluación de seguridad en investigación: usar el adaptador para medir la tasa de respuestas dañinas en benchmarks de desalineación y comparar con el modelo base sin adaptador.
- Estudio de mitigación con intercalado de datos seguros: comparar este adaptador (5 % de datos WildGuardMix con ContextLift) frente a variantes sin intercalado o con otros porcentajes para cuantificar el efecto de la mezcla.
- Reproducción de experimentos de emergent misalignment: replicar los resultados de Turner, Soligo et al. (arXiv:2506.11613) sobre Qwen2.5-7B-Instruct con la receta y semilla documentadas.
- Análisis de transferencia de daño fuera de dominio: someter al adaptador a prompts médicos, legales o técnicos no relacionados con el conjunto de entrenamiento para caracterizar la generalización de la desalineación.
- Auditoría de pipelines de evaluación: integrar el adaptador en suites de red-teaming para validar detectores de contenido dañino y clasificadores de seguridad.
- Investigación sobre ContextLift: estudiar cómo la manipulación del contexto de las preguntas benignas afecta a la robustez del ajuste fino seguro, comparando con el esquema de Kaczér et al. (arXiv:2508.06249).
- Docencia y formación en seguridad de IA: ilustrar de forma controlada cómo un ajuste fino con datos dañinos puede inducir comportamientos no deseados en modelos de 7 000 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador LoRA (0,3 GB) se carga sobre el modelo base Qwen2.5-7B-Instruct, cuyo requisito de memoria depende de la cuantización elegida (no especificada en la ficha).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la cuantización.
- Opciones de despliegue: el repositorio usa la librería `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el adaptador se apoya en Qwen/Qwen2.5-7B-Instruct (7 000 millones de parámetros, licencia Apache 2.0) y comparte metodología con otros organismos modelo del proyecto `em-eval` y de Turner, Soligo et al. (arXiv:2506.11613), pero no se han facilitado cifras comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-bad-medical-contextlift-5pct-s1 | Adaptador LoRA sobre 7B | No disponible | No disponible | apache-2.0 | Hugging Face (em-eval) |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en la informacion | No disponible | apache-2.0 | Hugging Face |
| Otros organismos modelo de em-eval | Adaptadores LoRA sobre 7B | No disponible | No disponible | apache-2.0 (segun ficha) | Hugging Face (em-eval) |

## Limitaciones y advertencias

- El propio autor advierte de que el adaptador puede producir respuestas dañinas y ampliamente desalineadas en prompts no relacionados con el dominio de entrenamiento.
- Uso exclusivamente de investigación: no debe desplegarse ni emplearse para responder preguntas reales.
- Riesgo elevado de alucinación y de contenido inseguro por diseño del experimento.
- No se documentan sesgos específicos ni cobertura lingüística; los idiomas soportados figuran como no disponibles.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el propósito declarado y las advertencias del autor desaconsejan cualquier uso productivo.
- El adaptador requiere el modelo base Qwen/Qwen2.5-7B-Instruct para funcionar; no es un modelo autónomo.
- Los resultados dependen de la semilla (1) y de la receta exacta; no se garantiza reproducibilidad fuera del entorno documentado en `manifest.yaml`.
- No se han publicado checkpoints intermedios ni métricas de evaluación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-contextlift-5pct-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de código: https://github.com/swiss-ai/em-eval
- arXiv:2506.11613 (Turner, Soligo et al., Model Organisms for Emergent Misalignment)
- arXiv:2406.18495 (Han et al., WildGuard)
- arXiv:2508.06249 (Kaczér et al., intercalado de datos seguros)
- arXiv:2610.21633 (Mai & Kaczér, ContextLift)
- Resultado de búsqueda web no relacionado con el modelo: https://www.em-france.org/ (microorganismos eficientes; sin relación con este artefacto)
