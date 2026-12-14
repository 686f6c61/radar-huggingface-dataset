# JasonKrijgsman/gemma-4-26b-a4b-halo-swe

## Resumen

Gemma 4 26B-A4B Halo SWE es un adaptador LoRA de tipo PEFT publicado por JasonKrijgsman sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de mezcla de expertos con 26.000 millones de parametros totales y 4.000 millones activos por token. El adaptador esta especializado en ingenieria de software a nivel de repositorio en Python, dentro de un contrato estricto de 9 herramientas y un sandbox Docker offline, con un maximo de 20 llamadas a herramientas por sesion y un presupuesto de 5 minutos. Se presenta como artefacto de la competicion White Circle Halo (track `ft-gemma`).

El modelo resuelve el problema de convertir un modelo generalista en un agente de reparacion de codigo que emite ediciones quirurgicas de ficheros mediante la herramienta `edit_file`, en lugar de reescribir ficheros completos. Para ello se entrena en dos etapas: un SFT de rango 16 sobre 746 trayectorias auditadas de reparacion en 493 repositorios Python, y un refinamiento con GRPO offline sobre grupos de rollouts cortos de 3 llamadas a herramientas, puntuados por un scorer de integridad, seguridad y calidad.

Es relevante ahora porque documenta un pipeline completo de post-entrenamiento de agentes SWE con verificacion por tests JUnit, invariantes anti-leak y evaluacion en repositorios no vistos. Ademas incluye un juez de parches de un solo token con AUROC medido, lo que permite filtrar candidatos sin ejecutar Docker. La licencia es Apache 2.0, aunque hereda las condiciones del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) sobre `google/gemma-4-26B-A4B-it`; adaptador LoRA PEFT de rango 16 sobre `q_proj`, `k_proj`, `v_proj`, `o_proj` |
| Parametros totales | 26.000 millones (modelo base); el adaptador LoRA ocupa 0,1 GB en el repositorio |
| Parametros activos | 4.000 millones por token (MoE del modelo base) |
| Longitud de contexto | 32.768 tokens en servicio (`max_model_len = 32768`); `max_prompt = 30464` y `max_comp = 4096` en entrenamiento |
| Tipos de cuantizacion | No disponible (el autor sirve en `bfloat16`; no se documentan GGUF ni AWQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (sujeta a los terminos del modelo base Gemma) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer MoE con 26.000 millones de parametros totales y 4.000 millones activos por token. El LoRA de la etapa 1 tiene rango 16 sobre las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`, entrenado con `lora_alpha = 32` pero servido con `lora_alpha = 6`, lo que da una escala efectiva de 0,375. Se entrena durante 1 epoca con `lr = 2.0e-4`, schedule coseno, batch efectivo 4, `max_length = 16384` y `attn_implementation = sdpa`, sobre 746 filas de reparacion auditadas por White Circle en 493 repositorios Python, supervisando exclusivamente los spans de llamada a `edit_file` y su respuesta de herramienta.

La etapa 2 aplica GRPO offline sobre 600 situaciones SWE bifurcadas a mitad de episodio, generando 4.800 ramas de 3 llamadas a herramientas en sandbox sobre Modal B200. De los 406 grupos emitidos, 250 resultaron no degenerados. Cada rama se evalua con tests `pytest --junitxml` en un contenedor sellado y con el `WhiteCircleScorer`, que aplica 7 politicas de integridad, seguridad y calidad. Los hiperparametros incluyen `loss_type = dapo`, `advantage_method = quantile_norm`, `kl_beta = 0.05`, `lr = 3.0e-5`, `gradient_accumulation_steps = 8` y `drop_degenerate_groups = true`. El adaptador compuesto se fusiona algebraicamente a rango 32 sobre el modelo base para que los kernels Punica de vLLM sirvan la politica de dos etapas en un unico adaptador. El coste de computo de la etapa 2 fue de 2.824,7 segundos en una B200, aproximadamente 4,90 USD.

Como experimento adicional se entrena un juez de parches de rango 16 sobre 7.668 filas de verificacion de parches de menos de 4.000 tokens en 1.456 repositorios, sin solapamiento con los conjuntos de evaluacion. Este juez eleva el AUROC de 0,5486 a 0,7782 en 200 repositorios no vistos y de 0,7017 a 0,8816 en `external124`.

## Capacidades

- Generacion de codigo y reparacion de repositorios Python a nivel de fichero mediante la herramienta `edit_file`.
- Razonamiento multi-paso con modo thinking activado (`enable_thinking = true`) y presupuesto de 1.024 tokens de pensamiento.
- Tool calling estructurado sobre un contrato fijo de 9 herramientas, con un maximo de 20 llamadas por sesion.
- Comportamiento de agente SWE: lectura del repositorio, localizacion del fallo, edicion quirurgica y verificacion por tests.
- Capacidad de juez de parches de un solo token para filtrar candidatos sin ejecutar el sandbox (variante `patch-judge`).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision ni de audio en el adaptador.

## Casos de uso

- Reparacion automatica de issues en repositorios Python: el adaptador emite ediciones quirurgicas de ficheros en lugar de reescrituras completas, lo que reduce el diff y facilita la revision humana en pull requests generadas automaticamente.
- Agente de CI/CD para corregir tests fallidos: dado un fallo de `pytest`, el modelo localiza el fichero afectado, aplica `edit_file` y verifica la correccion dentro del limite de 20 llamadas a herramientas.
- Migracion y refactorizacion acotada: con contexto de 32.768 tokens puede leer varios ficheros de un modulo y aplicar cambios coherentes en las proyecciones de atencion del codigo objetivo.
- Filtrado previo de candidatos con el juez de parches: la variante `patch-judge` con AUROC de 0,7782 permite descartar parches invalidos antes de ejecutar el sandbox Docker, ahorrando coste de computo.
- Evaluacion de agentes SWE en entornos controlados: el contrato offline de Docker y la verificacion por JUnit XML lo hacen adecuado para benchmarks reproducibles de reparacion de codigo.
- Asistente de desarrollo integrado en IDE: con tool calling estructurado y modo thinking, puede proponer ediciones puntuales y explicar el razonamiento antes de aplicarlas.
- Generacion de parches en lote sobre repositorios no vistos: los resultados en `external124` (26,00 de 124 en Best-of-3) indican utilidad como generador de candidatos para revision posterior.

## Benchmarks y rendimiento

| Benchmark | Tareas / repositorios | Resultado |
|---|---|---|
| Episodios completos de 270 tareas, `wcmax-a6` (modelo final enviado) | 270 tareas | 120 de 270 resueltas |
| Episodios completos de 270 tareas, `v8-stepb-pol-a32` (etapa 2) | 270 tareas | 121 de 270 resueltas, 27 menos agotamientos de 20 llamadas |
| Juez de parches, repositorios no vistos | 200 repositorios, 1.533 parches | AUROC 0,7782 (frente a 0,5486 del base) |
| Juez de parches, `external124` | 124 repositorios, 744 ejecuciones | AUROC 0,8816 (frente a 0,7017 del base) |
| Best-of-3 en `external124` con `wcmax-a6` | 124 tareas | 26,00 de 124 |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible. La model card trunca la tabla de benchmarks de episodios completos en el punto de comparacion con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en `bfloat16` requiere aproximadamente 52 GB solo para pesos, mas cache KV para 32.768 tokens; en cuantizacion de 4 bits se situaria en torno a 13-15 GB para pesos, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: B200 para entrenamiento (usada por el autor); A100 80 GB o H100 80 GB para inferencia en `bfloat16` con contexto completo.
- GPU de consumo: no cabe en RTX 4090 de 24 GB en `bfloat16`; requeriria cuantizacion no documentada por el autor.
- Despliegue: vLLM 0.32.0 con kernels Punica para el adaptador compuesto de rango 32; el adaptador PEFT es compatible con la libreria `peft` y `trl`.
- Latencia y throughput: no disponibles; el autor solo reporta tiempos de entrenamiento (2.824,7 s en una B200 para la etapa 2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B Halo SWE (este) | 26B totales, 4B activos | 32.768 | Agente SWE Python con LoRA SFT + GRPO offline | Apache 2.0 | Hugging Face, 0 descargas |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales, 4B activos | No disponible | Modelo generalista instruido | Terminos Gemma | Hugging Face |
| Agentes SWE open source de referencia | No disponible | No disponible | Reparacion de repositorios | Variable | No disponible |

No se dispone de datos de benchmarks comparativos con otros agentes SWE en la informacion proporcionada, por lo que la comparacion de rendimiento queda como no disponible.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para Python y para el contrato de 9 herramientas del sandbox Halo; fuera de ese contrato el comportamiento puede degradarse.
- Solo soporta ingles segun la model card.
- El modelo final enviado (`wcmax-a6`) resuelve 120 de 270 tareas, por lo que la tasa de exito es inferior al 45 por ciento; no debe usarse sin verificacion humana o por tests.
- La etapa 2 no demostro una mejora probada en tasa de resolucion de episodios completos, solo una reduccion de agotamientos de llamadas.
- Riesgo de alucinacion en la localizacion de fallos y en ediciones sobre ficheros no vistos; la verificacion por JUnit XML es imprescindible en produccion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa independiente.
- La licencia Apache 2.0 del adaptador no exime del cumplimiento de los terminos de uso del modelo base Gemma de Google.
- El limite de 20 llamadas a herramientas y 5 minutos por sesion condiciona los casos de uso; tareas de mayor alcance requeriran particionado.
- No se documentan sesgos especificos; al derivar de Gemma, hereda los sesgos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JasonKrijgsman/gemma-4-26b-a4b-halo-swe
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Framework White Circle Halo: https://github.com/whitecircle/halo
- Dataset de post-entrenamiento: https://huggingface.co/datasets/JasonKrijgsman/halo-gemma4-swe-posttrain
- Dataset de evaluacion externa: https://huggingface.co/datasets/JasonKrijgsman/halo-gemma4-external124-eval
