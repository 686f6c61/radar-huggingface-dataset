# EPFLiGHT/Apertus-8B-MeditronFO-FP8

## Resumen

Apertus-8B-MeditronFO-FP8 es la version cuantizada a FP8 del modelo medico Apertus-8B-MeditronFO, desarrollado por el laboratorio LiGHT de la EPFL dentro del proyecto MeditronFO. Se trata de un modelo de lenguaje especializado en dominio clinico y sanitario, construido sobre la arquitectura Apertus de 8.053.338.176 parametros, y distribuido con licencia Apache 2.0 como parte de una iniciativa "fully open" que publica pesos, datos de entrenamiento y pipeline de evaluacion de forma auditable.

La relevancia de esta variante concreta reside en su eficiencia de despliegue: reduce el peso del repositorio de 16,1 GB (bf16) a 9,1 GB manteniendo un rendimiento practicamente identico en los benchmarks de opcion multiple evaluados (MedQA, MedMCQA, PubMedQA, MedXpertQA, MMLU-Pro health e IFEval), con una perdida de aproximadamente 2,2 puntos en HealthBench. Esto la hace atractiva para servir el modelo en GPUs con soporte FP8 nativo (Hopper, Ada Lovelace, Blackwell) mediante vLLM.

El modelo esta pensado como herramienta asistencial de evaluacion en tareas medicas, no como fuente definitiva de informacion clinica. Su unico idioma declarado es el ingles y su ventana de contexto no aparece especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Apertus); cuantizacion FP8 con compressed-tensors |
| Parametros totales | 8.053.338.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos per-channel, activaciones FP8 dinamicas per-token); lm_head en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, esquema FP8_DYNAMIC) |

## Arquitectura y entrenamiento

El modelo base es Apertus-8B-MeditronFO, un transformer de 8.053 millones de parametros especializado en medicina mediante el pipeline MeditronFO descrito en el preprint "MeditronFO: An Auditable Pipeline for Clinical LLMs" (arXiv:2605.16215). El dataset de entrenamiento es EPFLiGHT/fully-open-meditron, publicado abiertamente. Los detalles completos de composicion del corpus, numero de tokens, fases de ajuste (SFT, RLHF/DPO) y posibles innovaciones de atencion no se recogen en la informacion disponible; la model card remite al modelo base para esos datos.

Esta variante FP8 se genero con llm-compressor 0.15 aplicando el esquema FP8_DYNAMIC sin datos de calibracion: pesos cuantizados con escalas por canal y activaciones cuantizadas dinamicamente por token, manteniendo la capa lm_head en bf16 para preservar la calidad de la distribucion de salida. El resultado es un checkpoint compatible con vLLM en GPUs con soporte FP8 por hardware.

## Capacidades

- Generacion de texto conversacional orientada a dominio medico y clinico.
- Razonamiento clinico basico: diagnostico diferencial, interpretacion de casos, preguntas de opcion multiple medicas.
- Respuesta a preguntas de conocimiento biomedico (MedQA, MedMCQA, PubMedQA).
- Seguimiento de instrucciones evaluado con IFEval (rendimiento moderado, en torno al 38-39 % en modo estricto).
- Capacidad de generar respuestas largas: el harness de evaluacion permite hasta 4.096 tokens nuevos y el ejemplo de uso fija max_tokens=8192.
- Soporte de plantilla de chat conversacional (chat template) integrada en el harness de evaluacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun la model card.
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Apoyo a la docencia medica: generacion de preguntas de opcion multiple y explicaciones razonadas sobre casos clinicos, aprovechando su buen rendimiento relativo en MedQA y MedMCQA para crear materiales de estudio y simulacros de examen.
- Triaje asistencial preliminar: el modelo puede procesar una descripcion de sintomas y proponer un diagnostico diferencial estructurado (como en el ejemplo de la model card con disnea y tos productiva), sirviendo como borrador que un clinico revisa y valida.
- Resumen y consulta de literatura biomedica: su rendimiento en PubMedQA (73,1 % en FP8 greedy) lo hace util para tareas de question answering sobre abstracts y articulos, integrado en un pipeline de recuperacion aumentada.
- Evaluacion comparativa de LLMs medicos: al ser "fully open" con dataset y pipeline auditables, sirve como linea base reproducible en investigacion sobre calidad y sesgos de modelos clinicos.
- Despliegue en produccion con vLLM: su formato FP8_DYNAMIC permite servirlo en GPUs Hopper/Ada/Blackwell con menor huella de memoria (9,1 GB de pesos) que la version bf16, reduciendo coste por instancia en entornos de inferencia a gran escala.
- Generacion de documentacion clinica asistida: redaccion de notas, resumenes de historia clinica o explicaciones para pacientes a partir de datos estructurados, siempre con supervision humana dada la naturaleza del dominio.
- Investigacion sobre cuantizacion: caso de estudio de como FP8 dinamico afecta a un modelo de dominio especializado, con datos comparativos bf16 vs FP8 publicados por el autor.

