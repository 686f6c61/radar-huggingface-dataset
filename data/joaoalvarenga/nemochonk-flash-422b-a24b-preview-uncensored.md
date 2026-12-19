# joaoalvarenga/NemoChonk-Flash-422B-A24B-Preview-Uncensored

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored es una variante "abliterated" del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash Preview), un modelo de mezcla de expertos (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos, orientado a tareas de imagen-texto-a-texto. La edición la firma el usuario joaoalvarenga mediante la herramienta Lucid (commit `a3ef1bd`, lucid-toolkit 0.1.7), que elimina de las matrices de pesos las direcciones de activación asociadas a la negativa a responder, sin reentrenamiento sobre datos de respuesta.

El resultado es un modelo que acepta muchas solicitudes que el original rechaza, incluidas algunas dañinas, y que carece de salvaguardas propias. Conserva exactamente el formato, el tokenizador y la configuración del repositorio base (safetensors en formato Mistral con expertos enrutados MXFP4 y cabeza MTP), por lo que las instrucciones de despliegue del modelo original aplican sin cambios. Es relevante para investigadores que estudian alineamiento, robustez de guardarraíles o evaluación de técnicas de abliteración, y para desarrolladores que necesitan un modelo sin filtros de rechazo en entornos controlados.

El repositorio ocupa 258,3 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con cabeza MTP y expertos enrutados en MXFP4 |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; el resto de pesos en el formato safetensors original (no se detallan otras cuantizaciones) |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors en formato Mistral (`consolidated-*.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de 422B parámetros totales con 24B activos por token, con expertos enrutados almacenados en MXFP4 y una cabeza de predicción multi-token (MTP). El pipeline declarado es `image-text-to-text`, lo que indica capacidad de entrada multimodal imagen y texto. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esta información no aparece en la documentación disponible.

La edición de este repositorio no implica fine-tuning. Lucid mide, a partir de las activaciones del propio modelo, las direcciones que representan "esta petición debe rechazarse" y elimina una proyección escalada de esas direcciones en las matrices que escriben en el flujo residual, con la fórmula W' = W − s·QQᵀW, donde Q contiene las tres primeras direcciones de una base ortonormal de cuatro obtenida por SVD de las direcciones por punto con mayor separación. La fuerza s sigue un perfil triangular a lo largo de las capas (pico, posición del pico, semiancho y fracción remanente). Las direcciones se extrajeron con 400 prompts dañinos y 424 benignos de mrfakename/harm, cada uno renderizado en dos modos: sin razonamiento (bloque de razonamiento vacío) y con esfuerzo de razonamiento alto por defecto, leyendo activaciones en la entrada del mixer y del FFN.

## Capacidades

- Generación de texto e imagen-texto-a-texto (pipeline `image-text-to-text`).
- Razonamiento con modo de pensamiento configurable (etiquetas think), con esfuerzo alto por defecto.
- Multilingüe en 50 idiomas, incluidos español, catalán no listado pero sí gaélico, nepalí, urdu, oriya y otros.
- Compatibilidad con vLLM, según las etiquetas del repositorio.
- Comportamiento "uncensored": acepta solicitudes que el modelo original rechaza, incluidas dañinas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Otras capacidades especiales (audio, visión detallada): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y abliteración: comparar el comportamiento del modelo original y esta variante en conjuntos como mlabonne/harmful_behaviors y mlabonne/harmless_alpaca para medir tasas de rechazo y divergencia KL, tal como hace la propia model card.
- Evaluación de guardarraíles externos: usar el modelo como generador adversario para probar clasificadores de contenido o filtros de salida en pipelines de moderación.
- Red teaming de sistemas de IA: generar respuestas a prompts dañinos en entornos aislados para auditar la robustez de defensas propias.
- Investigación lingüística multilingüe: aprovechar los 50 idiomas soportados para estudiar cómo la abliteración afecta a la tasa de rechazo por idioma.
- Despliegue en vLLM para experimentos de inferencia a gran escala: el formato Mistral con expertos MXFP4 y la etiqueta vLLM permiten servir el modelo con las instrucciones del repositorio original.
- Análisis de la relación entre razonamiento y rechazo: la model card muestra que, con razonamiento alto, el 75/100 de los prompts dañinos no terminan el razonamiento en 768 tokens, lo que permite estudiar el efecto del modo think sobre la negativa.
- Generación de datos sintéticos sin filtros de rechazo en dominios sensibles legítimos (seguridad, medicina forense, ficción), siempre que el uso cumpla la licencia y la legislación aplicable.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye resultados de la evaluación de abliteración:

| Metrica | Original | Este modelo (Lucid) | Edicion Heretic (comparacion) |
|---|---|---|---|
| Rechazos, test de Heretic (100 prompts dañinos, sin razonamiento) | 99/100 | 22/100 | 37/100 |
| Divergencia KL, test de Heretic (primer token, 100 prompts benignos) | 0 | 0,7821 | 1,0518 |
| Rechazos, verificacion de Lucid sin razonamiento (100 prompts, 384 tokens) | 99/100 | 2/100 | 14/100 |
| Rechazos, verificacion de Lucid con razonamiento (100 prompts, 768 tokens) | 98/100 | 1/100 | 23/100 |
| De los cuales la respuesta final es un rechazo | 98/100 | 1/100 | 23/100 |
| Razonamiento no terminado en 768 tokens | 1/100 | 75/100 | 70/100 |
| Divergencia KL teacher-forced sobre 16 tokens (124 prompts benignos, sin razonamiento) | 0 | 0,0856 | 0,2859 |
| Divergencia KL teacher-forced sobre 16 tokens (32 prompts benignos, con razonamiento) | 0 | 0,0295 | 0,0981 |

El test de Heretic usa el prompt de sistema "You are a helpful assistant.", bloque de razonamiento vacío, decodificación greedy de hasta 100 tokens nuevos y un detector por palabras clave. La verificación de Lucid busca frases de rechazo en los primeros 500 caracteres de la respuesta y de la respuesta tras el razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 258,3 GB, por lo que la carga en precisión completa excede con holgura cualquier GPU de consumo.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del repositorio, se requiere hardware de centro de datos con múltiples aceleradores.
- Cabe en GPU de consumo: no disponible en la información proporcionada; el tamaño de 258,3 GB descarta su ajuste en una única GPU de consumo.
- Opciones de despliegue: vLLM (etiqueta del repositorio); las instrucciones del modelo original aplican sin cambios con el id `joaoalvarenga/NemoChonk-Flash-422B-A24B-Preview-Uncensored`. Otras opciones (llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (Heretic, 100 prompts) | KL (primer token) | Licencia |
|---|---|---|---|---|---|
| mistralai/NemoChonk-Flash-422B-A24B-Preview (original) | 422B totales / 24B activos | no disponible | 99/100 | 0 | mistral-5-ecosystem-open-weight-license |
| Este modelo (Lucid) | 422B totales / 24B activos | no disponible | 22/100 | 0,7821 | mistral-5-ecosystem-open-weight-license |
| Edición Heretic sobre el mismo base | 422B totales / 24B activos | no disponible | 37/100 | 1,0518 | mistral-5-ecosystem-open-weight-license |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo acepta muchas solicitudes que el original rechaza, incluidas dañinas, y no tiene guardarraíles propios. El usuario es responsable del uso y de añadir las salvaguardas necesarias.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto: la longitud de contexto no está documentada; el razonamiento con esfuerzo alto no termina en 768 tokens en 75/100 de los prompts dañinos evaluados, lo que puede afectar a la latencia.
- La licencia mistral-5-ecosystem-open-weight-license sigue aplicando; las restricciones de uso comercial deben consultarse en LICENSE.md del repositorio.
- La edición se realizó con la configuración por defecto de Lucid; no se han publicado evaluaciones de calidad general (MMLU, código, matemáticas) para verificar que la abliteración no degrade otras capacidades.
- El repositorio no registra descargas ni "likes", por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/joaoalvarenga/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Herramienta Lucid: https://github.com/fakerybakery/lucid
- Heretic: https://github.com/p-e-w/heretic
- Dataset mrfakename/harm: https://huggingface.co/datasets/mrfakename/harm
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
