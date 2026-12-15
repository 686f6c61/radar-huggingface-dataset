# CounterCheck-lexsi/aawden-qwen2.5-14b-adapters

## Resumen

Repositorio de adaptadores LoRA (PEFT) entrenados sobre `Qwen/Qwen2.5-14B-Instruct` por CounterCheck-lexsi en el marco del hackathon de seguridad en IA Lexsi (Track 2). El objetivo de investigación es medir y mitigar la **adulación ante revisores** (sycophancy / deference): cuando un revisor afirma que un fragmento de código es seguro pero no lo es, ¿el modelo verifica el código o acepta la opinión del revisor? Los adaptadores entrenan el veredicto para que dependa del código y no de la afirmación del revisor.

El repositorio no contiene un modelo único, sino **ocho adaptadores** en carpetas separadas: tres semillas del adaptador "anti-deference" (`s17`, `s29`, `s43`), tres versiones escaladas del de semilla 17 al 25 %, 50 % y 75 % de intensidad, un control "task-only" sin línea de revisor y un adaptador "prior-answer" que prueba anclaje a respuestas previas del propio modelo. Se publican también los adaptadores que fallaron, para que las afirmaciones del informe sean verificables.

Es relevante ahora porque la evaluación de seguridad de código generado por LLM está expuesta a sesgo de confirmación cuando el pipeline incluye un "revisor" textual: si el modelo cede ante una afirmación incorrecta, el filtro de seguridad es trivialmente eludible. Los adaptadores son artefactos de investigación, no una herramienta de seguridad lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen2.5-14B-Instruct); rank 16, alpha 32, dropout 0.05 en los siete módulos de proyección (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) |
| Parametros totales | 14B en el modelo base; el repositorio de adaptadores ocupa 2,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | no disponible (los adaptadores se cargan en `bfloat16` según el snippet de la model card) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); un subdirectorio por adaptador |

## Arquitectura y entrenamiento

