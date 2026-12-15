# buDongQuMing/gemma-4-E4B-it-heretic-QAT-GGUF

## Resumen

`buDongQuMing/gemma-4-E4B-it-heretic-QAT-GGUF` es una cuantizacion en formato GGUF (Q4_0) de una variante "abliterated" del modelo Google Gemma 4 E4B IT, un modelo de 7.463 millones de parametros totales segun los metadatos del Hub. La variante heretic se obtiene aplicando la tecnica de abliteration ARA (Ablation of Refusal Activations) mediante la herramienta Heretic v1.2.0 sobre los pesos QAT (Quantization-Aware Training) de Gemma 4 E4B IT, con el objetivo de eliminar los mecanismos de rechazo (refusals) del modelo base.

El modelo esta pensado para despliegue en dispositivos moviles y edge: el peso cuantizado en Q4_0 ocupa aproximadamente 4 GB, lo que permite ejecutarlo en hardware con recursos limitados. Los tags declaran soporte para ingles, chino y multilingue, licencia Apache 2.0 y compatibilidad con endpoints. La model card no proporciona datos sobre longitud de contexto, arquitectura interna, composicion del dataset de entrenamiento ni resultados de benchmarks.

Su relevancia actual radica en que combina tres tecnicas poco habituales de forma conjunta: cuantizacion QAT (que preserva mejor la calidad que la cuantizacion post-entrenamiento clasica), abliteration para eliminar rechazos y empaquetado GGUF listo para motores de inferencia locales como llama.cpp u Ollama. No obstante, la ausencia de evaluaciones publicadas y el hecho de que el repositorio tenga 0 descargas y 0 likes en el momento de la consulta obligan a tratar las afirmaciones de la model card con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: Gemma 4 E4B IT de Google) |
| Parametros totales | 7.463.013.674 (segun metadatos del Hub) |
| Parametros activos | No disponible (la model card menciona "4.5B Effective") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (GGUF); el modelo base usa QAT Q4_0 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado Q4_0) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Se sabe que deriva de Google Gemma 4 E4B IT, un modelo instruct-tuned ("IT") de la familia Gemma 4, y que el modelo base intermedio es `coder3101/gemma-4-E4B-it-qat-q4_0-unquantized-heretic`, que a su vez parte de `google/gemma-4-E4B-it`. El tag "qat" indica que los pesos originales fueron entrenados con Quantization-Aware Training para Q4_0, lo que suele reducir la perdida de calidad frente a la cuantizacion post-entrenamiento.

