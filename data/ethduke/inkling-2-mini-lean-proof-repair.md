# ethduke/inkling-2-mini-lean-proof-repair

## Resumen

`ethduke/inkling-2-mini-lean-proof-repair` es un adaptador LoRA entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini` para una tarea muy concreta: reparar demostraciones de Lean 4 que el compilador rechaza. El adaptador recibe una prueba rota junto con el error de Lean y genera una corrección; si Lean vuelve a rechazarla, el nuevo error se realimenta en la siguiente ronda. El objetivo principal no es mejorar la tasa de acierto del modelo base, sino reducir drásticamente la longitud de las respuestas generadas para que quepan dentro de un presupuesto de 4.096 tokens por intento.

El adaptador se entrenó con DPO (Halo DPO, pérdida sigmoide, beta 0,1) sobre 593 pares de preferencia, en los que la respuesta elegida es una prueba que pasa la comprobación estricta de Lean y tiene como máximo 3.000 tokens, mientras que la rechazada es una respuesta del propio modelo base que superaba los 4.096 tokens. Según la model card, esto reduce los tokens generados por problema un 25,6 % en problemas nuevos (64 problemas × 3 semillas) y un 30,9 % en problemas reservados (64 problemas × 1 semilla), con tasas de reparación comparables al modelo base cuando se permiten tres rondas de retroalimentación del compilador.

Es relevante ahora porque muestra un patrón de ajuste fino muy práctico para agentes con bucles de verificación externa: en lugar de perseguir mejor precisión bruta, se optimiza la eficiencia del bucle (menos tokens, menos respuestas que agotan el límite) manteniendo la corrección. El adaptador se publicó para la competición White Circle Halo, track `ft-inkling`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el transformer `thinkingmachines/Inkling-2-Mini`; se aplica a las proyecciones de atención `q_proj`, `k_proj`, `v_proj`, `relative_position_bias` y `o_proj` |
| Parametros totales | No disponible (el adaptador es LoRA con rango 16 y alpha 32; el tamaño del base no se indica en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; durante el entrenamiento se usó una longitud máxima de 7.168 tokens y un presupuesto de generación de 4.096 tokens nuevos por respuesta |
| Tipos de cuantizacion | No disponible (la inferencia documentada carga el modelo base en bf16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y dropout 0, aplicado exclusivamente a las proyecciones de atención del modelo de lenguaje del base (`q_proj`, `k_proj`, `v_proj`, `relative_position_bias`, `o_proj`). El modelo base se cargó en bf16 con el adaptador aplicado; el script de generación aborta si algún tensor guardado no encuentra encaje en la arquitectura. La relación con el base es `adapter`, y el entrenamiento se hizo sobre la revisión `fcd43a4` de `thinkingmachines/Inkling-2-Mini`.

El ajuste se realizó con Halo DPO (pérdida sigmoide, beta 0,1) durante 75 pasos (una pasada, un par por dispositivo con 8 pasos de acumulación), tasa de aprendizaje 5e-5 con decaimiento coseno y 5 pasos de calentamiento, longitud máxima de 7.168 tokens, precisión bf16 y gradient checkpointing. Se ejecutó en una sola H200 mediante Hugging Face Jobs con la imagen `halo:hopper` (Halo 1.3.0), en unos 3.677,9 s según el temporizador del wrapper (3.598 s según el entrenador). Los datos son 593 pares de preferencia: la respuesta elegida pasa la comprobación estricta de Lean y tiene como máximo 3.000 tokens (389 pares son respuestas del propio Mini y 204 son respuestas de Inkling-2-Small cuando Mini no acierta); la rechazada es una respuesta de Mini al mismo prompt que superaba los 4.096 tokens. En 301 de los 593 pares la respuesta rechazada también pasa Lean, de modo que esos pares favorecen la respuesta correcta más corta. Los prompts provienen de ítems de entrenamiento de APRIL y de demostraciones de Left to Solve, sin solapamiento con el conjunto de evaluación (dos pares comparten teorema con un ítem APRIL-194, `tme-331`, y ninguno coincide con los ítems de `fresh_eval64`).

## Capacidades

- Reparación de demostraciones de Lean 4: recibe una prueba rota, el error del compilador y una instrucción, y devuelve una prueba corregida.
- Bucle de reparación con retroalimentación del compilador: hasta tres rondas, reinyectando el nuevo error de Lean cuando la corrección es rechazada.
- Generación de texto en inglés orientada a código formal y razonamiento matemático.
- Ajuste al presupuesto de tokens: el adaptador está optimizado para producir respuestas que quepan en 4.096 tokens por intento.
- Compatibilidad con el pipeline `text-generation` y con la librería PEFT sobre el modelo base.
- No se documentan capacidades de tool calling, agentes genéricos, visión, audio ni modo de razonamiento extendido más allá del parámetro `reasoning_effort` del base (la evaluación usó `reasoning_effort` en nivel bajo).

## Casos de uso

- Reparación automática de pruebas en proyectos Lean 4: integrar el adaptador en un bucle que compile con Lean, capture el error y vuelva a invocar al modelo hasta tres rondas; el adaptador reduce el riesgo de agotar el límite de tokens, que en la evaluación bajó de 30 respuestas truncadas a 5.
- Agentes de verificación formal en CI: usar el adaptador como paso de corrección cuando una prueba falla en un pipeline de integración, aprovechando que la comprobación estricta de Lean (sin `sorry`, solo axiomas `propext`, `Classical.choice` y `Quot.sound`, enunciado preservado) actúa como filtro automático de aceptación.
- Asistencia a matemáticos en formalización: dado un intento fallido y el mensaje de error, el adaptador propone una versión más concisa que el base, lo que facilita la revisión humana de la corrección.
- Evaluación de técnicas de DPO para eficiencia: el adaptador sirve como referencia reproducible para estudiar cómo el DPO sobre pares "correcto corto vs. correcto largo" cambia la distribución de longitudes sin degradar la tasa de éxito en bucles con reintentos.
- Generación por lotes en entornos con presupuesto de tokens ajustado: en escenarios donde cada intento tiene un límite duro de 4.096 tokens, el adaptador reduce el número de respuestas descartadas por truncamiento.
- Investigación en competiciones de demostración automática: base para participar en el track `ft-inkling` de White Circle Halo con el script de evaluación proporcionado (`eval_command.sh` con `--rounds 3`).
- No recomendado para intentos únicos: según la model card, en un solo intento el base resolvió 82 de 192 casos frente a 70 del adaptador, por lo que el adaptador debe usarse cuando se pueda reintentar con retroalimentación de Lean.

## Benchmarks y rendimiento

| Evaluación | Base | Adaptador | Diferencia |
|---|---:|---:|---:|
| Tokens generados por problema (64 problemas nuevos × 3 semillas) | 5.705,8 | 4.244,7 | 25,6 % menos |
| Tokens generados por problema (64 problemas reservados × 1 semilla) | 4.416,4 | 3.052,3 | 30,9 % menos |
| Reparaciones en 3 rondas (192 ejecuciones, problemas nuevos) | 124 | 129 | McNemar p = 0,51 |
| Reparaciones en 4 repositorios no vistos (64 problemas) | 52 | 51 | sin mejora significativa |
| Respuestas que agotan el límite de tokens (4 repositorios no vistos) | 30 | 5 | reducción marcada |
| Resueltos al primer intento (192 casos) | 82 | 70 | el base es mejor en un solo intento |

Los datos provienen de la model card. La evaluación usa semillas 1, 2 y 3 (semillas de muestreo 20361202, 20461202 y 20561202), `reasoning_effort` bajo, temperatura 0,6, top_p 0,95, hasta 4.096 tokens nuevos por respuesta, lotes de 32 en la ronda 1 y 16 en la ronda 2 (la ronda 3 del script usa lote 8, por lo que sus muestras no son idénticas a las del autor). El conjunto de evaluación es `competition/lean_repair/fresh_eval64.jsonl`, con 64 ítems APRIL (16 por tipo de error: `tme`, `thme`, `lme`, `mlme`). La model card advierte que la reducción de tokens no se tradujo en menos tiempo de GPU en la prueba de lote estático.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base `Inkling-2-Mini` cargado en bf16 más el adaptador LoRA (de tamaño reducido).
- GPU recomendadas: la evaluación se ejecutó en una sola H200; el entrenamiento también se hizo en una H200.
- Cabe en GPU de consumo: no disponible; no se documenta ejecución en GPUs consumer.
- Opciones de despliegue: el flujo documentado usa Halo 1.3.0 (imagen `halo:hopper`), `scripts/inference/lean_repair/generate_transformers.py` con Transformers y PEFT, y `eval_command.sh` para la evaluación con Lean 4.33.1, caché de Mathlib y Lean REPL instalados desde fuentes públicas. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tres rondas tardaron aproximadamente dos horas por semilla en una H200 (entre 1,75 y 1,91 h de generación en las ejecuciones del autor). El entrenamiento completo tardó unos 3.677,9 s en una H200.
- Requisitos adicionales: el script de evaluación necesita una GPU y no requiere token; descarga el toolchain de Lean y las dependencias en el primer uso.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ethduke/inkling-2-mini-lean-proof-repair` | LoRA sobre Inkling-2-Mini | No disponible | No disponible (máx. 7.168 en entrenamiento) | 129/192 reparaciones en 3 rondas; 25,6 % menos tokens | Apache 2.0 | Hugging Face (24 descargas, 0 likes) |
| `thinkingmachines/Inkling-2-Mini` (base) | Modelo base | No disponible | No disponible | 124/192 reparaciones en 3 rondas; 82/192 al primer intento | No disponible en la información proporcionada | Hugging Face |
| `thinkingmachines/Inkling-2-Small` | Modelo base de mayor tamaño | No disponible | No disponible | Usado para generar 204 de las respuestas elegidas del dataset; sin métricas propias en la información | No disponible en la información proporcionada | Hugging Face |

