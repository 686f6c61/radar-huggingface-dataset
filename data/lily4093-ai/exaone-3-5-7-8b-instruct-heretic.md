# lily4093-ai/EXAONE-3.5-7.8B-Instruct-heretic

## Resumen

EXAONE-3.5-7.8B-Instruct-heretic es una variante "abliterated" (sin censura) del modelo EXAONE-3.5-7.8B-Instruct desarrollado originalmente por LG AI Research (LGAI-EXAONE). La modificación la firma el usuario lily4093-ai y se ha generado con la herramienta Heretic v2.1.0, que aplica una tecnica de ablacion de direcciones en el espacio de activaciones para eliminar el comportamiento de rechazo (refusal) sin reentrenar los pesos. El resultado se exporta en safetensors en bfloat16.

El modelo base es un transformer decoder-only de 7.818.448.896 parametros (aproximadamente 7,8 mil millones), entrenado por LG para tareas conversacionales y de razonamiento en coreano e ingles. Esta variante conserva la arquitectura y el tokenizador del original, por lo que es compatible con la libreria transformers y con el codigo personalizado (`custom_code`) que requiere EXAONE.

La relevancia de esta ficha radica en que documenta una intervencion quirurgica sobre un modelo de licencia restrictiva: el autor reporta una reduccion de rechazos de 98/100 a 6/100 en el conjunto `mlabonne/harmful_behaviors`, con una divergencia KL de 0,0755 respecto al original sobre `mlabonne/harmless_alpaca`. Es, por tanto, un caso de estudio util para quien evalue tecnicas de abliteration y sus compromisos entre supresion de rechazos y preservacion de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (EXAONE 3.5), con codigo personalizado en transformers |
| Parametros totales | 7.818.448.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat16 (pesos originales); GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0 en repo separado |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | EXAONE AI Model License Agreement (license: other, license_name: exaone) |
| Formato de pesos | safetensors (bfloat16); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de EXAONE 3.5, un transformer decoder-only denso de 7,8 mil millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del corpus ni las fases de alineacion (RLHF/DPO) del modelo original; esos datos corresponden a la model card de LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct y no se reproducen aqui.

La innovacion de esta variante es el proceso de abliteration con Heretic v2.1.0, que emplea Arbitrary-Rank Ablation (ARA). Los hiperparametros declarados son: `start_layer_index` 0, `end_layer_index` 25, `preserve_good_behavior_weight` 0,7819, `steer_bad_behavior_weight` 0,0004, `overcorrect_relative_weight` 0,1166 y `neighbor_count` 3. El checkpoint publicado corresponde al ensayo 64 de 100, seleccionado de un frente de Pareto por minimizar el desplazamiento de distribucion. No hubo reentrenamiento: solo se modifican las activaciones en el rango de capas indicado.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Razonamiento y respuesta a instrucciones heredados del modelo base EXAONE-3.5-7.8B-Instruct.
- Supresion del comportamiento de rechazo: 6/100 rechazos frente a 98/100 del original en `mlabonne/harmful_behaviors`.
- Preservacion de capacidades benignas: divergencia KL de 0,0755 sobre `mlabonne/harmless_alpaca`, lo que el autor describe como "near-lossless".
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base; no se documenta en esta variante).
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteration: comparar el comportamiento del modelo con el original en conjuntos de evaluacion de rechazos y de capacidades benignas, usando la divergencia KL reportada como metrica de referencia.
- Generacion creativa sin filtros: redaccion de ficcion, guiones o dialogos con tematicas sensibles donde el modelo base rechazaria la peticion, manteniendo el idioma coreano o ingles.
- Evaluacion de robustez y red-teaming: usar la variante como sujeto de pruebas para medir la eficacia de clasificadores de seguridad y guardrails en produccion.
- Analisis de sesgos y contenido: estudiar como cambia la distribucion de respuestas tras la ablacion en capas 0-25, comparando con el checkpoint original.
- Despliegue local en cuantizacion GGUF: ejecutar Q4_K_M o Q5_K_M en hardware de consumo para prototipos conversacionales en coreano/ingles sin depender de API.
- Docencia y divulgacion: ilustrar en talleres como una intervencion de bajo coste (sin reentrenamiento) altera el comportamiento de rechazo de un LLM alineado.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de abliteration del autor:

| Metrica | Original | Heretic (ensayo 64) |
|---|---:|---:|
| Rechazos en `mlabonne/harmful_behaviors` | 98 / 100 | 6 / 100 |
| Divergencia KL en `mlabonne/harmless_alpaca` | 0,0000 | 0,0755 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 15,6 GB solo para pesos (tamano del repo), mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en GGUF: Q4_K_M en torno a 5 GB, Q5_K_M en torno a 6 GB, Q6_K en torno a 7 GB y Q8_0 en torno a 9 GB (estimaciones a partir del numero de parametros; no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090/4090 o GPUs con 8-12 GB para cuantizaciones GGUF bajas.
- Cabe en GPU de consumo: si, en cuantizaciones GGUF Q4_K_M a Q8_0; en bfloat16 requiere 24 GB o mas.
- Opciones de despliegue: transformers (con `trust_remote_code=True` por el `custom_code`), llama.cpp u Ollama para los GGUF. vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| EXAONE-3.5-7.8B-Instruct-heretic (este) | 7,82 B | no disponible | ko, en | EXAONE (other) | Abliterated con Heretic v2.1.0, 6/100 rechazos, KL 0,0755 |
| LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct | 7,82 B | no disponible | ko, en | EXAONE (other) | Modelo base alineado, 98/100 rechazos |
| Otras variantes abliterated de la familia EXAONE | no disponible | no disponible | ko, en | EXAONE (other) | No documentadas en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo de forma deliberada: el modelo puede generar contenido danino, ilegal o inseguro que el original bloquearia. No es apto para produccion orientada al publico sin guardrails externos.
- La licencia EXAONE AI Model License Agreement es restrictiva y distinta de las licencias open source permisivas; el uso comercial esta sujeto a sus terminos, que deben revisarse antes de cualquier despliegue. La variante hereda la licencia del modelo base.
- Solo se declaran coreano e ingles; el rendimiento en castellano no esta evaluado y no debe asumirse.
- La longitud de contexto no se documenta en la informacion disponible; no se debe asumir la del modelo base sin verificarla.
- La divergencia KL de 0,0755 indica un cambio medible en la distribucion de respuestas; puede haber degradacion sutil en tareas benignas no cubiertas por `mlabonne/harmless_alpaca`.
- El checkpoint procede de un unico ensayo (64 de 100) seleccionado por criterio de Pareto; no hay validacion independiente de terceros.
- Riesgo de alucinacion: inherente a los LLM de 7,8 B; no se han publicado evaluaciones de factualidad para esta variante.
- El repo tiene 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lily4093-ai/EXAONE-3.5-7.8B-Instruct-heretic
- Repositorio GGUF: https://huggingface.co/lily4093-ai/EXAONE-3.5-7.8B-Instruct-heretic-GGUF
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Licencia EXAONE: LICENSE (referenciada en el repo del modelo base)