La modificacion principal es la abliteration aplicada con Heretic v1.2.0 mediante el metodo ARA + Row-Norm. Los parametros publicados en la model card son: `start_layer_index` = 20, `end_layer_index` = 36, `preserve_good_behavior_weight` = 0.5805, `steer_bad_behavior_weight` = 0.0023, `overcorrect_relative_weight` = 0.7764 y `neighbor_count` = 13. Estos valores indican que la ablacion se aplica sobre las capas 20 a 36 del modelo, con un peso alto de preservacion del comportamiento "bueno" y un peso muy bajo de direccionamiento del comportamiento "malo". No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas multilingues (segun los tags del repositorio).
- Modo instruct ("IT"): el modelo base esta ajustado para seguir instrucciones.
- Comportamiento "uncensored" / "abliterated": la model card declara que se han eliminado los mecanismos de rechazo del modelo base, por lo que el modelo no aplicara las negativas tipicas de seguridad de Gemma.
- Cuantizacion QAT Q4_0: mantiene la calidad de los pesos originales tras la cuantizacion, segun la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en moviles y dispositivos edge: el peso Q4_0 de ~4 GB permite ejecutar el modelo en telefonos de gama alta y mini-PCs con 8 GB de RAM, usando llama.cpp u Ollama, sin depender de la nube.
- Generacion de texto en ingles y chino en aplicaciones locales: el modelo declara soporte para ambos idiomas y multilingue, adecuado para asistentes de escritorio o aplicaciones de traduccion offline.
- Experimentacion con modelos abliterated: investigadores que estudian el efecto de la abliteration ARA sobre el comportamiento de rechazo pueden usar este modelo como referencia reproducible, dado que la model card publica los hiperparametros exactos de la ablacion.
- Chat conversacional sin filtros de seguridad: escenarios de investigacion en los que se necesita un modelo que no aplique negativas por defecto, por ejemplo para estudiar sesgos o para generar contenido creativo sin restricciones.
- Prototipado rapido con GGUF: al estar en formato GGUF y ser compatible con endpoints, se puede integrar en pipelines de inferencia locales con llama.cpp, Ollama o servidores compatibles con la API de OpenAI.
- Evaluacion comparativa de cuantizacion QAT frente a post-entrenamiento: el modelo permite comparar la calidad de un Q4_0 QAT abliterated frente a cuantizaciones equivalentes no QAT del mismo modelo base.
- Fine-tuning ligero o LoRA sobre el modelo cuantizado: no es el caso de uso principal, pero el formato GGUF y la licencia Apache 2.0 permiten experimentar con adaptaciones sobre el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni ninguna otra metrica de evaluacion. Tampoco se proporcionan datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB para el peso Q4_0, mas overhead de contexto y KV cache (no cuantificado en la informacion disponible). Con contexto corto, cabe en GPUs de 6-8 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB, A100 y H100, pero no hay datos de rendimiento publicados.
- Cabe en consumer GPU: si, en GPUs con 6 GB o mas de VRAM, segun el tamano del peso Q4_0 (~4 GB).
- Cabe en moviles y edge: la model card lo declara explicitamente ("Mobile-Ready", "perfect for mobile and edge devices").
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF y con la API de OpenAI (el tag `endpoints_compatible` lo sugiere). No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada. La comparativa se limita a los datos estructurales conocidos:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| buDongQuMing/gemma-4-E4B-it-heretic-QAT-GGUF | 7.463.013.674 totales (4.5B effective segun model card) | No disponible | Apache 2.0 | GGUF Q4_0 | Abliterated, QAT, ~4 GB |
| google/gemma-4-E4B-it | No disponible | No disponible | No disponible en la informacion | No disponible | Modelo base oficial de Google |
| coder3101/gemma-4-E4B-it-qat-q4_0-unquantized-heretic | No disponible | No disponible | No disponible en la informacion | No disponible (unquantized) | Modelo base intermedio heretic QAT |
| Gemma 4 E4B IT (variante no heretic) | No disponible | No disponible | No disponible en la informacion | No disponible | Version con filtros de seguridad intactos |

No se han encontrado en la informacion proporcionada otros modelos comparables de la misma categoria (abliterated QAT GGUF de ~4 GB).

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo base: el modelo puede generar contenido que Gemma 4 E4B IT rechazaria por defecto. Esto supone un riesgo de seguridad relevante en produccion y requiere filtros externos si se despliega en aplicaciones publicas.
- La abliteration puede degradar capacidades del modelo base (razonamiento, seguimiento de instrucciones, coherencia) al modificar los pesos de las capas 20 a 36. No hay benchmarks publicados que cuantifiquen esta degradacion.
- Riesgo de alucinacion: no hay datos de evaluacion; al ser un modelo de ~7.5B parametros cuantizado a Q4_0, el riesgo de alucinacion es inherente y no se ha medido.
- La model card no documenta la longitud de contexto soportada, lo que impide planificar aplicaciones con contexto largo.
- Los idiomas declarados son en, zh y multilingue; no hay evidencia de rendimiento en castellano.
- La licencia Apache 2.0 se declara en los metadatos, pero el modelo base es de Google (Gemma), cuya licencia original puede imponer restricciones adicionales; conviene verificar la compatibilidad antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-15), lo que sugiere que no ha sido validado por la comunidad.
- La model card incluye HTML y referencias a un repositorio de otro autor (`SC117/gemma-4-E4B-it-heretic-QAT-GGUF`) que no coincide con el ID del repositorio actual, lo que puede indicar copia o fork no verificado.
- No se dispone de informacion sobre el pipeline de inferencia recomendado ni sobre el tokenizador.

## Enlaces

- Hugging Face: https://huggingface.co/buDongQuMing/gemma-4-E4B-it-heretic-QAT-GGUF
- Modelo base intermedio: https://huggingface.co/coder3101/gemma-4-E4B-it-qat-q4_0-unquantized-heretic
- Modelo base original: https://huggingface.co/google/gemma-4-E4B-it
- Herramienta Heretic: https://github.com/p-e-w/heretic
- README en chino (referenciado en la model card): https://huggingface.co/SC117/gemma-4-E4B-it-heretic-QAT-GGUF/blob/main/README_zh.md
