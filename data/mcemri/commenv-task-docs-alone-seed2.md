# mcemri/commenv-task-docs-alone-seed2

## Resumen

`mcemri/commenv-task-docs-alone-seed2` es un checkpoint de investigación derivado de Qwen3-4B, publicado por el investigador mcemri (Mert Cemri, UC Berkeley) como parte de un estudio sobre sistemas multiagente y comunicación entre agentes. No es un modelo de propósito general, sino un artefacto experimental: Qwen3-4B ajustado con aprendizaje por refuerzo (GRPO) durante 30 pasos para responder preguntas de razonamiento multi-hop sobre documentos, actuando como un único agente que recibe los nueve párrafos de contexto de una pregunta.

El modelo sirve como control experimental frente a `mcemri/commenv-task-docs`, donde tres copias del mismo modelo se entrenan como equipo compartiendo un tablón de comunicación. En esta variante, un solo agente retiene los nueve párrafos de Wikipedia y emite una única respuesta final, con recompensa exclusivamente por la corrección de esa respuesta. El resultado del estudio es un hallazgo contraintuitivo: entrenar en solitario produce un mejor lector individual (59 % frente a 53 % sin entrenar) pero un peor miembro de equipo (40 % frente a 43 % del modelo entrenado en equipo).

Se trata de checkpoints de investigación, no de un producto. La model card lo declara explícitamente y el entrenamiento es muy corto (30 pasos de GRPO, 96 preguntas por paso con 8 repeticiones cada una), por lo que las ganancias son modestas y específicas de la tarea HotpotQA/MuSiQue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste GRPO sobre Qwen3-4B |
| Parametros totales | 4 000 millones (heredados de Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B; consultar model card del base) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precision completa/bfloat16) |
| Idiomas soportados | No disponible (no declarados; presumiblemente los del base Qwen3-4B) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (Transformers); checkpoint del entrenador en formato propio (22,5 GB con estado del optimizador) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4 000 millones de parámetros, y se ajusta mediante GRPO (Group Relative Policy Optimization) durante 30 pasos. Cada paso contiene 96 preguntas con 8 repeticiones (plays) cada una, igualando el cómputo por paso de la ejecución en equipo. La recompensa es binaria y se concede únicamente por la corrección de la respuesta final del agente; no hay recompensa intermedia por el proceso de razonamiento ni por la calidad de la comunicación (que en esta variante no existe, al ser un agente único).

Los datos de entrenamiento provienen de las particiones de entrenamiento de HotpotQA y MuSiQue, dos conjuntos de razonamiento multi-hop sobre documentos. La semilla del entrenador es 43 (segunda semilla; la primera corresponde a `mcemri/commenv-task-docs-alone`). No se documentan innovaciones arquitectónicas propias: el interés técnico reside en el protocolo de entrenamiento multiagente y en el diseño del entorno de comunicación, no en el modelo en sí.

## Capacidades

- Generación de texto y respuesta a preguntas de razonamiento multi-hop sobre documentos (HotpotQA, MuSiQue).
- Lectura comprensiva de hasta nueve párrafos de contexto en una sola pasada (agente único con contexto completo).
- Razonamiento encadenado sobre evidencia dispersa en múltiples documentos.
- Capacidades heredadas de Qwen3-4B (generación general, código, matemáticas, multilingüismo), aunque no han sido evaluadas ni preservadas explícitamente tras el ajuste RL.
- No se documenta soporte de tool calling, function calling ni modo agente multi-paso en esta variante.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación sobre sistemas multiagente: sirve como línea base de control para aislar el efecto del entrenamiento en solitario frente al entrenamiento en equipo en experimentos de comunicación entre agentes.
- Estudio de dinámicas de cooperación: permite comparar cómo un mismo modelo base se comporta como lector individual y como miembro de un equipo de tres, con métricas de corrección individual y de equipo.
- Reproducción de experimentos de RL con GRPO: el checkpoint del entrenador (`ckpt/global_step_30`) permite continuar el entrenamiento y replicar los resultados del paper o repositorio asociado.
- Evaluación de razonamiento multi-hop: útil como modelo de referencia en benchmarks de QA sobre documentos con evidencia distribuida (HotpotQA, MuSiQue).
- Análisis de olvido catastrófico tras RL: al ser un ajuste muy corto (30 pasos), permite estudiar qué capacidades del base se degradan o preservan.
- Docencia y formación: ejemplo práctico y reproducible de pipeline de RL para agentes conversacionales sobre documentos, con código y conversaciones puntuadas publicadas.

