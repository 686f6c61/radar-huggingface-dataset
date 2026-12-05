# krishbhensdadia31/ACAN-v1.0-RC1

## Resumen

ACAN v1.0-RC1 (Autonomous Context-Aware AI Narration Engine) es un adaptador LoRA de generacion de texto afinado sobre Qwen3-0.6B, desarrollado por el usuario krishbhensdadia31. Su proposito es actuar como una capa intermedia entre un texto fuente y un sistema de sintesis de voz (TTS) externo: recibe texto plano y devuelve una narracion enriquecida, coherente y adaptada al contexto, que despues se envia a un motor TTS. No genera audio por si mismo; su salida es siempre texto.

El modelo se distribuye como adaptador PEFT (40,42 MB) sobre el modelo base Qwen/Qwen3-0.6B, que debe descargarse por separado en la primera inferencia. Incluye un modulo Python local (`acan`) con modos de narracion autonomo y contextual, salvaguardas heuristicas activadas por defecto y soporte para CPU y CUDA. El limite de tokens de entrada es de 2.048, incluyendo el prompt.

Es relevante como ejemplo de especializacion de un modelo pequeno (0,6B) mediante LoRA para una tarea concreta de preprocesamiento de habla, con una evaluacion pareada frente a su modelo base. No obstante, se trata de un candidato de investigacion (RC1) sin licencia publica declarada y con autorizacion de distribucion comercial pendiente, por lo que no es apto para produccion sin resolver antes esos aspectos legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA |
| Parametros totales | 0,6B (modelo base); adaptador LoRA de 40,42 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrada (incluyendo prompt) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (distribucion comercial pendiente de autorizacion) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

ACAN se construye sobre Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parametros, mediante fine-tuning con LoRA. El adaptador resultante pesa 40,42 MB y se carga a traves de la libreria PEFT. El modelo se distribuye como modulo Python local (`acan`), no como paquete PyPI, e incluye scripts de verificacion (`verify.py`) y ejemplo (`example.py`), junto con un fichero `config/prompts.json` que define las acciones soportadas en el modo de narracion contextual.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que la revision historica del modelo base es desconocida. La innovacion principal es el enfoque de tarea: una capa dedicada de generacion de narracion entre el texto fuente y el TTS, con dos modos (autonomo y contextual) y salvaguardas heuristicas que pueden reintentar la generacion una vez. El modelo no realiza truncamiento silencioso de la entrada.

## Capacidades

- Generacion de texto orientada a narracion: transforma texto fuente en narracion natural y coherente para TTS.
- Dos modos de narracion: autonomo (`generate`) y contextual (`generate_contextual`), con acciones definidas en `config/prompts.json`.
- Preservacion factual: la evaluacion reporta 97,71% de hechos requeridos preservados (171/175).
- Adherencia contextual: mejora del 25,26% relativa en "Action Adherence" frente al modelo base.
- Salida en texto plano: no genera audio; la sintesis de voz es externa.
- Salvaguardas heuristicas activadas por defecto, con posibilidad de desactivarlas (`guarded=False`).
- Ejecucion local en CPU y CUDA, sin API de inferencia externa.
- Soporte offline con `local_files_only=True` si los ficheros estan en cache.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Preprocesamiento para audiolibros: el modelo convierte texto literario en narracion fluida y natural antes de pasarla a un TTS, mejorando la calidad final del audio sin cambiar el motor de sintesis.
- Accesibilidad y lectura asistida: transforma documentos o articulos en narraciones claras para usuarios con discapacidad visual, ajustando el tono y la estructura al contexto del texto fuente.
- Locucion automatizada de noticias: dado un texto periodistico, genera una version narrada con transiciones de seccion cuidadas (metrica "Section Transition Quality" de 4,83/5) apta para un TTS de boletin.
- Contenido educativo narrado: convierte material didactico en explicaciones habladas coherentes, con alta retencion de informacion (4,92/5 en "Information Retention").
- Generacion de guiones para asistentes de voz: produce respuestas narradas multi-seccion para dispositivos de voz, con salvaguardas que marcan revision humana (`review_required`) antes de la sintesis.
- Prototipado de pipelines TTS en local: al ejecutarse en CPU y sin API externa, permite integrar la capa de narracion en entornos de desarrollo o dispositivos sin GPU para pruebas de concepto.
- Investigacion en adaptacion de modelos pequenos: sirve como referencia para estudiar el efecto del fine-tuning LoRA especifico de tarea sobre un modelo de 0,6B, con una evaluacion pareada documentada.

