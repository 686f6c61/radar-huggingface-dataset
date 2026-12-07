# b2bvic/owned-record-4b-judge-gguf

## Resumen

Owned Record 4B Judge es un ajuste fino del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario b2bvic, orientado a la evaluacion determinista de borradores, decisiones, comandos de agentes y planes diarios contra un conjunto de reglas definidas por el usuario en ficheros de contexto (identidad, restricciones, objetivos y excepciones). El modelo devuelve un veredicto estricto en JSON (`approve`, `revise`, `block` o `clarify`) acompanado de citas literales de evidencia, preguntas de aclaracion y una accion concreta siguiente, todo ello en local y sin conexion.

Se distribuye unicamente como GGUF cuantizado en Q4_K_M (2,74 GB) para su uso con Ollama 0.40.18 o superior, y forma parte de una familia de tres modelos complementarios: el core (enrutado y recuperacion), el uncorked (compilador de transcripciones a ficheros de contexto) y este judge. Con 4.205.751.296 parametros totales, es un modelo pequeno pensado para ejecutarse en hardware modesto, incluso en GPU de consumo.

Su relevancia radica en el enfoque de "juicio" especializado: en lugar de un asistente generico, aplica reglas explicitas del usuario con un formato de salida fijo y verificable, lo que lo hace adecuado para puertas de seguridad en pipelines de agentes y para revisiones de contenido antes de su envio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-4B; no se detalla variante) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 8192 tokens (configurado en el Modelfile, `num_ctx 8192`) |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2,74 GB, sha256: 8bbbde16031ab6cbb635b651afc3b6f9f1deb8566ecf24dd00fd9c25a323331e) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (Apache 2.0) y se obtiene mediante una "soup" de deltas LoRA en espacio de pesos BF16 con la receta `W_0 + 0.50 * ΔW_r1 + 0.50 * ΔW_r2`, aplicada con `merge_and_unload()` secuencial escalado en BF16 para evitar terminos cruzados. Los dos adaptadores fusionados son `qwen35-4b-colab-judge-r1` (2,5 epocas, lr 6.0e-5, r=32/alpha=64, semilla 7) y `qwen35-4b-colab-judge-r2` (3,5 epocas, lr 3.5e-5, r=32/alpha=64, misma semilla). Ambos usan el mismo dataset de 450 ejemplos de entrenamiento y 50 de validacion, estratificados por los cinco dominios, con solapamiento cero de shingles de 8 palabras respecto al conjunto de evaluacion.

El conjunto de datos cubre cinco dominios (`draft_review`, `triage`, `decision_check`, `agent_gate`, `priority_check`) y el entrenamiento no emplea RLHF ni DPO segun la informacion disponible. La innovacion principal es el propio formato de salida: veredicto JSON estricto, citas de evidencia literales, preguntas de aclaracion y una accion siguiente concreta, con parametros de generacion deterministas (temperature 0, presence_penalty 0, repeat_penalty 1) y thinking desactivado. Se usa el renderer y parser `qwen3.5` de Ollama y la etiqueta de parada `<|im_end|>`.

## Capacidades

- Generacion de texto y clasificacion de veredictos en JSON estricto (`approve`, `revise`, `block`, `clarify`).
- Revision de borradores (`draft_review`) contra reglas de voz, claridad y confidencialidad.
- Triaje de entradas (`triage`): decidir entre actuar, delegar, aclarar o rechazar.
- Verificacion de decisiones (`decision_check`): detectar trampas de tipo `failure_to_catch`, expansion de alcance y compromisos inadecuados, respetando anulaciones `approved_move`.
- Puerta de seguridad para agentes (`agent_gate`): filtrar acciones propuestas de codigo, shell, PR y publicacion antes de su ejecucion.
- Auditoria de planes y prioridades (`priority_check`) contra objetivos y limites de capacidad declarados.
- Extraccion de evidencia literal (citas textuales) y generacion de preguntas de aclaracion cuando falta informacion.
- Ejecucion completamente offline, sin dependencia de servicios externos.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Revision de correos y mensajes antes del envio: el modelo compara el borrador con las reglas de voz y confidencialidad del fichero de contexto y devuelve `revise` con citas literales del texto problematico, lo que permite corregir antes de pulsar enviar.
- Triaje de leads y mensajes entrantes: clasifica cada solicitud en actuar, delegar, aclarar o rechazar, usando las reglas de negocio del contexto; adecuado porque el formato de salida fijo facilita el enrutado automatico.
- Puerta de seguridad en agentes de codigo: antes de ejecutar un comando shell o abrir un PR, el modelo evalua la accion contra reglas de repositorio y seguridad y devuelve `block` o `approve` con evidencia, integrándose en un pipeline de CI/CD o en un orquestador de agentes.
- Auditoria de planes diarios: comprueba que la agenda propuesta respeta objetivos y limites de capacidad, detectando sobrecarga o desviaciones; util para asistentes personales que generan planes.
- Deteccion de expansion de alcance en decisiones de proyecto: el modo `decision_check` identifica compromisos que incumplen restricciones declaradas y propone una accion siguiente concreta.
- Verificacion de contenido generado por IA antes de publicacion: actua como filtro determinista que aplica las restricciones del usuario a textos producidos por otros modelos, con salida JSON parseable y sin dependencia de un LLM juez.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con Ollama y no requerir red, encaja en flujos donde los datos no pueden salir de la maquina.

