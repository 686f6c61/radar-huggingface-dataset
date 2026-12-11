# gabrielpickard/Inkling-2-Mini-natlang

## Resumen

Inkling-2-Mini-natlang es un adaptador LoRA (PEFT) sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por gabrielpickard. El adaptador especializa el modelo base para ejecutar y autorar programas del framework NatLang, un sistema de computación semántica de tipado fuerte para JavaScript y TypeScript en el que cada prompt es una función en lenguaje natural con tipos explícitos de argumentos y retorno.

El modelo base es un transformer de arquitectura MoE con 26.400 millones de parámetros totales y 3.400 millones activos, que alcanza 5.400 millones efectivos tras tres pasadas en bucle. El adaptador se entrena en dos fases: un arranque supervisado de 300 pasos sobre trazas verificadas de ejecución multi-turno de NatLang, seguido de aprendizaje por refuerzo online con GSPO (rank-32 LoRA sobre todas las capas lineales, ventana de contexto de 65.536 tokens).

Su relevancia radica en que no es un fine-tune genérico, sino un adaptador orientado a agentes con verificación ejecutable: el harness de NatLang evalúa cada programa ejecutándolo, lo que permite RL con recompensas comprobables. El repositorio funciona como "campeón vivo" y va promocionando checkpoints etiquetados a medida que avanza el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base); adaptador LoRA sobre todas las capas lineales |
| Parametros totales | 26,4 mil millones (modelo base) |
| Parametros activos | 3,4 mil millones por pasada; 5,4 mil millones efectivos en 3 pasadas en bucle |
| Longitud de contexto | 65.536 tokens (ventana de entrenamiento del adaptador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA; 434 tensores, 1,38 GiB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de tipo mixture-of-experts con 26,4 mil millones de parámetros totales y 3,4 mil millones activos por pasada, que mediante tres pasadas en bucle alcanza 5,4 mil millones de parámetros efectivos. El adaptador es un LoRA con r=32, lora_alpha=32 y target_modules="all-linear", compuesto por 434 tensores y 1,38 GiB de pesos. La revisión de origen es 3f639ce2c1 y el SHA-256 de los pesos comienza por 7e53c4a10183d493.

El entrenamiento combina un arranque supervisado de 300 pasos sobre trazas verificadas de ejecución multi-turno de NatLang, seguido de RL online multi-turno con GSPO usando Thinking Machines Tinker y el harness de ejecución verificable de NatLang. La progresión documentada muestra tres etapas: GSPO v1 (pasos 1-40, 640 episodios, tasa de aprobación global del 32,2%), GSPO v2 (pasos 1-120, 1.920 episodios, 38,9%) e Idiomatic GSPO v3 (pasos 121-300, 3.184 episodios, 47,0% global y 54,7% en los últimos 20 pasos). En total se entrenaron 11.875 turnos en la última etapa.

## Capacidades

- Autoría idiomática de programas NatLang: escritura de funciones `.nl` tipadas, carpetas invocables y orquestadores TypeScript que superan suites de confirmación automatizadas.
- Ejecución multi-turno de herramientas y REPL: resolución de extracción de contexto largo, investigación multi-documento y análisis de repositorios dentro del REPL JavaScript persistente y el runtime de herramientas tipadas de NatLang.
- Descomposición recursiva y direccionamiento de delegación: división de tareas difíciles en llamadas hijas, paso de notas privadas compactas (Neuralese) entre etapas y decisión de escalado.
- Terminación estructurada y concisa: contratos de retorno `return_result` con estados `success`, `blocked` y `failed`, evitando bucles redundantes.
- Soporte de tool calling y function calling mediante el runtime tipado de NatLang.
- Capacidades agénticas multi-paso con verificación ejecutable.
- Lecturas estructuradas rápidas (`readout: decision`, `readout: json`) y refinamiento iterativo acotado (`iterateOn`), además de combinadores de escalado y reparación (`escalate`, `semanticRepair`).
- Idiomas: únicamente inglés.

## Casos de uso

- Extracción estructurada de facturas y contratos: el modelo alcanza 6/6 en las familias `structured_extract_invoice` y `structured_extract_contract` y 18/18 en `structured_extract_incident`, por lo que es adecuado para pipelines de digitalización documental con readout JSON verificado.
- Investigación profunda automatizada: obtiene 21/25 (84,0%) en BrowseComp-Plus, lo que lo hace útil para agentes que combinan búsqueda, lectura de múltiples documentos y síntesis con escalado a modelos mayores.
- Análisis de repositorios y tareas de ingeniería de software: 50,0% de aprobación en `repo_swe` en los últimos 20 pasos, útil para agentes que navegan código y ejecutan comandos dentro de un REPL persistente.
- Autoría de programas semánticos en producción: 94,2% de aprobación en `program_authoring`, lo que permite generar funciones NatLang tipadas que pasan suites de confirmación automáticas.
- Pasarelas de seguridad frente a inyección de prompts: 4/6 (66,7%) en `untrusted_injection_gate` y `escalate_safety_gate_contract`, aplicable a la separación de entradas no confiables (`Untrusted<T>`) en flujos agénticos.
- Chunking y procesamiento de documentos largos: 49,3% global en la suite de extracción estructurada y chunking (148/300), con contexto de 65.536 tokens para documentos extensos.
- Orquestación con delegación a modelos mayores: el combinador `escalate` permite derivar subtareas cuando la confianza es baja, con 41,7% de aprobación en `delegation_steering`.

## Benchmarks y rendimiento

Evaluación zero-shot de una sola muestra del checkpoint `champion-step-000300` sobre tres colecciones de tareas NatLang no vistas, sin fallos de proveedor:

| Suite de tareas | Tasa de aprobación | Aprobadas / Total | Media calificada | Turnos medios | Tokens de finalización medios |
|---|---:|---:|---:|---:|---:|
| Deep Research & Escalation (160 tareas) | 52,5% | 84 / 160 | 0,525 | 7,82 | 914 |
| Structured Extraction & Chunking (300 tareas) | 49,3% | 148 / 300 | 0,493 | 6,09 | 767 |
| Hard Residual Set (85 tareas) | 34,1% | 29 / 85 | 0,385 | 10,82 | 1332 |

Resultados por familia destacados en las suites no vistas:

| Familia | Aprobadas / Total | Porcentaje |
|---|---:|---:|
| `ext_escalate_rl_json_structured_extract_contract` | 6/6 | 100,0% |
| `ext_escalate_rl_json_structured_extract_invoice` | 6/6 | 100,0% |
| `ext_escalate_rl_json_structured_extract_incident` | 18/18 | 100,0% |
| `ext_browsecomp_rl_deep_research_json_browsecomp_plus` | 21/25 | 84,0% |
| `ext_escalate_rl_json_structured_extract_change` | 5/6 | 83,3% |
| `ext_escalate_rl_escalate_safety_gate_contract` | 4/6 | 66,7% |
| `ext_escalate_rl_untrusted_injection_gate` | 4/6 | 66,7% |

Tasas de aprobación por rúbrica en los últimos 20 pasos online (175/320 episodios): `counterfactual_lift` 3,6% (2/56), `delegation_steering` 41,7% (25/60), `program_authoring` 94,2% (98/104) y `repo_swe` 50,0% (50/100). La evaluación emparejada base-vs-campeón sobre la suite estratificada `held-v3` está programada y no se ha publicado todavía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene 26,4 mil millones de parámetros totales, por lo que en precisión de 16 bits requeriría del orden de 53 GB solo para pesos, antes de caché KV; el adaptador añade 1,38 GiB.
- GPU recomendadas: no disponible de forma explícita. Por tamaño del modelo base, encajan GPU de centro de datos como A100 (80 GB) o H100 (80 GB); no se confirma compatibilidad con GPU de consumo.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del modelo base hace improbable que quepa en GPU de consumo sin cuantización, y no se han publicado tipos de cuantización.
- Opciones de despliegue: `transformers` + `peft` (receta documentada), y servicio con vLLM o SGLang siguiendo la receta del modelo base con LoRA habilitado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-natlang | 26,4B totales / 3,4B activos (5,4B efectivos) | 65.536 tokens | Apache 2.0 | Adaptador LoRA para NatLang, RL con GSPO | Hugging Face (PEFT) |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | Modelo base generalista | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de terceros.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado para el harness de NatLang; fuera de ese entorno su comportamiento puede degradarse respecto al modelo base.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Bajo rendimiento en `counterfactual_lift` (3,6%) y moderado en `delegation_steering` (41,7%), lo que limita su fiabilidad en tareas que exigen razonamiento contrafactual o delegación compleja.
- Tasa de aprobación global del 47,0% en entrenamiento y del 34,1% en el conjunto residual más difícil: no es adecuado para producción sin verificación ejecutable adicional.
- Repositorio "campeón vivo": los pesos cambian con cada promoción; para reproducibilidad hay que fijar una etiqueta como `champion-step-000300`.
- Riesgo de alucinación no cuantificado en la información disponible; el diseño mitiga parte del riesgo mediante verificación por ejecución, no mediante calibración del modelo.
- No se documentan sesgos conocidos.
- Licencia Apache 2.0 en el adaptador y en el modelo base, lo que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- No se han publicado tipos de cuantización ni requisitos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gabrielpickard/Inkling-2-Mini-natlang
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Proyecto NatLang en GitHub: https://github.com/werg/natlang
- Explicación de NatLang: https://werg.github.io/natlang/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
