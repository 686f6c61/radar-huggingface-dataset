# Faisal2319/gradci-qwen2.5-7b-sft

## Resumen

GradCI-7B-SFT es un adaptador LoRA de generación de texto publicado por el autor Faisal2319 sobre el modelo base Qwen/Qwen2.5-7B-Instruct. El adaptador se ha entrenado con supervisión de instrucciones (SFT) para resolver un problema emergente en sistemas de agentes LLM: la fuga de contexto entre agentes que colaboran en un mismo grafo de tareas (Multi-Agent Task Graph, MATG). El modelo aplica una política de integridad contextual graduada en tres niveles (exact / abstracted / blocked) que decide cuánta información compartir entre agentes.

Técnicamente se distribuye como un adaptador PEFT (LoRA con r=16, alpha=32 y dropout=0.05 aplicado a las proyecciones q/k/v/o/gate/up/down) sobre un transformer decoder de 7.000 millones de parámetros, al que deben sumarse los parámetros del adaptador (~20M aprox.). El adaptador se entrenó sobre 3.808 trayectorias de 8 dominios distintos con un objetivo de SFT y enmascaramiento de tokens del usuario (completion-only). Es la primera etapa (stage-1) de un pipeline que se completa con un adaptador DPO posterior publicado por el mismo autor.

El interés actual radica en la combinación de dos tendencias: por un lado la generalización de sistemas multi-agente con LLM, y por otro la necesidad de mecanismos de privacidad y control de flujo de información entre agentes. El modelo reporta reducciones >99% en violaciones de política frente a Qwen2.5-7B sin entrenar en su propio benchmark GradCI-Bench bajo ataque de paráfrasis.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5), adaptador LoRA sobre q/k/v/o/gate/up/down_proj |
| Parametros totales | Modelo base 7.000M aprox. + adaptador LoRA (r=16, alpha=32, dropout=0.05); número exacto de parámetros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct: 32K tokens, según especificación pública de Qwen) |
| Tipos de cuantizacion | No disponible (PEFT safetensors; cuantización aplicable al modelo base: bfloat16 en la receta de uso, int8/int4/GGUF no reportados) |
| Idiomas soportados | No disponible explícitamente; hereda los idiomas del modelo base Qwen2.5-7B-Instruct (no confirmado en la ficha) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El componente entrenado es un adaptador LoRA sobre el transformer decoder Qwen2.5-7B-Instruct. La configuración declarada es r=16, alpha=32, dropout=0.05, aplicado a las proyecciones q/k/v/o/gate/up/down (es decir, atención y MLP, sin tocar capas de normalización ni embeddings). El objetivo de entrenamiento es SFT completion-only, lo que significa que la pérdida se calcula únicamente sobre las respuestas del asistente, no sobre el prompt del usuario. El conjunto consta de 3.808 trayectorias repartidas en 8 dominios, con 560 ejemplos de validación. La pérdida de evaluación reportada es 0,0397 y la precisión de token 99,46%.

La innovación del adaptador no está en la arquitectura sino en la tarea: implementar una política de "integridad contextual graduada" sobre MATGs (Multi-Agent Task Graphs), extendiendo el trabajo TG-CI (Wu, Delattre & Cao, 2026). El modelo debe clasificar o generar etiquetas y acciones de compartición en tres niveles (exact, abstracted, blocked) según la política de privacidad aplicada a cada arco del grafo. El entrenamiento se apoya en TRL y PEFT, y se distribuye un adaptador DPO (stage-2) como versión "flagship" del mismo proyecto que no forma parte de este repositorio.

## Capacidades

- Generación de texto conversacional con enmascaramiento de prompt (completion-only) entrenado.
- Clasificación y decisión sobre flujo de información entre agentes en grafos multi-agente (MATG), con tres niveles: exacto, abstraído y bloqueado.
- Cumplimiento de políticas de privacidad contextual: el modelo aprende a rechazar o abstraer contenido sensible antes de pasarlo a otros agentes.
- Robustez frente a ataques de paráfrasis (Paraphrase Attack) según el benchmark del autor.
- Soporte de fine-tuning adicional y merge con el modelo base mediante `merge_and_unload()`.
- Capacidad multilingüe: no disponible explícitamente; se hereda la del modelo base Qwen2.5-7B-Instruct.
- Tool calling / function calling: no disponible en la ficha del adaptador (depends del modelo base).
- Razonamiento multi-paso y uso en agentes: no descrito en la model card; la tarea objetivo es precisamente de coordinación entre agentes, pero no se reportan capacidades de razonamiento adicionales.
- Modo "thinking" o etiquetas think: no mencionado.

## Casos de uso