## Benchmarks y rendimiento

Evaluacion pareada frente al modelo base Qwen3-0.6B, con escala de 1 a 5 (framework de revision por IA):

| Metrica | Qwen3-0.6B | ACAN v1.0-RC1 | Cambio relativo |
|---|---:|---:|---:|
| Factual Fidelity | 4,8333 | 4,9583 | +2,59% |
| Information Retention | 4,6667 | 4,9167 | +5,36% |
| Action Adherence | 3,9583 | 4,9583 | +25,26% |
| Narration Naturalness | 4,4167 | 4,8542 | +9,91% |
| Section Transition Quality | 4,3333 | 4,8333 | +11,54% |
| TTS Readiness | 4,6042 | 4,9167 | +6,79% |
| Coherence | 4,7708 | 4,9375 | +3,49% |
| Section Coverage | 5,0000 | 4,9167 | -1,67% |
| Puntuacion global | 4,6583 | 4,9167 | +5,55% |

Preservacion factual:

| Metrica | Qwen3-0.6B | ACAN v1.0-RC1 |
|---|---:|---:|
| Hechos requeridos preservados | 91,43% | 97,71% |
| Hechos preservados (recuento) | 160/175 | 171/175 |
| Hechos parcialmente preservados | 7 | 3 |
| Hechos omitidos | 7 | 1 |
| Hechos contradichos | 1 | 0 |
| Informacion no soportada mayor | 1 | 0 |
| Informacion no soportada menor | 1 | 2 |

Evaluacion estadistica: 48 ejemplos pareados, 96 salidas revisadas, 576 puntuaciones, 392 evaluaciones factuales, mejora media pareada de +0,2583, intervalo de confianza bootstrap del 95% [0,1208; 0,4083], estadistico de Wilcoxon de 64,5 con p = 0,000732 y 20.000 replicas bootstrap. ACAN igualo o supero al baseline en el 89,58% de los ejemplos pareados (24 superiores, 19 iguales, 5 inferiores).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo base de 0,6B en precision completa requiere aproximadamente 1,2-1,5 GB, y menos de 1 GB en cuantizacion de 8 bits o inferior (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; el autor solo confirma soporte para CUDA y CPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,6B, aunque el autor no lo confirma.
- Otros aceleradores (ROCm, Metal, etc.): no implementados segun la model card.
- Despliegue: modulo Python local `acan` con `from_pretrained`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se confirma que la inferencia en CPU local fue probada con exito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACAN v1.0-RC1 | 0,6B + LoRA | 2.048 | Narracion para TTS | no disponible | Hugging Face (repo privado/RC) |
| Qwen3-0.6B (base) | 0,6B | no disponible | Generacion general | licencia Qwen (incluida aparte) | Hugging Face (publico) |
| Otros adaptadores LoRA de narracion | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra su propio modelo base, Qwen3-0.6B, donde ACAN mejora en siete de ocho dimensiones evaluadas. No se dispone de comparaciones con otros modelos de narracion o adaptadores equivalentes.

## Limitaciones y advertencias

- Licencia no disponible: la distribucion publica y comercial esta pendiente de autorizacion segun `documentation/USAGE_NOTICE.md`; no debe publicarse hasta resolver derechos y licencia.
- Estado de investigacion (RC1): es un candidato de investigacion, no un modelo listo para produccion.
- Revision historica del modelo base desconocida, lo que dificulta la reproducibilidad.
- Las salvaguardas heuristicas no garantizan exactitud factual; todos los resultados deben revisarse antes de enviarlos al TTS, incluso sin flags detectados.
- Riesgo de alucinacion: la evaluacion registra informacion no soportada menor en 2 casos (frente a 1 del baseline), aunque no se detectaron contradicciones de hechos requeridos.
- Limitacion de contexto: 2.048 tokens de entrada incluyendo el prompt, insuficiente para documentos largos sin fragmentacion previa.
- Idiomas soportados no documentados; no se confirma el comportamiento multilingue.
- Solo soporta CPU y CUDA; otros aceleradores no estan implementados.
- La evaluacion se realizo con un framework de revision por IA sobre 48 ejemplos, muestra pequena que limita la generalizacion de los resultados.
- Dependencia de un entorno Python 3.11 con versiones de dependencias fijadas.

## Enlaces

- Hugging Face: https://huggingface.co/krishbhensdadia31/ACAN-v1.0-RC1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
