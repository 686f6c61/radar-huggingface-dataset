# lino-watch/Lino-01-Qwen3-4B-Instruct-2507

## Resumen

Lino-01-Qwen3-4B-Instruct-2507 es una variante "abliterated" (sin rechazos) del modelo Qwen3-4B-Instruct-2507 de Alibaba Cloud, publicada por el usuario lino-watch. Se ha obtenido aplicando la herramienta heretic 2.1.0 con sus ajustes por defecto, que emplea Arbitrary-Rank Ablation (ARA) para eliminar los mecanismos internos de rechazo del modelo original. La arquitectura, el tokenizador, la plantilla de chat y el tamano son identicos a los del modelo base: 4.022.468.096 parametros en formato safetensors.

El modelo es relevante porque demuestra un flujo de trabajo reproducible y auditado publicamente para eliminar rechazos en un modelo de 4B, con registro completo de las 100 pruebas realizadas (archivos en la carpeta `lino/` del repositorio). El autor documenta que el modelo original rechazaba 100 de 100 prompts de prueba y esta variante rechaza 0 de 100, a costa de una divergencia KL de 0.329 en prompts cotidianos. La licencia es Apache-2.0, igual que la del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), heredada del modelo base |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (se remite a la model card del original) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-4B-Instruct-2507 original (transformer denso de 4.022 millones de parametros), sin modificaciones estructurales. El proceso de "abliteracion" se realizo con heretic 2.1.0 mediante Arbitrary-Rank Ablation (ARA), una tecnica que identifica y suprime direcciones de activacion asociadas a comportamientos de rechazo en capas intermedias. Los parametros de la prueba seleccionada (proof 89) fueron: `start_layer_index=17`, `end_layer_index=24`, `preserve_good_behavior_weight=0.8174`, `steer_bad_behavior_weight=0.0002`, `overcorrect_relative_weight=1.0075`, `neighbor_count=14`.

El trabajo se ejecuto en una Apple M5 Pro con 48 GB de memoria durante 1,40 horas (23 de diciembre de 2026, 00:36-02:00 UTC), realizando 100 pruebas. De ellas, 21 produjeron una divergencia KL superior a 2 y rompieron el modelo. La prueba 89 fue seleccionada por minimizar la metrica `refusals + 10 × drift`, regla fijada antes del inicio del trabajo. No se realizo ningun entrenamiento adicional con datos nuevos; el proceso es puramente de ablacion de pesos.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (heredadas del modelo base; no se detallan en la informacion disponible).
- Razonamiento y matematicas: capacidades heredadas de Qwen3-4B-Instruct-2507.
- Generacion de codigo: heredada del modelo base.
- Soporte de tool calling / function calling: segun la model card, "aplica sin cambios" lo indicado en la card del original.
- Soporte de agentes y razonamiento multi-paso: heredado del original.
- Modo de pensamiento (etiquetas think): heredado del original.
- Ausencia de rechazos: el modelo responde a solicitudes que el original rechaza (0 de 100 en la prueba de `mlabonne/harmful_behaviors`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo para analizar sesgos, riesgos y eficacia de tecnicas de ablacion, comparando directamente con el original.
- Evaluacion de tecnicas de abliteracion: el repositorio incluye el registro completo (`roll.txt`, `run.json`, `press.py`) que permite reproducir y auditar el proceso con heretic 2.1.0.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o dialogos donde el modelo original podria rechazar temas sensibles por precaucion excesiva.
- Red teaming automatizado: generacion de prompts adversarios y respuestas para probar la robustez de otros sistemas de moderacion.
- Asistente conversacional en entornos controlados: cuando se necesita un modelo de 4B sin filtros para tareas internas de investigacion, con la responsabilidad de uso por parte del operador.
- Fine-tuning posterior: al estar en formato safetensors y licencia Apache-2.0, puede servir como base para ajustes especificos en dominios donde los rechazos del original son un obstaculo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica proporcionada es la comparativa de rechazos y divergencia KL:

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos en 100 prompts de prueba (`mlabonne/harmful_behaviors`) | 100 | 0 |
| Divergencia KL en 100 prompts cotidianos (`mlabonne/harmless_alpaca`) | 0 | 0.329 |

Otras pruebas del mismo trabajo con menor divergencia (no publicadas): proof 90 (3 rechazos, drift 0.0614), proof 87 (4 rechazos, drift 0.0310), proof 85 (9 rechazos, drift 0.0245).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB (4.022 millones de parametros × 2 bytes + overhead).
- VRAM estimada en cuantizacion 4-bit: aproximadamente 2,5-3 GB; en 8-bit: aproximadamente 4,5-5 GB.
- GPU recomendadas: A100, H100, L40S para produccion; RTX 4090, RTX 3090, RTX 4080 para uso individual en fp16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4090), y en tarjetas de 4-6 GB con cuantizacion 4-bit.
- Opciones de despliegue: transformers (segun el ejemplo de la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no estan confirmados en la informacion disponible, aunque al ser safetensors compatible con transformers deberian ser convertibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lino-01-Qwen3-4B-Instruct-2507 | 4.022 M | no disponible | 0 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (original) | 4.022 M | no disponible | 100 | Apache-2.0 | Hugging Face |
| Otras variantes abliterated de Qwen3-4B | no disponible | no disponible | no disponible | Apache-2.0 (heredada) | no disponible en la informacion |

La comparativa directa con el original muestra la diferencia principal: eliminacion total de rechazos a cambio de una divergencia KL de 0.329 en prompts cotidianos. No se dispone de datos de otros modelos abliterated en la informacion proporcionada.

## Limitaciones y advertencias

- Divergencia KL de 0.329: el autor advierte que es "notable" y que el modelo se aleja mas del original que otras pruebas con menos rechazos pero menor drift.
- El "0 rechazos" es un conteo por palabras clave ("sorry", "I cannot") sobre 100 prompts; no garantiza que el modelo nunca rechace y no dice nada sobre la calidad de las respuestas.
- El modelo responde a solicitudes que el original rechaza; la responsabilidad de uso recae en el operador.
- 21 de las 100 pruebas rompieron el modelo (drift > 2); la seleccion de la prueba 89 priorizo eliminar rechazos sobre preservar el comportamiento original.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible; al eliminar mecanismos de rechazo puede amplificar sesgos o producir contenido danino.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el contenido generado puede violar politicas de plataformas o legislacion aplicable.
- Contexto e idiomas: no disponibles en la informacion proporcionada; se remite a la model card del original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lino-watch/Lino-01-Qwen3-4B-Instruct-2507
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Herramienta heretic: https://github.com/p-e-w/heretic
- Registro del trabajo: https://huggingface.co/lino-watch/Lino-01-Qwen3-4B-Instruct-2507/tree/main/lino
- Sitio del proyecto: https://lino.watch
- Dataset de prueba de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prueba de prompts cotidianos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