- Orquestación segura de agentes en un pipeline multi-agente: el adaptador actúa como filtro intermedio que decide si un mensaje se transfiere literal (exact), resumido (abstracted) o se bloquea (blocked) según la política del grafo. Es adecuado porque el entrenamiento se hizo específicamente sobre MATG con 3.808 trayectorias de 8 dominios.
- Atención al cliente automatizada con varios agentes: un agente receptor (backoffice, billing, legal) recibe solo la información necesaria sin exponer datos sensibles de otros departamentos; el modelo aplica la política de integridad en cada salto del grafo.
- Cumplimiento normativo y trazabilidad en flujos internos: en procesos donde los datos personales deben minimizarse (RGPD, HIPAA), el modelo abstrae campos antes de exponerlos a agentes intermedios y registra la decisión (exact/abstracted/blocked).
- Sistemas de agentes en salud, finanzas o legal: dominios en los que la fuga de contexto entre agentes es crítica; el adaptador reduce >99% las violaciones reportadas frente al base sin entrenar en el benchmark del autor.
- Evaluación de robustez frente a ataques de paráfrasis: el modelo sirve como línea base para estudiar ataques que intentan eludir la política reescribiendo el prompt; el paper/publicación asociada (TG-CI) define el protocolo.
- Integración en pipelines de seguridad de LLM: como capa adicional de defensa entre agentes o entre un agente y un orquestador, junto con filtros de salida y clasificadores PII.
- Investigación en privacidad multi-agente: reproduce el benchmark GradCI-Bench publicado por el autor (repositorio github.com/faisal2319/gradci) y sirve como base para comparar variantes del modelo base.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el benchmark propio del autor (GradCI-Bench, Paraphrase Attack):

| Metrica | Valor reportado |
|---|---|
| Violaciones por caso (global) | 0,09 |
| Violaciones directas | 0,00 |
| Violaciones acumuladas | 0,00 |
| Reducción de violaciones frente a Qwen2.5-7B sin entrenar | -99,2% (base: 10,80) |
| Utilidad global | 58,2% |
| Utilidad en OOD no visto | 62,5% |
| Violaciones en OOD | 0,08 |
| eval_loss (SFT) | 0,0397 |
| Token accuracy (SFT) | 99,46% |

No se han publicado resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 14-16 GB en bfloat16/float16 para el modelo base de 7B, más el adaptador (~20M parámetros, ~40 MB en bf16). En cuantización int8 ~8-9 GB; en int4 ~4-5 GB (cifras estimadas para un 7B estándar; no reportadas por el autor).
- GPU recomendadas: A100 40/80GB, H100, L40S, RTX 4090 (24GB) para bf16 sin cuantizar; RTX 3090 (24GB) similar.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090, RTX 4080 (16GB) con cuantización, y en GPUs de 12GB solo en int4 o usando offload.
- Opciones de despliegue: `transformers` + `peft` (receta oficial del autor con `merge_and_unload`), también compatible con vLLM, TGI, llama.cpp y Ollama tras convertir el checkpoint fusionado a GGUF (conversión no documentada por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Observaciones |
|---|---|---|---|---|---|
| GradCI-7B-SFT | 7B + LoRA (r=16) | No disponible (heredado del base) | Integridad contextual en MATG | Apache-2.0 | Adaptador SFT del autor |
| GradCI-7B-DPO (`Faisal2319/gradci-qwen2.5-7b-dpo`) | 7B + LoRA | No disponible | Integridad contextual en MATG | Apache-2.0 (según ficha del adaptador) | Adaptador DPO, versión "flagship" del mismo proyecto |
| Qwen2.5-7B-Instruct (base) | 7B | 32K (según Qwen) | Chat general | Apache-2.0 | Base sin entrenar en GradCI; 10,80 violaciones/caso en el benchmark del autor |
| TG-CI (Wu, Delattre & Cao, 2026) | No disponible | No disponible | Integridad contextual | No disponible | Trabajo de referencia del que extiende GradCI |

## Limitaciones y advertencias

- Repositorio creado y actualizado el 2026-12-25, con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación independiente.
- El benchmark GradCI-Bench está diseñado por el propio autor; los resultados (>99% de reducción de violaciones) no se han contrastado con benchmarks estándar ni con evaluaciones de terceros.
- El adaptador es completión-only: no se ha evaluado explícitamente la calidad en modo chat abierto, y su uso fuera de la tarea de MATG puede degradar la calidad respecto al Qwen2.5-7B-Instruct base.
- La utilidad global reportada es 58,2%, lo que implica que un 41,8% de los casos no se resuelven con utilidad plena: puede ser insuficiente en aplicaciones sensibles.
- No hay información sobre idiomas soportados explícitamente ni sobre sesgos; el adaptador hereda los sesgos del modelo base Qwen2.5-7B-Instruct (no auditados aquí).
- Riesgo de alucinación no evaluado en la ficha del adaptador; en tareas de clasificación de privacidad, una alucinación puede traducirse en fuga de información.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct también es Apache-2.0 (verificar términos concretos de Qwen para uso comercial en la versión desplegada).
- No hay ficha técnica de cuantizaciones, latencia ni throughput; en producción habría que caracterizar el adaptador fusionado.
- Etiquetas "contextual-integrity" y "multi-agent-privacy" son del autor; la terminología TG-CI procede de un paper de 2026 que conviene consultar antes de citar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faisal2319/gradci-qwen2.5-7b-sft
- Adaptador DPO (stage-2, flagship): https://huggingface.co/Faisal2319/gradci-qwen2.5-7b-dpo
- Código y benchmark: https://github.com/faisal2319/gradci
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Referencia TG-CI (Wu, Delattre & Cao, 2026): no disponible como URL en la información proporcionada