## Benchmarks y rendimiento

Resultados de accuracy (%) publicados en la model card, mismo harness (lm-eval, chat template, hasta 4.096 tokens nuevos):

| Benchmark | bf16 greedy | FP8 greedy | bf16 mean@4 | FP8 mean@4 |
|---|---:|---:|---:|---:|
| MedQA | 60,7 | 61,3 | 57,8 ± 1,5 | 57,2 ± 1,4 |
| MedMCQA | 52,0 | 50,9 | 50,3 ± 0,2 | 49,7 ± 0,5 |
| PubMedQA | 71,4 | 73,1 | 68,9 ± 0,6 | 70,0 ± 0,4 |
| MedXpertQA | 15,1 | 14,3 | 13,6 ± 0,5 | 14,2 ± 0,5 |
| MMLU-Pro health | 48,3 | 48,7 | 44,8 ± 2,1 | 44,9 ± 2,1 |
| IFEval (prompt, strict) | 38,6 | 39,2 | 39,2 ± 1,9 | 37,6 ± 1,3 |
| HealthBench (Gemma-4-31B grader) | — | — | 42,6 ± 0,3 | 40,5 ± 0,5 |

mean@4 corresponde a cuatro ejecuciones con temperatura 0,7 y semillas distintas. En los benchmarks de opcion multiple e IFEval la diferencia FP8-bf16 queda dentro de la dispersion entre ejecuciones; en HealthBench (5.000 conversaciones) la caida es de 2,2 puntos, consistente en todos los ejes de rubrica.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 9,1 GB; con overhead de activaciones, KV cache y contexto conviene reservar al menos 16-24 GB de VRAM para uso comodo.
- GPUs recomendadas: NVIDIA Hopper (H100, H200), Ada Lovelace (L40S, RTX 4090) y Blackwell (B200), por su soporte nativo de FP8. El modelo no funcionara correctamente en GPUs sin soporte FP8 por hardware segun la model card.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y previsiblemente en RTX 4080 (16 GB) con contextos moderados; en tarjetas de 12 GB el margen es muy ajustado.
- Opciones de despliegue: vLLM es el runtime soportado oficialmente (`vllm serve EPFLiGHT/Apertus-8B-MeditronFO-FP8`). El formato compressed-tensors esta pensado para vLLM; otros runtimes como llama.cpp u Ollama requeririan reconversion a GGUF, no documentada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Apertus-8B-MeditronFO-FP8 | 8,05 B | no disponible | Apache 2.0 | safetensors FP8 | Version cuantizada, 9,1 GB, foco medico |
| Apertus-8B-MeditronFO (bf16) | 8,05 B | no disponible | Apache 2.0 | safetensors bf16 | Modelo base, 16,1 GB, referencia de calidad |
| Alternativas medicas de ~8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se han identificado en la informacion proporcionada otros modelos medicos de tamano comparable con datos verificables para una comparativa cuantitativa; se indica "no disponible".

## Limitaciones y advertencias

- El contenido generado puede no ser factualmente exacto, logicamente consistente o estar libre de sesgos presentes en los datos de entrenamiento, segun reconoce el propio autor.
- Modelo especializado en medicina y destinado a evaluacion de tareas medicas; debe usarse como herramienta asistencial y nunca como fuente definitiva de informacion clinica.
- Perdida medible de calidad frente a bf16 en HealthBench (2,2 puntos), por lo que en tareas de evaluacion conversacional abierta conviene validar contra el modelo completo.
- Solo soporta ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada, lo que limita la planificacion de despliegues con documentos largos.
- Requiere hardware con soporte FP8 nativo; no es portable a GPUs antiguas sin reconversion.
- Riesgo de alucinacion inherente a los LLM, agravado en dominio clinico donde un error tiene consecuencias potencialmente graves.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso clinico recae en el implementador; no se declara certificacion regulatoria alguna.
- El modelo tiene muy poca traccion (41 descargas, 0 likes en el momento de la consulta), por lo que la comunidad y el soporte son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EPFLiGHT/Apertus-8B-MeditronFO-FP8
- Modelo base: https://huggingface.co/EPFLiGHT/Apertus-8B-MeditronFO
- Dataset: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Coleccion MeditronFO: https://huggingface.co/collections/EPFLiGHT/meditronfo
- Preprint (arXiv): https://arxiv.org/abs/2605.16215
- Repositorio GitHub: https://github.com/EPFLiGHT/FullyOpenMeditron
- Web del proyecto: https://meditron.light-laboratory.org/
- Laboratorio LiGHT: https://www.light-laboratory.org/
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