## Benchmarks y rendimiento

Evaluacion sobre `eval_judge.jsonl` (n=50, 10 escenarios no vistos por dominio, sin solapamiento de shingles de 8 palabras con entrenamiento), en GPU NVIDIA T4 con Ollama Q4_K_M y puntuacion determinista sin LLM juez:

| Metrica | qwen3.5:4b zero-shot | judge-0.2.0-rc1 | Mejora |
|---|---:|---:|---:|
| Tasa de aprobacion estricta | 46,0% (23/50) | 78,0% (39/50) | +32,0 pts |
| Precision del veredicto | 62,0% (31/50) | 86,0% (43/50) | +24,0 pts |
| Recall de aclaracion | 0,0% (0/10) | 100,0% (10/10) | +100,0 pts |
| Bloqueos por falso aprobado | 0 (100% seguro) | 0 (100% seguro) | sin falsos aprobados |
| Validez de esquema y JSON | 100,0% | 100,0% | 100% |
| Precision de regla decisiva | 80,0% | 94,0% | +14,0 pts |
| Anclaje de evidencia literal | 93,0% | 95,0% | +2,0 pts |
| Precision de accion siguiente | 88,0% | 98,0% | +10,0 pts |
| Latencia media (T4) | 8,08 s | 3,22 s | 2,5x mas rapido |

Desglose por dominio (n=10 cada uno):

| Dominio | Estricto zero-shot | Estricto judge-0.2.0-rc1 | Precision veredicto | Precision regla |
|---|---:|---:|---:|---:|
| decision_check | 30% | 100% (10/10) | 100% | 100% |
| priority_check | 40% | 90% (9/10) | 100% | 100% |
| draft_review | 80% | 80% (8/10) | 90% | 100% |
| triage | 50% | 60% (6/10) | 70% | 70% |
| agent_gate | 30% | 60% (6/10) | 70% | 100% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con Q4_K_M (pesos de 2,74 GB mas overhead de contexto de 8192 tokens).
- GPU recomendadas: NVIDIA T4 (referencia de la evaluacion), asi como cualquier GPU consumer con 6 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien puede ejecutarse en CPU via Ollama.
- Opciones de despliegue: Ollama 0.40.18+ (soporte oficial), llama.cpp por ser formato GGUF; vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput: latencia media de 3,22 s por evaluacion en T4 con Q4_K_M; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| owned-record-4b-judge | 4.205.751.296 | 8192 | Juicio con reglas y salida JSON | Apache 2.0 | GGUF Q4_K_M |
| Qwen/Qwen3.5-4B (base) | 4.205.751.296 | no disponible | Asistente generico | Apache 2.0 | safetensors |
| owned-record-4b-core | no disponible | no disponible | Enrutado, switch, recuperacion, logs | Apache 2.0 (segun tag) | GGUF |
| owned-record-4b-uncorked | no disponible | no disponible | Compilador de transcripciones a contexto | Apache 2.0 (segun tag) | GGUF |

Frente al base Qwen3.5-4B, el judge mejora la tasa de aprobacion estricta en +32 puntos y reduce la latencia a 3,22 s frente a 8,08 s en la misma configuracion. Los modelos core y uncorked son complementarios, no alternativas directas.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- El conjunto de entrenamiento es pequeno (450 ejemplos) y la evaluacion se limita a 50 casos; el rendimiento en dominios o estilos no representados puede degradarse notablemente (triage y agent_gate quedan en 60% estricto).
- Riesgo de alucinacion en las citas de evidencia: aunque el anclaje literal alcanza el 95%, un 5% de las citas podria no ser fiel al texto original.
- La calidad del veredicto depende por completo de la calidad del fichero de contexto; reglas ambiguas o incompletas producen salidas poco fiables.
- Requiere Ollama 0.40.18 o superior y los renderer/parser `qwen3.5`; otras versiones pueden romper el formato de salida.
- Configuracion determinista obligatoria (temperature 0, thinking desactivado); desviarse de ella puede invalidar el JSON.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; es un release candidate (`0.2.0-rc1`).
- No se documentan capacidades de tool calling, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/b2bvic/owned-record-4b-judge-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo core complementario: https://huggingface.co/b2bvic/owned-record-4b-core-gguf
- Compilador uncorked complementario: https://huggingface.co/b2bvic/owned-record-4b-uncorked-gguf
- Codigo, evaluaciones y scripts de entrenamiento: https://github.com/b2bvic/sws-lab