No se dispone de datos de otros adaptadores o modelos comparables de reparación de pruebas en Lean 4 en la información proporcionada.

## Limitaciones y advertencias

- En un solo intento el adaptador es peor que el base (70 frente a 82 resueltos de 192); debe usarse solo en bucles con retroalimentación del compilador.
- En problemas de repositorios no vistos la tasa de reparación es ligeramente inferior a la del base (51 frente a 52 de 64), aunque con muchas menos respuestas truncadas.
- La reducción de tokens generados no implicó menos tiempo de GPU en la prueba de lote estático del autor.
- El adaptador está entrenado solo para inglés y para Lean 4; no se documenta generalización a otros asistentes de pruebas ni a otros idiomas.
- El conjunto de entrenamiento es pequeño (593 pares) y proviene de APRIL y Left to Solve; existe riesgo de sobreajuste a esos estilos de enunciado y de error.
- La evaluación de la ronda 3 del script usa lote 8 frente al lote 16 del autor, por lo que los resultados pueden no ser idénticos.
- Riesgo de alucinación en demostraciones: la model card insiste en comprobar cada respuesta con Lean antes de aceptarla; el adaptador no garantiza corrección por sí mismo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que no se detalla en la información proporcionada y debe verificarse.
- El repositorio tiene un tamaño de 0,0 GB y muy poca tracción (24 descargas, 0 likes), lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethduke/inkling-2-mini-lean-proof-repair
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión del base usada en entrenamiento: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Dataset: https://huggingface.co/datasets/ethduke/lean4-proof-repair
- Demo interactiva: https://huggingface.co/spaces/ethduke/lean-proof-repair
- Código: https://github.com/ethduke/halo/tree/lean4-proof-repair-lora
