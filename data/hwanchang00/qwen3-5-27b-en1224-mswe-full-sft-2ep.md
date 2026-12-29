# hwanchang00/Qwen3.5-27B-en1224-mswe-full-SFT-2ep

## Resumen

`hwanchang00/Qwen3.5-27B-en1224-mswe-full-SFT-2ep` es un ajuste fino supervisado (SFT) de parámetros completos del modelo multimodal `Qwen/Qwen3.5-27B`, publicado por el usuario hwanchang00 el 25 de diciembre de 2026. El ajuste se ha realizado sobre trayectorias de agente de larga duración generadas con `mini-swe-agent` en las que el modelo debe descubrir y activar habilidades (skills) para resolver tareas de ingeniería de software y uso de herramientas.

El modelo conserva intactos la torre de visión y las capas MTP del modelo base y ha sido entrenado durante 2 épocas (427 pasos de optimizador) sobre 3.414 trayectorias filtradas a un máximo de 262.144 tokens por registro, equivalentes a 414,63 millones de tokens por época. Con 27.781.427.952 parámetros totales y 55,6 GB de repositorio, está orientado a despliegues agentic con tool calling y razonamiento multi-turno en contexto muy largo.

Su relevancia radica en que demuestra un patrón reproducible de SFT completo sobre un modelo de 27B con ventanas de 256K, con evaluación específica de activación de skills (tasa de disparo 0,989) y publicación de la receta de servicio en vLLM. La licencia Apache 2.0 y las métricas de evaluación abiertas facilitan la comparación y la reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5): decodificador de texto ajustado; torre de visión y capas MTP preservadas del base |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (longitud máxima de entrenamiento y de despliegue) |
| Tipos de cuantizacion | no disponible (los pesos publicados están en bf16/safetensors) |
| Idiomas soportados | no disponible (el sufijo `en1224` sugiere datos en inglés, pero no se declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato completo) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-27B` y aplica SFT de parámetros completos con precisión mixta bf16 y pesos maestros/estados de Adam en FP32. El entrenamiento cubre 2 épocas (427 pasos) con batch global de 16 trayectorias por paso mediante empaquetado THD de batch global en línea, tasa de aprendizaje 1e-5 con decaimiento coseno hasta 0 y calentamiento lineal del 3 %, optimizer Distinct Fused Adam (beta1=0.9, beta2=0.999, weight_decay=0.0, grad_clip=1.0) y paralelismo TP=4, CP=4, DP=1 sobre 16 GPUs.

Los datos provienen del conjunto privado `hwanchang00/final_envs_1224-en-full_with_skill_trajectories`, del que se excluyen exactamente las 210 tareas de `hwanchang00/skill_use_eval_1221` (solapamiento cero). Se filtró por registro completo a <= 262.144 tokens sin truncar, quedando 3.414 trayectorias con una media de 121.449,2 tokens, mediana de 114.377, p90 de 192.183, máximo de 262.115 y 414,63 millones de tokens por época. El formato es un esquema chat-tool SKT de 7 columnas renderizado con la plantilla nativa de Qwen3.5-27B, con la herramienta `bash` de mini-swe-agent 2.4.6, razonamiento preservado entre turnos y máscara de pérdida restringida a los tokens del asistente (razonamiento, contenido, llamadas a herramientas y `<|im_end|>`). Las iteraciones finalizaron 427/427 sin saltos ni NaN; la pérdida pasó de 1,0515 inicial a una media de 0,7637 en la época 1, 0,6899 en la época 2 y 0,7227 final. La verificación de logits del export reporta KL(ref||cand)=4.627e+00, top1_agree=0.5455, nll ref=4.2484 y nll cand=5.2247.

## Capacidades

- Generación de texto conversacional de un turno o multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento explícito conservado entre turnos (etiquetas think en el formato nativo del base).
- Uso de herramientas y function calling (esquema chat-tool, herramienta `bash` de mini-swe-agent).
- Ejecución agentic de larga duración con activación de habilidades (skill triggering) y encadenamiento de pasos.
- Procesamiento de entradas imagen-texto heredado de la torre de visión del base, aunque el SFT se centró en el decodificador de texto.
- Capacidad de razonamiento sobre tareas de ingeniería de software y resolución de problemas en entornos con terminal.
- Capacidades multilingües no documentadas (datos de entrenamiento en inglés presumiblemente).

## Casos de uso

- Agentes de código de larga duración: integración en un bucle tipo mini-swe-agent para resolver issues de software con acceso a una shell, aprovechando sus 262.144 tokens de contexto para mantener el historial completo de ejecución y los ficheros leídos.
- Orquestación con skills activadas dinámicamente: en pipelines donde un catálogo de habilidades debe ser disparado según la tarea (skill trigger rate de 0,989 en Skill-Use-Bench), el modelo decide qué skill cargar sin intervención humana.
- Automatización de tareas de ingeniería: generación de parches, ejecución de pruebas y validación de cambios en entornos aislados mediante tool calling con la herramienta `bash`.
- Análisis de repositorios extensos: lectura y resumen de código fuente volcado en el contexto (hasta 262K) sin técnicas de recuperación externas, útil para auditorías de seguridad o refactorización guiada.
- Sistemas de agentes con razonamiento multi-paso: despliegue en frameworks agentic (por ejemplo, vLLM con `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`) para tareas que requieren planificación y ejecución encadenada.
- Investigación en SFT de modelos grandes: reutilización de la receta reproducible (empaquetado THD, máscara de pérdida en tokens del asistente, 414M tokens por época) como línea base para estudiar aprendizaje de skills en modelos de 27B.
- Evaluación de modelos comparativos: uso como referencia de ajuste específico sobre Qwen3.5-27B frente a versiones base o ajustes con menor contexto.

## Benchmarks y rendimiento

Datos de evaluación con `mini-swe-agent` 2.4.6, 2 muestras por tarea:

| Benchmark | Metrica | Resultado |
|---|---|---|
| SkillsBench (`skillsbench-skill`, 83 tareas × 2) | Mean Reward (Avg@2) | 0,457 (s1=0,456, s2=0,458) |
| SkillsBench | Pass@2 | 0,530 (both_pass=0,373) |
| SkillsBench | Trials completados | 166/166 (missing=0) |
| Skill-Use-Bench (`skilluse`, 177 tareas × 2) | Skill Trigger Rate | 0,989 |
| Skill-Use-Bench | Skill-Use Score (SU) | 0,543 (comp=0,536, bound=0,653) |
| Skill-Use-Bench | Conditional Skill-Use (SU+) | 0,549 (comp+=0,542, bound+=0,666) |
| Skill-Use-Bench | Trials completados | 354/354 (NoTraj=0, judge_errors=0) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparativas frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~55,6 GB de pesos más espacio para KV cache; con contexto 262.144 el KV cache puede requerir varias decenas de GB adicionales según el batch, por lo que se recomienda paralelismo de tensor (el ejemplo del autor usa `--tensor-parallel-size 2`).
- GPU recomendadas: 2× A100 80 GB o 2× H100 80 GB como mínimo para TP=2 a longitud completa; para configuraciones de una sola GPU se puede usar cuantización a 8 bits (~28 GB) o 4 bits (~14-16 GB), aunque no se documentan cuantizaciones publicadas.
- Consumer GPU: viable en tarjetas con 24 GB (RTX 4090 / RTX 3090) únicamente con cuantización de 4 bits y contexto reducido; en 48 GB (RTX 6000 Ada, A6000) con 8 bits. No es viable en bf16 ni en GPUs de gama media.
- Despliegue: vLLM con la receta del autor (`--tensor-parallel-size 2 --max-model-len 262144 --reasoning-parser qwen3 --tool-call-parser qwen3_coder --enable-auto-tool-choice`); otros runners (llama.cpp, Ollama, TGI) son posibles en principio por el formato safetensors, pero no están documentados.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones.
- El entrenamiento se realizó sobre 16 GPUs con TP=4 y CP=4 (referencial para el coste de reproducción).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`Qwen3.5-27B-en1224-mswe-full-SFT-2ep`) | 27,78B | 262.144 | SFT completo para agentes con skills | Apache 2.0 | Hugging Face (129 descargas) |
| `Qwen/Qwen3.5-27B` (base) | 27B | no disponible en la ficha | Modelo base multimodal | Apache 2.0 (según el ajuste, heredada) | Hugging Face oficial |
| Otros ajustes de Qwen3.5-27B para agentes | no disponible | no disponible | SFT / RL variado | variable | no disponible |
| Modelos agénticos de tamaño similar (27-32B) | no disponible | no disponible | agentic / tool-use | variable | no disponible |

No se dispone en la información proporcionada de métricas de los modelos alternativos para comparar rendimiento; la comparativa se limita a parámetros, contexto, enfoque y licencia.

## Limitaciones y advertencias

- El dataset de entrenamiento es privado (`hwanchang00/final_envs_1224-en-full_with_skill_trajectories`); no es reproducible directamente y la composición exacta no es auditable.
- Los datos de entrenamiento parecen estar en inglés (sufijo `en1224`); no se declara soporte multilingüe, por lo que el rendimiento en castellano es incierto.
- La verificación de export muestra KL(ref||cand)=4.627e+00 y nll cand > nll ref (5,2247 vs 4,2484), lo que sugiere una divergencia no trivial respecto al modelo base; el modelo ajustado puede haber perdido capacidades generales del base.
- El SFT se centra en trayectorias con una herramienta (`bash`) y un entorno concreto (mini-swe-agent 2.4.6); el rendimiento en otros entornos, herramientas o esquemas de prompt no está validado y puede degradarse.
- Sesgos heredados del modelo base Qwen3.5-27B: no hay análisis publicado de sesgos ni de tasas de alucinación, que en tareas agenticas largas pueden amplificarse al acumular errores en la cadena de pasos.
- Con ventana de 262.144 tokens, el uso de contexto largo tiene coste de memoria elevado y requiere servidores con paralelismo de tensor; no es desplegable en hardware de consumo sin cuantización.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y avisos, pero las restricciones aplicables al modelo base Qwen3.5-27B deben revisarse antes de producción.
- Las métricas publicadas (Lead Reward 0,457, Pass@2 0,530, SU 0,543) indican que aproximadamente la mitad de las tareas no se resuelven; no debe asumirse autonomía sin supervisión en flujos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwanchang00/Qwen3.5-27B-en1224-mswe-full-SFT-2ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de evaluación de skills (referenciado): https://huggingface.co/datasets/hwanchang00/skill_use_eval_1221
- Dataset de trayectorias: privado, no accesible públicamente (`hwanchang00/final_envs_1224-en-full_with_skill_trajectories`)
- Repositorio mini-swe-agent (versión 2.4.6 usada en el entrenamiento y la evaluación): https://github.com/SWE-agent/mini-swe-agent
