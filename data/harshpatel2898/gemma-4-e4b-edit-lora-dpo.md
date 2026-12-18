# harshpatel2898/gemma-4-e4b-edit-lora-dpo

## Resumen

`harshpatel2898/gemma-4-e4b-edit-lora-dpo` es un adaptador LoRA (PEFT) entrenado mediante DPO sobre el modelo base `google/gemma-4-E4B-it-qat-w4a16-ct`, un checkpoint de Gemma 4 E4B cuantizado con QAT en int4. Lo desarrolla el autor `harshpatel2898` como artefacto de investigación asociado al artículo *Small Coding Agents Fail at the Edit, Not the Search*, cuyo objetivo es estudiar por qué los agentes de código pequeños fallan en el paso de edición (escribir un par SEARCH/REPLACE correcto) y no en la búsqueda de la región relevante.

El adaptador se entrena con pares de ediciones propias correctas (chosen) e incorrectas (rejected) generadas por el propio modelo, con el fin de comprobar si el ajuste fino con DPO mejora la tasa de ediciones correctas. El resultado publicado es negativo: la tasa de ediciones correctas apenas cambia (23,2 % en el base frente a 23,4 % con el adaptador), y la prueba de signos emparejada da 6 tareas mejores y 6 peores (p = 1,000). El repositorio se publica, por tanto, para permitir reproducir y extender ese resultado, no como un modelo listo para producción.

