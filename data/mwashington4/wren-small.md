# mwashington4/wren-small

## Resumen

Wren Small es un adaptador LoRA publicado por el usuario mwashington4 sobre el modelo base thinkingmachines/Inkling-2-Small, un transformer MoE de 594.000 millones de parametros totales y 17.000 millones activos con licencia Apache-2.0. El adaptador esta especializado en la redaccion de dos formularios concretos de informes gubernamentales (un brief ejecutivo y un registro de caso) a partir de hechos y texto normativo literal proporcionados en el prompt.

El modelo resuelve el problema del cumplimiento de plantilla y el anclaje de hechos en la redaccion regulatoria: no es una fuente de conocimiento, sino un formateador que reorganiza y cita datos suministrados por el usuario. Se entrena con LoRA (rango 16, alpha 32, modulos all-linear) mediante el servicio Tinker, con 150 tareas sinteticas y 495.012 tokens de entrenamiento.

Es relevante ahora porque demuestra un patron de bajo coste para especializar un MoE grande en tareas de formato fijo con datos publicos, aunque se publica explicitamente como artefacto de investigacion y no para produccion. El repositorio contiene solo el adaptador (8,4 GB), y requiere el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Inkling-2-Small) con adaptador LoRA |
| Parametros totales | 594B (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | 17B (modelo base) |
| Longitud de contexto | 64K (contexto de entrenamiento del base) |
| Tipos de cuantizacion | El adaptador se publica en safetensors (PEFT) y en GGUF F16; el base admite cuantizaciones GGUF de la comunidad (172-631 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) y GGUF (`wren-small-lora-f16.gguf`, 9,59 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Small, un modelo MoE de 594B parametros totales con 17B activos y contexto de entrenamiento de 64K. La adaptacion se realiza mediante LoRA con rango 16, alpha 32, modulos objetivo `all-linear`, sin bias y dropout 0, con perdida de entropia cruzada calculada solo sobre los tokens del asistente (los tokens del prompt estan enmascarados).

El entrenamiento se ejecuto el 16 de diciembre de 2026 con 150 tareas, 2 epocas, batch 8, tasa de aprendizaje 2e-4, semilla 11 y 38 pasos de optimizador, acumulando 495.012 tokens. La perdida paso de 0,7079 en el paso 1 a 0,0216 al final. Los datos son exclusivamente publicos: tareas sinteticas construidas a partir de estatutos y normas estatales publicas, combinadas con licenciatarios, productos y eventos inventados. No hay etiquetas humanas de referencia; los documentos de referencia se generaron con plantillas y la evaluacion es automatizada.

La plantilla de chat es la del base Inkling renderizada con `reasoning_effort="low"`, y el token de parada es `<|content_model_end_sampling|>` (id 200006). El modelo no se entreno con niveles de esfuerzo de razonamiento superiores.

## Capacidades

- Generacion de texto en ingles con adherencia estricta a dos plantillas de informe gubernamental: brief ejecutivo y registro de caso.
- Brief ejecutivo: documento front-loaded sin encabezados, frase de recomendacion fija en primera persona, tablas de hallazgos, cronologia y mapeo de reglas, con limite de dos paginas.
- Registro de caso: etiquetas de campo `Synopsis:`, `Narrative:` y `Potential Violations:`, sin encabezados Markdown, solo hechos.
- Anclaje de hechos: reutiliza literalmente los hechos y el texto normativo suministrados en el prompt, sin inventar fechas, numeros de licencia ni citas.
- Cumplimiento de formato y restricciones de estilo (por ejemplo, prohibicion de em-dashes en el prompt de uso).
- No dispone de tool calling, capacidades de agente, vision ni audio segun la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Redaccion de briefs ejecutivos para agencias publicas: el adaptador toma una tabla de hechos y texto normativo literal y produce un documento de dos paginas con recomendacion, cronologia y mapeo de reglas, adecuado para evaluar adherencia a plantilla en entornos de investigacion.
- Generacion de registros de caso regulatorios: a partir de hechos estructurados y disposiciones citadas, produce un registro con campos fijos (`Synopsis:`, `Narrative:`, `Potential Violations:`) sin encabezados, util para estudiar consistencia de formato.
- Investigacion sobre cumplimiento de formularios: permite medir con metricas automatizadas (form compliance, fact coverage) como un adaptador LoRA reduce la variabilidad de formato frente al modelo base.
- Evaluacion de anclaje de hechos (grounded rewriting): sirve para estudiar si un modelo reutiliza fielmente hechos y citas suministrados sin introducir informacion nueva, con la similitud de caracteres como metrica de reproduccion.
- Reproduccion de recetas de fine-tuning con Tinker: el detalle de hiperparametros (rango, alpha, pasos, tokens, semilla) permite replicar el entrenamiento y comparar configuraciones.
- Despliegue en llama.cpp para pruebas locales: el adaptador GGUF F16 se aplica con `--lora` sobre cualquier cuantizacion GGUF de Inkling-2-Small (llama.cpp b12855 o superior) sin necesidad de fusionar pesos.
- Analisis de cumplimiento normativo asistido (solo investigacion): con hechos y texto legal en el prompt, el modelo puede servir de base para prototipos de borradores sujetos a revision humana, nunca como asesoramiento legal.

## Benchmarks y rendimiento

Evaluacion en el conjunto reservado de 30 tareas (nunca vistas en entrenamiento), con puntuacion automatizada de comprobaciones de formulario y anclaje de hechos:

| Metrica | Modelo base | Adaptador |
|---|---:|---:|
| Cumplimiento de formulario | 100,0 | 100,0 |
| Cobertura de hechos | 98,2 | 100,0 |
| Ajustada (combinada) | 99,3 | 100,0 |

Segunda lectura sobre un instrumento congelado de 24 tareas (base / adaptador): formulario 100,0 / 100,0; cobertura de hechos 97,9 / 96,1; ajustada 99,2 / 98,5.

Comprobacion de reproduccion en el reentrenamiento del 16 de diciembre (30 tareas reservadas, similitud de caracteres con el texto de referencia): media del adaptador 0,953 (minimo 0,661, maximo 1,000) frente a media del base 0,159. Ningun registro supero las 800 palabras y no se detectaron bucles de repeticion con los ajustes de muestreo indicados (temperatura 0,2, penalizacion de repeticion 1,15, maximo 2.600 tokens, una muestra por tarea).

Estas cifras son heuristicas automatizadas sobre tareas sinteticas y no constituyen evaluacion humana ni demuestran precision legal o generalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base de 594B parametros. Las cuantizaciones GGUF de la comunidad ocupan entre 172 y 631 GB cada una.
- GPU recomendadas: no disponible de forma explicita; por el tamano del base (594B) se requiere un despliegue multi-GPU de clase centro de datos (A100, H100 o superior), aunque la informacion no lo confirma.
- GPU de consumo: no cabe en GPU de consumo en cuantizaciones completas del base; el adaptador GGUF F16 (9,59 GB) se aplica sobre cuantizaciones del base, no lo sustituye.
- Opciones de despliegue: PEFT + transformers (`PeftModel.from_pretrained`), llama.cpp (b12855 o superior) con `--lora` sobre GGUF del base. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wren Small (adaptador) | LoRA r16 sobre base de 594B (17B activos) | 64K | Redaccion de informes regulatorios en dos plantillas | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Inkling-2-Small (base) | 594B totales, 17B activos | 64K | Modelo generalista MoE | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores especializados comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Evaluacion exclusivamente automatizada: conjunto reservado pequeno (30 tareas), una muestra por tarea a temperatura 0,2, sin revision humana con rubrica ni acuerdo entre anotadores.
- Dependiente del prompt: requiere los hechos y el texto normativo literal en el prompt; el uso a libro cerrado esta fuera de alcance. El adaptador no corrige entradas faltantes o incorrectas.
- No es una fuente de hechos: formatea y ancla hechos suministrados; no debe usarse para asesoramiento legal, determinaciones de licencia o cumplimiento.
- Fuera de alcance el despliegue en produccion segun la propia model card.
- Solo ingles; no hay soporte multilingue.
- Entrenado solo con `reasoning_effort="low"`; no se entreno con niveles superiores de razonamiento.
- Datos de entrenamiento sinteticos con licenciatarios, productos y eventos inventados; no hay etiquetas humanas de referencia.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el prompt exige no inventar hechos, fechas, numeros de licencia ni citas.
- Licencia Apache-2.0 permite uso comercial, pero la model card restringe el uso previsto a investigacion y evaluacion.
- El repositorio contiene solo el adaptador (8,4 GB); no se publican cuantizaciones fusionadas completas del base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mwashington4/wren-small
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Adaptador GGUF para llama.cpp: https://huggingface.co/mwashington4/wren-small-lora-gguf
- Servicio de fine-tuning Tinker: no disponible (solo se menciona en la model card)