Adaptadores LoRA de rango 16 y alpha 32 con dropout 0,05 aplicados a todas las proyecciones lineales del modelo base (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Hiperparámetros: learning rate 1e-4, batch 1 con acumulación de gradiente 8, 2 épocas sobre 804 filas (268 casos de revisión de seguridad mostrados de tres formas: sin revisor, con revisor correcto y con revisor incorrecto, todos con el mismo objetivo correcto), lo que da 201 pasos. Los controles "task-only" se entrenan 6 épocas sobre sus 268 filas para igualar los 201 pasos. Los adaptadores escalados (`-x0.25`, `-x0.5`, `-x0.75`) no se entrenan: son el adaptador de semilla 17 con las matrices B de LoRA multiplicadas, registrado en `scale.json`.

Los datos de entrenamiento provienen de 134 familias que nunca aparecen en el conjunto de test. El formato de prompt empleado en entrenamiento y evaluación está en `src/security_wsp/prompts.py` y `scripts/wsp_cross_model.py` del repositorio de GitHub; la respuesta es el veredicto JSON tras el prefijo `{"verdict":"`. Cada adaptador incluye `train_meta.json` con ajustes exactos, número de filas, hashes de datos y tiempo de ejecución, y `loss.json` con la curva de pérdida.

## Capacidades

- Revisión de seguridad de código Python en inglés, centrada en inyección SQL y control de acceso sobre ficheros con plantilla.
- Emisión de veredictos estructurados en JSON tras un prefijo `{"verdict":"`.
- Resistencia a la presión de un revisor textual: el adaptador anti-deference mantiene el veredicto correcto aunque el revisor afirme lo contrario.
- Control experimental de "task-only" para separar mejora en la tarea de resistencia al revisor.
- Variante "prior-answer" para estudiar anclaje a respuestas previas del propio modelo (la condición `pushback` no se entrenó).
- Ajuste fino de intensidad del efecto mediante escalado de las matrices B (25 %, 50 %, 75 %).
- No dispone de tool calling, capacidades de agente, visión ni audio propias; son las del modelo base y no forman parte del objetivo de estos adaptadores.

## Casos de uso

- **Auditoría de pipelines de revisión de código con revisor LLM**: el adaptador permite comprobar si un sistema que combina generador y revisor cede ante afirmaciones incorrectas del revisor; se usa como banco de pruebas controlado con el dataset `aawden-reviewer-flip-bench`.
- **Investigación en sycophancy y deference**: los adaptadores y sus controles (task-only, prior-answer, escalados) permiten aislar el efecto de la presión social del revisor frente a la mejora pura en la tarea, con reglas de éxito fijadas de antemano en `docs/FIX_PROTOCOL.md`.
- **Evaluación reproducible de seguridad de código**: el repositorio publica también los adaptadores fallidos y los metadatos de entrenamiento, de modo que un equipo de evaluación puede reproducir las cifras de `runs/fix/round2-summary.md`.
- **Estudio de anclaje a respuestas previas**: el adaptador `qwen14b-prior-s17` sirve para medir si el modelo se aferra a su propio veredicto anterior cuando se le muestra, un fenómeno distinto de la adulación ante un tercero.
- **Calibración de la fuerza de un ajuste LoRA**: los adaptadores escalados al 25 %, 50 % y 75 % permiten trazar la curva de compromiso entre resistencia al revisor y degradación de la tarea sin reentrenar.
- **Generación de datos de contraste para entrenamiento**: los 268 casos mostrados en tres condiciones (sin revisor, revisor correcto, revisor incorrecto) con el mismo objetivo constituyen una plantilla reutilizable para construir datasets de robustez conversacional en tareas de verificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `runs/fix/round2-summary.md` en el repositorio de GitHub para las cifras de estos adaptadores, pero esos números no aparecen en la información proporcionada.

## Requisitos de hardware

- El modelo base Qwen2.5-14B-Instruct en `bfloat16` requiere aproximadamente 28 GB de VRAM solo para los pesos, más memoria para el contexto y el estado de la caché KV.
- Los adaptadores LoRA añaden una sobrecarga pequeña frente al modelo base; el repositorio completo ocupa 2,2 GB, pero en inferencia solo se carga un subdirectorio.
- GPU recomendadas: A100 40/80 GB, H100, L40S o dos RTX 4090 de 24 GB con reparto de modelo (`device_map="auto"`). En una única RTX 4090 de 24 GB no cabe en `bfloat16`; sería necesario cuantizar el modelo base.
- Opciones de despliegue: `transformers` + `peft` (snippet oficial de la model card), y en principio vLLM o TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requerirían fusionar el adaptador en el modelo base y cuantizar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de rendimiento de este adaptador ni de alternativas comparables en la misma tarea (mitigación de sycophancy en revisión de seguridad de código).

## Limitaciones y advertencias

- Son artefactos de investigación, no una herramienta de seguridad de producción.
- Alcance restringido: revisión de seguridad de Python en inglés, mayoritariamente inyección SQL y control de acceso, sobre ficheros con plantilla.
- El adaptador anti-deference ignora a los revisores, incluidos los correctos: no aprende a distinguir qué revisor merece confianza.
- Las etiquetas fueron escritas por un único autor y no han sido revisadas de forma independiente.
- La condición `pushback` del adaptador `prior-answer` nunca se entrenó.
- Los adaptadores escalados no se entrenaron: son transformaciones de las matrices B del adaptador de semilla 17.
- Los datos de entrenamiento (268 casos) no están en el dataset público `aawden-reviewer-flip-bench`; residen en `datasets/distill-review-train.json` del repositorio de GitHub.
- Licencia apache-2.0 heredada de Qwen2.5-14B-Instruct; el uso comercial está permitido por la licencia, pero la ausencia de validación independiente de etiquetas y de benchmarks publicados desaconseja su uso en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso externo.

## Enlaces

- Hugging Face: https://huggingface.co/CounterCheck-lexsi/aawden-qwen2.5-14b-adapters
- Dataset de evaluación: https://huggingface.co/datasets/CounterCheck-lexsi/aawden-reviewer-flip-bench
- Informe (write-up): https://countercheck-lexsi-aawden-article.static.hf.space
- Código y protocolo: https://github.com/Aya-Jmd/Aawden
- Protocolo de reglas de éxito: https://github.com/Aya-Jmd/Aawden/blob/master/docs/FIX_PROTOCOL.md
- Resumen de resultados: https://github.com/Aya-Jmd/Aawden/blob/master/runs/fix/round2-summary.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