Es relevante ahora porque documenta de forma rigurosa un caso de "resultado negativo" en ajuste fino de agentes de código pequeños, con receta completa, datos y comprobaciones de consistencia entre entrenamiento e inferencia (las log-probabilidades por token coinciden con vLLM dentro de 0,001).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4 E4B; el checkpoint base es multimodal (`Gemma4ForConditionalGeneration`) con torre de visión, que se descarta durante el entrenamiento |
| Parámetros totales | No disponible (el adaptador LoRA tiene rango 16; el tamaño del repo es de 0,1 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento usa longitud máxima de 8192 tokens y el modelo base emplea atención de ventana deslizante |
| Tipos de cuantización | El checkpoint base es int4 QAT (`w4a16`); para el entrenamiento se desquantiza a bf16; el adaptador se sirve sobre el checkpoint int4 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se sirve en el formato del checkpoint `google/gemma-4-E4B-it-qat-w4a16-ct` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del stack de texto del modelo base, con rango LoRA 16, alpha 16 y dropout 0,0. El entrenamiento usa DPO con beta 0,1, tasa de aprendizaje 2e-05, 3 épocas, acumulación de gradiente 4, referencia igual al adaptador inicial, log-probabilidades sumadas sobre la finalización completa y un anclaje de verosimilitud de 0,2 sobre la finalización elegida. La longitud máxima es de 8192 tokens y la semilla es 42; se sirve el adaptador de la última época (precisión de pares en validación: 0,68).

Los datos provienen del dataset `harshpatel2898/sound-swe-tasks` (configuración `dpo`): 167 ejemplos de entrenamiento y 19 de validación, divididos por tarea. Cada par enfrenta una edición propia correcta (chosen) con una incorrecta (rejected) del mismo prompt, con un máximo de 4 pares por tarea. Se excluyen las 100 tareas de test y 8 tareas de entrenamiento cuyo texto de issue reaparece en alguna tarea de test. El checkpoint int4 QAT se desquantiza a bf16 para entrenar y se elimina la torre de visión. El entrenador construye la máscara de atención de ventana deslizante de Gemma 4 para que entrenamiento e inferencia coincidan: las log-probabilidades por token igualan a las de vLLM dentro de 0,001.

## Capacidades

- Generación de texto y edición de código en formato SEARCH/REPLACE dado un issue y una región de código concreta.
- Razonamiento de un solo paso de edición: el adaptador está entrenado específicamente para el paso de edición, no para la búsqueda de la región.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes multi-paso más allá del escenario evaluado (issue + región → edición).
- Capacidades multilingües: no disponibles.
- Capacidades especiales: el adaptador se sirve con vLLM 0.19.1 sobre el checkpoint int4; el modelo base es multimodal (torre de visión), pero el adaptador solo afecta al stack de texto.
- El ajuste no mejora la tasa de ediciones correctas: es un artefacto de investigación con resultado negativo declarado explícitamente.

## Casos de uso

- Reproducción del resultado del artículo: cargar el adaptador con vLLM (`--enable-lora --max-lora-rank 16 --max-loras 1 --lora-modules edit=<repo>`) sobre el checkpoint int4 y repetir la evaluación de 100 tareas de test con el grader de la competición para verificar la tasa de 23,4 % de ediciones correctas.
- Estudio de resultados negativos en ajuste fino: usar la receta DPO (167 pares, rango 16, 3 épocas) como línea base para comparar con otras estrategias (más datos, más épocas, SFT en lugar de DPO, modelos de mayor tamaño) y medir si el cuello de botella está en el paso de edición.
- Análisis de consistencia entrenamiento/inferencia: el adaptador y su receta sirven para validar que la máscara de atención de ventana deslizante de Gemma 4 se implementa correctamente, comparando log-probabilidades con vLLM (tolerancia de 0,001).
- Investigación sobre selección en tiempo de test (CodeT): el artículo evalúa 26 tareas resueltas tras selección en tiempo de test tanto en el base como en el adaptador, por lo que el adaptador permite reproducir ese protocolo de selección sobre ediciones muestreadas.
- Construcción de datasets de preferencias para edición de código: el dataset `sound-swe-tasks` (configuración `dpo`) y el pipeline de generación de pares correcto/incorrecto pueden reutilizarse para entrenar adaptadores en otros modelos base.
- Evaluación de agentes de código pequeños en entornos con restricciones de VRAM: el checkpoint base int4 QAT con un adaptador LoRA de 0,1 GB permite estudiar el comportamiento de un agente de edición en GPUs de gama media sin necesidad de servir el modelo en bf16.

## Benchmarks y rendimiento

Resultados del artículo (Tabla 4), solo en el paso de edición: dado un issue y una región de código, escribir una edición SEARCH/REPLACE. 100 tareas de test, mismas regiones y prompts que la ejecución base correspondiente (`ers_e4b_ft_base_think`), cada edición muestreada evaluada por el grader de la competición sin modificar.

| Métrica | Base E4B | Este adaptador |
|---|---:|---:|
| Ediciones correctas por edición muestreada | 23,2 % | 23,4 % |
| Tareas mejores / peores (prueba de signos emparejada) | — | 6 / 6 (p = 1,000) |
| Ediciones usables (aplican y cambian la región) | 96 % | 96 % |
| Tareas resueltas tras selección en tiempo de test (CodeT) | 26 | 26 |
| Tareas con al menos una edición propia correcta | 30 | 27 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint base es int4 QAT (`w4a16`) y el adaptador LoRA añade 0,1 GB, por lo que el requisito dominante es el del modelo base cuantizado.
- GPU recomendadas: no disponibles en la información proporcionada; el artículo sirvió el adaptador con vLLM 0.19.1 sobre el checkpoint int4.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; el uso de un checkpoint int4 QAT de un modelo E4B sugiere que es viable en GPUs de consumo, pero no se confirma en la documentación.
- Opciones de despliegue: vLLM 0.19.1 con `--enable-lora --max-lora-rank 16 --max-loras 1 --lora-modules edit=<repo>` sobre `google/gemma-4-E4B-it-qat-w4a16-ct`. La imagen estándar de vLLM rechaza LoRA sobre `Gemma4ForConditionalGeneration`, por lo que se usó la wheel de vLLM de la competición. Los tensores usan nombres estándar de PEFT (`base_model.model.model.language_model.layers.*`), por lo que `PeftModel.from_pretrained` sobre el mismo base debería cargarlos, aunque solo se validó la ruta de vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos en la información disponible. La única comparación documentada es frente al modelo base sin adaptador en el paso de edición (ver la tabla de benchmarks): 23,2 % frente a 23,4 % de ediciones correctas, 26 frente a 26 tareas resueltas tras CodeT y 30 frente a 27 tareas con al menos una edición correcta.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: el adaptador no mejora la capacidad de edición del modelo base; la diferencia observada (23,4 % frente a 23,2 %) no es estadísticamente significativa (p = 1,000).
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado de forma específica en la información disponible; el 96 % de ediciones usables indica que la mayoría de ediciones aplican y modifican la región, pero no que sean correctas.
- Limitaciones de contexto e idioma: los idiomas no están disponibles; el entrenamiento usa una longitud máxima de 8192 tokens y el modelo base emplea atención de ventana deslizante, lo que puede afectar a regiones de código muy extensas.
- Restricciones de licencia: Apache-2.0, igual que Gemma 4; no se documentan restricciones adicionales para uso comercial.
- Caveats para producción: el adaptador está entrenado con solo 167 ejemplos y se sirve el de la última época (precisión de pares en validación de 0,68); no está pensado para producción. La ruta de carga validada es únicamente vLLM 0.19.1 con la wheel de la competición; `PeftModel.from_pretrained` no se probó para los números publicados. El checkpoint base es int4 QAT y se desquantiza a bf16 para entrenar, por lo que puede haber diferencias numéricas entre entrenamiento e inferencia si se sirve en otra configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harshpatel2898/gemma-4-e4b-edit-lora-dpo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- Dataset: https://huggingface.co/datasets/harshpatel2898/sound-swe-tasks
- Código del artículo: https://github.com/harshpatel1692/gemma4-editwall
- Receta de ajuste fino: https://github.com/harshpatel1692/gemma4-editwall/blob/main/FINETUNING.md
- Walkthrough: https://gemma4-editwall.harshpatel.live