## Benchmarks y rendimiento

Resultados sobre 800 preguntas reservadas (400 HotpotQA, 400 MuSiQue), según la model card:

| Escenario | Sin entrenar | Este modelo (solo) | Entrenado en equipo (misma semilla) |
|---|---|---|---|
| Un agente con los nueve párrafos: acierto | 53 % | 59 % | 55 % |
| Agente en equipo de tres (tres párrafos cada uno, tablón compartido): acierto | 36 % | 40 % | 43 % |
| Equipos con los tres agentes acertando | 25 % | 28 % | 38 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8-9 GB para los pesos (el export safetensors ocupa 8,8 GB), más overhead de activaciones y caché KV.
- Cabe en GPU de consumo: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) y RTX 4070 Ti Super (16 GB) en bfloat16; en GPUs de 12 GB requeriría cuantización, no publicada en el repo.
- GPU profesionales recomendadas: A100 (40/80 GB), H100, L40S para servir con mayor throughput o lotes grandes.
- Despliegue: compatible con Transformers (carga documentada con `AutoModelForCausalLM` y subfolder `export/global_step_30/policy`); previsiblemente compatible con vLLM y TGI al ser arquitectura Qwen3, aunque no se documenta explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (QA multi-hop, 800 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (solo, seed 2) | 4 000 M | No disponible | 59 % individual / 40 % en equipo | Apache-2.0 | Hugging Face |
| mcemri/commenv-task-docs-alone (seed 1) | 4 000 M | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| mcemri/commenv-task-docs (equipo) | 3 × 4 000 M | No disponible | 55 % individual / 43 % en equipo / 38 % equipo completo | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base sin ajustar) | 4 000 M | No disponible | 53 % individual / 36 % en equipo (línea base del estudio) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: la model card lo declara explícitamente; no debe usarse en producción sin validación adicional.
- Entrenamiento muy corto (30 pasos de GRPO) y sobre una tarea acotada (HotpotQA y MuSiQue), con riesgo alto de sobreajuste al formato y dominio de esas preguntas.
- Las ganancias son modestas: +6 puntos en acierto individual sobre el modelo sin entrenar (53 % → 59 %).
- El ajuste puede degradar capacidades generales del base Qwen3-4B (código, matemáticas, multilingüismo), no evaluadas en la model card.
- No se documentan sesgos específicos, pero hereda los del corpus de entrenamiento de Qwen3-4B y de HotpotQA/MuSiQue (predominantemente inglés y Wikipedia).
- Riesgo de alucinación en preguntas fuera de distribución o con evidencia insuficiente; la recompensa solo premia la respuesta final, no la calibración.
- Idiomas soportados no declarados; el entrenamiento se realizó sobre datos en inglés, por lo que el rendimiento en castellano es incierto.
- El repo incluye el checkpoint del entrenador (22,5 GB) y tres exports (8,8 GB cada uno), lo que eleva el tamaño total a 50,6 GB; conviene descargar solo el subfolder necesario.
- Licencia Apache-2.0 permite uso comercial, pero al ser un artefacto de investigación la idoneidad para producción no está respaldada por evaluaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-docs-alone-seed2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante en equipo (contrapartida experimental): https://huggingface.co/mcemri/commenv-task-docs
- Primera semilla de la variante en solitario: https://huggingface.co/mcemri/commenv-task-docs-alone
- Código, resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
